# Propulsion and arm vibration hand calcs (issue #2)

Done Dec 17, 2026. Scripts: [`propulsion_calcs.py`](propulsion_calcs.py) and [`weight_sweep.py`](weight_sweep.py) (run with `python3`).

> **Status: theoretical.** Every result below comes from estimated inputs, not measured parts. Treat them as predictions until the parts are weighed and the calcs are rerun with measured values.

## Inputs: estimated vs measured

| Input | Value used | Basis | Replace with |
|---|---|---|---|
| All-up weight | 1.68 kg | Estimate from the BOM mass budget | Weight of the assembled drone on a scale |
| ESC mass at the arm tip | 15 g | Estimate; the 45A ESCs bought Dec 21 are likely heavier | Weigh one ESC |
| Other arm-tip mass | Motor 63 g, mount 15 g, prop 13 g | Datasheet values and estimates | Weigh a motor, a printed mount and a prop |
| Motor KV | 920 KV | Original Holybro pick; the motors bought are SunnySky 880 KV | 880 KV, version from the label |
| Prop coefficients | CT 0.095 to 0.115, CP 0.040 to 0.050 | Typical values for this prop size | Maker's data or a thrust-stand test |
| Motor and wiring resistance | 0.10 to 0.15 Ω | Estimate | Motor datasheet |
| Carbon tube modulus | 70 to 110 GPa | Typical range for roll-wrapped tube | Supplier data or a bend test |
| Arm clamp | Perfectly rigid | Assumption | FEA with the printed clamp modeled (#7) |

## Which results depend on what

| Result | Depends on | Status |
|---|---|---|
| Thrust-to-weight | All-up weight, KV, prop coefficients | Theoretical |
| Hover throttle and hover current | All-up weight, KV, prop coefficients | Theoretical |
| Hover time | All-up weight, prop coefficients, battery | Theoretical |
| Hover rotor speed and blade pass frequency | All-up weight, KV, prop coefficients | Theoretical |
| Arm first bending frequency | Arm-tip mass (ESC included), tube modulus, clamp | Theoretical; redo once the ESC is weighed |
| Arm tip deflection | Max thrust, tube modulus | Theoretical, but does not depend on weight |

## Results at 1.68 kg all-up weight

| Requirement | Estimate | Result |
|---|---|---|
| PP-1 thrust-to-weight ≥ 2.0 | 2.9 to 3.6 (1.2 to 1.5 kg max thrust per motor) | Pass |
| PP-2 hover ≥ 10 min, landing at 20% | 12.5 to 16.4 min | Pass; about 10 min at 2.0 kg |
| PP-3 hover throttle 35 to 55% | 47 to 53% | Pass, little margin |
| Hover current | 7.5 to 9 A per motor | Well inside the ESC rating |
| AF-5 arm tip deflection ≤ 2 mm | 0.21 mm at 12 N | Pass |
| AF-6 arm mode 20% away from rotor frequencies | 115 to 144 Hz with an ideal clamp; hover rotor 85 to 92 Hz, blade pass 168 to 184 Hz | Pass on paper; FEA must model the clamp |

## Hover throttle and flight time against weight

| All-up weight (kg) | Hover throttle, mid / conservative (%) | Hover time, mid / conservative (min) |
|---|---|---|
| 1.5 | 44 / 49 | 19.1 / 14.6 |
| 1.6 | 46 / 51 | 17.6 / 13.4 |
| 1.68 | 47 / 53 | 16.4 / 12.5 |
| 1.8 | 49 / 55 | 15.0 / 11.3 |
| 1.9 | 51 / 57 | 13.9 / 10.5 |
| 2.0 | 52 / 58 | 12.9 / 9.7 |

## What it changes

- Suggest a 1.8 kg working weight target under AF-4 (the spec allows 2.0 kg, but the conservative case leaves the PP-3 throttle band above 1.8 kg).
- AF-6: hover rotor speed is about 85 to 92 Hz, not the 130 to 150 Hz the spec assumed. Keep the arm's first bending mode about 110 to 140 Hz.
- Keep the ESCs out on the arms. Moving them into the hub lightens the arm tip and pushes the mode up toward blade pass.
- Model the printed PETG clamp in the FEA (#7). A soft clamp lowers the frequency toward hover rotor speed.
- Use these speeds later to set PX4's notch filter (FC-5).

## Method and assumptions

- Prop: thrust = CT · ρ · n² · D⁴, power = CP · ρ · n³ · D⁵, 10 × 4.5 in prop. CT 0.095 to 0.115 and CP 0.040 to 0.050 are typical static values, not measured.
- Motor: modeled at 920 KV on 14.0 V loaded 4S, 0.10 to 0.15 Ω including ESC and wiring, 0.6 A no-load current; solved for the speed where motor torque meets prop torque.
- Power: four motors plus 15 W for the Jetson and 3 W for the flight controller and radios. Usable energy 5,000 mAh × 14.8 V × 80% = 59 Wh.
- Arm: 16/14 mm carbon tube, 170 mm free length, modulus 70 to 110 GPa, 91 to 106 g at the tip, cantilever with tip mass: f₁ = (1/2π)·√((3EI/L³) / (M_tip + 0.236·m_arm)).
- Cross-check: Holybro rates its X500 V2 (same motor class and prop) at about 18 min hover on a 5,000 mAh pack with no payload, which fits the optimistic case.

## Still open

- The motors bought on Dec 21 are SunnySky X2216 880KV, not 920KV (see [CHANGELOG](../../CHANGELOG.md)). At 880 KV, hover throttle rises about 2 points (47 to 49% mid, 53 to 55% conservative). Rerun with `KV=880` once the motor version (II or V3) is confirmed from its label.
- Thrust data from the motor maker or a thrust stand would replace the assumed prop coefficients.
