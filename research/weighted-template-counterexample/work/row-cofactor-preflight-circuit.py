"""Small, deterministic CNF circuits for exact finite-width arithmetic.

A bitvector is a nonempty little-endian tuple of signed CNF literals.  Literal
``v`` denotes Boolean variable v; ``-v`` denotes its negation.  Arithmetic
``add``, ``sub``, and ``neg`` is unsigned modulo the requested width: inputs
are zero-extended or truncated.  Call ``extend(..., signed=True)`` explicitly
before arithmetic when an input needs two's-complement sign extension.

``signed_mul`` interprets both operands as two's-complement integers and
returns their exact product in len(a) + len(b) bits.  Its short-operand
schoolbook circuit never replaces a short input with a full-width multiplier.

Every nontrivial gate has both a Tseitin CNF definition and a topologically
ordered record.  ``evaluate`` follows those records to supply the unique
canonical gate assignment for given primary and free auxiliary variables.
It does not assert satisfaction of clauses added by a model builder.

This module uses only the Python standard library and performs no work on
import beyond defining its type alias and class.
"""

from collections.abc import Iterable, Mapping, Sequence


BitVector = tuple[int, ...]


class Circuit:
    """A shared Boolean circuit with public DIMACS clauses and gate records.

    ``variables`` is the greatest allocated variable ID.  Variables 1 through
    ``primary`` are primary inputs.  The next variable is fixed true by a unit
    clause, so the default constructor has ``true == 79`` and ``false == -79``.
    A gate record is ``(operation, output, left_literal, right_literal)``;
    operations are ``"and"`` and ``"xor"``.  OR uses De Morgan's law and
    therefore requires only an AND record and a negated output literal.

    ``newvar`` allocates an otherwise free auxiliary input.  Model builders
    may append clauses directly to ``clauses``.  They must not mutate existing
    gate records, variable IDs, or existing gate definitions.
    """

    def __init__(self, primary: int = 78) -> None:
        if type(primary) is not int or primary < 0:
            raise ValueError("primary must be a nonnegative integer")
        self.primary = primary
        self.variables = primary
        self.clauses: list[tuple[int, ...]] = []
        self.gates: list[tuple[str, int, int, int]] = []
        self._cache: dict[tuple[str, int, int], int] = {}
        self._free: set[int] = set()
        self.true = self.newvar()
        self._free.remove(self.true)
        self.false = -self.true
        self.clauses.append((self.true,))

    def newvar(self) -> int:
        """Allocate a free Boolean input; pass its value in evaluate's extra."""
        self.variables += 1
        self._free.add(self.variables)
        return self.variables

    def _literal(self, literal: int) -> int:
        if type(literal) is not int or not 1 <= abs(literal) <= self.variables:
            raise ValueError("a literal must name an allocated nonzero variable")
        return literal

    @staticmethod
    def _width(width: int) -> int:
        if type(width) is not int or width < 1:
            raise ValueError("a bitvector width must be a positive integer")
        return width

    def _word(self, bits: Iterable[int]) -> BitVector:
        word = tuple(self._literal(bit) for bit in bits)
        if not word:
            raise ValueError("a bitvector must be nonempty")
        return word

    def _gate(self, operation: str, a: int, b: int) -> int:
        """Allocate a cached gate after simplification and input ordering."""
        key = (operation, a, b)
        existing = self._cache.get(key)
        if existing is not None:
            return existing
        result = self.newvar()
        self._free.remove(result)
        self._cache[key] = result
        self.gates.append((operation, result, a, b))
        if operation == "and":
            # result <=> a AND b, valid also when a or b is a negative literal.
            self.clauses.extend(((-a, -b, result), (a, -result), (b, -result)))
        elif operation == "xor":
            # Equal inputs force -result; unequal inputs force result.
            self.clauses.extend(
                ((a, b, -result), (-a, -b, -result),
                 (a, -b, result), (-a, b, result))
            )
        else:
            raise ValueError("unsupported gate operation")
        return result

    def and_(self, a: int, b: int) -> int:
        """Conjunction with constant, equality, opposite, and cache folding."""
        a, b = self._literal(a), self._literal(b)
        if a == self.false or b == self.false or a == -b:
            return self.false
        if a == self.true:
            return b
        if b == self.true or a == b:
            return a
        if b < a:
            a, b = b, a
        return self._gate("and", a, b)

    def xor(self, a: int, b: int) -> int:
        """Exclusive OR; input signs are folded into the output literal."""
        a, b = self._literal(a), self._literal(b)
        if a == b:
            return self.false
        if a == -b:
            return self.true
        if a == self.false:
            return b
        if b == self.false:
            return a
        if a == self.true:
            return -b
        if b == self.true:
            return -a
        negative = (a < 0) != (b < 0)
        a, b = abs(a), abs(b)
        if b < a:
            a, b = b, a
        result = self._gate("xor", a, b)
        return -result if negative else result

    def or_(self, a: int, b: int) -> int:
        """Disjunction represented by a negated AND of negated inputs."""
        a, b = self._literal(a), self._literal(b)
        return -self.and_(-a, -b)

    def all(self, literals: Iterable[int]) -> int:
        """Conjoin literals in input order; the empty conjunction is true."""
        result = self.true
        for literal in literals:
            result = self.and_(result, literal)
        return result

    def any(self, literals: Iterable[int]) -> int:
        """Disjoin literals in input order; the empty disjunction is false."""
        result = self.false
        for literal in literals:
            result = self.or_(result, literal)
        return result

    def const(self, integer: int, width: int) -> BitVector:
        """Encode integer modulo 2**width, including negative integers."""
        if type(integer) is not int:
            raise ValueError("a bitvector constant must be an integer")
        self._width(width)
        return tuple(self.true if (integer >> bit) & 1 else self.false
                     for bit in range(width))

    def extend(self, a: Iterable[int], width: int, signed: bool = True) -> BitVector:
        """Truncate to width or extend with a's sign bit (zero if unsigned)."""
        self._width(width)
        word = self._word(a)
        if width <= len(word):
            return word[:width]
        padding = word[-1] if signed else self.false
        return word + (padding,) * (width - len(word))

    def add(self, a: Iterable[int], b: Iterable[int], width: int) -> BitVector:
        """Return (unsigned(a) + unsigned(b)) modulo 2**width.

        Ripple addition uses s = a XOR b XOR carry and
        carry_next = (a AND b) OR ((a XOR b) AND carry).  The last carry is
        deliberately omitted because it lies outside the requested width.
        """
        left = self.extend(a, width, signed=False)
        right = self.extend(b, width, signed=False)
        carry = self.false
        result = []
        for index, (abit, bbit) in enumerate(zip(left, right)):
            different = self.xor(abit, bbit)
            result.append(self.xor(different, carry))
            if index + 1 < width:
                carry = self.or_(self.and_(abit, bbit),
                                 self.and_(different, carry))
        return tuple(result)

    def neg(self, a: Iterable[int], width: int) -> BitVector:
        """Return -unsigned(a) modulo 2**width via bitwise complement plus 1."""
        word = self.extend(a, width, signed=False)
        return self.add(tuple(-bit for bit in word), self.const(1, width), width)

    def sub(self, a: Iterable[int], b: Iterable[int], width: int) -> BitVector:
        """Return (unsigned(a) - unsigned(b)) modulo 2**width."""
        return self.add(a, self.neg(b, width), width)

    def signed_mul(self, a: Iterable[int], b: Iterable[int]) -> BitVector:
        """Return an exact two's-complement product with len(a) + len(b) bits.

        Let Ua, Ub be the unsigned words, m and n their widths, and sa, sb
        their sign bits.  Their signed product equals

            Ua*Ub - 2**m*sa*Ub - 2**n*sb*Ua  (modulo 2**(m+n)).

        The omitted positive term 2**(m+n)*sa*sb is zero modulo the output
        modulus.  The exact signed product always fits the output width, so
        the returned residue is also its exact two's-complement encoding.
        For a compact circuit, combine the unsigned sign-B row with its
        correction.  The same expression is

            sum(Ua*b[j]*2**j for j < n-1)
            - Ua*sb*2**(n-1) - sa*Ub*2**m.

        The schoolbook sum iterates over the shorter operand.  The two final
        subtractions operate only on their affected suffixes of m+1 and n
        bits; lower bits cannot change when subtracting a multiple of their
        place value.  All sign-A partial products share the earlier AND gates.
        """
        left, right = self._word(a), self._word(b)
        # Canonical operand order also shares gates for reversed calls.
        if (len(left), left) < (len(right), right):
            left, right = right, left
        m, n = len(left), len(right)
        width = m + n
        zero = self.false
        product = (zero,) * width
        for shift, multiplier_bit in enumerate(right[:-1]):
            row = ((zero,) * shift
                   + tuple(self.and_(bit, multiplier_bit) for bit in left)
                   + (zero,) * (n - shift))
            product = self.add(product, row, width)
        sign_right = tuple(self.and_(right[-1], bit) for bit in left)
        product = (product[:n - 1]
                   + self.sub(product[n - 1:], sign_right, m + 1))
        sign_left = tuple(self.and_(left[-1], bit) for bit in right)
        return product[:m] + self.sub(product[m:], sign_left, n)

    @staticmethod
    def _boolean(value: bool | int) -> bool:
        if type(value) not in (bool, int) or value not in (False, True):
            raise ValueError("an assignment value must be Boolean or integer 0/1")
        return bool(value)

    def evaluate(
        self,
        primaryvalues: Mapping[int, bool | int] | Sequence[bool | int],
        extra: Mapping[int, bool | int] | None = None,
    ) -> dict[int, bool]:
        """Assign all circuit variables from primary and free auxiliary inputs.

        A primary mapping must contain exactly IDs 1 through ``primary``.
        A primary sequence has length ``primary`` and starts at variable 1.
        ``extra`` must assign exactly the free IDs returned by ``newvar``;
        it may not overwrite primary inputs, the constant, or defined gates.
        Output is an ID-to-Boolean dictionary; a negative literal's value is
        the negation of its positive ID's value.  Appended model clauses are
        not checked here, allowing separate evaluation and clause auditing.
        """
        if isinstance(primaryvalues, Mapping):
            if (any(type(key) is not int for key in primaryvalues)
                    or set(primaryvalues) != set(range(1, self.primary + 1))):
                raise ValueError("primary mapping must assign exactly the primary IDs")
            values = {key: self._boolean(value)
                      for key, value in primaryvalues.items()}
        else:
            if len(primaryvalues) != self.primary:
                raise ValueError("primary sequence length must equal primary")
            values = {index: self._boolean(value)
                      for index, value in enumerate(primaryvalues, start=1)}
        auxiliary = {} if extra is None else extra
        if (any(type(key) is not int for key in auxiliary)
                or set(auxiliary) != self._free):
            raise ValueError("extra must assign exactly the free auxiliary IDs")
        values.update({key: self._boolean(value) for key, value in auxiliary.items()})
        values[self.true] = True

        def literal_value(literal: int) -> bool:
            value = values[abs(literal)]
            return value if literal > 0 else not value

        for operation, output, a, b in self.gates:
            left, right = literal_value(a), literal_value(b)
            if operation == "and":
                values[output] = left and right
            elif operation == "xor":
                values[output] = left != right
            else:
                raise ValueError("unsupported gate record")
        return values
