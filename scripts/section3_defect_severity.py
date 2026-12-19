"""Corollary 2 (defect severity and the organization of deployers), Section 3.

A defect makes a share u of the deployments that would not otherwise fail do so.
Developer liability needed per deployment for first-best care, safety observable:
  single-unit deployers: (H - kappa)(1 - q) u
  groups (qH <= kappa < H): max{0, H(1 - q)u - (kappa - qH)}
Groups need none if u <= a = (kappa - qH)/((1 - q)H), less than single-unit
deployers if u < u_hat = (kappa - qH)/(kappa(1 - q)), and more above u_hat.
"""
H, kappa, q = 1.0, 0.017, 0.01

def single(u):
    return (H - kappa) * (1 - q) * u

def group(u):
    return max(0.0, H * (1 - q) * u - (kappa - q * H))

a = (kappa - q * H) / ((1 - q) * H)
u_hat = (kappa - q * H) / (kappa * (1 - q))
print(f"kappa = {kappa:.1%} of H, q = {q:.0%}")
print(f"groups owe nothing below u = a = {a:.2%}")
print(f"groups need less developer liability than single-unit deployers below u_hat = {u_hat:.1%}")
for u in (0.005, 0.1, u_hat, 0.5, 1.0):
    print(f"u = {u:6.1%}: single-unit {single(u):.5f}, groups {group(u):.5f}")
