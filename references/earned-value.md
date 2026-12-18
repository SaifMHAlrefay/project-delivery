# Earned value management

Inputs: BAC (budget at completion), PV (planned value — budgeted cost of work scheduled to date),
EV (earned value — budgeted cost of work actually performed), AC (actual cost to date).

| Measure | Formula | Meaning |
|---|---|---|
| Cost variance | CV = EV − AC | negative = over budget |
| Schedule variance | SV = EV − PV | negative = behind schedule (in money terms) |
| Cost performance index | CPI = EV / AC | < 1 over budget |
| Schedule performance index | SPI = EV / PV | < 1 behind |
| Estimate at completion | EAC = BAC / CPI | if current cost efficiency continues |
| Estimate to complete | ETC = EAC − AC | |
| Variance at completion | VAC = BAC − EAC | |
| To-complete performance index | TCPI = (BAC − EV) / (BAC − AC) | efficiency needed to finish on budget |

Other EAC forms: AC + (BAC − EV) if the overrun was one-off; AC + (BAC − EV)/(CPI × SPI) when
both cost and schedule pressures continue.

## Worked example
BAC = AED 1,000k, PV = 400k, EV = 350k, AC = 420k → CV = −70k, SV = −50k, CPI = 0.833,
SPI = 0.875, EAC = 1,200k, ETC = 780k, VAC = −200k, TCPI = 650/580 = 1.12.
The project is over budget and behind; finishing on budget would need 12% better cost efficiency
than planned — unlikely without scope or method changes. (`scripts/evm.py`)

SPI in money terms tends to 1.0 at the end even if late; use earned schedule or the programme
for time forecasts.
