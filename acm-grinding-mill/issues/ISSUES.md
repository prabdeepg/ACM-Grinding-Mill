# Known Issues & Solutions — ACM Grinding Mill

---

## Issue #1: Rotor Pin Wear — D50 Drift

**Symptom**: Product D50 gradually drifted from 18µm to 31µm over 18 months.

**Root Cause**: Rotor pins worn from 12mm OD to 9.8mm OD. Reduced pin OD → lower effective impact velocity → coarser product. No monitoring program was in place.

**Solution**:
1. Established quarterly pin inspection: measure OD with digital micrometer
2. Replace when OD < 11.5mm (5% reduction → 10% D50 increase, acceptable limit)
3. Switched to Hardox 450 (from Hardox 400) — 12% harder, extends pin life by ~20%
4. Added particle size trending: if daily D50 > 20µm, trigger pin inspection

**Preventive action**: Pin wear log maintained. Expected service interval: 8 months at current operating conditions.

---

## Issue #2: Bearing Failure at 11 Months (Over-Preload)

**Symptom**: Drive-end bearing overheated (85°C) and seized at 11 months service.

**Root Cause**: Maintenance technician over-tightened the shaft locking nut to 95 Nm (vs. specified 45 Nm). Axial preload estimated at 2,800N (vs. design 500N). Running friction from excess preload generated heat; lubricant degraded; metal-to-metal contact.

**Bearing life at 2800N axial preload**:
```
P_equiv = 0.56 × 993 + 1.45 × 2800 = 4614 N
L10 = (61800/4614)^3 × 10^6 / 540,000 = 13.4^3 × 1852 = 4,462 hours
4,462 hours / 8,760 hours/year = 0.51 years ≈ 6 months
```
(Observed failure at 11 months — longer than prediction due to grease reservoir delaying final failure.)

**Solution**:
1. Torque wrench mandatory for shaft nut (painted red, stored adjacent to mill)
2. Nut torque recorded in maintenance log with technician sign-off
3. IR thermometer check on DE housing daily during first week after maintenance
4. Maximum temperature limit: 65°C. Alarm at 55°C.

---

## Issue #3: Classifier Gap Wear — GSD Increase

**Symptom**: GSD increased from 1.43 to 1.68 over 6 months.

**Root Cause**: Classifier blade tips worn from 0.80mm clearance to 3.1mm. Wider gap allows coarser particles to exit, broadening size distribution.

**Solution**:
1. Implemented selective assembly shim system (see tolerance-stackup.md)
2. Classifier gap inspected monthly with feeler gauge
3. Replace shim set when gap exceeds 1.2mm
4. Switched blade material to Stellite 6 overlay on leading edge (5× wear resistance improvement)

---

## Issue #4: Foreign Material Ingestion — Pin Breakage

**Symptom**: Three rotor pins sheared simultaneously during batch run. Mill shut down automatically (vibration alarm).

**Root Cause**: 8mm steel bolt fragment ingested with feed material. Pin shear stress from bolt impact exceeded Hardox 400 shear strength.

**Shear force on pin from bolt impact**:
```
F = m × Δv / Δt = 0.025 × 127 / 0.001 = 3175 N
τ = F / A = 3175 / (π × 0.006²) = 28.1 MPa << shear strength 200 MPa
```
Calculation shows individual bolt impact alone shouldn't shear pin. Investigation revealed fatigue cracks were already present from previous impacts — these caused cascade failure.

**Solution**:
1. Rare earth magnetic drum separator installed upstream of mill inlet
2. Metal detector with auto-reject diverter gate
3. Rotor pins inspected with dye-penetrant every 500 hours
4. Feed material origin tracking — source of bolt identified (improper raw material cleaning)

---

## Issue #5: Mill Surge at High Classifier Speed

**Symptom**: At classifier speed > 1,600 RPM, product D50 became unstable (±15µm variation vs ±2µm at normal operation).

**Root Cause**: At high classifier speed, centrifugal force exceeds drag force for even fine particles at the classifier inlet radius — classifier cannot pass any material. Fine particles accumulate, causing periodic surging as internal pressure fluctuates.

**Critical classifier speed for 18µm product**:
```
ω_critical = sqrt(18μv_r / (ρ_p × d_cut² × r))
           = sqrt(18 × 1.81e-5 × 0.098 / (1450 × (18e-6)² × 0.12))
           = 1,247 RPM
```

At 1,600 RPM > 1,247 RPM → beyond stable operation zone.

**Solution**:
1. Classifier speed limit set to 1,350 RPM in HMI (includes 8% safety margin)
2. Added surge detection: variance of outlet pressure signal; alarm if >2× baseline
3. Operating map created: allowable classifier RPM vs. required D50

---

## Issue #6: Mill Housing Cracking at Rotor Exit

**Symptom**: Hairline crack observed in cast iron housing at rotor exit port after 2 years service.

**Root Cause**: High-velocity particles exiting rotor zone at 140 m/s impact housing wall. Repeated impact over 2 years caused fatigue crack at stress concentration (sharp corner at port edge).

**Solution**:
1. Replaced cast iron housing section with 316L stainless steel plate (3mm thick)
2. All inside corners blended to minimum R6mm radius
3. Applied hardened ceramic coating (Belzona 1321) to impact zones
4. Housing thickness increased from 8mm to 12mm at exit zone
