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

## 风险、限制与未验证项

- L1 峰值超过候选 Isat 下限 45 A，平均值超过单相 40 A 额定能力。禁止以当前结果批准磁件。无法由此确认饱和或保护动作。
- 优先保留原厂负载与功率级，只切换参数模式及相位，再分别改变保护、补偿、L/DCR 和负载。复查从机识别、SYNC、VSHARE 和启动初值。独立执行冷启动。根因 TBD。
- 仿真中 BCX 两脚共用 NC，DRTN 接地，MSEL2 保留原厂分压。板级必须分开 BCX_CLK/DAT，DRTN 只接本相旁路回端，主机 MSEL2 按设计悬空。60 A、阶跃、寄生、温升、EMI 和实测均未覆盖。

## 复现步骤

1. 用 [Capture 工程](../vccint-first-simulation/pspice/TPS546D24A_TRANS.opj) 选 Steady_State_2Phase 为根和 Buck_steady 为活动配置，运行 PSpice → Run。重新运行前保存 DAT。
2. 在报告目录执行以下命令。默认用 CSV 复绘。仅在原始 DAT 哈希匹配时加 --extract。使用 Python 3.12.16、NumPy 2.5.5、Matplotlib 3.11.2 及本机样式脚本。

~~~powershell
powershell -File ..\vccint-first-simulation\pspice\check_netlist.ps1 -Netlist .\att_002_capture.net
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

数据手册 Table 7-5 和 §8.3.12 已经明确了当前最重要的修正。两相堆叠时，U1 的 MSEL2 必须悬空，U2 的 MSEL2 必须短接 PGND。当前失败网表仍然使用旧参考工程的 U1 MSEL2 分压 `21.5 kΩ / 4.64 kΩ`，所以它不能作为正确的两相生产配置。该接法会改变 STACK_CONFIG、软启动和过流阈值，能够合理解释从机没有承担输出电流。

550 kHz 保持不变。MSEL1 仍采用 U1 `26.1 kΩ` 到 AGND、top open 的 pin-strap #18。U2 的 MSEL1 不使用。第一修正版 P0-001 只修正 MSEL2 堆叠配置，保持 270 nH、COUT-A、当前参数化补偿和保护参数不变。若 P0-001 恢复均流，再单独验证补偿。若仍失败，下一步只恢复 TI 参考补偿，不能同时改变电感和电容。

P0-001 网表见 [diagnostics/P0-001_datasheet_stack.cir](diagnostics/P0-001_datasheet_stack.cir)。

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

PSpice 模型中 U1/U2 的 `PINSTRAP=0`、`PHASE=0/180` 和显式补偿仅用于模型诊断。它们不能替代板级 MSEL1/MSEL2、BCX 和 pin-strap 行为。P0-001 只验证 MSEL2 堆叠配置，未通过前不得冻结补偿和磁件。