"""Pure finite model for the strict twelve-label diagonal C3 frontier.

All dependencies are standard library. This file launches no executable and
performs no resource or artifact mutation. The accepted count reduction is
documented separately; all reconstructed templates still need literal reception.
"""

from itertools import combinations

LABELS = tuple(range(12))
ARC_KEY = tuple((i, j, d) for i in range(4) for j in range(4) for d in range(3)
                if i != j or d != 0)
ARC_ID = {key: index for index, key in enumerate(ARC_KEY, 1)}


def arc_id(a, b):
    assert a != b
    return ARC_ID[(a // 3, b // 3, (b-a) % 3)]


def shifted(vertices, step):
    return tuple(sorted(3*(v//3)+(v+step) % 3 for v in vertices))


def reverse_id(var):
    i, j, d = ARC_KEY[var-1]
    return ARC_ID[(j, i, (-d) % 3)]


def fan_pair(center, left, right):
    return tuple(sorted((arc_id(center, left), arc_id(center, right))))


def model(degrees=(5, 4, 4, 4), deletion="either"):
    """Encode row degrees and quartet coverage by actual stars or one deletion.

    deletion='either' uses one selector: false deletes row0, true deletes row1.
    An integer fixes a deleted row. None deletes nothing, for generic controls.
    """
    if len(degrees) != 4 or any(type(d) is not int or not 0 <= d <= 11 for d in degrees):
        raise ValueError("four row degrees between zero and eleven are required")
    if not (deletion is None or deletion == "either" or type(deletion) is int and 0 <= deletion < 4):
        raise ValueError("deletion must be either, a row index, or None")
    opposites = sorted({tuple(sorted((-var, -reverse_id(var)))) for var in range(1, 45)})
    all_fans = sorted({fan_pair(a, b, c) for a in (0, 3, 6, 9)
                       for b, c in combinations([v for v in LABELS if v != a], 2)})
    impossible_fans = [pair for pair in all_fans if reverse_id(pair[0]) == pair[1]]
    fans = [pair for pair in all_fans if pair not in impossible_fans]
    fan_ids = {pair: 45+i for i, pair in enumerate(fans)}
    next_var = 44+len(fans)
    selector = None
    if deletion == "either":
        next_var += 1
        selector = next_var
    degree_clauses = []
    for row, degree in enumerate(degrees):
        row_vars = [i for i, key in enumerate(ARC_KEY, 1) if key[0] == row]
        degree_clauses.extend(tuple(-v for v in subset)
                              for subset in combinations(row_vars, degree+1))
        degree_clauses.extend(tuple(subset)
                              for subset in combinations(row_vars, len(row_vars)-degree+1))
    fan_clauses = []
    for pair, var in fan_ids.items():
        a, b = pair
        fan_clauses.extend([(-var, a), (-var, b), (var, -a, -b)])
    quartet_reps = sorted({min(shifted(q, d) for d in range(3)) for q in combinations(LABELS, 4)})
    quartet_clauses = []
    quartet_record = []
    for quartet in quartet_reps:
        full_rows = [i for i in range(4) if all(3*i+d in quartet for d in range(3))]
        assert len(full_rows) <= 1
        if type(deletion) is int and deletion in full_rows:
            continue
        terms = {fan_ids[pair] for a in quartet
                 for b, c in combinations([v for v in quartet if v != a], 2)
                 if (pair := fan_pair(a, b, c)) in fan_ids}
        if deletion == "either":
            if 0 in full_rows:
                terms.add(-selector)
            elif 1 in full_rows:
                terms.add(selector)
        clause = tuple(sorted(terms))
        quartet_clauses.append(clause)
        quartet_record.append((quartet, clause))
    clauses = opposites+degree_clauses+fan_clauses+quartet_clauses
    return {"degrees": tuple(degrees), "deletion": deletion, "arc_key": ARC_KEY,
            "fan_ids": fan_ids, "impossible_fans": impossible_fans,
            "selector": selector, "variables": next_var, "clauses": clauses,
            "opposite_clauses": opposites, "degree_clauses": degree_clauses,
            "fan_clauses": fan_clauses, "quartet_clauses": quartet_clauses,
            "quartet_record": quartet_record}


def selected_row(instance, selector_value=False):
    return int(selector_value) if instance["deletion"] == "either" else instance["deletion"]


def extension(instance, chosen_arcs, selector_value=False):
    values = [False]*(instance["variables"]+1)
    for var in chosen_arcs:
        if not 1 <= var <= 44:
            raise ValueError("arc variable outside 1 through 44")
        values[var] = True
    for (a, b), var in instance["fan_ids"].items():
        values[var] = values[a] and values[b]
    if instance["selector"] is not None:
        values[instance["selector"]] = bool(selector_value)
    return values


def satisfies(clauses, values):
    return all(any(values[abs(v)] == (v > 0) for v in clause) for clause in clauses)


def decode(chosen_arcs, deleted_row):
    chosen_arcs = set(chosen_arcs)
    edges = {tuple(sorted((a, a, b))) for a in LABELS for b in LABELS
             if a != b and arc_id(a, b) in chosen_arcs}
    for triple in combinations(LABELS, 3):
        if deleted_row is not None and all(v//3 == deleted_row for v in triple):
            continue
        forced_absent = any(all(arc_id(a, b) in chosen_arcs for b in triple if b != a)
                            for a in triple)
        if not forced_absent:
            edges.add(triple)
    return {"weights": [1]*12, "edges": [list(e) for e in sorted(edges)]}


def orbit_arcs_from_template(candidate):
    chosen = set()
    for a, b, c in candidate["edges"]:
        if a == b:
            chosen.add(arc_id(a, c))
        elif b == c:
            chosen.add(arc_id(b, a))
    return chosen


def row_degrees(chosen_arcs):
    return tuple(sum(var in chosen_arcs for var, key in enumerate(ARC_KEY, 1) if key[0] == i)
                 for i in range(4))


def tournament_control():
    return {var for var, (i, j, d) in enumerate(ARC_KEY, 1) if i < j or i == j and d == 1}
