"""Finite Goldbach and conductor-pattern toy experiment.

This is a bounded computation, not evidence for an asymptotic theorem.
Run with: python experiments/goldbach_toy.py
"""

from math import gcd


def primes_up_to(limit):
    if isinstance(limit, bool) or not isinstance(limit, int) or limit < 0:
        raise ValueError("limit must be a nonnegative integer")
    if limit < 2:
        return []
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0] = 0
    sieve[1] = 0
    p = 2
    while p * p <= limit:
        if sieve[p]:
            sieve[p * p : limit + 1 : p] = b"\x00" * (((limit - p * p) // p) + 1)
        p += 1
    return [n for n, is_prime in enumerate(sieve) if is_prime]


def run(limit=10_000, block_start=5_000):
    if (isinstance(limit, bool) or not isinstance(limit, int) or limit < 2):
        raise ValueError("limit must be an integer at least 2")
    if (isinstance(block_start, bool) or not isinstance(block_start, int)
            or block_start < 4 or block_start > limit):
        raise ValueError("block_start must lie in [4, limit]")
    primes = primes_up_to(limit)
    prime_set = set(primes)
    first_target = block_start + (block_start % 2)
    if first_target > limit:
        raise ValueError("the requested block has no even target")
    targets = range(first_target, limit + 1, 2)
    counts = {}
    bad = []
    for m in targets:
        count = sum(p <= m - p and (m - p) in prime_set for p in primes)
        counts[m] = count
        if count == 0:
            bad.append(m)
    conductors = (2, 3, 5, 7)
    pattern_counts = {}
    high_count = 0
    for m in targets:
        pattern = tuple(i for i, r in enumerate(conductors) if m % r == 0)
        q = 1
        for i in pattern:
            q = q * conductors[i] // gcd(q, conductors[i])
        pattern_counts[pattern] = pattern_counts.get(pattern, 0) + 1
        high_count += q > 5
    return {
        "limit": limit,
        "block": (first_target, limit),
        "prime_count": len(primes),
        "target_count": len(counts),
        "bad_count": len(bad),
        "min_pair_count": min(counts.values()),
        "max_pair_count": max(counts.values()),
        "high_lcm_count": high_count,
        "pattern_counts": pattern_counts,
    }


if __name__ == "__main__":
    result = run()
    for key, value in result.items():
        print(f"{key}: {value}")
