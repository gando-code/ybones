"""Exhaustive small-domain comparisons to separate enumerative oracles."""

import hashlib
import itertools
import json
import unittest
from dataclasses import replace

from continuum import (
    Context,
    interval_gate,
    receipt_gate,
    review_report,
    shared_sink,
    thermal_peak,
)


class Verification(unittest.TestCase):
    def test_shared_capacity(self):
        tested = misses = 0
        for a, b, x, y, common, reserve in itertools.product(range(4), repeat=6):
            if reserve > common:
                continue
            available = common - reserve
            # Oracle enumerates every allocation of the common sink.
            expected = any(
                a <= x + i and b <= y + j
                for i in range(available + 1)
                for j in range(available - i + 1)
            )
            actual = shared_sink((a, b), (x, y), common, reserve)
            self.assertEqual(actual, expected)
            naive = a <= x + available and b <= y + available
            misses += naive and not expected
            tested += 1
        print(f"shared capacity: {tested} cases; naive false accepts: {misses}")

    def test_thermal_peak(self):
        tested = misses = 0
        for initial in range(3):
            for loads in itertools.product(range(3), repeat=4):
                for cooling in itertools.product(range(3), repeat=4):
                    # Oracle: maximum contiguous net loading, ending before
                    # current cooling; also consider the initial reservoir.
                    end_peaks = []
                    for end in range(4):
                        end_peaks.append(max(
                            sum(loads[start:end + 1]) - sum(cooling[start:end])
                            + (initial if start == 0 else 0)
                            for start in range(end + 1)
                        ))
                    expected = max(initial, *end_peaks)
                    self.assertEqual(thermal_peak(loads, cooling, initial), expected)
                    terminal = max(0, end_peaks[-1] - cooling[-1])
                    misses += terminal <= 3 < expected
                    tested += 1
        print(f"thermal histories: {tested}; endpoint misses at cap=3: {misses}")

    def test_interval_gate(self):
        tested = misses = 0
        bounds = [(a, b) for a in range(5) for b in range(a, 5)]
        for before, after in itertools.product(bounds, repeat=2):
            comparisons = [
                new - old
                for old in range(before[0], before[1] + 1)
                for new in range(after[0], after[1] + 1)
            ]
            expected = "INDETERMINATE"
            if all(delta <= 0 for delta in comparisons):
                expected = "BOUNDED_NONINCREASE"
            elif all(delta > 0 for delta in comparisons):
                expected = "BOUNDED_INCREASE"
            self.assertEqual(interval_gate(before, after), expected)
            misses += sum(after) <= sum(before) and expected != "BOUNDED_NONINCREASE"
            tested += 1
        print(f"interval cases: {tested}; midpoint unsupported accepts: {misses}")

    def test_receipt_binding(self):
        tested = matches = 0
        for tamper, scope, rev, subject, future, expired, revoked in itertools.product(
            (False, True), repeat=7
        ):
            # Independently varied defects; only the pristine case may match.
            obj = {
                "scope": "site-A" if not scope else "site-B",
                "revision": "v1" if not rev else "v2",
                "subject_sha256": ("b" if subject else "a") * 64,
                "issued": 11 if future else 1,
                "expires": 10 if expired else 20,
            }
            raw = json.dumps(obj, sort_keys=True).encode()
            digest = hashlib.sha256(raw).hexdigest()
            ctx = Context("site-A", "v1", "a" * 64, 10,
                          frozenset({digest}) if revoked else frozenset())
            result = receipt_gate(raw + (b" " if tamper else b""), digest, ctx)
            expected_match = not any((tamper, scope, rev, subject, future, expired, revoked))
            self.assertEqual(result == "PINNED_RECEIPT_MATCH", expected_match)
            matches += result == "PINNED_RECEIPT_MATCH"
            tested += 1
        print(f"receipt cases: {tested}; matches: {matches}")

    def test_malformed(self):
        ctx = Context("site-A", "v1", "a" * 64, 10, frozenset())
        invalid = [
            b"", b"not-json", b"[]", b"null", b"\xff", b"x" * 8193,
            b'{"scope":"a","scope":"b"}',
            b'{"scope":"site-A","revision":"v1","subject_sha256":"'
            + b"a" * 64 + b'","issued":true,"expires":20}',
            b'{"scope":"site-A","revision":"v1","subject_sha256":"'
            + b"a" * 64 + b'","issued":NaN,"expires":20}',
        ]
        for raw in invalid:
            self.assertEqual(receipt_gate(raw, hashlib.sha256(raw).hexdigest(), ctx),
                             "REVIEW")
        raw = json.dumps({
            "scope": "site-A", "revision": "v1", "subject_sha256": "a" * 64,
            "issued": 1, "expires": 20,
        }).encode()
        digest = hashlib.sha256(raw).hexdigest()
        for invalid_ctx in (replace(ctx, now=True), replace(ctx, now=-1),
                            replace(ctx, revoked_receipts=frozenset({"bad"}))):
            self.assertEqual(receipt_gate(raw, digest, invalid_ctx), "REVIEW")
        for bad in (-1, True, float("nan"), float("inf"), 10**13, "2", None):
            with self.assertRaises(ValueError):
                shared_sink((bad, 0), (0, 0), 1)
            with self.assertRaises(ValueError):
                thermal_peak((bad,), (0,))
            with self.assertRaises(ValueError):
                interval_gate((0, 1), (0, bad))
        for fn, args in (
            (shared_sink, ((0, 0), (0, 0), 1, 2)),
            (shared_sink, ((0,), (0, 0), 1)),
            (thermal_peak, ((), ())),
            (thermal_peak, ((0,), (0, 1))),
            (interval_gate, ((2, 1), (0, 1))),
        ):
            with self.assertRaises(ValueError):
                fn(*args)
        print("malformed/boundary cases: 38")

    def test_no_self_authorization(self):
        tested = candidates = 0
        for receipt, energy, thermal, risk in itertools.product(
            ("PINNED_RECEIPT_MATCH", "REVOKED", "REVIEW"),
            (True, False, 1), (True, False, 1),
            ("BOUNDED_NONINCREASE", "BOUNDED_INCREASE", "INDETERMINATE"),
        ):
            report = review_report(receipt, energy, thermal, risk)
            self.assertIs(report["deployment_authorized"], False)
            self.assertEqual(report["ato_status"], "NOT_GRANTED_OR_VERIFIED")
            expected = (receipt == "PINNED_RECEIPT_MATCH" and energy is True
                        and thermal is True and risk == "BOUNDED_NONINCREASE")
            self.assertEqual(report["result"] == "RESEARCH_REVIEW_CANDIDATE", expected)
            candidates += expected
            tested += 1
        print(f"review verdict cases: {tested}; candidates: {candidates}; authorizations: 0")


if __name__ == "__main__":
    unittest.main(verbosity=2)
