# Design and parts change log

Every change to a part, supplier or design target is recorded here with the date, what changed and why, so the BOM and requirements spec can be traced back to decisions. Newest first.

## Part and design changes

| Date | Area | Was | Now | Why | Effect |
|---|---|---|---|---|---|
| 2026-12-21 | Motors (B2) | Holybro 2216 920KV | SunnySky X2216 880KV, short shaft (Amazon) | No US hobby shop had the Holybro 920KV in stock | Hover throttle about 2 points higher (47 to 49% mid case). Confirm version (II or V3) from the label; V3 means higher arm load. Confirm bolt pattern before drawing the motor mount. |
| 2026-12-21 | ESCs (B3) | EMAX Bullet 30A (chosen Dec 19) | 45A 2–6S BLHeli_S 4-pack, DShot | Bought in place of the EMAX set | More current margin. Weigh one on arrival: the arm vibration calc assumes 15 g per ESC at the arm tip. |
| 2026-12-21 | Props (B4) | Generic 10 × 4.5 (HQProp or similar) | APC 10x4.5MR-B4 (2 CW + 2 CCW, adapter rings) | Complete matched set from one listing | No spare set yet; buy one before the first hover. |
| 2026-12-17 | Charger (B8) | ToolkitRC M7AC (BOM estimate $50, priced $97.49) | ToolkitRC C4, 50 W, 2–4S ($25.08, planned) | Cost cut | About 1.5 to 2 hours per 5,000 mAh charge. Not bought yet. |
| 2026-12-17 | Flight controller (B1) | Pixhawk 6C bundle | Pixhawk 6C, GPS and PM02 bought separately (planned) | Bundles sold out | Kept the full 6C over the cheaper 6C Mini. Not bought yet. |
| 2026-12-17 | Weight target (AF-4) | ≤ 2.0 kg limit | 1.8 kg working target (proposed) | Hand calcs: little hover-throttle margin above 1.8 kg | See [propulsion calcs](docs/analysis/propulsion-calcs.md). Not yet in the spec. |
| 2026-12-17 | Arm vibration (AF-6) | Rotor speed assumed 130 to 150 Hz | Hover rotor speed 85 to 92 Hz, blade pass 168 to 184 Hz | Hand calcs | Spec wording to update; FEA (#7) targets an arm mode of about 110 to 140 Hz. |

## Purchases

| Date | Part | Paid | Store |
|---|---|---|---|
| 2026-12-21 | Motors, SunnySky X2216 880KV (4) | $100.00 | Amazon |
| 2026-12-21 | ESCs, 45A 4-pack | $40.00 | |
| 2026-12-21 | Carbon tubes, 16 × 14 mm (2) | $30.00 | |
| 2026-12-21 | PETG, 2 kg | $30.00 | |
| 2026-12-21 | Props, APC 10x4.5MR-B4 (4) | $15.51 | eBay |
| | **Dec 21 total** | **$215.51** | |

Tooling bought before Dec 21 (Bambu Lab A1 printer, soldering station, PLA, heat-set inserts) is in the BOM spreadsheet.

## How to add an entry

When a part, supplier or target changes, add a row at the top of the first table with the date, what it was, what it is now, why, and what it affects (weight, calcs, CAD, cost). Log every purchase in the second table, then update the BOM.
