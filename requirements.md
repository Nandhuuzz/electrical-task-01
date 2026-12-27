# Requirements: simulated low-voltage circuit (educational)

## Circuit assumption
An ideal DC source in series with one resistor (`resistance_ohm`) and one load (`load_ohm`).
Nominal current: I = voltage_v / (resistance_ohm + load_ohm).

## Units
| Field | Unit | Meaning |
|---|---|---|
| case_id | text | Synthetic identifier |
| voltage_v | volt (V) | DC source voltage |
| resistance_ohm | ohm | Series resistor |
| tolerance_pct | percent | Resistor tolerance (assumed to apply to the series resistor only) |
| load_ohm | ohm | Load resistance |

## Requirements
The task files give no limits. These were chosen for this exercise, after looking at the practice data.

| ID | Requirement |
|---|---|
| R1 | All five fields are filled in; missing values are not replaced |
| R2 | case_id is unique and has the form CASE-0000 |
| R3 | voltage_v is above 0 and no more than 12 |
| R4 | resistance_ohm is from 100 to 1000 |
| R5 | load_ohm is from 100 to 1000 |
| R6 | tolerance_pct is from 1 to 5 |
