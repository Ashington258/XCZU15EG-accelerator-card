# VCCINT First Two-Phase Stack Simulation Report

> [P0-000 completed. Regulation and sharing failed. The baseline below predates this run.](../vccint-pspice-simulation/vccint_pspice_simulation_report_en.md)

| Field | Content |
|---|---|
| Report type | simulation |
| Status | preliminary, current operating point has not been solved in PSpice |
| Object and version | XCZU15EG `-1` VCCINT, 2 × TPS546D24A stack |
| Design point | 12 V to 0.85 V, 550 kHz (MSEL1 pin-strap), 0.27 µH per phase, 30 A typical, 50 A high-load, 60 A peak design point |
| Author / date | Engineering / 2026-12-20 |
| Change record | v0.1 / 2026-12-20 / established the first calculated baseline, simulation inputs, and unverified items; v0.2 / 2026-12-21 / baseline changed from 375 kHz to 550 kHz (pin-strap), calculated results and figures updated |

> Language note: this English report and [report_zh.md](report_zh.md) use the same dataset, calculations, figures, and conclusion statuses. Figures are generated once and shared as English-labeled figures.

## Summary

This report establishes the first simulation inputs and calculated baseline for the VCCINT two-phase stack. The design point is 12 V input, 0.85 V output, 550 kHz switching frequency (MSEL1 pin-strap, starts without a PMBus host), 0.27 µH per phase, and 50–60 A total output current. Under ideal current sharing, 60 A total output gives 30 A per phase, approximately 5.32 A p-p per-phase inductor ripple, 32.66 A peak inductor current, and 30.04 A RMS current.

The TI TPS546D24A two-phase PSpice project and model files are present locally. The new Conda `spice` environment provides NGSpice, so a fixed-average-duty two-phase equivalent power-stage model has been run. This is not an IC-level TPS546D24A model, and its results are labeled **simulated, averaged equivalent model**. The TI PSpice `.DSN` is a binary schematic file that NGSpice cannot execute directly. Startup, IC control-loop, protection, and thermal results remain TBD. Current conclusion status is `partially verified`, `blocked`, or `not verified`.

## Conclusions

| ID | Conclusion | Status |
|---|---|---|
| C-001 | At 60 A total output, the calculated ripple ratio for 550 kHz and 0.27 µH is approximately 17.7% (21.3% at 50 A), within the first-pass candidate range and significantly lower than the former 375 kHz baseline (26.0%). | partially verified, calculated only |
| C-002 | The calculated per-phase peak inductor current is approximately 32.66 A (27.66 A at 50 A). Saturation current after DC bias and thermal performance still need to be checked for the selected part. | partially verified, calculated only |
| C-003 | After a 50 A to 60 A load step at 2.0 ms, the averaged equivalent model gives approximately 0.515–0.871 V in the 2.0–2.2 ms window, showing a large dynamic deviation for this fixed-duty model. | partially verified, simulated averaged equivalent model |
| C-004 | The averaged model gives approximately 25 A per phase before the step and 30 A per phase after the step. Current sharing is identical in this ideal model. | partially verified, simulated averaged equivalent model |
| C-005 | This report does not demonstrate that TPS546D24A IC-level startup, control-loop, protection, or thermal behavior meets its targets. | blocked, IC-level PSpice not executed |
| C-006 | A runnable PSpice environment and the defined operating cases are required before COMPENSATION_CONFIG, output capacitance, and protection parameters can be frozen. | verified as process requirement |

## Objectives and acceptance criteria

| ID | Metric | Target | Evidence | Current status |
|---|---|---:|---|---|
| T-001 | Input voltage | 10.8 / 12.0 / 13.2 V simulation corners, normal server acceptance boundary provisionally 11.4–12.6 V | target / assumed | preliminary |
| T-002 | Output voltage | 0.85 V nominal | target | open |
| T-003 | Switching frequency | 550 kHz (MSEL1 pin-strap) | target | preliminary |
| T-004 | Inductor per phase | 0.27 µH nominal | target / assumed | open |
| T-005 | Output-current design points | 30 A typical, 50 A high-load, 60 A peak | target / assumed | preliminary |
| T-006 | Load transient | 50→60 A / 1 µs nominal, 40→60 A / 1 µs stress, 30→60 A / 100 ns fast stress | target / assumed | preliminary |
| T-007 | Output ripple | limit TBD | target | blocked |
| T-008 | Overshoot/undershoot | limit TBD | target | blocked |
| T-009 | Current-sharing error | limit TBD | target | blocked |
| T-010 | Temperature rise | limit and ambient TBD | target | blocked |

## Inputs, parameters, and environment

| Item | Value | Evidence | Source/status |
|---|---:|---|---|
| Load device | XCZU15EG `-1` | target | project power plan |
| Input voltage | 10.8 / 12.0 / 13.2 V simulation corners | target / assumed | first-pass design-input table, platform specification pending |
| Output voltage | 0.85 V | target | user-confirmed |
| Topology | 2 × TPS546D24A stack | target | user-confirmed and TI material |
| Switching frequency | 550 kHz | target | user confirmation (2026-12-21), MSEL1 pin-strap |
| Inductor per phase | 0.27 µH nominal | assumed | first simulation point |
| Total output current | 30 A typical, 50 A high-load, 60 A peak | target / assumed | design points |
| Phase current | 25 A, 30 A under ideal sharing | calculated | $I_{phase}=I_{OUT}/2$ |
| Remote sense | differential sense at load | target | design constraint |
| PMBus | enabled, address and defaults TBD | target | design constraint |
| Simulation model | `TPS546D24ARVF_TRANS.OLB`, `TPS546D24A_TRANS.LIB` | assumed | local TI material |
| PSpice project | `TPS546D24A_TRANS.DSN` / `.OPJ` | assumed | local TI material |
| Solver | NGSpice 41 | simulated | Conda `spice` environment, averaged equivalent model |
| TI reference run (2026-12-23) | PSpice for TI 23.1.0 | simulated | The two-phase 12 V to 0.8 V, 40 A reference completed transient analysis in 804.17 s (`JOB CONCLUDED`). The 0.85 V design remains unverified. See [plan section 6](pspice-simulation-plan.md) for settings and warnings. |
| Operating system | Windows | measured | current work environment |
| Simulation temperature | TBD | assumed | not configured |
| Input file checksums | TBD | TBD | not calculated |

## Method

### Calculated baseline

Per-phase current is calculated under ideal current sharing:

$$I_{phase}=\frac{I_{OUT}}{2}$$

Inductor ripple uses the buck approximation:

$$\Delta I_L=\frac{(V_{IN}-V_{OUT})V_{OUT}}{V_{IN}f_{SW}L}$$

Peak and RMS inductor current are calculated as:

$$I_{L,peak}=I_{phase}+\frac{\Delta I_L}{2}$$

$$I_{L,RMS}=\sqrt{I_{phase}^2+\frac{\Delta I_L^2}{12}}$$

The calculation script and input data are [plot_baseline.py](scripts/plot_baseline.py) and [vccint_calculated_baseline.csv](data/vccint_calculated_baseline.csv). Values are shown at report precision. Calculated values are not presented as component guarantees.

### Planned PSpice cases

| Case ID | Content | Status |
|---|---|---|
| SIM-001 | 12 V, 550 kHz, 0.27 µH/phase, startup, light load | blocked |
| SIM-002 | 12 V, 550 kHz, 0.27 µH/phase, 50 A steady state | blocked |
| SIM-003 | 12 V, 550 kHz, 0.27 µH/phase, 60 A steady state | blocked |
| SIM-004 | 10.8/12/13.2 V, COUT-A/B, LT-000 through LT-004 | simulated, averaged equivalent model |
| SIM-005 | pre-biased startup | blocked |
| SIM-006 | two-phase current sharing and phase interleaving | blocked |
| SIM-007 | EN, OCP, OVP, UVP, and fault recovery | blocked |
| SIM-008 | device, inductor, and PCB thermal loss | blocked |

## Results

### Interleaved switching check at 12 V (NGSpice 41, simulated)

| Effective COUT | Nominal load | Output ripple p-p | Phase A / B mean | Phase ripple p-p |
|---|---:|---:|---:|---:|
| 1.50 mF | 50 A | 7.013 mV | 25.006 / 24.994 A | 5.533 A |
| 2.20 mF | 50 A | 7.012 mV | 25.006 / 24.994 A | 5.532 A |
| 1.50 mF | 60 A | 6.949 mV | 30.006 / 29.994 A | 5.575 A |
| 2.20 mF | 60 A | 6.948 mV | 30.006 / 29.994 A | 5.575 A |

The [switching check](data/vccint_interleaved_check.cir) imposes ideal 550 kHz PWM with 180° interleaving, 1 ns edges, 270 nH and 1.5 mΩ DCR per phase, 1.5 mΩ bank ESR and a resistive load. Duty includes winding drop, so the 0.85 V mean is set by construction. This explains the higher phase ripple than the zero-DCR 5.32 A estimate. The two banks give nearly identical ripple at equal ESR. Compare load steps before selecting a bank. The imposed timing and matched phases cannot verify controller operation or current sharing.

Run `ngspice -b vccint_interleaved_check.cir` in `data` to regenerate the [last 20 cycles of measurements](data/vccint_interleaved_check.txt) at a 0.5 ns maximum step. Reducing the step from 2 ns changed output ripple by at most 0.071 mV. The separate [PSpice P0-000 case](pspice/P0-000.cir) has no confirmed solver output yet.

### Calculated results

| Metric | Value | Unit | Evidence | Condition/range | Target | Assessment | Source |
|---|---:|---|---|---|---|---|---|
| Phase current | 25.00 / 30.00 | A | calculated | 50 / 60 A total | TBD | informational | `data/vccint_calculated_baseline.csv` |
| Per-phase inductor ripple | 5.32 | A p-p | calculated | 550 kHz, 0.27 µH, 50/60 A | TBD | informational | calculation script |
| Ripple / phase current | 21.27 / 17.73 | % | calculated | 50 / 60 A total | initial ~20–30% | both in range | calculation script |
| Inductor peak current | 27.66 / 32.66 | A | calculated | 50 / 60 A total | below device/inductor limit | not assessed | calculation script |
| Inductor RMS current | 25.05 / 30.04 | A | calculated | 50 / 60 A total | below thermal rating | not assessed | calculation script |

### Simulated results

| Metric | Value | Unit | Evidence | Condition/model boundary | Status |
|---|---:|---|---|---|---|
| VOUT before load step | 0.824 | V | simulated, averaged equivalent model | 1.999 ms, 50 A, fixed average source | partially verified |
| VOUT after load step | 0.811 | V | simulated, averaged equivalent model | 2.001 ms, 60 A, fixed average source | partially verified |
| Minimum VOUT in step window | 0.515 | V | simulated, averaged equivalent model | 2.0–2.2 ms, 50 A to 60 A | not acceptable against 0.85 V target, model-level only |
| Maximum VOUT in step window | 0.871 | V | simulated, averaged equivalent model | 2.0–2.2 ms, 50 A to 60 A | not acceptable against 0.85 V target, model-level only |
| Phase A average current | 24.96 / 30.00 | A | simulated, averaged equivalent model | before / after step | partially verified |
| Phase B average current | 24.96 / 30.00 | A | simulated, averaged equivalent model | before / after step | partially verified |
| Startup time and monotonicity | TBD | — | simulated | TPS546D24A IC model not run | blocked |
| OCP, OVP, UVP, and fault recovery | TBD | — | simulated | TPS546D24A IC model not run | blocked |
| Thermal loss and temperature rise | TBD | — | simulated | no loss or thermal network | blocked |

### NGSpice parameter-matrix results

This pass completed 30 averaged-equivalent-model cases covering three input-voltage corners, two output-capacitor configurations, and five load-transient cases. The model uses fixed nominal duty ratio, two averaged phases, and 1 mΩ series resistance per phase. It does not include the TPS546D24A IC control loop.

| Item | Result |
|---|---|
| Input corners | 10.8 V, 12.0 V, 13.2 V |
| Output capacitors | COUT-A 2.2 mF nominal / 1.5 mF effective, COUT-B 3.3 mF nominal / 2.2 mF effective |
| Load steps | LT-000, LT-001, LT-002, LT-003, LT-004 |
| Simulation count | 30 cases |
| Raw results | [vccint_ngspice_sweep.csv](data/vccint_ngspice_sweep.csv) |
| Summary | [vccint_ngspice_sweep_summary.md](data/vccint_ngspice_sweep_summary.md) |

At 12 V, COUT-B, and LT-001, the averaged model gives 0.766 V minimum and 0.857 V maximum VOUT. The 10.8 V and 13.2 V cases show clear undervoltage and overvoltage. This is the open-loop averaged model response to fixed nominal duty ratio and input variation. It does not represent the final line regulation of the closed-loop TPS546D24A.

### Two-phase mismatch results

Nine averaged-model cases were completed with inductor and DCR mismatch combinations, including ±10% stress combinations. Inductance-only mismatch kept the steady-state average currents near 30 A per phase. With ±10% DCR mismatch, the worst model case was 27 A / 33 A, corresponding to approximately 20% sharing error. This result shows why the PCB, component matching, and current-sharing loop still require verification. It is not a TPS546D24A current-sharing accuracy result.

Raw results are in [vccint_ngspice_mismatch.csv](data/vccint_ngspice_mismatch.csv).

### Figure index

#### Figure F-001 Calculated VCCINT inductor ripple baseline

- Purpose: compare per-phase inductor ripple across switching frequencies and total output currents.
- Type: comparison
- Evidence: calculated
- Data source: [vccint_calculated_baseline.csv](data/vccint_calculated_baseline.csv)
- Generation: Python, Matplotlib, [sci_style.py](../../../../../../Users/Ashin/.copilot/skills/engineering-report-generator/scripts/sci_style.py), command `python scripts/plot_baseline.py`
- Parameters: 325/375/450/550 kHz, 0.27 µH, 50/60 A, ideal current sharing
- Coordinates and units: x = total output current (A), y = per-phase inductor ripple current (A p-p)
- Samples and uncertainty: n = 8 calculated operating points, uncertainty N/A
- Reproducibility: available, source CSV and script included
- Export: PDF and PNG, PNG 300 dpi, actual 149.2 × 85.9 mm
- Conclusion: calculated ripple is approximately 5.32 A p-p at 550 kHz, 0.27 µH, and 60 A. This does not replace the PSpice result.

![F-001](figures/F-001_inductor_ripple_baseline.png)

#### Figure F-004 Input-corner load-step envelope

- Purpose: compare VOUT extrema for the 50 A to 60 A step across input-voltage corners and COUT configurations.
- Type: comparison
- Evidence: simulated, averaged equivalent model
- Data source: [vccint_ngspice_sweep.csv](data/vccint_ngspice_sweep.csv)
- Generation: Python, Matplotlib, sci_style.py, command `python scripts/plot_sweep_summary.py`
- Parameters: LT-001, 10.8/12.0/13.2 V, COUT-A/B
- Coordinates and units: x = input voltage (V), y = VOUT (V)
- Samples and uncertainty: n = 6 plotted configurations, model uncertainty not quantified
- Reproducibility: available, CSV and script included
- Export: PDF and PNG, PNG 300 dpi, actual 150.8 × 89.5 mm
- Conclusion: the fixed-duty averaged model shows line-voltage sensitivity. Closed-loop IC behavior remains unverified.

![F-004](figures/F-004_input_corner_load_step.png)

#### Figure F-003 Averaged equivalent load-step simulation

- Purpose: observe VOUT and phase currents during a 50 A to 60 A load step in the fixed-average-duty two-phase equivalent power stage.
- Type: time series
- Evidence: simulated, averaged equivalent model
- Data source: [vccint_two_phase_averaged.csv](data/vccint_two_phase_averaged.csv)
- Generation: NGSpice 41, Python, Matplotlib, sci_style.py, commands `ngspice -b data/vccint_two_phase_averaged.cir` and `python scripts/plot_simulated_waveform.py`
- Parameters: 0.27 µH per phase, 2.2 mF output capacitor, 1 mΩ equivalent phase series resistance, 1 µs maximum step, 50 A to 60 A step at 2.0 ms
- Coordinates and units: x = time (ms), upper y = VOUT (V), lower y = phase current (A)
- Samples and uncertainty: n = 4028 time points, solver uncertainty not quantified
- Reproducibility: available, netlist, raw CSV, and plotting script included
- Export: PDF and PNG, PNG 300 dpi, actual 173.0 × 134.0 mm
- Conclusion: the fixed-average model has a large VOUT excursion of approximately 0.515–0.871 V in the 2.0–2.2 ms window. This is a model-level observation and is not an IC-level TPS546D24A conclusion.

![F-003](figures/F-003_averaged_load_step.png)

#### Figure F-002 Calculated ripple ratio at 60 A total output

- Purpose: compare per-phase ripple ratio at 60 A total output for different frequencies.
- Type: comparison
- Evidence: calculated
- Data source: [vccint_calculated_baseline.csv](data/vccint_calculated_baseline.csv)
- Generation: Python, Matplotlib, sci_style.py, command `python scripts/plot_baseline.py`
- Parameters: 0.27 µH, 60 A total output, ideal current sharing
- Coordinates and units: x = switching frequency (kHz), y = inductor ripple / phase current (%)
- Samples and uncertainty: n = 4 calculated operating points, uncertainty N/A
- Reproducibility: available, source CSV and script included
- Export: PDF and PNG, PNG 300 dpi, actual 148.5 × 85.7 mm
- Conclusion: calculated ripple ratio is 17.73% at 550 kHz, 0.27 µH, and 60 A (26.0% at the former 375 kHz baseline).

![F-002](figures/F-002_ripple_ratio_60A.png)

## Risks, limitations, and unverified items

1. **IC-level PSpice simulation was not executed**. NGSpice ran the averaged equivalent power-stage model, but the TI TPS546D24A `.DSN` cannot be executed directly by NGSpice. IC-level control-loop, startup, and protection results remain TBD.
2. **Old `.prb` files are not applicable**. The project contains 2019 result files that do not demonstrate the current 0.85 V, 550 kHz, 0.27 µH operating point.
3. **A first input-voltage boundary is established**. Use 10.8 V / 12.0 V / 13.2 V as simulation corners and 11.4–12.6 V as the provisional normal server acceptance boundary. The target-server specification still needs confirmation.
4. **A first engineering load-transient matrix is defined, but platform workload confirmation is still required**. Use 50→60 A / 1 µs as nominal, 40→60 A / 1 µs and 30→60 A / 100 ns as stress cases. Provisionally use ±20 mV instantaneous deviation and ≤100 µs recovery to ±1% VOUT.
5. **Compensation and PMBus are not frozen**. `COMPENSATION_CONFIG`, addresses, OCP, soft-start, and NVM strategy require confirmation against actual Cout, L, and the startup window.
6. **Inductor part number is not frozen**. 0.27 µH is only a nominal design point. Saturation curve, DCR, and thermal rating are TBD.
7. **Remote-sense parasitics are not modeled**. PCB copper, vias, ESL, sense routing, and branch filtering are not included.
8. **Thermal results are unverified**. Device, inductor, input capacitor, output capacitor, and PCB temperature rise are TBD.
9. **550 kHz is the pin-strap baseline**. Table 7-8 supports 550 kHz; MSEL1 Rbot 26.1 kΩ to AGND with top open gives 550 kHz / COMPENSATION_CONFIG #18 at power-up without a PMBus host (375 kHz is not pin-strap selectable and is no longer the baseline). The 550 kHz custom compensation is COUT-A `22 14 48 2C 84` and COUT-B `22 18 46 2C 84`, optionally writable via PMBus; the calculator 10 A step estimates are 24.6 mV (COUT-A) and 20.2 mV (COUT-B), still requiring PSpice/prototype verification. External-circuit parameters, pin connections, footprints, and PSpice parameter mapping are in [VCCINT schematic design package](../../vccint-schematic-design-package.md).

## Reproduction steps

1. Open `resource/TPS546D24A/simulation/slum708/TPS546D24A_PSPICE_2PHASE_TRANS/TPS546D24A_TRANS.OPJ` in a runnable TI PSpice environment.
2. Confirm that `TPS546D24A_TRANS.LIB` and `TPS546D24ARVF_TRANS.OLB` are associated correctly.
3. Set the two-phase parameters to 550 kHz, 0.27 µH per phase, and 0.85 V total output target (PSpice model `PINSTRAP=0`, `FREQUENCY=550K`; compensation parameters per the section 9 mapping table).
4. Set 12 V input and explicitly define simulation temperature, input tolerance, and load-transient parameters.
5. Run SIM-001 through SIM-008 and save raw waveforms, convergence logs, and project version.
6. Place exported CSV or waveform files in `data/` and update the simulated-results table.
7. Run `python scripts/run_ngspice_sweep.py` to reproduce the 30 averaged-model matrix cases.
8. Run `python scripts/run_mismatch_sweep.py` to reproduce the 9 two-phase mismatch cases.
9. Run `python scripts/plot_baseline.py` and `python scripts/plot_sweep_summary.py` to regenerate figures.
10. Add separate scripts and figure records for measured or IC-level simulated waveforms.
11. Compare the Chinese and English reports for matching numbers, figure IDs, statuses, and conclusions.

## Attachments and figure index

- [VCCINT first-pass design-input table](../../vccint-design-inputs.md)
- [VCCINT schematic design package](../../vccint-schematic-design-package.md)
- [VCCINT two-phase Capture project (0.85 V, 50 A, pending execution)](pspice/TPS546D24A_TRANS.opj)
- [VCCINT PSpice simulation plan and run instructions](pspice-simulation-plan.md)
- [PSpice case matrix](data/pspice_case_matrix.csv)
- [VCCINT BOM](../../../bom/vccint-bom.csv)
- [VCCINT pin connection table](../../../schematic/vccint/vccint-pin-connections.csv)
- [Calculated baseline CSV](data/vccint_calculated_baseline.csv)
- [Averaged equivalent model netlist](data/vccint_two_phase_averaged.cir)
- [Averaged equivalent model waveform CSV](data/vccint_two_phase_averaged.csv)
- [NGSpice smoke test](data/ngspice_smoke.cir)
- [NGSpice sweep script](scripts/run_ngspice_sweep.py)
- [NGSpice sweep results](data/vccint_ngspice_sweep.csv)
- [NGSpice sweep summary](data/vccint_ngspice_sweep_summary.md)
- [Two-phase mismatch script](scripts/run_mismatch_sweep.py)
- [Two-phase mismatch results](data/vccint_ngspice_mismatch.csv)
- [Input-corner plot script](scripts/plot_sweep_summary.py)
- [Plotting script](scripts/plot_baseline.py)
- [F-001 PDF](figures/F-001_inductor_ripple_baseline.pdf)
- [F-001 PNG](figures/F-001_inductor_ripple_baseline.png)
- [F-002 PDF](figures/F-002_ripple_ratio_60A.pdf)
- [F-002 PNG](figures/F-002_ripple_ratio_60A.png)
- [TPS546D24A simulation project](../../resource/TPS546D24A/simulation/slum708/TPS546D24A_PSPICE_2PHASE_TRANS/TPS546D24A_TRANS.OPJ)

## Assumptions and TBD

| ID | Assumption/TBD | Basis | Impact | Verification method | Status |
|---|---|---|---|---|---|
| A-001 | Ideal two-phase current sharing | first design calculation | actual sharing error is not covered | PSpice and prototype measurement | open |
| A-002 | 12 V is the nominal input | user confirmation | worst-case input is not covered | freeze board input range | open |
| A-003 | 0.27 µH is the nominal inductor per phase | user confirmation | saturation and DCR are not covered | freeze part number and import parasitics | open |
| A-004 | 550 kHz is the fixed switching frequency (MSEL1 pin-strap, Rbot 26.1 kΩ, top open) | user confirmation (2026-12-21) | frequency configuration and loss are unverified | measure frequency and verify thermal/efficiency on prototype | open |
| A-005 | Remote sense is taken at the XCZU15EG load point | design constraint | PCB parasitics are not covered | schematic and PCB review | open |
| A-006 | PMBus is enabled | user confirmation | addresses, pull-ups, and startup write timing are TBD | bus test and fault injection | open |

## Change record

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 2026-12-20 | Engineering | established the calculated baseline, simulation cases, and preliminary report |
| v0.2 | 2026-12-21 | Engineering | baseline changed to 550 kHz (pin-strap); calculated ripple/peak/RMS, figures F-001/F-002, configuration codes, and risk items updated |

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
## Standardized Capture project

The runnable project structure is documented in [standardized/README.md](pspice/standardized/README.md). The current case instructions are [run-P0-001.md](pspice/standardized/docs/run-P0-001.md) and [P0-001-datasheet-stack.md](pspice/standardized/docs/P0-001-datasheet-stack.md). The parent `pspice/TPS546D24A_TRANS.opj` remains the golden baseline and must not be used for P0-001.

> Important status note: the standardized directories are structural working copies. The copied DSN is not electrically prevalidated as P0-001. Capture must regenerate the NET after the documented edits, and the resulting OUT/DAT must be checked before treating the case as a new simulation.
