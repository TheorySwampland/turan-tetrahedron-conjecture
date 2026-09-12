"""Constant nine-label correlated lift; no launcher or resource policy."""

from itertools import combinations, combinations_with_replacement

LABELS = tuple(range(9))
TRIPLES = tuple(combinations_with_replacement(LABELS, 3))


def block(vertex):
    return vertex // 3


def color(vertex):
    return vertex % 3


def shifts(phase):
    assert phase in (1, 2)
    result = {(0, 1): 0, (1, 2): 0, (2, 0): phase}
    result.update({(b, a): (1 - s) % 3 for (a, b), s in tuple(result.items())})
    return result


def pair_link(left, right, link_color):
    if left == right:
        return left == link_color
    return {left, right} != {link_color, (link_color + 1) % 3}


def base_edge(triple, shift):
    rows = tuple(block(v) for v in triple)
    if len(set(rows)) == 1:
        colors = tuple(color(v) for v in triple)
        if len(set(colors)) == 3:
            return True
        if len(set(colors)) == 1:
            return False
        repeated = next(c for c in colors if colors.count(c) == 2)
        singleton = next(c for c in colors if c != repeated)
        return singleton == (repeated + 1) % 3
    if len(set(rows)) == 2:
        double = next(r for r in rows if rows.count(r) == 2)
        single = next(r for r in rows if r != double)
        left, right = (color(v) for v in triple if block(v) == double)
        outside = next(color(v) for v in triple if block(v) == single)
        return pair_link(left, right, (outside + shift[double, single]) % 3)
    return False


def make_model(phase):
    shift = shifts(phase)
    base = frozenset(t for t in TRIPLES if base_edge(t, shift))
    available = []
    for i in range(3):
        for j in range(3):
            for k in range(3):
                triple = (i, 3 + j, 6 + k)
                legal = True
                for v in triple:
                    others = tuple(x for x in triple if x != v)
                    if all(tuple(sorted((v, v, x))) in base for x in others):
                        legal = False
                if legal:
                    available.append(triple)
    conflicts = []
    for first, second in combinations(available, 2):
        different = [r for r in range(3) if first[r] != second[r]]
        if len(different) != 1:
            continue
        r = different[0]
        doubled = (first[r], second[r])
        other = [first[s] for s in range(3) if s != r]
        if all(tuple(sorted((*doubled, v))) in base for v in other):
            conflicts.append((first, second))
    assert len(available) == 18 and len(conflicts) == 9
    assert sorted(t for e in conflicts for t in e) == sorted(available)
    return {"phase": phase, "base": base, "available": tuple(available),
            "conflicts": tuple(conflicts)}


def product(triple, weights):
    a, b, c = triple
    return weights[a] * weights[b] * weights[c]


def template(model, weights):
    chosen = set(model["base"])
    for first, second in model["conflicts"]:
        chosen.add(first if product(first, weights) >= product(second, weights) else second)
    return tuple(sorted(chosen))


def numerator(model, weights):
    value = sum((3 if len(set(t)) == 2 else 6) * product(t, weights)
                for t in model["base"])
    value += 6 * sum(max(product(a, weights), product(b, weights))
                     for a, b in model["conflicts"])
    return value
