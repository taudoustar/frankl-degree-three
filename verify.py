"""Verify a downward transport certificate with no knowledge of its construction.

The original input, not the certificate, determines the points and the set of
rows. Each rational is an exact integer or a numerator/denominator string.
"""

import argparse
import json
from fractions import Fraction
from pathlib import Path


def check(test, message):
    if not test:
        raise ValueError(message)


def rational(s):
    check(isinstance(s, str), "Expected a rational string")
    x = Fraction(s)
    check(x >= 0, "Negative amount")
    return x


def verify(generators, certificate):
    """Return the number of distinct unions and the minimum final score."""
    check(isinstance(generators, list) and generators, "Expected generators")
    family = {frozenset()}
    for a in generators:
        check(isinstance(a, list) and a, "Expected nonempty generators")
        check(all(type(x) is int for x in a), "Expected integer labels")
        family |= {row.union(a) for row in family}

    points = sorted(set().union(*family))
    bit = {x: 1 << i for i, x in enumerate(points)}
    check(isinstance(certificate, dict), "Expected a certificate object")
    check(certificate.get("format") == "frankl-pairing-v1", "Unknown format")
    weights = certificate.get("weights")
    check(isinstance(weights, list) and len(weights) == len(points), "Weight count")
    alpha = dict(zip(points, map(rational, weights)))
    mass = sum(alpha.values())
    check(mass > 0, "All point weights are zero")
    score = {
        sum(bit[x] for x in row): 2 * sum(alpha[x] for x in row) - mass
        for row in family
    }

    transfers = certificate.get("transfers")
    check(isinstance(transfers, list), "Expected a transfer list")
    for item in transfers:
        check(isinstance(item, list) and len(item) == 3, "Malformed transfer")
        upper, lower, s = item
        check(type(upper) is int and type(lower) is int, "Expected integer masks")
        check(upper in score and lower in score, "Transfer outside the family")
        check(lower != upper and lower & upper == lower, "Transfer is not downward")
        amount = rational(s)
        score[upper] -= amount
        score[lower] += amount

    worst = min(score, key=score.get)
    check(score[worst] >= 0, f"Row {worst} has negative balance {score[worst]}")
    return len(score), score[worst]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("family", type=Path)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    size, minimum = verify(
        json.loads(args.family.read_text(encoding="utf-8-sig")),
        json.loads(args.certificate.read_text(encoding="utf-8-sig")),
    )
    print(f"Verified {size} distinct unions. Minimum final score: {minimum}.")
