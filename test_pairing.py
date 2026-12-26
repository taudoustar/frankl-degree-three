"""Regression and negative tests. Run with python -m unittest -v."""

import json
import unittest
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path

from pairing import solve
from verify import verify

EXAMPLES = Path(__file__).parent / "examples"


def load(name):
    return json.loads((EXAMPLES / name).read_text(encoding="utf-8"))


class PairingTests(unittest.TestCase):
    def test_published_certificate(self):
        edges = load("nested.json")
        stats = Counter()
        certificate = solve(edges, stats)
        self.assertEqual(certificate, load("certificate.json"))
        self.assertEqual(verify(edges, certificate), (24, 0))
        self.assertEqual(stats["tie_double"], 1)
        # X={0,4,5,6,7,8}, A={5,7,8}, Q={3,4,5,7,8}.
        self.assertIn([497, 416, "1"], certificate["transfers"])
        self.assertIn([440, 416, "1"], certificate["transfers"])

    def test_named_branches(self):
        for name, edges in load("regressions.json").items():
            with self.subTest(branch=name):
                stats = Counter()
                certificate = solve(edges, stats)
                verify(edges, certificate)
                self.assertGreater(stats[name], 0)

    def test_twins_repetitions_and_labels(self):
        for edges in (
            [[0]],
            [[-9, 1, 3], [-9, 1, 3], [2, 1, -9]],
            [[4, 4, 12], [12, 17], [17, 4]],
            [[1000, 4, -5, 0], [-5, 0, 3], [3, 4], [-5, 0, 4, 3]],
        ):
            with self.subTest(edges=edges):
                verify(edges, solve(edges))

    def test_all_upper_sets_on_small_example(self):
        # A second direct check of the consequence for monotone row weights.
        edges = [[0, 1, 2], [0, 2, 3, 4], [2, 3, 4], [0, 1, 4]]
        alpha = list(map(Fraction, solve(edges)["weights"]))
        rows = set()
        for k in range(len(edges) + 1):
            for chosen in combinations(edges, k):
                rows.add(frozenset().union(*chosen))
        rows = list(rows)
        for mask in range(1 << len(rows)):
            selected = {x for i, x in enumerate(rows) if mask & (1 << i)}
            if all(y in selected for x in selected for y in rows if x <= y):
                score = sum(2 * sum(alpha[v] for v in x) - sum(alpha) for x in selected)
                self.assertGreaterEqual(score, 0)

    def test_reject_bad_inputs(self):
        for bad in ([], [[]], [[False]], [["x"]], [[1], [1, 2], [1, 3], [1, 4]]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                solve(bad)

    def test_tampering(self):
        edges = [[0, 1]]
        original = solve(edges)
        self.assertEqual(verify(edges, original), (2, 0))
        for change in (
            {"weights": ["0", "0"]},
            {"weights": ["-1", "2"]},
            {"transfers": []},
            {"transfers": [[3, 0, "2"]]},
            {"transfers": [[0, 3, "1"]]},
            {"transfers": [[3, 0, "-1"]]},
            {"transfers": [[3, 1, "1"]]},
            {"transfers": [[3, 0, "0.9999999999999999999999999999"]]},
        ):
            with self.subTest(change=change), self.assertRaises(ValueError):
                verify(edges, {**original, **change})


if __name__ == "__main__":
    unittest.main()
