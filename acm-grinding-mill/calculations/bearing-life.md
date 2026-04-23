# Bearing Life Calculation

## Bearing Selection

| Position | Bearing Type | Size | Load Rating C |
|----------|-------------|------|---------------|
| Drive End | Angular contact, paired | 6310 (50×110×27mm) | 61.8 kN |
| Free End | Deep groove | 6308 (40×90×23mm) | 41.0 kN |

---

## Loads on Bearings

### Radial Loads
At 9000 RPM with residual unbalance U = 764 µg·m:
```
F_unbalance = U × ω² = 764×10⁻⁶ × 942² = 677 N ≈ 0.68 kN
```

Belt tension (V-belt drive, 22kW at 9000 RPM):
```
Torque = P/ω = 22,000/942 = 23.4 Nm
Belt tension (wrap angle 160°): F_belt = 2T/(d_pulley × sin(160°/2)) = 2×23.4/(0.150×0.985) = 316 N
```

Total radial load at DE bearing: 677 + 316 = 993 N ≈ 1.0 kN

### Axial Loads
Fan creates axial thrust ≈ 200N (measured by load cell during commissioning)

Axial preload on angular contact pair: 500N (spring washer pack)

---

## L10 Life Calculation

ISO 281:
```
L10 = (C/P)^p × 10^6 / (60 × n)
```
Where p = 3 for ball bearings

**Drive End Bearing:**
Equivalent dynamic load:
```
P_DE = X×F_r + Y×F_a = 0.56×1000 + 1.45×200 = 560 + 290 = 850 N = 0.85 kN
```
(Using e factor for 6310 at F_a/C₀ = 200/38000 = 0.0053 → e = 0.19, since F_a/F_r = 200/1000 = 0.2 > e, use X=0.56, Y=1.45)

```
L10 = (61800/850)^3 × 10^6 / (60 × 9000)
    = 72.7^3 × 10^6 / 540,000
    = 384,245 × 10^6 / 540,000
    = 711,565 hours
```

L10 life ≈ **711,000 hours** — far exceeds any realistic requirement.

### Adjusted Life (ISO 281:2007, a_ISO factor)

Accounting for contamination (mill environment, κ = 0.8) and viscosity ratio:
```
L10m = a1 × a_ISO × L10
```
For contamination factor h_c = 0.3 (light contamination, sealed bearing):
```
a_ISO ≈ 1.5 (from ISO 281 tables at κ=0.8, C_u/P = 0.18)
L10m = 1.0 × 1.5 × 711,565 = 1,067,347 hours
```

**Conclusion**: Bearings are generously sized. Failure at 18 months was due to excessive axial preload (see ISSUES.md #2), not fatigue.
