"""Table 2 and the group-size figures in Section 6.

A group of n deployments, capital kappa per deployment, developer care at its first-best
level so that pi = 5%. Per-deployment cost of care x:
  C_D(x) + (1 - pi) E[min(kappa, H J/n)] + pi kappa,  J ~ Binomial(n, q(x)),
with q(x) = p0(1 - x), C_D(x) = k x^2/2, p0 = 2%, H = 1, k = 0.04.
The group's best response is found on a grid of care levels (step 0.001).
These are best responses at fixed developer care, not finite-group equilibria.
"""
import numpy as np
from scipy.stats import binom

p0, H, k, pi = 0.02, 1.0, 0.04, 0.05
xs = np.round(np.arange(0, 1.0001, 0.001), 3)
x_star = (1 - pi) * p0 * H / k
S_star = p0 * (1 - x_star) * H + k * x_star ** 2 / 2 / (1 - pi)

def care(n, kappa):
    j = np.arange(n + 1)
    loss = np.minimum(kappa, H * j / n)
    best, bx = None, None
    for x in xs:
        c = k * x * x / 2 + (1 - pi) * np.dot(binom.pmf(j, n, p0 * (1 - x)), loss) + pi * kappa
        if best is None or c < best - 1e-15:
            best, bx = c, x
    return bx

def capital_needed(n, grid):
    for kap in grid:
        if care(n, kap) >= 0.95 * x_star - 1e-9:
            return kap
    return None

print(f"first-best care x*_pi = {x_star:.3f}, S*_pi = {S_star:.5f}")
print("Table 2")
grids = {10: np.round(np.arange(0.100, 0.2001, 0.005), 3),
         100: np.round(np.arange(1.00, 4.001, 0.01), 2) * S_star,
         1000: np.round(np.arange(1.00, 2.001, 0.01), 2) * S_star,
         10000: np.round(np.arange(1.00, 1.101, 0.01), 2) * S_star}
for n in (10, 100, 1000, 10000):
    kap = capital_needed(n, grids[n])
    print(f"n = {n:6d}: care at 1.01 S* = {care(n, 1.01 * S_star):.3f}; "
          f"capital for care >= 0.95 x* = {kap:.4f} ({kap / S_star:.2f} x S*)")
print("Care at 1.01 S* by group size")
for n in (50, 100, 200, 500, 1000, 2000, 5000, 10000):
    print(f"n = {n:6d}: {care(n, 1.01 * S_star):.3f}")
