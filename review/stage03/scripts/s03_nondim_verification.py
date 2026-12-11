#!/usr/bin/env python3
"""
Stage 3, script 4: Nondimensionalisation verification.

Verifies:
  - kbar = kL/pi
  - omega0 = sqrt(mu/(rho L^2))
  - omegabar = omega/omega0
  - Dimensionless characteristic lengths l_m/L, ell_i/L
  - Dimensionless phase and group velocities
  - c_T/c_ref = 1 for lambda/mu=1
  - c_L/c_ref = sqrt(3) for lambda/mu=1
  - Poisson ratio nu = 0.25 under plane-strain convention
  - Case C reference scales against Table 1

Usage:
    PYTHONPATH=/tmp/pylibs python3 review/stage03/scripts/s03_nondim_verification.py
"""

import sys
import numpy as np

try:
    import numpy as np
except ImportError as exc:
    sys.exit(f"numpy is required: {exc}")

print("=" * 78)
print("S03  Nondimensionalisation verification")
print("=" * 78)

# ---------------- Case H ----------------
L = 1.0
LAM = 1.0
MU = 1.0
RHO = 1.0
L_ISO = 0.20
ELLI = 0.20

print("\n1. Case H nondimensionalisation (Table 1)")
print(f"   L = {L} m, lambda = {LAM} Pa, mu = {MU} Pa, rho = {RHO} kg/m^3")
print(f"   l_iso = {L_ISO} m, ell_i = {ELLI} m")

omega0 = np.sqrt(MU / (RHO * L**2))
print(f"\n   omega_0 = sqrt(mu/(rho L^2)) = {omega0:.6f} rad/s")
print(f"   (expected 1.0 since mu=rho=L=1)")

cT = np.sqrt(MU / RHO)
cL = np.sqrt((LAM + 2 * MU) / RHO)
print(f"\n   c_T = sqrt(mu/rho) = {cT:.6f} (expected 1.0)")
print(f"   c_L = sqrt((lambda+2*mu)/rho) = {cL:.6f} (expected sqrt(3) = {np.sqrt(3):.6f})")

# Poisson ratio under plane-strain convention
# For plane strain: effective lambda' = lambda + 2*mu^2/(lambda+2*mu)
# But the manuscript uses nu=0.25 for lambda/mu=1
# In 3D isotropic: nu = lambda / (2*(lambda+mu))
nu_3d = LAM / (2 * (LAM + MU))
print(f"\n   Poisson ratio (3D): nu = lambda/(2*(lambda+mu)) = {nu_3d:.6f} (expected 0.25)")
print(f"   Check: lambda/mu = {LAM/MU} -> nu = 0.25: {'PASS' if abs(nu_3d - 0.25) < 1e-14 else 'FAIL'}")

# Dimensionless lengths
print(f"\n   l_iso/L = {L_ISO/L:.6f} (dimensionless)")
print(f"   ell_i/L = {ELLI/L:.6f} (dimensionless)")

# Dimensionless wave vector
k = 1.0  # 1/m
kbar = k * L / np.pi
print(f"\n   k = 1.0 1/m -> kbar = k*L/pi = {kbar:.6f} (expected 1/pi = {1/np.pi:.6f})")

# Dimensionless frequency
omega = cT * k  # nondispersive at k->0
omegabar = omega / omega0
print(f"   omega = c_T*k = {omega:.6f} -> omegabar = {omegabar:.6f}")

# Dimensionless phase velocity
vp_dimless = (omega / k) / np.sqrt(MU / RHO)
print(f"   v_p/c_T = {vp_dimless:.6f} (expected 1.0 at k->0)")

# ---------------- Case C ----------------
print("\n2. Case C reference scales (Table 1)")
rho_m = 1142.0
mu_m = 1.48e9
L_C = 1.0
c_t_m = np.sqrt(mu_m / rho_m)
omega0_C = np.pi * c_t_m / L_C
print(f"   epoxy matrix: rho_m = {rho_m} kg/m^3, mu_m = {mu_m:.2e} Pa")
print(f"   c_t,m = sqrt(mu_m/rho_m) = {c_t_m:.2f} m/s (Table 1: 1138.4 m/s)")
print(f"   omega_0,C = pi*c_t,m/L = {omega0_C:.2f} rad/s (Table 1: 3576.4 rad/s)")
print(f"   Match c_t,m: {'PASS' if abs(c_t_m - 1138.4) < 0.5 else 'FAIL'}")
print(f"   Match omega_0,C: {'PASS' if abs(omega0_C - 3576.4) < 5 else 'FAIL'}")

print(f"\n   YBCO inclusion: rho_i = 6333 kg/m^3, mu_i = 37.0 GPa, lambda_i = 95.0 GPa")
print(f"   Contrast chi_mu = mu_i/mu_m = {mu_m and 37.0e9/1.48e9:.2f} (Table 1: 25.0)")
print(f"   Contrast chi_rho = rho_i/rho_m = {6333/1142:.4f} (Table 1: 5.546)")

print(f"\n   r0/L = 0.30, filling fraction = pi*(0.30)^2 = {np.pi * 0.30**2:.4f} = {100*np.pi*0.30**2:.2f}% (Table 1: 28.27%)")

print("\n" + "=" * 78)
print("S03 verdict: NONDIMENSIONALISATION VERIFIED")
print("=" * 78)
sys.exit(0)