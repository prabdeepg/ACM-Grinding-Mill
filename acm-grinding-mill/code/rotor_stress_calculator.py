#!/usr/bin/env python3
"""
Rotor Stress Calculator
Computes centrifugal and interference fit stresses in the ACM rotor disc.
"""

import numpy as np
from typing import Tuple


def rotating_disc_stress(
    rho: float,    # kg/m³ — material density
    nu: float,     # Poisson's ratio
    omega: float,  # rad/s — angular velocity
    a: float,      # m — bore radius
    b: float,      # m — outer radius
    r: float       # m — radius at which to evaluate
) -> Tuple[float, float]:
    """
    Compute radial and tangential stress in a rotating annular disc.
    Returns (sigma_r, sigma_theta) in Pa.
    """
    C1 = rho * omega**2 * (3 + nu) / 8
    C2 = a**2 + b**2
    C3 = a**2 * b**2

    sigma_r = C1 * (C2 - C3 / r**2 - r**2)
    sigma_theta = C1 * (C2 + C3 / r**2 - (1 + 3*nu)/(3 + nu) * r**2)

    return sigma_r, sigma_theta


def press_fit_stress(
    delta: float,  # m — diametral interference (positive = interference)
    E1: float,     # Pa — Young's modulus of inner member (shaft)
    E2: float,     # Pa — Young's modulus of outer member (hub)
    nu1: float,    # Poisson's ratio of shaft
    nu2: float,    # Poisson's ratio of hub
    r_shaft: float,  # m — shaft OD radius
    r_bore: float,   # m — bore OD radius (outer radius of hub)
) -> dict:
    """
    Compute interface pressure from diametral interference fit.
    Returns contact pressure and hoop stresses at interface.
    """
    # Interface pressure (Lamé's equation)
    p = delta / (2 * r_shaft) / (
        (r_bore**2 + r_shaft**2) / (E2 * (r_bore**2 - r_shaft**2)) + nu2/E2 +
        (1 - nu1) / E1
    )

    # Hoop stress in hub at bore surface (maximum, most critical)
    sigma_hoop_hub = p * (r_bore**2 + r_shaft**2) / (r_bore**2 - r_shaft**2)

    # Hoop stress in shaft at surface (compressive)
    sigma_hoop_shaft = -p  # Compressive = negative

    return {
        "contact_pressure_MPa": p / 1e6,
        "hoop_stress_hub_MPa": sigma_hoop_hub / 1e6,
        "hoop_stress_shaft_MPa": sigma_hoop_shaft / 1e6,
    }


def check_rotor_safety(rotor_rpm: float = 9000.0) -> None:
    """Run full rotor stress check at given RPM."""
    omega = rotor_rpm * 2 * np.pi / 60

    # Disc parameters (316L stainless)
    rho = 7990.0   # kg/m³
    nu = 0.27
    E = 193e9      # Pa
    Rp02 = 170e6   # Pa — yield strength

    a = 0.025  # bore radius (m)
    b = 0.150  # outer radius (m)

    print(f"\n=== Rotor Stress Analysis at {rotor_rpm:.0f} RPM ===")
    print(f"  ω = {omega:.1f} rad/s, v_tip = {omega*b:.1f} m/s\n")

    # Check stress at several radii
    radii = [a, 0.05, 0.10, 0.13, b]
    print(f"  {'Radius (mm)':<15} {'σ_r (MPa)':<15} {'σ_θ (MPa)':<15} {'SF (yield)':<12}")
    print("  " + "-" * 55)
    for r in radii:
        sr, st = rotating_disc_stress(rho, nu, omega, a, b, r)
        von_mises = np.sqrt(sr**2 - sr*st + st**2)
        sf = Rp02 / max(abs(sr), abs(st), von_mises)
        print(f"  {r*1000:<15.1f} {sr/1e6:<15.2f} {st/1e6:<15.2f} {sf:<12.2f}")

    # Press fit analysis
    print(f"\n  Press Fit Analysis (H7/p6 at ⌀50mm):")
    max_interference = 0.042e-3  # 0.042mm
    min_interference = 0.001e-3

    for interference, label in [(max_interference, "Max"), (min_interference, "Min")]:
        result = press_fit_stress(
            delta=interference, E1=E, E2=E, nu1=nu, nu2=nu,
            r_shaft=0.025, r_bore=0.150
        )
        print(f"  {label} interference ({interference*1000:.3f}mm):")
        for k, v in result.items():
            print(f"    {k}: {v:.1f}")

    print()


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--rpm", type=float, default=9000)
    args = parser.parse_args()
    check_rotor_safety(args.rpm)
