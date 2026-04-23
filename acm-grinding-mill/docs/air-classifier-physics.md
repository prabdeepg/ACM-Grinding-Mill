# Air Classifier Physics

## Operating Principle

The ACM combines two processes in a single chamber:

1. **Impact grinding**: Material impacts rotating pins at high velocity, fracturing particles
2. **Pneumatic classification**: A rotating classifier wheel separates fine and coarse particles by centrifugal force balance

---

## Classification Theory

In the classifier wheel, a particle experiences two opposing forces:

**Drag force** (inward, towards fine particle exit):
```
F_drag = 3π · μ_air · d_p · v_r
```
Where:
- μ_air = 1.81×10⁻⁵ Pa·s (air viscosity)
- d_p = particle diameter (m)
- v_r = radial air velocity (m/s)

**Centrifugal force** (outward, back to grinding zone):
```
F_cent = (π/6) · ρ_p · d_p³ · ω² · r
```
Where:
- ρ_p = particle density (kg/m³)
- ω = classifier wheel angular velocity (rad/s)
- r = classifier wheel radius (m)

---

## Cut Size Equation

At equilibrium (F_drag = F_cent):

```
d_cut = √(18 · μ_air · v_r / (ρ_p · ω² · r))
```

### Design Calculation

Target D50 = 18µm, material = API powder (ρ_p = 1450 kg/m³)

Classifier wheel: r = 0.12m, ω = 2π×120 = 754 rad/s (at 1200 RPM)

Required radial velocity:
```
v_r = d_cut² · ρ_p · ω² · r / (18 · μ_air)
   = (18×10⁻⁶)² × 1450 × 754² × 0.12 / (18 × 1.81×10⁻⁵)
   = (3.24×10⁻¹⁰ × 1450 × 568516 × 0.12) / (3.258×10⁻⁴)
   = 3.21×10⁻² / 3.258×10⁻⁴
   = 0.098 m/s = 98 mm/s
```

Required air flow for 98 mm/s radial velocity through classifier wheel annulus:
```
Q = v_r × A_annulus
A_annulus = π × (r_outer² - r_inner²) = π × (0.14² - 0.12²) = 0.0163 m²
Q = 0.098 × 0.0163 = 1.60×10⁻³ m³/s = 1.60 L/s = 5.76 m³/hr per unit width
```

At classifier width 0.08m: total flow ≈ 460 m³/hr through classifier. Fan delivers 1200 m³/hr total; remainder is make-up air through mill body.

---

## Grinding Kinetics

First-order breakage model (Austin's equation):
```
dF/dt = -S · F
```
Where F = mass fraction of feed size, S = specific breakage rate (s⁻¹)

Breakage rate depends on impact energy:
```
S = k · (v_tip)^n · (d_feed)^m
```
For this rotor geometry: k=0.0012, n=1.8, m=0.6 (empirical constants)

At v_tip = 9000 RPM × π × 0.3m = 141 m/s:
```
S ≈ 0.0012 × 141^1.8 × 100^0.6 = 0.0012 × 6318 × 15.85 = 120 s⁻¹
```

Mean residence time in mill ≈ 0.8s → product D50 ≈ 18µm ✓
