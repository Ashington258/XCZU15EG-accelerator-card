# VCCINT Two-Phase Buck Steady-State Simulation Report

| Field | Content |
|---|---|
| Report type | simulation |
| Status | preliminary |
| Report ID | vccint_steady_state_simulation / preliminary |
| Object and version | TPS546D24A_TRANS two-phase VCCINT Buck, PSpice profile `Steady_State_2Phase-Buck_steady` |
| Author / date | Codex / 2026-12-24 |
| Language note | This report and the Chinese report use the same dataset, raw logs, calculations, and figure records |
| Change record | v0.1, 2026-12-24, initial analysis based on this PSpice output |

## Summary

This run generated a PSpice transient data file and ended with `JOB CONCLUDED`, `ExitCode=0`, and `Simulation complete` in the log. The same run reported many unconverged nodes, controlled-source currents, and devices during the initial bias and pseudo-transient stages. The log also contains candidate internal model values far above the supply voltage, including `SW_FREQ=550.00KV` and `N16812092=180V`.

The run therefore confirms that the simulator completed a data-generation flow. It does not confirm steady-state voltage accuracy, ripple, current sharing, or stability for VCCINT. The report conclusion is **preliminary, steady-state performance not verified**.

The nominal parameters produce calculated values of `RLOAD=17mΩ`, `POUT=42.5W`, and an ideal Buck duty ratio of approximately `7.083%`. These are **calculated** results. They are not measured values or converged **simulated** results.

## Conclusions

| ID | Conclusion | Status | Evidence boundary |
|---|---|---|---|
| C-001 | PSpice completed the run and generated a `.dat` data file | partially verified | Supported by `ExitCode=0` in `Buck_steady.json`, the existing `.dat` file, and the end of the log. Full data credibility remains limited by convergence errors |
| C-002 | The nominal operating point is set to `VIN=12V`, `VOUT_COMMAND=0.85V`, and `ILOAD=50A` | verified | Supported by the generated netlist parameters and load expression |
| C-003 | The nominal load resistance is `17mΩ` and nominal output power is `42.5W` | verified | **calculated** using $R=V/I$ and $P=VI$ |
| C-004 | The initial transient solution reports `VOUT=0.7783V` | partially verified | This is the logged initial transient operating point and cannot be used as the steady-state output value |
| C-005 | Steady-state output accuracy, ripple, two-phase current sharing, and loop stability meet design requirements | not verified | Credible converged waveforms, acceptance limits, and a steady-state window statistic are missing |
| C-006 | The convergence problem is associated with controller macro-model state transitions, initialization, and input excitation settings | partially verified | Inferred from the concentration of unconverged nodes inside `TPS546D24A_TRANS` and `PULSE 12 12 10u 10u`. This requires staged experiments |

**Overall assessment**: this simulation is **preliminary / blocked for design sign-off**. It must not be used to declare the VCCINT power design passed.

## Objectives and acceptance criteria

| Metric | Target | Evidence label | Current assessment |
|---|---:|---|---|
| Input voltage | 12 V | target / assumed | Parameter is set, input transition intent remains TBD |
| Output voltage command | 0.85 V | target / assumed | Parameter is set |
| Load current | 50 A | target / assumed | Set through a resistive load expression |
| Steady-state output error | TBD | target | Specification revision was not provided, blocked |
| Output ripple | TBD | target | Bandwidth, window, and limit were not provided, blocked |
| Two-phase current-sharing error | TBD | target | Sharing tolerance was not provided, blocked |
| Startup time / overshoot | TBD | target | This profile is a steady-state profile and is not a standalone startup verification |
| Loop stability | TBD | target | Bode or load-step acceptance criteria were not provided |
| Convergence state | All key nodes and devices converge | target | failed, the log explicitly reports a convergence problem |

## Inputs, parameters, and environment

| Item | Content | Evidence label | Source |
|---|---|---|---|
| Simulator | PSpice 23.1.0, 30 January 2024 | simulated | `Buck_steady.out` |
| Environment | Windows, local OrCAD/PSpice project | assumed | Current workspace, exact OS build TBD |
| Device model | `TPS546D24A_TRANS`, library `tps546d24a_trans.lib` | simulated | `Buck_steady.cir` |
| Topology | Two phase, U1 phase 0, U2 phase 180 | simulated | `Steady_State_2Phase.net` |
| Input | `VIN=12V` | assumed + simulated | `.PARAM vin=12`, initial transient `PVIN=12V` |
| Output command | `VOUT=0.85V` | target + assumed | `.PARAM vout=0.85` |
| Load | `ILOAD=50A`, resistive load | assumed + calculated | `R_Rload VOUT 0 {VOUT/ILOAD}` |
| Inductor per phase | `270nH`, `1.5mΩ` DCR | assumed | `X_L1` and `X_L2` |
| Switching frequency | `550kHz` | assumed + simulated | Controller parameter `FREQUENCY=550k` |
| Transient setup | `0` to `300us`, print start `200us`, maximum step `15ns` | simulated | `.TRAN 0 300u 200u 15n` |
| Temperature | `27°C` | simulated | `INITIAL TRANSIENT SOLUTION` |
| Convergence settings | `ADVCONV`, `ITL1=500`, `ITL2=50`, `ITL4=100`, `ABSTOL=1n` | simulated | `Buck_steady.cir` |
| Auto-convergence settings | `ITL1/ITL2/ITL4=1000`, `RELTOL=0.05`, `ABSTOL=1mA`, `VNTOL=1mV` | simulated | `Buck_steady.out` |
| Runtime | `1885.06s` | simulated | `Buck_steady.out` |
| Raw data | `Buck_steady.dat`, binary waveform file | simulated | Simulation directory, independent waveform export is pending |

SHA-256 values for the main inputs are listed below.

| File | SHA-256 |
|---|---|
| [`Buck_steady.out`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady/Buck_steady.out) | `682A0832CF04C8C24368134325AF2EA9539477E2FA85FC7662D743D3FC7AF73A` |
| [`Buck_steady.cir`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady/Buck_steady.cir) | `9C3633BF174F83ABCB7F39957C06A350D3EC7C7E2E7910907636CB146104D955` |
| [`Steady_State_2Phase.net`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Steady_State_2Phase.net) | `940FF95054FD2B67A560812ED5BF8378093F60D5638E3C92314E32D83C649D86` |

## Method

1. Inspect the simulation profile, generated netlist, convergence options, output log, and waveform data file.
2. Extract input voltage, output command, load, inductors, phase settings, and switching frequency from the netlist.
3. Extract convergence failures, initial transient node values, exit status, and runtime from the output log.
4. Calculate nominal load resistance, output power, and ideal Buck duty ratio.
5. Record the logged operating point separately from convergence status. Abnormally high currents and power from unconverged stages are excluded from performance conclusions.

The calculation formulas are as follows.

$$
R_{load}=\frac{V_{OUT}}{I_{LOAD}}=\frac{0.85\ \mathrm{V}}{50\ \mathrm{A}}=17\ \mathrm{m\Omega}
$$

$$
P_{OUT}=V_{OUT}I_{LOAD}=0.85\ \mathrm{V}\times50\ \mathrm{A}=42.5\ \mathrm{W}
$$

$$
D_{ideal}=\frac{V_{OUT}}{V_{IN}}=\frac{0.85}{12}=0.0708333\approx7.083\%
$$

Under the ideal CCM assumption, the average current per phase is approximately `25A`. Using `270nH`, `550kHz`, and the ideal Buck voltage relationship gives an estimated inductor ripple of approximately `5.32A peak-to-peak` per phase. This estimate excludes controller modulation limits, dead time, MOSFET voltage drops, DCR, input drop, and capacitor ESR. Its evidence label is **calculated + assumed**.

## Results

| Metric | Value | Unit | Evidence label | Condition / sample range | Target | Deviation or assessment | Source |
|---|---:|---|---|---|---|---|---|
| Simulation exit code | 0 | code | simulated | This job | 0 | Indicates job completion only, not convergence | `Buck_steady.json` |
| Data file | present | — | simulated | `Buck_steady.dat` | present | Readability and waveform credibility TBD | Simulation directory |
| Initial `PVIN` | 12.0000 | V | simulated | Initial transient solution, 27°C | 12 | Consistent with parameter | `Buck_steady.out` |
| Initial `VOUT` | 0.7783 | V | simulated | Initial transient solution, 27°C | 0.85 | -71.7mV, not a steady-state error | `Buck_steady.out` |
| Initial `EN` | 2.990 | V | simulated | Initial transient solution | TBD | Specification not provided | `Buck_steady.out` |
| Initial input-source current | -315.8 | A | simulated_untrusted | Initial transient solution | TBD | Physically suspicious, excluded from efficiency or power conclusions | `Buck_steady.out` |
| Initial total power | 3790 | W | simulated_untrusted | Initial transient solution | TBD | Incompatible with `42.5W` nominal output power, excluded from conclusions | `Buck_steady.out` |
| Unconverged state | present | — | simulated | Initial bias / pseudo-transient | must be absent | failed | `Buck_steady.out` |
| Nominal load resistance | 17 | mΩ | calculated | 0.85V, 50A | Design-defined | calculated | `vccint_steady_state_simulation_data.csv` |
| Nominal output power | 42.5 | W | calculated | 0.85V, 50A | Design-defined | calculated | `vccint_steady_state_simulation_data.csv` |

The screenshot and log both show supply currents and devices failed to converge. The screenshot is **simulated** run evidence supplied by the user. Raw figure data is `TBD`.

### Figure F-001 Simulation output window and convergence errors

- Purpose: Record the run completion state and convergence errors
- Type: traceability
- Evidence: simulated
- Data source: PSpice output-window screenshot supplied by the user, chat attachment `粘贴的图像.png`
- Generation: Cadence PSpice Probe / Output Window, with PSpice 23.1.0 confirmed by the log
- Parameters: Current profile `Steady_State_2Phase-Buck_steady`
- Coordinates and units: N/A, the figure is a log window
- Samples and uncertainty: N/A
- Reproducibility: Requires the original screenshot attachment, raw figure data TBD
- Conclusion: The simulator reported convergence failures and also ended the job

![Figure F-001 PSpice output window](att_001_pspice_output_window.png)

## Root-cause review and netlist audit

### Confirmed netlist and simulation-file issues

| ID | Finding | Netlist evidence | Datasheet comparison | Impact assessment |
|---|---|---|---|---|
| R-001 | BCX_CLK and BCX_DAT are `NC NC` for both devices | The fourth and fifth pin arguments of `X_U1` and `X_U2` are both `NC NC` | The datasheet defines BCX_CLK/BCX_DAT as back-channel communication between stacked devices and requires the stacked devices to be connected | **High-confidence root cause**. Stack state, synchronization, and master/slave communication may not be established, which can cause no switching, invalid internal states, and bias non-convergence |
| R-002 | U2 `ADRSEL_P2` is floating | `X_U2 ADRSEL_P2 0 PVIN ...` has no ADRSEL_P2-to-AGND resistor or 0-ohm connection in the netlist | The design baseline requires U1 ADRSEL auto-detect and U2 ADRSEL tied to PGND. ADRSEL participates in SYNC and master/slave configuration | **High-confidence configuration error**. The slave synchronization role is not fixed as designed and may combine with R-001 to prevent stack startup |
| R-003 | The steady-state input source is not an explicit DC source | `V_V1 PVIN 0` is followed only by `PULSE {STEADY_STATE*VIN} {VIN} 10u 10u`, which becomes `PULSE 12 12 10u 10u` at `STEADY_STATE=1`, without explicit pulse width and period | A steady-state profile should use an explicit DC 12V source. A startup profile should define a complete input ramp separately | **Medium-to-high confidence contributor**. The input has no actual transition and the PSpice bias/pseudo-transient initialization intent is ambiguous. Change it to `DC {VIN}` |
| R-004 | AVIN is directly connected to PVIN without a series RC filter | `X_U1 ... PVIN ...` and `X_U2 ... PVIN ...` use PVIN directly, with no separate AVIN node and 1–10Ω series resistor | The datasheet allows a common AVIN/PVIN supply but recommends 1–10Ω and at least a 10µs RC filter to reduce switching noise | **Medium contributor**. A 12V DC operating point is within range, so this is not an input-voltage violation. It reduces noise margin in the model and hardware |
| R-005 | MSEL/VSEL wiring does not select model parameters when `PINSTRAP=0` | Both U1 and U2 explicitly set `PINSTRAP=0`, `VOUT_COMMAND`, `FREQUENCY`, and `PHASE` | The TI model states that `PINSTRAP=0` uses parameters, while `PINSTRAP=1` enables pin strapping | **Not the primary cause**. U1 MSEL2 floating and U2 MSEL1 grounded still need correction for real hardware, but they cannot explain all current PSpice anomalies in parameter mode |

### Confirmed correct or broadly reasonable items

- `AVIN=PVIN=12V` does not violate the device's 4–16V single-supply range. The missing RC filter is an implementation and noise-margin issue.
- The EN divider `30.1kΩ/7.5kΩ` gives approximately `2.99V` at 12V, above the datasheet EN/UVLO turn-on threshold of approximately `1.05V`.
- U1 GOSNS is pulled to ground through `49.9Ω`, and U2 GOSNS is pulled to BP1V5 through `10kΩ`, which has the correct master/slave identification direction.
- The two devices share VSHARE and each has `33pF` to ground, which is directionally reasonable.
- Thirty `50µF/45mΩ` output-capacitor cells in parallel produce approximately `1.5mF` and `1.5mΩ`, consistent with the initial COUT-A model.
- `ILOAD=50A` and `IOUT_OC_FAULT_LIMIT=52A` represent total load and per-phase protection settings. The 50A total load alone should not directly trip a 52A per-phase limit under ideal sharing.

### Root-cause conclusion

The most likely cause is that **stack communication and master/slave configuration are not implemented in the netlist**. `BCX_CLK/BCX_DAT=NC` is the primary issue, and floating `U2 ADRSEL_P2` is the second confirmed configuration error. `PULSE 12 12 10u 10u` makes steady-state initialization less reliable. Together they explain the logged `SYNC=0`, switching nodes near zero, large internal-state jumps, and kA-scale controlled-source candidate currents.

The current evidence does not support attributing the anomaly primarily to 12V input overvoltage, the 50A load, output-capacitor count, or the 550kHz frequency itself.

### Recommended repair sequence

1. Connect U1 and U2 BCX_CLK and BCX_DAT in the schematic and generated netlist. Do not leave them as `NC NC`.
2. Connect U2 ADRSEL_P2 to AGND according to the datasheet and design baseline, preferably with an explicit 0-ohm network rather than a floating node.
3. Replace the steady-state source with explicit `V_V1 PVIN 0 DC {VIN}`. Use a complete `PULSE` definition only in a separate startup profile.
4. Create a separate AVIN node with the datasheet-recommended 1–10Ω series resistor and at least 1µF bypass. For model-only isolation, first hold AVIN=PVIN and then compare the RC effect separately.
5. Regenerate the netlist. Run a 12V/0.85V low-load cold-start case before restoring the 50A load. Eliminate `transient bias point calculation`, `supply currents`, and `devices failed to converge` messages before analyzing waveforms.
6. Recheck `SYNC`, `VSHARE`, `I(L1:IN)`, `I(L2:IN)`, and `VOUT`. Confirm switching activity in both phases before calculating steady-state statistics.

## Risks, limitations, and unverified items

1. `Buck_steady.out` explicitly reports `Convergence problem in transient bias point calculation` and lists failed voltages, supply currents, and devices. The steady-state waveform cannot be used directly for sign-off.
2. The initial transient `VOUT=0.7783V` is only the logged initial transient solution. No mean value, peak-to-peak value, or trend was extracted from the `200us` to `300us` window.
3. The input source is written as `PULSE {STEADY_STATE*VIN} {VIN} 10u 10u`. With `STEADY_STATE=1`, this is `PULSE 12 12 10us 10us`. It creates no actual voltage transition and does not explicitly specify pulse width or period. Its intent requires confirmation.
4. The auto-convergence settings relax `RELTOL` to `0.05`, `ABSTOL` to `1mA`, and `VNTOL` to `1mV`. These settings may help generate data, but they reduce the strength of the result as precision steady-state evidence.
5. Values such as `SW_FREQ=550.00KV`, internal node `180V`, and controlled-source current `-275kA` appear in unconverged candidate solutions. They are diagnostic evidence of a solver or model anomaly and must not be treated as real circuit stress.
6. No revision of the VCCINT voltage tolerance, ripple, current sharing, startup overshoot, efficiency, thermal, or loop-stability targets was provided. These items remain `TBD` and block acceptance.
7. The current model does not include PCB routing parasitics, package parasitics, actual component tolerances, temperature sweeps, load steps, input disturbances, thermal coupling, EMI, or layout-dependent current loops.
8. Independent waveform export and scripted statistics from `Buck_steady.dat` were not completed. Raw figure data is `TBD`.

## Reproduction steps

Use a Windows OrCAD/PSpice 23.1.0 environment and follow these steps.

1. Open [`Buck_steady.sim`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady.sim).
2. Confirm that the profile uses [`Steady_State_2Phase.net`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Steady_State_2Phase.net), `tps546d24a_trans.lib`, and [`PSpice_Convergence_Options.inc`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/PSpice_Convergence_Options.inc).
3. Confirm transient settings of `TSTOP=300us`, `TSTART=200us`, and `TMAX=15ns`, with temperature at `27°C`.
4. Run the `Buck_steady` profile.
5. Save and inspect `Buck_steady.out`, `Buck_steady.dat`, `Buck_steady.json`, and `Buck_steady.mrk`.
6. In Probe, export `V(VOUT)`, `I(RLOAD)`, `I(L1:IN)`, `I(L2:IN)`, `V(SW)`, `V(SW_P2)`, and `V(PVIN)` from `200us` to `300us`.
7. Calculate steady-state mean, peak-to-peak, current-sharing error, and efficiency only after the key waveforms and model devices show no convergence errors.

The recommended repair-validation sequence is as follows.

1. Set the steady-state profile input to an explicit DC `12V`, or define a complete startup `PULSE` and maintain separate startup and steady-state profiles.
2. Confirm convergence with a simpler controller initialization and shorter load run, then restore the `50A` load and all output capacitors step by step.
3. Tighten the auto-convergence settings progressively and record the effect of each parameter change on convergence and waveforms.
4. Export the steady-state window data and verify `VOUT`, both phase inductor currents, input current, and switching nodes.
5. Continue with load-step, input-voltage-range, temperature-range, and component-tolerance verification.

## Attachments and figure index

| ID | Attachment or figure | Type | Status |
|---|---|---|---|
| F-001 | User-supplied PSpice Output Window screenshot | simulated evidence | Provided, raw waveform data TBD |
| A-001 | [`Buck_steady.out`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady/Buck_steady.out) | simulation log | Provided |
| A-002 | [`Buck_steady.cir`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady/Buck_steady.cir) | generated netlist | Provided |
| A-003 | [`Steady_State_2Phase.net`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Steady_State_2Phase.net) | source netlist | Provided |
| A-004 | [`Buck_steady.dat`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady/Buck_steady.dat) | binary waveform data | Generated, not independently exported |
| A-005 | [`vccint_steady_state_simulation_data.csv`](vccint_steady_state_simulation_data.csv) | extracted and calculated data | Generated |
| A-006 | [`att_001_pspice_output_window.png`](att_001_pspice_output_window.png) | copied user-supplied screenshot | Generated |

## Assumptions and TBD items

| ID | Assumption or gap | Basis | Impact | Verification method | Status |
|---|---|---|---|---|---|
| A-001 | `VIN=12V`, `VOUT=0.85V`, and `ILOAD=50A` are the design targets for this run | Netlist `.PARAM` | Used for nominal-point calculations | Check against the specification revision | open |
| A-002 | The two phases share the total 50A output current | Two controllers share `VOUT`, with one `RLOAD` | Used for the approximately 25A per-phase estimate | Export `I(L1:IN)` and `I(L2:IN)` | open |
| A-003 | The ideal Buck duty-ratio formula is suitable for an initial sanity check | Calculation assumption | Excludes non-ideal losses | Recheck with switching-node waveforms and device drops | open |
| A-004 | `PULSE 12 12 10u 10u` is the intended steady-state initialization scheme | Netlist text | The excitation intent may not match the profile name | Confirm schematic intent and define an explicit source | open |
| A-005 | Total effective output capacitance, ESR, temperature, and tolerance are represented by the model settings | Multiple `50uF/45mΩ` cells appear in the netlist | Affects ripple and loop poles | Count the components and compare with BOM, layout, and specification | open |
| A-006 | VCCINT voltage tolerance, ripple, and current-sharing limits | Not provided by the user | Blocks final pass/fail | Provide specification revision and acceptance values | open |

## Change record

| Version | Date | Author | Change summary |
|---|---|---|---|
| v0.1 | 2026-12-24 | Codex | Created bilingual preliminary simulation analysis report and extracted netlist, log, and convergence findings |
