# Assembly Procedure — ACM Rotor Assembly

## Tools Required

- Torque wrench: 5–80 Nm range (calibrated, <±2%)
- DTI (dial test indicator): 0.001mm resolution
- V-blocks: matched pair, surface plate
- Bearing induction heater
- Feeler gauge set: 0.05mm to 2.0mm
- Anti-seize compound (Molykote P-37)
- Thread-locking compound (Loctite 243)

---

## Pre-Assembly Inspection

### Step 1: Clean All Parts
- Degrease all mating surfaces with IPA
- Inspect bore and shaft surfaces for burrs, nicks — stone smooth if found
- Verify all dimensions against drawing before assembly

### Step 2: Shaft Inspection
- Check journal diameters with micrometer (target k6 tolerance)
- Measure shaft straightness: place in V-blocks, rotate, record TIR
- Accept if TIR < 0.005mm; reject and replace if exceeded

### Step 3: Rotor Disc Inspection
- Check bore diameter (target H7 tolerance)
- Verify pin hole perpendicularity with pin gauge + indicator
- Accept all pin holes if true position error < 0.1mm

---

## Assembly Sequence

### Step 4: Press Rotor Disc onto Shaft
- Heat rotor disc to 80°C (induction heater)
- Apply thin film of anti-seize to shaft OD
- Press disc onto shaft to shoulder, align keyway
- Allow to cool completely before proceeding
- Verify disc face runout: TIR < 0.05mm (reject if exceeded)

### Step 5: Install Rotor Pins
- Thread M8 pin retaining screws with Loctite 243
- Torque to 22 Nm in star pattern
- Verify pin protrusion: 40 ± 0.5mm using depth gauge

### Step 6: Install Drive-End Bearing
- Heat bearing inner race to 80°C
- Slide onto shaft journal until seated on shoulder
- Lock with M42 shaft nut, torque to 45 Nm

### Step 7: Install Free-End Bearing
- Install with slight axial preload (spring washer pack, preload = 500N)
- Do NOT overtighten — axial preload > 800N causes premature failure (see ISSUES.md #2)

### Step 8: Dynamic Balancing
- Mount assembly in balancing machine
- Balance in two planes at 13,500 RPM
- Correct balance by drilling rotor disc (removal) or adding balance weights
- Accept when residual unbalance < 764 µg·m per plane

### Step 9: Install Classifier Wheel
- Set classifier gap with precision shim stack
- Target gap: 0.80mm ± 0.10mm
- Verify at 4 points with feeler gauge
- Lock classifier shaft nut at 35 Nm

### Step 10: Final Verification
- Spin rotor by hand: smooth, no roughness
- Check axial play: should be 0.05–0.15mm
- Record all measurements on inspection sheet
- Sign off before installation in mill housing
