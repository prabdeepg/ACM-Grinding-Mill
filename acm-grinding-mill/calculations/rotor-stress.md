# Rotor Stress Analysis

## Material: Stainless Steel 316L (Rotor Disc)

| Property | Value |
|----------|-------|
| Yield strength (Rp0.2) | 170 MPa |
| UTS | 485 MPa |
| Density | 7990 kg/m³ |
| Young's modulus | 193 GPa |

---

## Centrifugal Stress in Rotating Disc

For a solid disc rotating at ω rad/s, maximum tangential stress at disc centre:
```
σ_θ_max = (3+ν)/8 × ρ × ω² × r²
```

For a disc with central bore (bore radius a, outer radius b):
```
σ_θ = ρω²/8 × [(3+ν)(a²+b²) + (1-ν)×a²b²/r² - (1+3ν)r²]
σ_r  = ρω²(3+ν)/8 × [a² + b² - a²b²/r² - r²]
```

### Rotor Parameters
- a = 0.025m (shaft bore radius, 50mm bore)
- b = 0.150m (disc outer radius, 300mm dia)
- ρ = 7990 kg/m³
- ν = 0.27 (Poisson's ratio, 316L)
- ω = 942 rad/s (9000 RPM)

### Tangential Stress at Bore (r = a = 0.025m):
```
σ_θ(bore) = 7990 × 942² / 8 × [(3+0.27)(0.025² + 0.15²) + (1-0.27)×0.025²×0.15²/0.025² - (1+3×0.27)×0.025²]
```

Computing:
- ω² = 887,364 rad²/s²
- ρω²/8 = 7990 × 887364 / 8 = 886,002,030

```
Term1 = 3.27 × (0.000625 + 0.0225) = 3.27 × 0.023125 = 0.07562
Term2 = 0.73 × 0.000625 × 0.0225 / 0.000625 = 0.73 × 0.0225 = 0.01643
Term3 = 1.81 × 0.000625 = 0.00113
σ_θ(bore) = 886,002,030 × (0.07562 + 0.01643 - 0.00113) = 886,002,030 × 0.09092
           = 80.6 MPa
```

### Safety Factor
```
SF = Rp0.2 / σ_θ(bore) = 170 / 80.6 = 2.11
```

**Safety factor 2.11 — acceptable for continuous operation.**

---

## Disc Bore Hoop Stress (H7/k6 Interference Fit)

Interference at k6/H7 fit at 50mm bore:
- Nominal bore: 50.000mm
- H7 bore: +0.000/+0.025mm → bore range 50.000–50.025mm
- k6 shaft: +0.002/+0.018mm → shaft range 50.002–50.018mm
- Maximum interference: 50.018 - 50.000 = 0.018mm
- Minimum interference: 50.002 - 50.025 = negative → clearance possible at min metal!

**Finding**: H7/k6 gives a "transition fit" — can be clearance or interference.
For a press fit without clearance risk, upgraded to **H7/p6** (guaranteed interference).

H7/p6 at ⌀50mm:
- p6: +0.026/+0.042mm
- Max interference: 50.042 - 50.000 = 0.042mm
- Min interference: 50.026 - 50.025 = 0.001mm (always interference)

Hoop stress from press fit:
```
σ_hoop = E × δ / (2 × r_bore) = 193,000 × 0.042 / (2 × 25) = 162 MPa
```
At bore: total stress = 80.6 (centrifugal) + 162 (fit) = 242 MPa > 170 MPa yield!

**Fix**: At 9000 RPM, centrifugal growth of bore reduces effective interference:
```
Δr_centrifugal = σ_θ(bore) × r / E = 80.6×10⁶ × 0.025 / 193×10⁹ = 10.4µm
```
Effective interference at speed: 42µm - 10.4µm = 31.6µm → stress = 122 MPa
Combined: 80.6 + 122 = 202.6 MPa → SF = 170/202.6 = 0.84 — FAIL at max interference!

**Final fix**: Use shrink fit with heating + key for torque, do NOT rely on press fit for torque transmission alone. Hoop stress from assembly reduced by using 80°C heating (thermal expansion at assembly).
