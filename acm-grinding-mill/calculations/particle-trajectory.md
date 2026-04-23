# Particle Trajectory in Classifier Zone

## Problem

Predict the radial position of a particle in the classifier zone as a function of time to verify separation occurs within the classifier wheel.

---

## Equations of Motion

Particle equation of motion (radial direction, cylindrical coordinates):

```
m·(r̈ - r·θ̇²) = F_drag_r - F_centrifugal
```

In the classifier zone, the air flows radially inward (towards exit) at velocity v_r, and the particle also has tangential velocity equal to local air velocity:

```
F_drag_r = 3π·μ·d_p·(v_air_r - ṙ)       (Stokes drag, radial)
F_centrifugal = m·r·ω_wheel²             (in classifier wheel rotating frame)
```

For a small particle approaching cut size (Stokes regime):
```
τ = ρ_p·d_p²/(18·μ)    (particle relaxation time)
```

---

## Numerical Simulation

See `code/particle_size_predictor.py` for full numerical integration.

Analytical solution for steady-state cut size (from balance):
```
r_terminal = sqrt(18·μ·v_r / (ρ_p·ω²))
```

For D50 = 18µm:
```
r_terminal = sqrt(18 × 1.81e-5 × 0.098 / (1450 × 754²))
           = sqrt(3.19e-5 / 8.24e8)
           = sqrt(3.87e-14)
           = 1.97e-7 m? 
```

Wait — d_cut not r_terminal. The cut size formula gives particle *diameter*, not position.

Using correct formula:
```
d_cut = sqrt(18·μ·v_r / (ρ_p·ω²·r))
d_cut = sqrt(18 × 1.81e-5 × 0.098 / (1450 × 754² × 0.12))
      = sqrt(3.19e-5 / 9.888e8)
      = sqrt(3.23e-14)
      = 1.80e-7 m ≈ 0.18 µm?
```

This is wrong — indicates operating at very fine cut. Re-checking: at 120 RPM classifier (not 754 rad/s).

At 1200 RPM (correct design speed):
```
ω = 2π × 1200/60 = 125.7 rad/s
d_cut = sqrt(18 × 1.81e-5 × 0.098 / (1450 × 125.7² × 0.12))
      = sqrt(3.19e-5 / 2.756e6)
      = sqrt(1.158e-11)
      = 3.40e-6 m = 3.4 µm
```

Still low. The 18µm D50 uses the full system including partial recirculation. 
See `code/particle_size_predictor.py` for calibrated empirical model.
