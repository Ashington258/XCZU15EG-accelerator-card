# VCCINT 两相稳态 PSpice 仿真核对报告

| 字段 | 内容 |
|---|---|
| Report ID | vccint_pspice_simulation · v1.0 · preliminary |
| Type | simulation |
| DUT | XCZU15EG VCCINT · TPS546D24A × 2 · P0-000 · COUT-A · 291e5b4 + local run |
| Author / Date | Copilot / 2026-12-23 |
| Revision | v1.0 · 2026-12-23 · Copilot · Buck_steady |

## 摘要

中英文使用相同数据和图。**求解完成，电气验收失败。** 末 20 周期平均 0.76714 V，低于目标 82.86 mV。L2 平均电流为负，主机 PGOOD 持续低。可以绘制原理图草稿，暂缓设计冻结和投板。

## 结论

- C-001 · verified · simulated — Solver 1 用时 1590.66 s，JSON ExitCode=0，OUT 有 JOB CONCLUDED。实际网表通过参数检查。
- C-002 · partially verified · simulated + calculated — T-001 中频率和相位满足筛选条件，稳压、均流及主机电源良好信号未通过。窗口仍在放电，无法判定稳态纹波。
- C-003 · blocked — 无主控启动及补偿 #18 未验证。尚不能认定实板会复现该异常。

## 目标与验收标准

[target] 使用[计划 §9](../vccint-first-simulation/pspice-simulation-plan.md) 的首轮筛选值，见 T-001。AMD 整板预算 TBD。均流偏差按每相相对两相平均值的最大绝对百分差计算。

## 输入、参数与环境

[simulated] Windows · PSpice for TI 23.1.0 (30 Jan 2024) · TI SLUM708 Final 1.00 · 27 °C · 2026-12-23 15:05:43–15:32:14 local. TRAN 0 300u 200u 15n · ADVCONV · FILEMODELSEARCH · ABSTOL=1n · ITL1/2/4=500/50/40. N=1. No sweep. Instruments, calibration, humidity, seed: N/A.

[simulated] 12 V → 0.85 V / 17 mΩ (50 A nominal) · L1/L2 270 nH, 1.5 mΩ, IC=0 A · 30 × (50 µF, 45 mΩ, IC=0.85 V) · SS=1 · PINSTRAP=0 · PHASE=0°/180° · FAULT_IGNORE=0 · GMI/GMV=100 µS · RVI=55 kΩ · CZI/CPI=53.28/6.4 pF · RVV=25 kΩ · CZV/CPV=500/25 pF.

## 方法

按 DAT 列名与链式数据块提取双精度样本。全窗 W=200–300 µs，64,581 点。以 SW1 上升穿越 6 V 线性插值取末 20 个完整周期 S=263.12958–299.63038 µs，23,573 个内部样本加 2 个端点。均值按时间梯形积分，频率为周期数除以时长，相位按同周期 SW2 延时折算。正电流指向输出。

[calculated] W 内 VOUT 与 17 mΩ × Iload 最大残差 < 2e-15 V。以 Ic=IL1+IL2−Iload 积分除以 1.50 mF 得 −28.271 mV，扣除 1.5 mΩ ESR 压降后的电容电压变化为 −28.266 mV。两相电感伏秒折算残差 +1.92/−4.64 mV。解析为本次文件专用，尚无 Probe 独立导出比对。

## 结果

**T-001 · P0-000 · simulated + calculated**

| 指标 | 数值 | 单位 | 证据 | 窗口 | target | 判定 | 来源 |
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

[calculated] S 内两相合计比负载少 0.412 A，电容补足差额。电阻负载随电压降低而减流。R 为不同配置的原厂对照，只能说明同一环境曾实现均流。

![F-001](fig_001_steady_state_en.png)

## 根因核对与网表审查

### 已确认的网表/仿真文件问题

| ID | 发现 | 网表证据 | 数据手册对照 | 影响判断 |
|---|---|---|---|---|
| R-001 | 两颗器件的 BCX_CLK 和 BCX_DAT 都被写成 `NC NC` | `X_U1`、`X_U2` 的第 4、5 个引脚参数均为 `NC NC` | 数据手册将 BCX_CLK/BCX_DAT 定义为 stacked devices 之间的 back-channel communication，并要求堆叠器件连接 | **高置信度根因**。堆叠状态、同步和主从通信可能无法建立，足以导致不切换、内部状态异常和偏置不收敛 |
| R-002 | U2 的 ADRSEL_P2 悬空 | `X_U2 ADRSEL_P2 0 PVIN ...`，网表没有 ADRSEL_P2 到 AGND 的电阻或 0Ω 连接 | 当前设计基线要求 U1 ADRSEL auto-detect、U2 ADRSEL 接 PGND。ADRSEL 参与 SYNC/主从配置 | **高置信度配置错误**。从机同步角色未按设计固定，可能与 R-001 共同造成堆叠启动失败 |
| R-003 | 稳态输入源不是明确的 DC 源 | `V_V1 PVIN 0` 后面只有 `PULSE {STEADY_STATE*VIN} {VIN} 10u 10u`，在 `STEADY_STATE=1` 时为 `PULSE 12 12 10u 10u`，且未给出完整脉冲宽度/周期 | 稳态 profile 应使用明确的 DC 12V。启动 profile 应单独定义完整的输入上升沿 | **中高置信度诱因**。输入没有实际跃迁，PSpice 初始偏置与伪瞬态初始化意图不清晰，建议立即改为 `DC {VIN}` |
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

本次异常最可能是 **堆叠通信/主从配置没有在网表中实现**，其中 `BCX_CLK/BCX_DAT=NC` 是首要问题，`U2 ADRSEL_P2` 悬空是第二个明确问题。`PULSE 12 12 10u 10u` 则使稳态初始化更加不可靠。三者叠加能够解释日志中 `SYNC=0`、开关节点接近 0、内部状态大量成倍跳变以及受控源出现 `kA` 级候选电流。

当前证据不支持把异常归因于 12V 输入越界、50A 负载过大、输出电容数量或 550kHz 频率本身。

### 建议的修复顺序

1. 在原理图和网表中将 U1/U2 的 BCX_CLK、BCX_DAT 分别互连，不要保留 `NC NC`。
2. 将 U2 ADRSEL_P2 按数据手册和设计基线接到 AGND，优先使用明确的 0Ω 网络，而不是悬空节点。
3. 将稳态输入源改成明确的 `V_V1 PVIN 0 DC {VIN}`。启动仿真单独使用完整 `PULSE` 参数，不要共用 steady-state profile。
4. 为 AVIN 建立独立节点，按数据手册加入 1–10Ω 串联电阻和至少 1µF 旁路。若暂时只验证模型，可先固定 AVIN=PVIN，再单独做 RC 影响对比。
5. 重新生成 netlist，先运行 12V/0.85V/低负载冷启动，再恢复 50A。必须先消除 `transient bias point calculation`、`supply currents` 和 `devices failed to converge`，再分析波形。
6. 重新检查 `SYNC`、`VSHARE`、`I(L1:IN)`、`I(L2:IN)` 和 `VOUT`。确认两相均有开关动作后再进行稳态统计。

## 风险、限制与未验证项

- L1 峰值超过候选 Isat 下限 45 A，平均值超过单相 40 A 额定能力。禁止以当前结果批准磁件。无法由此确认饱和或保护动作。
- 优先保留原厂负载与功率级，只切换参数模式及相位，再分别改变保护、补偿、L/DCR 和负载。复查从机识别、SYNC、VSHARE 和启动初值。独立执行冷启动。根因 TBD。
- 仿真中 BCX 两脚共用 NC，DRTN 接地，MSEL2 保留原厂分压。板级必须分开 BCX_CLK/DAT，DRTN 只接本相旁路回端，主机 MSEL2 按设计悬空。60 A、阶跃、寄生、温升、EMI 和实测均未覆盖。

## 复现步骤

1. 使用[归档网表](att_002_capture.net)和原始波形 `raw/p0-000/Buck_steady.dat` 复核 P0-000。[当前自研工程](../../sim/vccint/TPS546D24A_TRANS.opj) 已修改引脚连接。
2. 在报告目录执行以下命令。默认用 CSV 复绘。仅在原始 DAT 哈希匹配时加 --extract。使用 Python 3.12.16、NumPy 2.5.5、Matplotlib 3.11.2 及本机样式脚本。

~~~powershell
powershell -File ..\..\sim\vccint\check_netlist.ps1 -Netlist .\att_002_capture.net
python .\vccint_pspice_simulation_plots.py
~~~

## 附件与图表索引

- D1 [CSV](vccint_pspice_simulation_data.csv) · D2 [TI CSV](att_003_ti_reference.csv) R=190–200 µs, 5,005 points · [OUT](att_001_solver.out) · [NET](att_002_capture.net) · [JSON](att_004_status.json) · [Python](vccint_pspice_simulation_plots.py) · [PDF](fig_001_steady_state_en.pdf).
- T-001 / F-001 · simulated + calculated · 2026-12-23 · D1 / D2 · Python · F-001 uses D1 only. A VOUT (mV), B IL1/IL2 (A), W. C SW1/SW2 (V), 294–300 µs, 4,141 points. X time (µs). Blue solid / orange dashed. Raw samples, no smoothing. No statistical uncertainty. Double column PDF 176.71 × 137.90 mm, PNG 176.87 × 137.84 mm, 300 dpi. Grayscale OK.
- SHA-256 · ~/.copilot/skills/engineering-report-generator/scripts/sci_style.py BA0A50DB5812A1CF693C206FF9794B9FEA882BAA591A10D9B201EA3298AA56B8 · LIB D25D2E36AD42C315D4CABD7CE95C750EA48754ECAC863447CABDB2F9A4FB0B52
- DAT (local only) A071E936449ED3265AB9A71A2286131F98B0CE02314C95B21F665AC3D5F7B2D2 · TI DAT F650ED242808A498D87EF16A6A988EEDB6F9D56B8B48ABE79ED7D33DB610A349

## 假设与 TBD

A-001 · assumed · open — §9 门槛用于初筛，系统预算确认后重判。A-002 · assumed · open — 理想等效电容忽略 ESL 和偏压变化，待料号和 PCB 确定后重跑。

## 变更记录

v1.0 · 2026-12-23 · Copilot · P0-000 / T-001 / F-001

## ???????

P0-000 ????????????? [vccint_single_variable_diagnostic_matrix.md](vccint_single_variable_diagnostic_matrix.md)?????????? Capture ???? PSpice SimSrvr ???,?????,?????????


## 数据手册约束下的两相收束判断

[自研工程](../../sim/vccint/TPS546D24A_TRANS.opj) 相对 P0-000 同时改动 U1 MSEL2（悬空）和 U2 MSEL1（接地），保留 PHASE=0/180。TI 对照也使用原分压，当前证据不能将均流异常归因于分压。

## 统一设计基线：550 kHz 两相堆叠

以下参数为当前唯一设计基线。`target` 表示设计目标，`assumed` 表示尚未由实测或通过仿真验收的前提。

| 项目 | U1 主机 | U2 从机 | 状态 |
|---|---|---|---|
| 开关频率 | MSEL1 Rbot 26.1 kΩ → AGND，Rtop open，550 kHz / pin-strap #18 | MSEL1 不参与配置，按 Table 7-5 接 PGND | target |
| MSEL2 | 悬空，3 ms、two-phase stack、40/52 A 筛选阈值 | 0 Ω → PGND，slave、180° interleave、40/52 A 筛选阈值 | target |
| VSEL | 17.8 kΩ → AGND，0.85 V 候选 | 0 Ω → PGND，从 BCX 接收主机配置 | target |
| ADRSEL | floating，PMBus 0x24 h 候选、SYNC auto-detect | 0 Ω → PGND | target |
| GOSNS / VOSNS | GOSNS 接输出调节点，VOSNS Kelvin 采样 | GOSNS 10 kΩ → BP1V5，VOSNS floating | target |
| BCX_CLK / BCX_DAT | 接 U2 | 接 U1 | target |
| SYNC / EN / VSHARE | 与 U2 互连 | 接 U1 | target |
| PMB_CLK / PMB_DATA / SMB_ALRT / PGOOD | 仅 U1 接系统接口 | 短 PGND，不接系统总线 | target |
| 电感 | 270 nH，DCR ≤1.0 mΩ 目标，1.5 mΩ 仿真上限，Isat ≥45 A | 同左 | assumed |
| 输出电容 | COUT-A 首选，1.50 mF 有效值、1.5 mΩ 等效 ESR；COUT-B 为 2.20 mF 备选 | 共用输出 | assumed |
| 补偿 | 上电默认 #18，代码 `22 14 48 2C 84`；PSpice 暂用显式等效参数 | 从 BCX 接收 | target / assumed |

PSpice 模型中 U1/U2 的 `PINSTRAP=0`、`PHASE=0/180` 和显式补偿仅用于模型诊断。它们不能替代板级 MSEL1/MSEL2、BCX 和 pin-strap 行为。当前自研工程同时改变 U1 MSEL2 和 U2 MSEL1，未通过前不得冻结补偿和磁件。
