"""Exact flagged-block optimization and finite-population sampling checks."""
from fractions import Fraction as Q
from math import comb, log2


def entropy(p):
    return -sum(x * log2(x) for x in (p, 1 - p) if x)


def overlap(weights, n, m):
    # A pure target with j Bell pairs has flat Schmidt spectrum.
    assert sum(weights.values()) == 1
    assert all(0 <= j <= n for j in weights)
    return sum(w * min(Q(1), Q(2) ** (m - j)) for j, w in weights.items())


def extremal(n, m, r):
    # A vertex of the mean-constrained simplex has at most two atoms.
    x = r * n
    return max(
        overlap({i: (j - x) / (j - i), j: (x - i) / (j - i)}, n, m)
        for i in range(n)
        for j in range(i + 1, n + 1)
        if i <= x <= j
    )


def sample_error(n, k, j):
    # Given j marked positions, sum over all possible sample compositions.
    return sum(
        Q(comb(j, u) * comb(n - j, k - u), comb(n, k))
        * (Q(u, k) - Q(j - u, n - k)) ** 2
        for u in range(k + 1)
    )


r, f = Q(3, 5), Q(4, 5)
for n in (10, 20, 40, 80):
    m = n // 2
    witness = overlap({m: f, n: 1 - f}, n, m)
    assert witness == extremal(n, m, r) == f + (1 - f) * Q(1, 2**m)
    independent = {
        j: comb(n, j) * r**j * (1 - r)**(n - j) for j in range(n + 1)
    }
    iid = overlap(independent, n, m)
    assert iid < f
    print(n, float(witness), float(iid))

assert abs(entropy(r) - float(f) - 0.17095059445466854) < 1e-12
for n in range(2, 21):
    for k in range(1, n // 2 + 1):
        for j in range(n + 1):
            predicted = Q(j * (n - j), (n - k) * k * (n - 1))
            assert sample_error(n, k, j) == predicted
print("All binary histograms through length 20 passed.")
