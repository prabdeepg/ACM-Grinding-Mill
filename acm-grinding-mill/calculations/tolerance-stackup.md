# Tolerance Stack-Up Analysis — Classifier Gap

## Objective
Determine the worst-case and RSS classifier blade clearance given manufacturing tolerances.

---

## Gap Contributors

The classifier wheel blade tip clearance is set by a stack of dimensions:

| # | Dimension | Nominal (mm) | Tolerance (mm) | Contribution |
|---|-----------|-------------|----------------|-------------|
| 1 | Housing bore depth | 240.00 | ±0.05 | +ve increases gap |
| 2 | Classifier shaft shoulder height | 48.00 | ±0.02 | -ve decreases gap |
| 3 | Shim stack thickness | 191.20 | ±0.03 | -ve decreases gap |
| 4 | Blade hub depth | 0.00 (reference) | ±0.01 | direct |
| 5 | Blade tip clearance (target) | 0.80 | — | result |

---

## Worst-Case Analysis

```
Gap_max = 0.80 + 0.05 + 0.02 + 0.03 + 0.01 = 0.91mm
Gap_min = 0.80 - 0.05 - 0.02 - 0.03 - 0.01 = 0.69mm
```

Range: 0.69mm to 0.91mm = **±0.11mm** variation (just within ±0.10mm spec!)

At D50 sensitivity of 8µm per 0.1mm gap:
- Gap variation ±0.11mm → D50 variation ±8.8µm
- Expected D50 range: 18 ± 8.8µm → 9.2 to 26.8µm (too wide!)

---

## RSS Analysis (Realistic)

```
Gap_RSS = 0.80 ± √(0.05² + 0.02² + 0.03² + 0.01²)
        = 0.80 ± √(0.0025 + 0.0004 + 0.0009 + 0.0001)
        = 0.80 ± √0.0039
        = 0.80 ± 0.062mm
```

At 3σ (99.7% of assemblies): ±0.062mm → D50 variation ±5µm → 13–23µm range.

---

## Corrective Action

Worst-case is too wide. Options considered:
1. **Tighten housing bore tolerance**: ±0.05mm → ±0.02mm (requires grinding, costly)
2. **Use precision-ground shim set**: ±0.03mm → ±0.005mm (practical)
3. **In-situ measurement + selective shim**: Measure actual stack, select shim to achieve 0.80mm ±0.05mm

Selected option 3:
- Measure actual housing depth and hub depth with gauge
- Calculate required shim from measurement
- Select from set of shims ground to ±0.005mm tolerance
- Residual tolerance: ±0.015mm → D50 variation ±1.2µm (excellent)

**Implemented**: Selective assembly with custom shims. Gap verified at 4 points with feeler gauge before finalising.
