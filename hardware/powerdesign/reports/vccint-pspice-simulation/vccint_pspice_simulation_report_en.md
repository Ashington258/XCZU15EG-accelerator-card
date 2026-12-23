# VCCINT Two-Phase Steady-State PSpice Simulation Report

| Field | Content |
|---|---|
| Report ID | vccint_pspice_simulation · v1.0 · preliminary |
| Type | simulation |
| DUT | XCZU15EG VCCINT · TPS546D24A × 2 · P0-000 · COUT-A · 291e5b4 + local run |
| Author / Date | Copilot / 2026-12-23 |
| Revision | v1.0 · 2026-12-23 · Copilot · Buck_steady |

## Summary

Both editions share the data and figure. **The solver completed, but electrical acceptance failed.** The last 20 periods averaged 0.76714 V, 82.86 mV below target. L2 carried negative mean current and master PGOOD stayed low. Draft the schematic and hold design release and fabrication.

## Conclusions

- C-001 · verified · simulated — Solver 1 took 1590.66 s. JSON ExitCode=0 and OUT contains JOB CONCLUDED. The generated netlist passed the parameter check.
- C-002 · partially verified · simulated + calculated — Frequency and phase meet screening limits in T-001. Regulation, sharing and master power good fail. Discharge continues, leaving steady-state ripple unverified.
- C-003 · blocked — Host-free startup and compensation #18 remain unverified. Reproduction on hardware is unknown.

## Objectives and acceptance criteria

[target] T-001 uses the screening limits in [plan §9](../vccint-first-simulation/pspice-simulation-plan.md). AMD board budget TBD. Sharing error is the maximum absolute percentage deviation from the two-phase mean.

## Inputs, parameters and environment

[simulated] Windows · PSpice for TI 23.1.0 (30 Jan 2024) · TI SLUM708 Final 1.00 · 27 °C · 2026-12-23 15:05:43–15:32:14 local. TRAN 0 300u 200u 15n · ADVCONV · FILEMODELSEARCH · ABSTOL=1n · ITL1/2/4=500/50/40. N=1. No sweep. Instruments, calibration, humidity, seed: N/A.

[simulated] 12 V → 0.85 V / 17 mΩ (50 A nominal) · L1/L2 270 nH, 1.5 mΩ, IC=0 A · 30 × (50 µF, 45 mΩ, IC=0.85 V) · SS=1 · PINSTRAP=0 · PHASE=0°/180° · FAULT_IGNORE=0 · GMI/GMV=100 µS · RVI=55 kΩ · CZI/CPI=53.28/6.4 pF · RVV=25 kΩ · CZV/CPV=500/25 pF.

## Method

Decode double samples from named DAT columns and linked blocks. W=200–300 µs contains 64,581 points. Interpolate rising SW1 crossings at 6 V to define the last 20 complete periods S=263.12958–299.63038 µs with 23,573 interior samples plus 2 endpoints. Use trapezoidal time averages, periods divided by duration and SW2 delay within each period. Positive current flows to the output.

[calculated] In W, max residual between VOUT and 17 mΩ × Iload is < 2e-15 V. Integrating Ic=IL1+IL2−Iload over 1.50 mF gives −28.271 mV against −28.266 mV after subtracting the 1.5 mΩ ESR drop. Inductor volt-second residuals normalized by duration are +1.92/−4.64 mV. The decoder targets this file only. Independent Probe export comparison is pending.

## Results

**T-001 · P0-000 · simulated + calculated**

| Metric | Value | Unit | Evidence | Window | target | Verdict | Source |
|---|---:|---|---|---|---|---|---|
| VOUT | 0.76714 | V | simulated + calculated | S | 0.8415–0.8585 | FAIL −9.75% | D1 |
| VOUT min–max | 0.75835–0.79347 | V | simulated | W | ≥0.8415 | FAIL | D1 |
| Iload | 45.126 | A | simulated + calculated | S | 50 nominal | −4.874 | D1 |
| IL1 / IL2 | 46.733 / −2.019 | A | simulated + calculated | S | 25 / 25 nominal | FAIL | D1 |
| Sharing | 109.03 | % | calculated | S | ≤10 | FAIL | D1 |
| IL1 peak | 50.999 | A | simulated | W | TBD | review Isat | D1 |
| PGOOD / PGOOD_P2 | 0.03473 / 4.99725 | V | simulated + calculated | S | U1 high | FAIL | D1 |
| SW1 / SW2 | 547.451 / 547.452 | kHz | calculated | W · 55 rises each | 550 ±5% | PASS | D1 |
| SW2 delay | 183.31–184.97 | ° | calculated | S | 180 ±10 | PASS | D1 |
| VOUT p-p | 17.038 | mV | calculated | S | ≤8.5 steady | drift · blocked | D1 |
| VOUT p-p per cycle | 7.458–7.930 | mV | calculated | S | ≤8.5 steady | blocked | D1 |
| TI VOUT / Iload | 0.80010 / 40.005 | V / A | simulated + calculated | R | 0.8 / 40 | reference | D2 |
| TI IL1 / IL2 | 20.113 / 19.966 | A | simulated + calculated | R | 20 / 20 | reference | D2 |

[calculated] In S the phases supply 0.412 A less than the load. The capacitor supplies the deficit. Resistive load current falls with voltage. R is a different TI configuration and only demonstrates sharing in the same environment.

![F-001](fig_001_steady_state_en.png)

## Risks, limitations and unverified items

- L1 peak exceeds the proposed 45 A minimum Isat and its mean exceeds the 40 A phase rating. Hold magnetics approval. Saturation and protection response are unconfirmed.
- First retain the TI load and power stage and change parameter mode and phase selection. Then isolate protection, compensation, L/DCR and load. Check slave recognition, SYNC, VSHARE and initial conditions. Run cold startup separately. Root cause TBD.
- Simulation shares NC across BCX pins, grounds DRTN and retains the TI MSEL2 divider. Separate BCX_CLK/DAT on the board, isolate each DRTN bypass return and leave master MSEL2 open as designed. No 60 A, step, parasitic, thermal, EMI or bench coverage.

## Reproduction steps

1. Open the [Capture project](../vccint-first-simulation/pspice/TPS546D24A_TRANS.opj), set Steady_State_2Phase as root and Buck_steady as active, then PSpice → Run. Archive DAT before rerunning.
2. Run below from the report directory. Replay uses CSV. Add --extract only for the original DAT hash. Use Python 3.12.16, NumPy 2.5.5, Matplotlib 3.11.2 and the local style helper.

~~~powershell
powershell -File ..\vccint-first-simulation\pspice\check_netlist.ps1 -Netlist .\att_002_capture.net
python .\vccint_pspice_simulation_plots.py
~~~

## Attachments and figure index

- D1 [CSV](vccint_pspice_simulation_data.csv) · D2 [TI CSV](att_003_ti_reference.csv) R=190–200 µs, 5,005 points · [OUT](att_001_solver.out) · [NET](att_002_capture.net) · [JSON](att_004_status.json) · [Python](vccint_pspice_simulation_plots.py) · [PDF](fig_001_steady_state_en.pdf).
- T-001 / F-001 · simulated + calculated · 2026-12-23 · D1 / D2 · Python · F-001 uses D1 only. A VOUT (mV), B IL1/IL2 (A), W. C SW1/SW2 (V), 294–300 µs, 4,141 points. X time (µs). Blue solid / orange dashed. Raw samples, no smoothing. No statistical uncertainty. Double column PDF 176.71 × 137.90 mm, PNG 176.87 × 137.84 mm, 300 dpi. Grayscale OK.
- SHA-256 · ~/.copilot/skills/engineering-report-generator/scripts/sci_style.py BA0A50DB5812A1CF693C206FF9794B9FEA882BAA591A10D9B201EA3298AA56B8 · LIB D25D2E36AD42C315D4CABD7CE95C750EA48754ECAC863447CABDB2F9A4FB0B52
- DAT (local only) A071E936449ED3265AB9A71A2286131F98B0CE02314C95B21F665AC3D5F7B2D2 · TI DAT F650ED242808A498D87EF16A6A988EEDB6F9D56B8B48ABE79ED7D33DB610A349

## Assumptions and TBD

A-001 · assumed · open — Screen against §9 pending system budget approval. A-002 · assumed · open — Equivalent capacitance excludes ESL and bias variation. Repeat with selected parts and PCB.

## Change record

v1.0 · 2026-12-23 · Copilot · P0-000 / T-001 / F-001

## Single-variable diagnostic status

The original P0-000 run remains preserved. The diagnostic matrix is in [vccint_single_variable_diagnostic_matrix.md](vccint_single_variable_diagnostic_matrix.md). Dynamic reruns are pending because the existing PSpice SimSrvr instance is held by the open Capture session. No process was terminated and no original output was overwritten.


## Datasheet-constrained two-phase closure

TI Table 7-5 and Section 8.3.12 identify the highest-priority correction. In a two-phase stack, U1 MSEL2 must be floating and U2 MSEL2 must be shorted to PGND. The failed netlist still used the old reference-project U1 MSEL2 divider of `21.5 kΩ / 4.64 kΩ`, so it cannot represent the intended production two-phase configuration. That setting changes STACK_CONFIG, soft-start and overcurrent thresholds and can reasonably explain why the slave did not carry output current.

The 550 kHz target remains fixed. U1 keeps the `26.1 kΩ` MSEL1 resistor to AGND with the top resistor open for pin-strap #18. U2 MSEL1 is unused. P0-001 changes only the MSEL2 stack configuration and keeps 270 nH, COUT-A, the current parameterized compensation and protection settings unchanged. If P0-001 restores sharing, compensation will be checked separately. If it fails, the next test restores only the TI reference compensation. Inductance and capacitance must not be changed in the same run.

The P0-001 netlist is [diagnostics/P0-001_datasheet_stack.cir](diagnostics/P0-001_datasheet_stack.cir).

## Unified design baseline: 550 kHz two-phase stack

The following is the single current design baseline. `target` is a design target. `assumed` is still awaiting simulation acceptance or hardware measurement.

| Item | U1 master | U2 slave | Status |
|---|---|---|---|
| Switching frequency | MSEL1 Rbot 26.1 kΩ to AGND, Rtop open, 550 kHz / pin-strap #18 | MSEL1 is not used, connect per Table 7-5 to PGND | target |
| MSEL2 | Floating for 3 ms, two-phase stack and 40/52 A screening limits | 0 Ω to PGND for slave, 180° interleave and 40/52 A screening limits | target |
| VSEL | 17.8 kΩ to AGND, 0.85 V candidate | 0 Ω to PGND, receives master settings over BCX | target |
| ADRSEL | Floating, PMBus 0x24 h candidate and SYNC auto-detect | 0 Ω to PGND | target |
| GOSNS / VOSNS | GOSNS at the output regulation point, VOSNS Kelvin sense | GOSNS 10 kΩ to BP1V5, VOSNS floating | target |
| BCX_CLK / BCX_DAT | Connect to U2 | Connect to U1 | target |
| SYNC / EN / VSHARE | Interconnect to U2 | Connect to U1 | target |
| PMB_CLK / PMB_DATA / SMB_ALRT / PGOOD | U1 only connects to system interfaces | Short to PGND, isolated from the system bus | target |
| Inductor | 270 nH, DCR ≤1.0 mΩ target, 1.5 mΩ simulation upper bound, Isat ≥45 A | Same | assumed |
| Output capacitors | COUT-A first choice, 1.50 mF effective and 1.5 mΩ equivalent ESR. COUT-B is a 2.20 mF alternative | Shared output | assumed |
| Compensation | Power-on default #18, code `22 14 48 2C 84`. PSpice uses explicit equivalent parameters for diagnosis | Receives master settings over BCX | target / assumed |

In the PSpice model, U1/U2 `PINSTRAP=0`, `PHASE=0/180` and explicit compensation are diagnostic model controls. They do not replace board MSEL1/MSEL2, BCX or pin-strap behavior. P0-001 changes only the MSEL2 stack configuration. Compensation and magnetics remain unfrozen until it passes.