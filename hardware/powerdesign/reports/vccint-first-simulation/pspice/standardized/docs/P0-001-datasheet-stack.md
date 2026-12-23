# P0-001 datasheet two-phase stack case

## Objective

Validate the two-phase stack configuration while keeping 550 kHz, the present 270 nH power stage, COUT-A and the present parameterized compensation unchanged. This isolates the datasheet-required MSEL2 stack configuration.

## Capture schematic edits in this case copy

| Item | U1 master | U2 slave |
|---|---|---|
| MSEL1 | 26.1 kΩ to AGND, top open | Unused, short to PGND per Table 7-5 |
| MSEL2 | DNP / floating | 0 Ω to PGND |
| VSEL | 17.8 kΩ to AGND for 0.85 V candidate | Short to PGND |
| ADRSEL | Floating | Short to PGND |
| GOSNS/SLAVE | Output regulation point ground | 10 kΩ to BP1V5_U2 |
| PMB_CLK, PMB_DATA, SMB_ALRT, PGOOD/RST_B | System interface on U1 | Short to PGND |
| EN/UVLO | Connect to U2 | Connect to U1 |
| SYNC | Connect to U2 | Connect to U1 |
| VSHARE | Common net, 33 pF to AGND per device | Common net, 33 pF to AGND per device |
| BCX_CLK / BCX_DAT | Connect to U2 | Connect to U1 |

Do not place a 1 MΩ resistor on the production schematic. The 1 MΩ element in the standalone diagnostic netlist only represents a floating pin for the encrypted model.

## Electrical values

| Parameter | Value |
|---|---:|
| PVIN | 12 V nominal |
| VOUT command | 0.85 V |
| Load | 17 mΩ nominal equivalent, about 50 A at 0.85 V |
| Frequency | 550 kHz |
| L1, L2 | 270 nH |
| DCR model | 1.5 mΩ per phase, diagnostic upper bound |
| COUT-A | 1.50 mF effective, 1.5 mΩ effective ESR |
| Compensation | Current parameterized case, RVI 55 kΩ, CZI 53.28 pF, CPI 6.4 pF, GMV 100 µS, RVV 25 kΩ, CZV 500 pF, CPV 25 pF |
| PINSTRAP | 0 in the model because the model does not implement MSEL1 COMPENSATION_CONFIG lock-in |
| FAULT_IGNORE | 0 |
| TON_RISE | 3 ms |
| TON_DELAY | 0.4 ms |
| PHASE property | U1 0°, U2 0° in the stack model. Let the stack configuration provide interleave |

## Acceptance for P0-001

- VOUT time average 0.8415–0.8585 V
- U1 and U2 average currents approximately 25 A each
- sharing error ≤10%
- master PGOOD high
- 550 kHz ±5%
- interleave 180° ±10°

P0-001 does not validate 60 A, cold start, PMBus behavior, temperature or the production #18 compensation lock-in.