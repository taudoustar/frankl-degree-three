"""Construct an exact downward transport certificate for a finite input.

Input: a JSON array of generators, each an array of integer point labels.
This is an executable version of the proof, not a polynomial-time algorithm.
It enumerates all distinct unions, including the empty one. Python >= 3.10.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import lcm
from pathlib import Path


def bits(mask: int):
    """Iterate over one-bit masks in increasing order."""
    while mask:
        bit = mask & -mask
        yield bit
        mask -= bit


def require(test: bool, message: str) -> None:
    if not test:
        raise ArithmeticError(message)


def columns(generators):
    """Merge equal incidence columns and retain a map to original labels."""
    if not isinstance(generators, list) or not generators:
        raise ValueError("Expected a nonempty array of generators")
    raw = []
    for row in generators:
        if not isinstance(row, list) or not row or any(type(x) is not int for x in row):
            raise ValueError("Expected nonempty arrays of integers")
        raw.append(frozenset(row))
    raw = list(dict.fromkeys(raw))
    labels = sorted(set().union(*raw))
    groups = {}
    for i, x in enumerate(labels):
        membership = tuple(j for j, edge in enumerate(raw) if x in edge)
        if len(membership) > 3:
            raise ValueError(f"Point {x} belongs to more than three generators")
        groups.setdefault(membership, []).append(i)
    edges = [0] * len(raw)
    for j, membership in enumerate(groups):
        for e in membership:
            edges[e] |= 1 << j
    return edges, list(groups.values())


class Pairing:
    """All scores use a common integral scale. A cell is (row, generator)."""

    def __init__(self, edges, groups):
        self.edges = edges
        self.groups = groups
        self.stats = Counter()
        self.rows = {0}
        for edge in edges:
            self.rows |= {x | edge for x in self.rows}
        self.stats["rows"] = len(self.rows)
        self.ids = range(len(edges))
        # Weight denominators divide a product of at most three factors
        # (e.g. 4*r*(r+1)). Every fee is split at most once into at most
        # len(edges) parts. This keeps the entire ledger integral.
        self.scale = lcm(*range(1, max(4, len(groups) + 2, len(edges) + 1))) ** 3
        self.flow = Counter()
        self.weights = Counter()
        self.cells = Counter()
        self.first = {}
        self.held = Counter()
        self.ports = set()
        self.portions = Counter()
        self.extra_sources = set()

    def move(self, source, target, amount):
        """A transfer within a row or from a row to a subset."""
        u, _ = source
        x, _ = target
        require(amount >= 0 and isinstance(amount, int), "Nonintegral or negative flow")
        require(x & ~u == 0, "Attempted to pay from a nonsuperset")
        self.cells[source] -= amount
        self.cells[target] += amount
        if u != x:
            self.flow[u, x] += amount

    def setup(self):
        edges = self.edges
        ids = self.ids
        self.parent = {}
        self.child = {}
        for c in ids:
            supersets = [p for p in ids if c != p and not edges[c] & ~edges[p]]
            if supersets:
                require(len(supersets) == 1, "A child has multiple parents")
                p = supersets[0]
                self.parent[c] = p
                self.child.setdefault(p, c)
        self.C = set(self.parent)
        self.P = set(self.child)
        self.N = set(ids) - self.C - self.P
        require(not self.C & self.P, "Three levels of nesting")
        self.stats["nested_pairs"] = len(self.C)

        special = 0
        for c in self.C:
            special |= edges[c]
        self.special = special
        self.L = {g: edges[g] & ~special for g in self.N}
        self.total = {}
        self.alpha = {}
        self.bonus = {}
        unit = self.scale
        for c in sorted(self.C):
            self.alpha[c] = {
                x: 2 * unit // edges[c].bit_count() for x in bits(edges[c])
            }
            self.total[c] = 2 * unit

        for g in sorted(self.N):
            reg = list(bits(self.L[g]))
            sp = list(bits(edges[g] & special))
            r = len(reg)
            a, b = {}, {}
            if not sp:
                # A witness of at most three points suffices because a point
                # belongs to at most two generators other than g.
                triple = next(
                    t
                    for t in combinations(reg, 3)
                    if not any(i != g and not sum(t) & ~edges[i] for i in ids)
                )
                a = {x: unit // 3 for x in triple}
                b = a.copy()
                self.total[g] = unit
                self.stats["no_special"] += 1
            elif r >= 2:
                delta = unit // (2 * (r + 1))
                t = unit // 4 + delta // 2
                u = (unit + delta - t) // r
                a = {x: u for x in reg}
                a[sp[0]] = t
                b = {x: u - delta // 2 for x in reg}
                b[sp[0]] = unit // 2
                self.total[g] = unit + delta
                self.stats["many_regular"] += 1
            elif r == 1:
                a = {x: unit // 2 for x in reg + sp[:2]}
                b = {reg[0]: unit // 4}
                self.total[g] = 3 * unit // 2
                self.stats["one_regular"] += 1
            else:
                a = {x: unit // 2 for x in sp[:3]}
                self.total[g] = 3 * unit // 2
                self.stats["no_regular"] += 1
            self.alpha[g] = a
            self.bonus[g] = b
            require(sum(b.values()) <= self.total[g], "Bonus weights exceed total")

        for e, a in self.alpha.items():
            require(sum(a.values()) == self.total[e], "Wrong edge weight")
            self.weights.update(a)

    def mass(self, e, x):
        return sum(v for bit, v in self.alpha[e].items() if bit & x)

    def prepare_rows(self):
        self.R = {}
        self.D = {}
        for x in sorted(self.rows):
            residual = {g: e & ~x for g, e in enumerate(self.edges) if e & ~x}
            deps = {
                g: {h for h, r in residual.items() if h != g and not r & ~s}
                for g, s in residual.items()
            }
            self.R[x] = residual
            self.D[x] = deps
            for e in self.total:
                self.cells[x, e] = 2 * self.mass(e, x) - self.total[e]
                if e in residual and deps[e] <= {self.parent.get(e)}:
                    key = (x | self.edges[e], e)
                    require(key not in self.first, "First matching is not injective")
                    self.first[key] = x

    def use_bonus(self, x, e, f, reason):
        """Use a disjoint portion of the unpaired full cell (x union f,e)."""
        r = self.R[x][e]
        u = x | self.edges[f]
        require(
            (u, e) not in self.first and not self.edges[e] & ~u,
            "A bonus does not come from an unpaired full cell",
        )
        for z in bits(r):
            key = u, e, z
            require(key not in self.ports, "A bonus point was used twice")
            self.ports.add(key)
        value = sum(self.bonus[e].get(z, 0) for z in bits(r))
        self.move((u, e), (x, e), value)
        self.stats["bonus_" + reason] += 1

    def parent_payment(self, x, p, target, amount, *, redirected=False):
        """The full child at x union p is free when only p is added."""
        require(not self.D[x][p], "Parent is not alone")
        u = x | self.edges[p]
        d = self.child[p]
        require(
            (u, d) not in self.first and not self.edges[d] & ~x,
            "Parent payment collides with a match",
        )
        self.portions[u, d] += amount
        require(self.portions[u, d] <= 2 * self.scale, "Parent overspent")
        self.move((u, d), target, amount)
        self.stats["parent_redirect" if redirected else "parent_single"] += 1

    def tied_parents(self, x, p, q, target, amount):
        """Two terminal parents share a singleton with an ordinary generator."""
        r = self.R[x]
        require(r[p] == r[q] and r[p].bit_count() == 1, "Unexpected parent tie")
        c = self.child[p]
        require(not self.edges[c] & ~x and self.edges[p] & ~x, "Wrong child status")
        self.move((x, c), target, amount)
        key = x, c
        if key not in self.first:
            self.stats["tie_unpaired"] += 1
            return
        old = self.first[key]
        self.held[key] += amount
        require(self.held[key] <= self.scale, "Excessive reduction of a first match")
        lost = x & ~old
        require(lost == self.R[old][c], "The child does not reconstruct the row")
        if not lost & ~self.edges[q]:
            require(lost.bit_count() == 1, "Expected a single lost point")
            self.stats["tie_self"] += 1
        else:
            # Do not move money directly from old union q to x. The two
            # rows may be incomparable. Reduce x -> old and top up old.
            self.parent_payment(old, q, (old, c), amount, redirected=True)
            kind = "tie_double" if self.R[old][q].bit_count() == 2 else "tie_single"
            self.stats[kind] += 1

    def charge_child(self, x, c):
        p = self.parent[c]
        d = self.D[x][c] - {p}
        if not d:
            return
        value = 2 * self.scale // len(d)
        require(value * len(d) == 2 * self.scale, "Inexact child split")
        for f in sorted(d):
            require(self.R[x][f].bit_count() == 1, "Child target is not a singleton")
            if f in self.P:
                if self.R[x][c].bit_count() == 1:
                    self.stats["child_self"] += 1
                    continue
                self.parent_payment(x, f, (x, c), value)
                self.stats["child_to_parent"] += 1
            else:
                self.move((x, f), (x, c), value)
                if f in self.N:
                    if len(d) == 1:
                        self.use_bonus(x, f, c, "special")
                    self.stats["child_to_ordinary"] += 1
                else:
                    self.stats["child_to_child"] += 1
        if len(d) > 1:
            self.stats["child_split"] += 1

    def supplement(self, x, g):
        delta = self.total[g] - self.scale
        if not delta or 2 * self.mass(g, x) >= delta:
            return
        d = self.D[x][g]
        f = min(d)
        add = self.R[x][f]
        require(not add & ~self.L[g] and not x & self.L[g], "Supplement is not regular")
        y = x | add
        require(y & ~self.L[g] == x and y in self.rows, "Supplement inverse failed")
        require((y, g) not in self.extra_sources, "Reused a supplement")
        self.extra_sources.add((y, g))
        self.move((y, g), (x, g), delta)
        self.stats["supplement"] += 1
        if self.R[y][g].bit_count() == 1:
            self.stats["supplement_singleton"] += 1

    def charge_ordinary(self, x, g, terminals):
        deps = self.D[x]
        d = deps[g]
        r = self.R[x]
        if not d:
            return
        if d & self.C:
            c = min(d & self.C)
            self.move((x, c), (x, g), self.total[g])
            self.stats["ordinary_to_child"] += 1
            return
        self.supplement(x, g)
        # One representative per class of terminal parents.
        targets = [(e,) for e in sorted(d & self.N)]
        classes = defaultdict(list)
        for p in sorted(d & terminals):
            classes[r[p]].append(p)
        targets.extend(tuple(ps) for ps in classes.values())
        if not targets:
            require(d <= self.P and all(r[g] == r[p] for p in d), "Invalid self charge")
            if len(d) == 1:
                self.use_bonus(x, g, min(d), "virtual")
            self.stats["self_charge"] += 1
            return
        fee = self.scale // len(targets)
        require(fee * len(targets) == self.scale, "Inexact ordinary split")
        for group in targets:
            e = group[0]
            if e in self.P:
                if len(group) == 1:
                    self.parent_payment(x, e, (x, g), fee)
                else:
                    p, q = group
                    self.tied_parents(x, p, q, (x, g), fee)
                continue
            self.move((x, e), (x, g), fee)
            if d == {e}:
                self.use_bonus(x, e, g, "simple")
            elif len(d) == 2 and len(deps[e]) == 1:
                p = next(iter(d - {e}))
                if p in self.P and deps[e] == {p} and r[p] == r[e]:
                    self.use_bonus(x, e, g, "triple")
            self.stats["ordinary_to_ordinary"] += 1
        if len(targets) > 1:
            self.stats["ordinary_split"] += 1

    def small(self, e):
        edge = self.edges[e]
        unit = self.scale
        for z in bits(edge):
            self.weights[z] = unit
        for x in self.rows:
            self.cells[x, e] = (2 * (x & edge).bit_count() - edge.bit_count()) * unit
        for x in self.rows:
            if not x & edge:
                self.move((x | edge, e), (x, e), edge.bit_count() * unit)
        self.stats["small_edge"] = 1

    def construct(self):
        e = min(self.ids, key=lambda i: self.edges[i].bit_count())
        if self.edges[e].bit_count() <= 2:
            self.small(e)
        else:
            self.setup()
            self.prepare_rows()
            for x in sorted(self.rows):
                deps, r = self.D[x], self.R[x]
                terminals = {
                    p
                    for p in self.P & r.keys()
                    if deps[p] <= self.P and all(r[q] == r[p] for q in deps[p])
                }
                for c in sorted(self.C & r.keys()):
                    self.charge_child(x, c)
                for g in sorted(self.N & r.keys()):
                    self.charge_ordinary(x, g, terminals)
            for key, x in self.first.items():
                _, e = key
                self.move(key, (x, e), self.total[e] - self.held[key])
            self.stats["first_matches"] = len(self.first)
        for (row, i), value in self.cells.items():
            require(
                value >= 0,
                f"Overdraft at reduced row {row}, generator {i}: "
                f"{F(value, self.scale)}",
            )
        return self.certificate()

    def certificate(self):
        def fraction(a):
            return str(F(a, self.scale))

        weights = ["0"] * sum(map(len, self.groups))
        expansion = {}
        for j, group in enumerate(self.groups):
            weights[group[0]] = fraction(self.weights[1 << j])
            expansion[1 << j] = sum(1 << i for i in group)
        decode = {x: sum(expansion[z] for z in bits(x)) for x in self.rows}
        transfers = [
            [decode[u], decode[x], fraction(t)]
            for (u, x), t in sorted(self.flow.items())
            if t
        ]
        return {
            "format": "frankl-pairing-v1",
            "weights": weights,
            "transfers": transfers,
        }


def solve(generators, stats=None):
    """Return a JSON-serializable certificate, collecting optional diagnostics."""
    run = Pairing(*columns(generators))
    certificate = run.construct()
    if stats is not None:
        stats.update(run.stats)
    return certificate


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("family", type=Path)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    if args.family.resolve() == args.certificate.resolve():
        parser.error("Choose a certificate path different from the input")
    diagnostics = Counter()
    cert = solve(json.loads(args.family.read_text(encoding="utf-8-sig")), diagnostics)
    args.certificate.write_text(
        json.dumps(cert, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps(diagnostics, sort_keys=True))
