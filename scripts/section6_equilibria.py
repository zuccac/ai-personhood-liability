"""Section 6, "Other equilibria": two equilibria under the same licence-price rule.

H = 1, q(x) = 0.9(1 - x), pi(y) = 0.9(1 - y), C_D(x) = x^2/2, c_M(y) = N y^2/2, kappa = 0.73.
With the price t0 - [(1 - pi(y)) m + pi(y) kappa], where m is deployers' average payment for
ordinary failures, the developer minimizes c_M(y) + N pi(y)(H - m), so y = 0.9(H - m).
A group takes care iff kappa exceeds min_x {q(x)H + C_D(x)/(1 - pi)}.
The probabilities are chosen to show the possibility, not to describe AI systems.
"""
H, kappa = 1.0, 0.73

def threshold(pi):
    x = 0.9 * (1 - pi)                      # minimizer of q(x)H + x^2/(2(1 - pi))
    return 0.9 * (1 - x) * H + x * x / 2 / (1 - pi)

x = y = 0.5                                  # equilibrium with care: m = q(x)H
for _ in range(500):
    m = 0.9 * (1 - x) * H
    y = 0.9 * (H - m)
    x = 0.9 * (1 - 0.9 * (1 - y))
pi = 0.9 * (1 - y)
print(f"care: x = {x:.3f}, y = {y:.3f}, pi = {pi:.3f}, threshold {threshold(pi):.3f} < kappa = {kappa}")
y_d = 0.9 * (H - kappa)                      # groups default: m = kappa
pi_d = 0.9 * (1 - y_d)
print(f"default: y = {y_d:.3f}, pi = {pi_d:.3f}, threshold {threshold(pi_d):.3f} > kappa")
print(f"capital that rules out the default equilibrium: above {threshold(0.9):.3f}")
