# VCCINT 两相 Buck 稳态仿真分析报告

| 字段 | 内容 |
|---|---|
| 报告类型 | simulation |
| 状态 | preliminary |
| 报告 ID | vccint_steady_state_simulation / preliminary |
| 对象与版本 | TPS546D24A_TRANS 两相 VCCINT Buck，PSpice profile `Steady_State_2Phase-Buck_steady` |
| 作者 / 日期 | Codex / 2026-12-24 |
| 语言说明 | 本报告与英文报告使用同一组数据、原始日志、计算结果和图表记录 |
| 变更记录 | v0.1，2026-12-24，基于本次 PSpice 输出建立初版分析 |

## 摘要

本次运行生成了 PSpice 瞬态数据文件，并在日志末尾给出 `JOB CONCLUDED`、`ExitCode=0` 和 `Simulation complete`。同时，仿真在初始偏置和伪瞬态阶段报告了大量未收敛节点、受控源电流和器件。日志还显示若干内部模型变量出现远大于电源电压的候选值，例如 `SW_FREQ=550.00KV` 和 `N16812092=180V`。

因此，本次结果可以确认仿真器完成了数据生成流程，不能确认 VCCINT 输出已经满足稳态精度、纹波、负载分配或稳定性要求。报告结论为 **preliminary，稳态性能 not verified**。

额定参数对应的计算值为 `RLOAD=17mΩ`、`POUT=42.5W` 和理想 Buck 占空比约 `7.083%`。这些是 **calculated** 结果，不是对波形的测量或已收敛的 **simulated** 结果。

## 结论

| ID | 结论 | 状态 | 证据边界 |
|---|---|---|---|
| C-001 | PSpice 运行完成并生成了 `.dat` 数据文件 | partially verified | 由 `Buck_steady.json` 的 `ExitCode=0`、`.dat` 文件存在和日志尾部支持。数据是否全部可信仍受收敛错误限制 |
| C-002 | 标称工作点被设置为 `VIN=12V`、`VOUT_COMMAND=0.85V`、`ILOAD=50A` | verified | 由生成的 netlist 参数和负载表达式支持 |
| C-003 | 标称负载电阻为 `17mΩ`，标称输出功率为 `42.5W` | verified | **calculated**，公式为 $R=V/I$ 和 $P=VI$ |
| C-004 | 初始瞬态解显示 `VOUT=0.7783V` | partially verified | 这是日志中的初始瞬态工作点，不能作为稳态输出值 |
| C-005 | 输出稳态精度、纹波、两相均流和环路稳定性满足设计要求 | not verified | 缺少可信收敛波形、验收门槛和稳态窗口统计 |
| C-006 | 当前收敛问题与控制器宏模型的内部状态切换、初始化和输入激励设置有关 | partially verified | 由未收敛节点集中在 TPS546D24A_TRANS 内部以及 `PULSE 12 12 10u 10u` 推断，需通过分步实验确认 |

**总体判定**：本次仿真为 **preliminary / blocked for design sign-off**。不能据此宣布 VCCINT 电源设计通过。

## 目标与验收标准

| 指标 | 目标 | 证据标签 | 当前判定 |
|---|---:|---|---|
| 输入电压 | 12 V | target / assumed | 参数已设置，输入变化过程仍需澄清 |
| 输出电压命令 | 0.85 V | target / assumed | 参数已设置 |
| 负载电流 | 50 A | target / assumed | 通过电阻负载表达式设置 |
| 输出稳态误差 | TBD | target | 未提供规格版本，blocked |
| 输出纹波 | TBD | target | 未提供验收带宽、窗口和限值，blocked |
| 两相均流误差 | TBD | target | 未提供均流容差，blocked |
| 启动时间 / 过冲 | TBD | target | 本次 profile 是稳态 profile，未完成独立启动验证 |
| 环路稳定性 | TBD | target | 未提供 Bode 或负载阶跃验收标准 |
| 收敛状态 | 所有关键节点和器件收敛 | target | failed，日志明确报告 convergence problem |

## 输入、参数与环境

| 项目 | 内容 | 证据标签 | 来源 |
|---|---|---|---|
| 仿真器 | PSpice 23.1.0，30 January 2024 | simulated | `Buck_steady.out` |
| 操作环境 | Windows，本地 OrCAD/PSpice 工程 | assumed | 当前工作区环境，精确 OS build TBD |
| 器件模型 | `TPS546D24A_TRANS`，库文件 `tps546d24a_trans.lib` | simulated | `Buck_steady.cir` |
| 拓扑 | 两相，U1 相位 0，U2 相位 180 | simulated | `Steady_State_2Phase.net` |
| 输入 | `VIN=12V` | assumed + simulated | `.PARAM vin=12`，初始瞬态 `PVIN=12V` |
| 输出命令 | `VOUT=0.85V` | target + assumed | `.PARAM vout=0.85` |
| 负载 | `ILOAD=50A`，电阻负载 | assumed + calculated | `R_Rload VOUT 0 {VOUT/ILOAD}` |
| 每相电感 | `270nH`，`1.5mΩ` DCR | assumed | `X_L1` 和 `X_L2` |
| 开关频率 | `550kHz` | assumed + simulated | 控制器参数 `FREQUENCY=550k` |
| 瞬态设置 | `0` 到 `300us`，打印起点 `200us`，最大步长 `15ns` | simulated | `.TRAN 0 300u 200u 15n` |
| 温度 | `27°C` | simulated | `INITIAL TRANSIENT SOLUTION` |
| 收敛设置 | `ADVCONV`，`ITL1=500`，`ITL2=50`，`ITL4=100`，`ABSTOL=1n` | simulated | `Buck_steady.cir` |
| 自动收敛设置 | `ITL1/ITL2/ITL4=1000`，`RELTOL=0.05`，`ABSTOL=1mA`，`VNTOL=1mV` | simulated | `Buck_steady.out` |
| 运行时间 | `1885.06s` | simulated | `Buck_steady.out` |
| 原始数据 | `Buck_steady.dat`，二进制波形文件 | simulated | 仿真目录，尚未完成独立波形导出 |

主要输入文件的 SHA-256 如下。

| 文件 | SHA-256 |
|---|---|
| [`Buck_steady.out`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady/Buck_steady.out) | `682A0832CF04C8C24368134325AF2EA9539477E2FA85FC7662D743D3FC7AF73A` |
| [`Buck_steady.cir`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady/Buck_steady.cir) | `9C3633BF174F83ABCB7F39957C06A350D3EC7C7E2E7910907636CB146104D955` |
| [`Steady_State_2Phase.net`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Steady_State_2Phase.net) | `940FF95054FD2B67A560812ED5BF8378093F60D5638E3C92314E32D83C649D86` |

## 方法

1. 检查仿真 profile、自动生成的 netlist、收敛选项、输出日志和波形数据文件。
2. 从 netlist 提取输入电压、输出命令、负载、电感、相位和开关频率。
3. 从输出日志提取收敛失败信息、初始瞬态节点值、退出状态和运行时间。
4. 计算标称负载电阻、输出功率和理想 Buck 占空比。
5. 将日志中的工作点与收敛状态分离记录。未收敛阶段的异常大电流和功率不用于性能结论。

计算公式如下。

$$
R_{load}=\frac{V_{OUT}}{I_{LOAD}}=\frac{0.85\ \mathrm{V}}{50\ \mathrm{A}}=17\ \mathrm{m\Omega}
$$

$$
P_{OUT}=V_{OUT}I_{LOAD}=0.85\ \mathrm{V}\times50\ \mathrm{A}=42.5\ \mathrm{W}
$$

$$
D_{ideal}=\frac{V_{OUT}}{V_{IN}}=\frac{0.85}{12}=0.0708333\approx7.083\%
$$

在理想 CCM 假设下，每相平均电流约为 `25A`。按 `270nH`、`550kHz` 和理想 Buck 电压关系估算，每相电感纹波约为 `5.32A peak-to-peak`。该估算没有包含控制器调制限制、死区、MOSFET 导通压降、DCR、输入压降和电容 ESR，状态为 **calculated + assumed**。

## 结果

| 指标 | 数值 | 单位 | 证据标签 | 条件 / 样本范围 | 目标 | 偏差或判定 | 来源 |
|---|---:|---|---|---|---|---|---|
| 仿真退出码 | 0 | code | simulated | 本次 job | 0 | 仅表示 job 结束，不表示收敛 | `Buck_steady.json` |
| 数据文件 | 存在 | — | simulated | `Buck_steady.dat` | 存在 | 可读取性和波形可信度 TBD | 仿真目录 |
| 初始 `PVIN` | 12.0000 | V | simulated | 初始瞬态解，27°C | 12 | 参数一致 | `Buck_steady.out` |
| 初始 `VOUT` | 0.7783 | V | simulated | 初始瞬态解，27°C | 0.85 | -71.7mV，不能作为稳态偏差 | `Buck_steady.out` |
| 初始 `EN` | 2.990 | V | simulated | 初始瞬态解 | TBD | 规格未提供 | `Buck_steady.out` |
| 初始输入源电流 | -315.8 | A | simulated_untrusted | 初始瞬态解 | TBD | 非物理可疑，未用于效率或功率结论 | `Buck_steady.out` |
| 初始总功耗 | 3790 | W | simulated_untrusted | 初始瞬态解 | TBD | 与 `42.5W` 标称输出功率不相容，未用于结论 | `Buck_steady.out` |
| 未收敛状态 | 存在 | — | simulated | 初始偏置 / 伪瞬态 | 不应存在 | failed | `Buck_steady.out` |
| 标称负载电阻 | 17 | mΩ | calculated | 0.85V，50A | 由设计定义 | calculated | `vccint_steady_state_simulation_data.csv` |
| 标称输出功率 | 42.5 | W | calculated | 0.85V，50A | 由设计定义 | calculated | `vccint_steady_state_simulation_data.csv` |

截图与日志共同显示了 supply currents 和 devices failed to converge。截图属于本次用户提供的 **simulated** 运行证据，原始图表数据为 `TBD`。

### Figure F-001 仿真输出窗口与收敛错误

- Purpose: 记录本次仿真结束状态和收敛错误
- Type: traceability
- Evidence: simulated
- Data source: 用户提供的 PSpice 输出窗口截图，聊天附件 `粘贴的图像.png`
- Generation: Cadence PSpice Probe / Output Window，版本由日志确认是 PSpice 23.1.0
- Parameters: 当前 profile `Steady_State_2Phase-Buck_steady`
- Coordinates and units: N/A，截图是日志窗口
- Samples and uncertainty: N/A
- Reproducibility: 依赖原始截图附件，原始图表数据 TBD
- Conclusion: 仿真器报告了收敛失败，同时显示 job 结束

![Figure F-001 PSpice output window](att_001_pspice_output_window.png)

## 根因核对与网表审查

### 已确认的网表和仿真文件问题

| ID | 发现 | 网表证据 | 数据手册对照 | 影响判断 |
|---|---|---|---|---|
| R-001 | 两颗器件的 BCX_CLK 和 BCX_DAT 都被写成 `NC NC` | `X_U1`、`X_U2` 的第 4、5 个引脚参数均为 `NC NC` | 数据手册将 BCX_CLK/BCX_DAT 定义为 stacked devices 之间的 back-channel communication，并要求堆叠器件连接 | **高置信度根因**。堆叠状态、同步和主从通信可能无法建立，足以导致不切换、内部状态异常和偏置不收敛 |
| R-002 | U2 的 ADRSEL_P2 悬空 | `X_U2 ADRSEL_P2 0 PVIN ...`，网表没有 ADRSEL_P2 到 AGND 的电阻或 0Ω 连接 | 当前设计基线要求 U1 ADRSEL auto-detect、U2 ADRSEL 接 PGND。ADRSEL 参与 SYNC/主从配置 | **高置信度配置错误**。从机同步角色未按设计固定，可能与 R-001 共同造成堆叠启动失败 |
| R-003 | 稳态输入源不是明确的 DC 源 | `V_V1 PVIN 0` 后面只有 `PULSE {STEADY_STATE*VIN} {VIN} 10u 10u`，在 `STEADY_STATE=1` 时为 `PULSE 12 12 10u 10u`，且未给出完整脉冲宽度和周期 | 稳态 profile 应使用明确的 DC 12V。启动 profile 应单独定义完整的输入上升沿 | **中高置信度诱因**。输入没有实际跃迁，PSpice 初始偏置与伪瞬态初始化意图不清晰，建议立即改为 `DC {VIN}` |
| R-004 | AVIN 直接连接 PVIN，没有串联 RC 滤波电阻 | `X_U1 ... PVIN ...`、`X_U2 ... PVIN ...`，未看到 AVIN 独立节点和 1–10Ω 串联电阻 | 数据手册允许 AVIN/PVIN 同源，但建议使用 1–10Ω 和至少 10µs RC 滤波降低 PVIN 开关噪声 | **中等诱因**。12V 直流工作点在范围内，因此不是输入电压越界错误，但会降低模型和实际电路的抗噪声裕量 |
| R-005 | `PINSTRAP=0` 时，网表中的 MSEL/VSEL 硬件连接不参与模型参数选择 | U1/U2 都显式设置 `PINSTRAP=0`、`VOUT_COMMAND`、`FREQUENCY`、`PHASE` 等参数 | TI 模型说明明确写出 `PINSTRAP=0` 使用参数，`PINSTRAP=1` 才使用 pin strap | **不是本次异常的首要原因**。U1 MSEL2 悬空、U2 MSEL1 接地的差异仍需修正为真实硬件设计，但在当前 PSpice 参数模式下不能解释全部异常 |

### 已确认正确或基本合理的部分

- `AVIN=PVIN=12V` 没有违反器件 4–16V 单源工作范围。缺少 RC 滤波属于实现和噪声裕量问题。
- EN 分压 `30.1kΩ/7.5kΩ` 在 12V 下约为 `2.99V`，高于数据手册约 `1.05V` 的 EN/UVLO 启动门槛。
- U1 的 GOSNS 通过 `49.9Ω` 拉到地，U2 的 GOSNS 通过 `10kΩ` 拉到 BP1V5，符合主机/从机识别方向。
- 两颗器件共用 VSHARE 并各有 `33pF` 到地，连接方向合理。
- 30 个 `50µF/45mΩ` 输出电容单元并联，模型等效约为 `1.5mF` 和 `1.5mΩ`，与 COUT-A 初始模型一致。
- `ILOAD=50A`、`IOUT_OC_FAULT_LIMIT=52A` 是总负载与单相保护阈值的组合，理论上没有因为 50A 总负载直接触发 52A 单相限流的理由。

### 根因结论

本次异常最可能是 **堆叠通信和主从配置没有在网表中实现**，其中 `BCX_CLK/BCX_DAT=NC` 是首要问题，`U2 ADRSEL_P2` 悬空是第二个明确问题。`PULSE 12 12 10u 10u` 则使稳态初始化更加不可靠。三者叠加能够解释日志中 `SYNC=0`、开关节点接近 0、内部状态大量成倍跳变以及受控源出现 `kA` 级候选电流。

当前证据不支持把异常归因于 12V 输入越界、50A 负载过大、输出电容数量或 550kHz 频率本身。

### 建议的修复顺序

1. 在原理图和网表中将 U1/U2 的 BCX_CLK、BCX_DAT 分别互连，不要保留 `NC NC`。
2. 将 U2 ADRSEL_P2 按数据手册和设计基线接到 AGND，优先使用明确的 0Ω 网络，而不是悬空节点。
3. 将稳态输入源改成明确的 `V_V1 PVIN 0 DC {VIN}`。启动仿真单独使用完整 `PULSE` 参数，不要共用 steady-state profile。
4. 为 AVIN 建立独立节点，按数据手册加入 1–10Ω 串联电阻和至少 1µF 旁路。若暂时只验证模型，可先固定 AVIN=PVIN，再单独做 RC 影响对比。
5. 重新生成 netlist，先运行 12V/0.85V/低负载冷启动，再恢复 50A。必须先消除 `transient bias point calculation`、`supply currents` 和 `devices failed to converge`，再分析波形。
6. 重新检查 `SYNC`、`VSHARE`、`I(L1:IN)`、`I(L2:IN)` 和 `VOUT`。确认两相均有开关动作后再进行稳态统计。

## 风险、限制与未验证项

1. `Buck_steady.out` 明确报告 `Convergence problem in transient bias point calculation`，并列出多个 failed voltages、supply currents 和 devices。稳态波形不能直接用于 sign-off。
2. 初始瞬态解的 `VOUT=0.7783V` 只代表日志记录的 initial transient solution。没有从 `200us` 到 `300us` 窗口提取并统计 `VOUT` 平均值、峰峰值和趋势。
3. 输入源写成 `PULSE {STEADY_STATE*VIN} {VIN} 10u 10u`，在 `STEADY_STATE=1` 时等价于 `PULSE 12 12 10us 10us`。该激励没有形成实际电压跃迁，且未显式给出脉冲宽度和周期。其意图需要确认。
4. 自动收敛参数把 `RELTOL` 放宽到 `0.05`，`ABSTOL` 与 `VNTOL` 放宽到 `1mA` 和 `1mV`。这些设置可能帮助仿真器完成数据生成，但会降低结果作为精密稳态证据的强度。
5. `SW_FREQ=550.00KV`、内部节点 `180V`、受控源电流达到 `-275kA` 等值出现在收敛失败候选解中。它们应视为模型求解异常的诊断证据，不能视为电路真实应力。
6. 未提供 VCCINT 输出容差、纹波、均流、启动过冲、效率、热和环路稳定性目标版本。上述项目为 `TBD`，验收被阻塞。
7. 当前模型未覆盖 PCB 走线寄生、封装寄生、实际器件容差、温度扫描、负载阶跃、输入扰动、热耦合、EMI 和布局相关的电流回路。
8. 未完成 `Buck_steady.dat` 的独立波形导出和脚本化统计，图表原始数据为 `TBD`。

## 复现步骤

在 Windows 的 OrCAD/PSpice 23.1.0 环境中执行以下步骤。

1. 打开 [`Buck_steady.sim`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady.sim)。
2. 确认 profile 使用 [`Steady_State_2Phase.net`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Steady_State_2Phase.net)、`tps546d24a_trans.lib` 和 [`PSpice_Convergence_Options.inc`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/PSpice_Convergence_Options.inc)。
3. 确认 transient 设置为 `TSTOP=300us`、`TSTART=200us`、`TMAX=15ns`，温度为 `27°C`。
4. 运行 `Buck_steady` profile。
5. 保存并检查 `Buck_steady.out`、`Buck_steady.dat`、`Buck_steady.json` 和 `Buck_steady.mrk`。
6. 在 Probe 中导出 `V(VOUT)`、`I(RLOAD)`、`I(L1:IN)`、`I(L2:IN)`、`V(SW)`、`V(SW_P2)` 和 `V(PVIN)` 的 `200us` 至 `300us` 波形。
7. 只有在关键波形和模型器件均无收敛错误后，才计算稳态平均值、峰峰值、两相均流误差和效率。

建议的修复验证顺序如下。

1. 将 steady-state profile 的输入源改为明确的 DC `12V`，或提供完整的启动 `PULSE` 参数，并分别建立 startup 和 steady-state 两个 profile。
2. 先用较简单的控制器初始化和较短负载运行确认收敛，再逐步恢复 `50A` 负载和全部输出电容。
3. 逐步收紧自动收敛参数，记录每一次参数变化对收敛和波形的影响。
4. 导出稳态窗口数据，验证 `VOUT`、两相电感电流、输入电流和开关节点。
5. 使用负载阶跃、输入电压范围、温度范围和器件容差进行后续验证。

## 附件与图表索引

| ID | 附件或图表 | 类型 | 状态 |
|---|---|---|---|
| F-001 | 用户提供的 PSpice Output Window 截图 | simulated evidence | 已提供，原始波形数据 TBD |
| A-001 | [`Buck_steady.out`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady/Buck_steady.out) | simulation log | 已提供 |
| A-002 | [`Buck_steady.cir`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady/Buck_steady.cir) | generated netlist | 已提供 |
| A-003 | [`Steady_State_2Phase.net`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Steady_State_2Phase.net) | source netlist | 已提供 |
| A-004 | [`Buck_steady.dat`](../../TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady/Buck_steady.dat) | binary waveform data | 已生成，未独立导出 |
| A-005 | [`vccint_steady_state_simulation_data.csv`](vccint_steady_state_simulation_data.csv) | extracted and calculated data | 已生成 |
| A-006 | [`att_001_pspice_output_window.png`](att_001_pspice_output_window.png) | copied user-supplied screenshot | 已生成 |

## 假设与 TBD

| ID | 假设或缺口 | 依据 | 影响 | 验证方法 | 状态 |
|---|---|---|---|---|---|
| A-001 | `VIN=12V`、`VOUT=0.85V`、`ILOAD=50A` 是本次设计目标 | netlist `.PARAM` | 用于额定点计算 | 与规格版本核对 | open |
| A-002 | 两相输出总电流为 50A | 两个控制器共享 `VOUT`，负载为单个 `RLOAD` | 用于每相约 25A 的估算 | 导出 `I(L1:IN)` 和 `I(L2:IN)` | open |
| A-003 | 理想 Buck 占空比公式可用于初步 sanity check | 计算假设 | 不包含非理想损耗 | 用开关节点波形和器件压降复核 | open |
| A-004 | `PULSE 12 12 10u 10u` 是 steady-state 初始化方案 | netlist 原文 | 可能导致激励意图与 profile 名称不一致 | 确认原理图设计意图并改为明确源定义 | open |
| A-005 | 输出电容总有效值、ESR、温度和容差满足模型设定 | netlist 中存在多个 `50uF/45mΩ` 单元 | 影响纹波和环路极点 | 统计元件数量并与 BOM、布局和规格核对 | open |
| A-006 | VCCINT 电压容差、纹波和均流门槛 | 用户未提供 | 阻塞最终 pass/fail | 提供规格文档版本和验收值 | open |

## 变更记录

| 版本 | 日期 | 作者 | 变更摘要 |
|---|---|---|---|
| v0.1 | 2026-12-24 | Codex | 建立双语 preliminary 仿真分析报告，提取 netlist、日志和收敛问题 |
