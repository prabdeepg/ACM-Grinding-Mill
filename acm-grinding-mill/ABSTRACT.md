# Abstract — ACM Grinding Mill Reverse Engineering & Rebuild

## Background

An industrial ACM (Air Classifier Mill) used in API (Active Pharmaceutical Ingredient) micronisation showed declining particle size performance (D50 drifted from 18µm to 31µm over 18 months) with increasing vibration signature (6.2 mm/s RMS, above ISO 10816 alarm limit of 4.5 mm/s).

## Objectives

1. Identify root causes of performance degradation through reverse engineering
2. Rebuild rotor assembly and classifier to original specifications
3. Implement GD&T-controlled manufacturing tolerances on critical dimensions
4. Validate rebuilt mill to achieve D50 ≤ 20µm with GSD ≤ 1.5

## Methodology

Full teardown and dimensional inspection of all rotating components. Critical dimensions compared against back-calculated design intent. Tolerance stack-up analysis performed on classifier gap (D50 driver) and rotor journal diameter (bearing preload driver).

Rotor pins found worn from 12mm OD to 9.8mm OD (18% diameter reduction). Classifier wheel blade clearance grown from original 0.8mm to 3.1mm due to wear.

Manufacturing drawings recreated with GD&T annotations per ASME Y14.5-2018 standard. New rotor pins manufactured to h6 tolerance; classifier blades rebuilt with 0.8mm±0.1mm clearance controlled by precision-ground shim stack.

## Results

- D50: 18µm (target ≤20µm) ✓
- GSD: 1.43 (target ≤1.5) ✓
- Vibration: 1.8 mm/s RMS (well below 4.5 mm/s alarm) ✓
- Throughput: 62 kg/hr at 18µm D50 (original design: 60 kg/hr) ✓
- Running continuously 900+ hours since rebuild without intervention

## Conclusions

Rotor pin wear and classifier blade erosion were primary performance degradation mechanisms. GD&T-controlled tolerances on critical dimensions prevent recurrence. ISO G1.0 dynamic balancing eliminated vibration root cause.
