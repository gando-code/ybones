"""Compare augmenting-path solver with exhaustive cut enumeration."""

import itertools
import unittest

from capacity_network import deliverable, sink_outage_report


def cut_oracle(demand, capacity, links):
    """Enumerate all source-side partitions; calculate their exact cut costs."""
    n, m = len(demand), len(capacity)
    return min(
        sum(demand[i] for i in range(n) if not a[i])
        + sum(links[i][j] for i in range(n) for j in range(m) if a[i] and not b[j])
        + sum(capacity[j] for j in range(m) if b[j])
        for a in itertools.product((False, True), repeat=n)
        for b in itertools.product((False, True), repeat=m)
    )


class NetworkVerification(unittest.TestCase):
    def test_cut_oracle_and_outages(self):
        networks = checks = hidden = resilient = 0
        for n, m, link_levels in ((2, 2, range(3)), (3, 2, (0, 2))):
            for flat in itertools.product(link_levels, repeat=n * m):
                links = tuple(tuple(flat[i*m:(i+1)*m]) for i in range(n))
                for values in itertools.product(range(3), repeat=n + m):
                    demand, capacity = values[:n], values[n:]
                    report = sink_outage_report(demand, capacity, links)
                    expected = [cut_oracle(demand, capacity, links)]
                    for j in range(m):
                        expected.append(cut_oracle(
                            demand, capacity[:j] + (0,) + capacity[j+1:], links
                        ))
                    self.assertEqual(
                        (report["baseline"], *report["single_sink_outages"]),
                        tuple(expected)
                    )
                    expected_resilience = min(expected) == sum(demand)
                    self.assertEqual(report["bounded_n_minus_one"], expected_resilience)
                    self.assertIs(report["deployment_authorized"], False)
                    hidden += expected[0] == sum(demand) and not expected_resilience
                    resilient += expected_resilience
                    networks += 1
                    checks += m + 1
        print(f"network configurations: {networks}; cut comparisons: {checks}; "
              f"baseline false assurance under modeled outages: {hidden}; "
              f"resilient configurations: {resilient}")

    def test_invalid_topologies(self):
        for args in (
            ((), (1,), ()),
            ((1,), (), ((),)),
            ((1,), (1,), ((1, 2),)),
            ((1,), (1,), ((-1,),)),
            ((True,), (1,), ((1,),)),
            ((1,), (float("inf"),), ((1,),)),
            ((1,), (1,), [[1]]),
            ((1,) * 17, (1,), ((1,),) * 17),
        ):
            with self.assertRaises(ValueError):
                deliverable(*args)
        print("invalid network inputs: 8 rejected")


if __name__ == "__main__":
    unittest.main(verbosity=2)
