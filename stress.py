"""Reproducible exact tests, including exhaustive incidence patterns on <=4 edges."""

import argparse
import json
import random
from collections import Counter
from itertools import combinations

from pairing import solve
from verify import verify


def from_columns(m, columns):
    """Turn point-to-generator memberships into the generators themselves."""
    return [[j for j, c in enumerate(columns) if i in c] for i in range(m)]


def small_patterns():
    # With equal columns merged, the only choice left for each nonempty
    # membership pattern of size <= 3 is whether to use it or not.
    for m in range(1, 5):
        possible = [t for k in range(1, 4) for t in combinations(range(m), k)]
        for use in range(1, 1 << len(possible)):
            cols = [c for i, c in enumerate(possible) if use & (1 << i)]
            edges = from_columns(m, cols)
            if all(edges) and len(set(map(tuple, edges))) == m:
                yield edges


def random_pattern(rng):
    # Generate columns directly. Deliberately include nested generators,
    # pairs of children sharing a parent, and cross-parent incidences.
    while True:
        parents = rng.choices([0, 1, 2, 3], [1, 4, 6, 2])[0]
        n = rng.randint(2 if parents else 3, max(3, 8 - 2 * parents))
        base = n + parents
        child_of = list(range(parents))
        if parents and rng.random() < 0.25:
            child_of.append(rng.randrange(parents))
        m = base + len(child_of)
        cols = set()
        for j, p in enumerate(child_of):
            c = base + j
            options = [i for i in range(base) if i != p]
            options += [base + i for i, q in enumerate(child_of) if p == q and i != j]
            if len(options) < 3 or rng.random() < 0.85:
                cols.add((p, c))
            need = max(0, 3 - sum(c in col for col in cols))
            for i in rng.sample(options, rng.randint(need, len(options))):
                cols.add(tuple(sorted((p, c, i))))
        density = rng.uniform(0.08, 0.7)
        for k in range(1, 4):
            for pattern in combinations(range(base), k):
                if rng.random() < density:
                    cols.add(pattern)
        cols = sorted(cols)
        rng.shuffle(cols)
        edges = from_columns(m, cols)
        if min(map(len, edges)) >= 3 and len(set(map(tuple, edges))) == len(edges):
            rng.shuffle(edges)
            return edges


def exercise(edges, total, examples=None):
    local = Counter()
    try:
        certificate = solve(edges, local)
        rows, _ = verify(edges, certificate)
        if rows != local["rows"]:
            raise ArithmeticError("Row counts differ")
    except Exception:
        print("Failing input:", json.dumps(edges))
        raise
    if examples is not None:
        for key in local:
            if key not in examples or sum(map(len, edges)) < sum(
                map(len, examples[key])
            ):
                examples[key] = edges
    total.update(local)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--random", type=int, default=300)
    parser.add_argument("--seed", type=int, default=271828)
    parser.add_argument("--exhaustive", action="store_true")
    args = parser.parse_args()
    rng = random.Random(args.seed)
    total = Counter()
    count = 0
    if args.exhaustive:
        for edges in small_patterns():
            exercise(edges, total)
            count += 1
        print("Exhaustive families checked:", count)
    for _ in range(args.random):
        exercise(random_pattern(rng), total)
        count += 1
    print("Total families checked:", count)
    print(json.dumps(total, indent=2, sort_keys=True))
