"""Section 6: first-best deployer care and the capital threshold S*_pi with a shared defect.

Calibration of Section 5: q(x) = p0(1 - x), C_D(x) = k x^2/2, p0 = 2%, H = 1, k = 0.04.
With defect probability pi, first-best deployer care is x*_pi = (1 - pi) p0 H / k and
S*_pi = q(x*)H + C_D(x*)/(1 - pi) = min_x {q(x)H + C_D(x)/(1 - pi)}.
"""
p0, H, k = 0.02, 1.0, 0.04
for pi in (0.0, 0.05):
    x = min(1.0, (1 - pi) * p0 * H / k)
    S = p0 * (1 - x) * H + k * x * x / 2 / (1 - pi)
    print(f"pi = {pi:4.0%}: first-best deployer care {x:.3f}, S*_pi = {S:.5f}")
