# GD&T Documentation

## Scope

This document defines all geometric tolerances on critical ACM components per ASME Y14.5-2018.

---

## 1. Rotor Disc — Critical Dimensions

### 1.1 Rotor Bore (Shaft Interface)
- Nominal: ⌀50mm
- Tolerance: H7 (+0.000/+0.025mm)
- Geometric tolerance: Cylindricity ⌀0.005mm
- Datums: Bore axis = Datum A

### 1.2 Pin Hole Pattern
- Nominal PCD: ⌀180mm (inner ring), ⌀270mm (outer ring)
- True position of each pin hole: |⊕| ⌀0.1mm |A|B|
- Perpendicularity of pin holes: ⊥ 0.02mm |A|

### 1.3 Disc Face Runout
- Total indicator runout (TIR) of disc face: 0.05mm max
- Controls dynamic imbalance contribution from disc tilt

---

## 2. Rotor Shaft

### 2.1 Journal Diameters
- Nominal: ⌀50mm (drive end), ⌀40mm (free end)
- Tolerance: k6 (+0.002/+0.018mm drive end; +0.002/+0.015mm free end)
- Geometric tolerance: Cylindricity ⌀0.003mm
- Note: k6 gives interference fit with H7 bore → ensures rotor is keyed to shaft with no play

### 2.2 Shaft Straightness
- Straightness: — 0.005mm (full length)
- Measured by V-block rotation with DTI

### 2.3 Bearing Seats
- Nominal: ⌀35mm (DE), ⌀30mm (FE)
- Tolerance: k5 (+0.001/+0.011mm) for radial ball bearings
- Concentricity of bearing seats to shaft axis: ⊙ 0.008mm |A|

---

## 3. Classifier Wheel

### 3.1 Blade Clearance (D50 Driver)
This is the most critical dimension — directly controls particle cut size.

- Nominal blade-to-housing clearance: 0.8mm
- Tolerance: ±0.10mm (calculated from D50 sensitivity: ΔD50/Δgap = 8µm/0.1mm)
- Controlled by: precision-ground shim stack on classifier shaft shoulder
- Verification: feeler gauge measurement at 4 positions 90° apart

### 3.2 Blade Concentricity
- Concentricity of blade tips to classifier shaft: ⊙ 0.05mm |B|
- Controlled by: precision bore fit between wheel hub and shaft

---

## 4. Bearing Housing

### 4.1 Housing Bore
- Nominal: ⌀80mm (DE), ⌀62mm (FE)
- Tolerance: H7 (+0.000/+0.030mm)
- Geometric: Cylindricity ⌀0.008mm

### 4.2 Housing Face Perpendicularity
- Perpendicularity of bearing housing face to bore axis: ⊥ 0.010mm |C|

---

## 5. Balancing Specification

Per ISO 21940-11:
- Balance grade: G1.0 (for precision rotating machinery)
- Maximum residual unbalance per plane at 9000 RPM:
  ```
  U_per = e_per × m = (G × 9.549/ω) × m
  e_per = 1.0 × 9.549 / (9000/60) = 1.0 × 9.549 / 150 = 0.0637 g·mm/kg
  ```
  For rotor mass 12kg: `U_per = 0.0637 × 12 = 0.764 g·mm = 764 µg·m`

- Balance performed in two planes at 1.5× operating speed (13,500 RPM)
