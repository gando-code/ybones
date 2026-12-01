"""Offline planning primitives; never authorize live traffic control."""
from itertools import product


def risk_gate(before, after):
    """Require robust nonincrease for matched bounded scenarios."""
    if not before or before.keys() != after.keys():
        return False
    return all(after[k] <= before[k] for k in before)


def peak_queue(initial, events):
    """Track transient occupancy, not merely terminal occupancy."""
    q = peak = initial
    for event in events:
        q = max(0, q + event)
        peak = max(peak, q)
    return peak


def verify():
    hidden = count = 0
    for a, b, c, d in product(range(5), repeat=4):
        before, after = {0: a, 1: b}, {0: c, 1: d}
        expected = c <= a and d <= b
        assert risk_gate(before, after) == expected
        hidden += int(c + d <= a + b and not expected)
        count += 1
    transient = queues = 0
    for initial in range(5):
        for events in product((-1, 1), repeat=6):
            q = initial
            history = [q]
            for event in events:
                q = max(0, q + event)
                history.append(q)
            peak = peak_queue(initial, events)
            assert peak == max(history)
            transient += int(q <= 4 < peak)
            queues += 1
    print(f'risk cases={count}, hidden harms={hidden}')
    print(f'queue cases={queues}, terminal-only misses={transient}')


if __name__ == '__main__':
    verify()
