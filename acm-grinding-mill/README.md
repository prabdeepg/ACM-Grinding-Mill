# ACM Grinding Mill (Air Classifier Mill)

![Status](https://img.shields.io/badge/status-production-brightgreen)
![Version](https://img.shields.io/badge/version-2.1-blue)
![License](https://img.shields.io/badge/license-MIT-green)

> Reverse-engineered and precision-rebuilt air classifier mill for pharmaceutical-grade particle size reduction. Achieved D50 = 18µm with GSD < 1.45 through rotor geometry optimisation and bearing tolerance stack-up redesign.

---

## Overview

An Air Classifier Mill (ACM) combines impact grinding with integrated pneumatic classification. Material enters the grinding chamber, is reduced by a rotating pin rotor, and classified by a vortex classifier wheel — oversized particles recirculate, undersized particles exit with the air stream.

| Parameter | Value |
|-----------|-------|
| Rotor diameter | 300mm |
| Rotor speed | 4,500–9,000 RPM |
| Feed rate | 15–120 kg/hr |
| Particle size range (D50) | 10–150 µm |
| Achieved D50 (production) | 18 µm |
| GSD (geometric std dev) | 1.43 |
| Drive power | 22 kW |
| Air flow | 1,200 m³/hr |

---

## Repository Structure

```
acm-grinding-mill/
├── README.md
├── ABSTRACT.md
├── docs/
│   ├── air-classifier-physics.md
│   ├── rotor-impact-theory.md
│   ├── gdt-documentation.md
│   └── assembly-procedure.md
├── calculations/
│   ├── rotor-stress.md
│   ├── bearing-life.md
│   ├── tolerance-stackup.md
│   └── particle-trajectory.md
├── code/
│   ├── particle_size_predictor.py
│   ├── tolerance_analyzer.py
│   └── rotor_stress_calculator.py
├── bom/
│   ├── BOM.md
│   └── BOM.csv
├── issues/
│   └── ISSUES.md
└── results/
    └── RESULTS.md
```

---

## Quick Start

```bash
git clone https://github.com/yourusername/acm-grinding-mill
cd acm-grinding-mill
pip install numpy scipy matplotlib
python code/particle_size_predictor.py --rpm 6500 --feed-rate 45
```

---

## Key Engineering Challenges

1. **Rotor imbalance** — 300mm pin rotor at 9,000 RPM creates enormous centrifugal loads; ISO G1.0 balance specification required
2. **Bearing preload** — axial preload too high → bearing failure at speed; too low → rotor whirl instability
3. **GD&T stack-up** — classifier wheel gap controls cut size; ±0.1mm gap variation changes D50 by ±8µm
4. **Material ingestion** — hard foreign particles cause instant rotor pin failure; magnetic separator and metal detector mandatory

---

## License

MIT License
