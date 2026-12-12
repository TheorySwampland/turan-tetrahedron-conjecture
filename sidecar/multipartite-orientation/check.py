"""Verify the review files, small configurations and exact numerical margins.

The separate cycle_box.py calculation is required only for Theorem 1.3.
No external packages, network access, or proof assistant are needed.
"""
import argparse
import hashlib
import itertools
import math
import shutil
import sys
from fractions import Fraction as F
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CYCLE_SHA = "496084f7441f9b76a89feb88f63f4d0a97f970ffa8c5a6dae355828973707094"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest_files():
    files = []
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf8").splitlines():
        expected, name = line.split("  ", 1)
        source = ROOT / name
        require(not Path(name).is_absolute() and ".." not in Path(name).parts,
                "Expected a relative file name")
        require(source.resolve() == source and source.is_file(), "Not a regular file " + name)
        require(digest(source) == expected, "Digest mismatch for " + name)
        files.append(name)
    require(len(files) == len(set(files)), "Duplicate entry in the manifest")
    require(digest(ROOT / "cycle_box.py") == CYCLE_SHA, "Unexpected interval certificate")
    return files + ["SHA256SUMS"]


def copy_review(files, destination):
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=False)
    for name in files:
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)
        require(digest(target) == digest(ROOT / name), "Copy mismatch for " + name)
    print("Copied", len(files), "review files to a new directory.")


def eligible(triple, arcs):
    # Positions are distinct even if their labels agree.
    for i, u in enumerate(triple):
        others = [v for j, v in enumerate(triple) if j != i]
        if all((u, v) in arcs for v in others):
            return False
        if all((u, v) not in arcs and (v, u) not in arcs for v in others):
            return False
    return True


def induced_cycle(vertices, arcs):
    return all(sum((u, v) in arcs for v in vertices) == 1
               and sum((v, u) in arcs for v in vertices) == 1
               for u in vertices)


def check_obstruction():
    vertices = "abcd"
    pairs = list(itertools.combinations(vertices, 2))
    total = cycles = 0
    for orientations in itertools.product((-1, 0, 1), repeat=len(pairs)):
        arcs = {pair[::sign] for pair, sign in zip(pairs, orientations) if sign}
        full = all(eligible(triple, arcs) for triple in itertools.combinations(vertices, 3))
        require(full == induced_cycle(vertices, arcs), "Failure on four distinct vertices")
        total += 1
        cycles += int(full)
    require((total, cycles) == (729, 6), "Unexpected orientation count")
    print("Lemma 2.1 passed on all 729 labelled orientations, including 6 cycles.")


def key(triple):
    return "".join(sorted(triple))


def template(labels, arrows, distinct):
    arcs = {tuple(pair) for pair in arrows.split()}
    require(all(i in labels and j in labels and i != j and (j, i) not in arcs
                for i, j in arcs), "Bad arc")
    edges = {key(t) for t in distinct.split()} | {key(i + i + j) for i, j in arcs}
    require(all(eligible(t, arcs) for t in edges), "Ineligible triple")
    quads = itertools.combinations_with_replacement(labels, 4)
    for q in quads:
        require(any(key(t) not in edges for t in itertools.combinations(q, 3)),
                "Tetrahedron on " + str(q))
    p = F(sum(key(t) in edges for t in itertools.product(labels, repeat=3)), len(labels)**3)
    return arcs, edges, p


def complement(word, edges):
    return {"".join(str(k + 1) for k in indices)
            for indices in itertools.combinations(range(len(word)), 3)
            if key(word[k] for k in indices) not in edges}


def check_examples():
    arcs = {tuple(p) for p in "ab bc cd da".split()}
    require(F(sum(eligible(t, arcs) for t in itertools.product("abcd", repeat=3)), 64)
            == F(9, 16), "Full four-cycle mass")
    require(template("abcd", "ab bc cd da", "abc bcd cda")[2] == F(30, 64),
            "Four-cycle after one deletion")
    require(template("abc", "ab bc ca", "abc")[2] == F(5, 9), "Cyclic equality")
    labels = "aAbBcC"
    split = {(i, j) for pair in ("aAbB", "bBcC", "cCaA")
             for i in pair[:2] for j in pair[2:]}
    for i, j in ("ab", "bc", "ca"):
        split.remove((i, j))
        split.add((j, i))
    full = " ".join("".join(t) for t in itertools.combinations(labels, 3)
                    if eligible(t, split))
    require(template(labels, " ".join(i+j for i, j in split), full)[2] == F(5, 9),
            "Six-label equality")
    for m in (1, 2, 3, 11, 25):
        n = 3 * m
        edges = m**3 + 3 * math.comb(m, 2) * m
        require(F(6 * edges, n**3) + F(1, n) == F(5, 9), "Finite correction")
        require(F(edges, math.comb(n, 3)) > F(5, 9), "Ordinary finite density")

    labels, arrows, triples = "xzywr", "xy yz zw wx wr ry", "xyz yzw zwx wry"
    first, _, p = template(labels, arrows, triples)
    require(p == F(42, 125), "Two-part example")
    second, edges, p = template(labels, arrows + " xr zr", triples + " yzr")
    require(p == F(54, 125), "Three-part example")
    for arcs, expected in ((first, 2), (second, 1)):
        require(sum(induced_cycle(v, arcs) for v in itertools.combinations(labels, 4))
                == expected, "Induced cycle count")
    forced = {"xxz": "y", "zzx": "w", "yyw": "z", "wwy": "r", "xyw": "z",
              "xyy": "z", "yyr": "z", "zzy": "r", "rrz": "y"}
    for t, fourth in forced.items():
        require(key(t) not in edges, "Expected a nonedge")
        require(all(key(pair + (fourth,)) in edges for pair in itertools.combinations(t, 2)),
                "Fourth vertex does not force a nonedge")
    require(complement("yywwx", edges) == complement("12345", {"345"}), "H3")
    require(complement("xwxyz", edges) == {"123", "124", "234", "135"}, "H4")
    require(complement("yyzzrr", edges) == {"125", "126", "134", "234", "356", "456"}, "M2")
    print("Sections 2, 4 and 5 passed the multiset, equality and induced-subgraph checks.")


def check_margins():
    # All terminating decimals in the manuscript are interpreted as rationals.
    gap = F(19, 200) * (F(3, 32) - F(3, 50)) - F(13, 4096)
    require(gap == F(83, 2560000) > 0, "Penalty margin")
    remainder = F("0.1351") - F(1, 32) - F(1, 4096) - F(19, 3200)
    require(remainder > 0 and remainder**2 > F(39, 4096), "Square-root margin")
    require(F("0.1351") + F("0.111")**2 < F("0.148"), "Pointwise margin")
    require(F("0.097") * F("0.403") > F("0.039"), "Small-part test")
    require(F("0.306") * F("0.792") - F("0.153")**2 > F("0.148"), "Small-part exclusion")
    require(F("1.4")**2 + F("0.794")**2 + 2*F("0.403")**2 < 3-F("0.039"),
            "Four-part exclusion")
    require(F(2, 3)*(F(3, 32) + F("0.039")) < F("0.30")**2, "Three-part margin")
    require(F(10, 147) > F(1, 16), "Missing pair mass")
    print("Sections 7 and 8 passed the selected exact margin checks.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--copy", metavar="DIRECTORY", help="write the reviewed files to a new directory")
    args = parser.parse_args()
    files = manifest_files()
    print("Verified", len(files) - 1, "file digests.")
    check_obstruction()
    check_examples()
    check_margins()
    if args.copy is not None:
        copy_review(files, args.copy)
    print("For Theorem 1.3 also run python3 -B cycle_box.py.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
