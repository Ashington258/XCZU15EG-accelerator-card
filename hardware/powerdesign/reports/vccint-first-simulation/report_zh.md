# VCCINT 第一轮两相 Stack 仿真报告

> [P0-000 芯片级仿真已完成，稳压和均流未通过。以下为此前的基线报告。](../vccint-pspice-simulation/vccint_pspice_simulation_report_zh.md)

| 字段 | 内容 |
|---|---|
| 报告类型 | simulation |
| 状态 | preliminary，当前版本未完成本工况 PSpice 求解 |
| 对象与版本 | XCZU15EG `-1` VCCINT，2 × TPS546D24A stack |
| 设计工况 | 12 V → 0.85 V，550 kHz（MSEL1 引脚配置），0.27 µH/相，30 A 典型、50 A 高负载、60 A 峰值设计点 |
| 作者 / 日期 | Engineering / 2026-12-20 |
| 变更记录 | v0.1 / 2026-12-20 / 建立第一轮计算基线、仿真输入和未验证项；v0.2 / 2026-12-21 / 基线由 375 kHz 改为 550 kHz（引脚可配置），更新 calculated 结果与图表 |

> 语言说明：本中文报告与 [report_en.md](report_en.md) 使用相同数据集、计算结果、图表和结论状态。图表只生成一次，两个版本共用相同的 English-labeled figures。

## 摘要

本报告建立 VCCINT 第一轮两相 stack 的仿真输入和 calculated 基线。设计目标为 12 V 输入、0.85 V 输出、550 kHz 开关频率（MSEL1 引脚配置，免 PMBus 主控也能启动）、每相 0.27 µH 电感和 50–60 A 总输出电流。按理想均流计算，在 60 A 总输出时每相电流为 30 A，每相电感纹波约 5.32 A p-p，电感峰值约 32.66 A，RMS 电流约 30.04 A。

本机已找到 TI TPS546D24A 两相 PSpice 工程和模型文件。当前 Conda `spice` 环境提供 NGSpice，因此已运行一个固定平均占空比的两相等效功率级模型。该模型不是 TPS546D24A 芯片级模型，结果标记为 **simulated, averaged equivalent model**。TI PSpice `.DSN` 是二进制原理图文件，NGSpice 不能直接执行。启动、芯片控制环、保护和热结果仍为 TBD，当前结论状态为 `partially verified`、`blocked` 或 `not verified`。

## 结论

| ID | 结论 | 状态 |
|---|---|---|
| C-001 | 550 kHz、0.27 µH 在 60 A 总输出下的计算纹波比例约为 17.7%（50 A 时为 21.3%），位于第一轮候选范围内；较原 375 kHz 基线（26.0%）明显降低。 | partially verified，calculated only |
| C-002 | 每相电感峰值电流的计算值约为 32.66 A（50 A 时 27.66 A）。实际选型还必须检查直流偏置后的饱和电流和温升。 | partially verified，calculated only |
| C-003 | 平均等效模型在 2.0 ms 施加 50 A → 60 A 负载阶跃后，VOUT 在 2.0–2.2 ms 窗口内约为 0.515–0.871 V，说明该固定占空比模型存在明显动态偏差。 | partially verified，simulated averaged equivalent model |
| C-004 | 平均模型显示两相电流在阶跃前约 25 A/相、阶跃后约 30 A/相，理想模型中均流一致。 | partially verified，simulated averaged equivalent model |
| C-005 | 本报告不能证明 TPS546D24A 芯片级启动、控制环、保护或热性能满足目标。 | blocked，IC-level PSpice not executed |
| C-006 | 需要在可执行的 PSpice 环境中完成本报告定义的工况后，才能冻结 COMPENSATION_CONFIG、输出电容和保护参数。 | verified as process requirement |

## 目标与验收标准

| ID | 指标 | 目标 | 证据标签 | 当前状态 |
|---|---|---:|---|---|
| T-001 | 输入电压 | 10.8 / 12.0 / 13.2 V 仿真角，服务器常规验收边界暂按 11.4–12.6 V | target / assumed | preliminary |
| T-002 | 输出电压 | 0.85 V nominal | target | open |
| T-003 | 开关频率 | 550 kHz（MSEL1 引脚配置） | target | preliminary |
| T-004 | 每相电感 | 0.27 µH nominal | target / assumed | open |
| T-005 | 输出电流设计点 | 30 A 典型、50 A 高负载、60 A 峰值 | target / assumed | preliminary |
| T-006 | 负载阶跃 | 50→60 A / 1 µs nominal，40→60 A / 1 µs stress，30→60 A / 100 ns fast stress | target / assumed | preliminary |
| T-007 | 输出纹波 | 限值 TBD | target | blocked |
| T-008 | 过冲/下冲 | 限值 TBD | target | blocked |
| T-009 | 均流误差 | 限值 TBD | target | blocked |
| T-010 | 温升 | 限值和环境条件 TBD | target | blocked |

## 输入、参数与环境

| 项目 | 数值 | 证据标签 | 来源/状态 |
|---|---:|---|---|
| 负载器件 | XCZU15EG `-1` | target | 工程电源规划 |
| 输入电压 | 10.8 / 12.0 / 13.2 V 仿真角 | target / assumed | 第一轮设计输入冻结表，平台规格待确认 |
| 输出电压 | 0.85 V | target | 用户确认 |
| 拓扑 | 2 × TPS546D24A stack | target | 用户确认与 TI 资料 |
| 开关频率 | 550 kHz | target | 用户确认（2026-12-21），MSEL1 引脚配置 |
| 每相电感 | 0.27 µH nominal | assumed | 第一轮仿真点 |
| 总输出电流 | 30 A 典型、50 A 高负载、60 A 峰值 | target / assumed | 设计点 |
| 每相电流 | 25 A、30 A，理想均流 | calculated | $I_{phase}=I_{OUT}/2$ |
| 远端采样 | 负载端差分采样 | target | 设计约束 |
| PMBus | 开启，地址和默认值 TBD | target | 设计约束 |
| 仿真模型 | `TPS546D24ARVF_TRANS.OLB`、`TPS546D24A_TRANS.LIB` | assumed | 本地 TI 资料 |
| PSpice 工程 | `TPS546D24A_TRANS.DSN` / `.OPJ` | assumed | 本地 TI 资料 |
| 求解器 | NGSpice 41 | simulated | Conda 环境 `spice`，平均等效模型 |
| 原厂工程对照（2026-12-23） | PSpice for TI 23.1.0 | simulated | TI 两相 12 V → 0.8 V / 40 A 稳态瞬态分析完成，804.17 s，`JOB CONCLUDED`。仅验证求解流程，未验收 0.85 V 设计。复现条件及警告见[计划第 6 节](pspice-simulation-plan.md)。 |
| 操作系统 | Windows | measured | 当前工作环境 |
| 仿真温度 | TBD | assumed | 尚未设置 |
| 输入文件校验和 | TBD | TBD | 尚未计算 |

## 方法

### 计算基线

每相电流按理想均流计算：

$$I_{phase}=\frac{I_{OUT}}{2}$$

电感纹波按 buck 近似式计算：

$$\Delta I_L=\frac{(V_{IN}-V_{OUT})V_{OUT}}{V_{IN}f_{SW}L}$$

电感峰值和 RMS 电流计算为：

$$I_{L,peak}=I_{phase}+\frac{\Delta I_L}{2}$$

$$I_{L,RMS}=\sqrt{I_{phase}^2+\frac{\Delta I_L^2}{12}}$$

计算脚本和输入数据位于 `scripts/plot_baseline.py` 与 `data/vccint_calculated_baseline.csv`。计算值保留到报告显示精度，未将计算值包装成器件保证值。

### 计划中的 PSpice 工况

| 工况 ID | 内容 | 状态 |
|---|---|---|
| SIM-001 | 12 V、550 kHz、0.27 µH/相、启动、轻载 | blocked |
| SIM-002 | 12 V、550 kHz、0.27 µH/相、50 A 稳态 | blocked |
| SIM-003 | 12 V、550 kHz、0.27 µH/相、60 A 稳态 | blocked |
| SIM-004 | 10.8/12/13.2 V，COUT-A/B，LT-000~LT-004 | simulated, averaged equivalent model |
| SIM-005 | 预偏置启动 | blocked |
| SIM-006 | 两相均流和相位交错 | blocked |
| SIM-007 | EN、OCP、OVP、UVP 和故障恢复 | blocked |
| SIM-008 | 器件、电感和 PCB 热损耗 | blocked |

## 结果

### 12 V 两相交错开关校核（NGSpice 41，simulated）

| 有效输出容量 | 标称负载 | 输出纹波峰峰值 | 两相平均电流 | 每相纹波峰峰值 |
|---|---:|---:|---:|---:|
| 1.50 mF | 50 A | 7.013 mV | 25.006 / 24.994 A | 5.533 A |
| 2.20 mF | 50 A | 7.012 mV | 25.006 / 24.994 A | 5.532 A |
| 1.50 mF | 60 A | 6.949 mV | 30.006 / 29.994 A | 5.575 A |
| 2.20 mF | 60 A | 6.948 mV | 30.006 / 29.994 A | 5.575 A |

[开关校核网表](data/vccint_interleaved_check.cir) 使用理想 550 kHz、180° 交错 PWM，边沿 1 ns，每相 270 nH、DCR 1.5 mΩ，整组 ESR 1.5 mΩ，电阻负载。占空比预先补偿绕组压降，因此均值 0.85 V 由输入设定，每相纹波也高于零 DCR 计算值 5.32 A。两组电容在相同 ESR 下的稳态纹波接近，需结合负载阶跃选型。交错时序和两相对称性均为模型输入，不能据此验收控制器或均流。

在 `data` 目录执行 `ngspice -b vccint_interleaved_check.cir`，按末 20 个完整周期统计[测量结果](data/vccint_interleaved_check.txt)。最大步长从 2 ns 收紧到 0.5 ns 后，输出纹波变化不超过 0.071 mV。独立的 [PSpice P0-000 工况](pspice/P0-000.cir) 尚未确认求解输出。

### Calculated 结果

| 指标 | 数值 | 单位 | 证据标签 | 条件/范围 | 目标 | 判定 | 来源 |
|---|---:|---|---|---|---|---|---|
| 每相电流 | 25.00 / 30.00 | A | calculated | 50 / 60 A total | TBD | informational | `data/vccint_calculated_baseline.csv` |
| 每相电感纹波 | 5.32 | A p-p | calculated | 550 kHz，0.27 µH，50/60 A | TBD | informational | 计算脚本 |
| 纹波占每相电流 | 21.27 / 17.73 | % | calculated | 50 / 60 A total | 初始约 20–30% | 均在范围内 | 计算脚本 |
| 电感峰值 | 27.66 / 32.66 | A | calculated | 50 / 60 A total | 低于器件/电感限制 | 未判定 | 计算脚本 |
| 电感 RMS | 25.05 / 30.04 | A | calculated | 50 / 60 A total | 低于热额定值 | 未判定 | 计算脚本 |

### Simulated 结果

| 指标 | 数值 | 单位 | 证据标签 | 条件/模型边界 | 状态 |
|---|---:|---|---|---|---|
| 负载阶跃前 VOUT | 0.824 | V | simulated, averaged equivalent model | 1.999 ms，50 A，固定平均源 | partially verified |
| 负载阶跃后 VOUT | 0.811 | V | simulated, averaged equivalent model | 2.001 ms，60 A，固定平均源 | partially verified |
| 阶跃窗口 VOUT 最小值 | 0.515 | V | simulated, averaged equivalent model | 2.0–2.2 ms，50 A → 60 A | not acceptable against 0.85 V target，model-level only |
| 阶跃窗口 VOUT 最大值 | 0.871 | V | simulated, averaged equivalent model | 2.0–2.2 ms，50 A → 60 A | not acceptable against 0.85 V target，model-level only |
| 相 A 平均电流 | 24.96 / 30.00 | A | simulated, averaged equivalent model | 阶跃前 / 阶跃后 | partially verified |
| 相 B 平均电流 | 24.96 / 30.00 | A | simulated, averaged equivalent model | 阶跃前 / 阶跃后 | partially verified |
| 启动时间和单调性 | TBD | — | simulated | 未运行 TPS546D24A 芯片模型 | blocked |
| OCP、OVP、UVP 和故障恢复 | TBD | — | simulated | 未运行 TPS546D24A 芯片模型 | blocked |
| 热损耗和温升 | TBD | — | simulated | 未建立损耗和热网络 | blocked |

### NGSpice 参数矩阵结果

本轮已完成 30 个平均等效模型工况，覆盖 3 个输入电压、2 个输出电容配置和 5 个负载阶跃。模型使用固定 nominal duty ratio、两相平均功率级、每相 1 mΩ 串联电阻，不包含 TPS546D24A 芯片控制环。

| 工况 | 结果 |
|---|---|
| 输入电压角 | 10.8 V、12.0 V、13.2 V |
| 输出电容 | COUT-A 2.2 mF nominal / 1.5 mF effective，COUT-B 3.3 mF nominal / 2.2 mF effective |
| 负载阶跃 | LT-000、LT-001、LT-002、LT-003、LT-004 |
| 仿真数量 | 30 cases |
| 原始结果 | [vccint_ngspice_sweep.csv](data/vccint_ngspice_sweep.csv) |
| 汇总结果 | [vccint_ngspice_sweep_summary.md](data/vccint_ngspice_sweep_summary.md) |

12 V、COUT-B、LT-001 的平均模型结果为 VOUT 最小 0.766 V、最大 0.857 V。10.8 V 和 13.2 V 工况分别显示明显欠压和过压，这是固定 nominal duty ratio 的开环平均模型对输入变化的响应，不能代表闭环 TPS546D24A 的最终线电压调整率。

### 两相参数不匹配结果

已完成 9 个电感和 DCR 不匹配平均模型工况，包含 ±10% 组合。仅有电感值差异时，稳态平均电流仍接近 30 A/相。加入 ±10% DCR 不匹配后，最坏模型结果为 27 A / 33 A，均流误差约 20%。这项结果用于说明 PCB、器件和均流环必须继续校核，不能作为 TPS546D24A current-sharing 精度结论。

原始结果见 [vccint_ngspice_mismatch.csv](data/vccint_ngspice_mismatch.csv)。

### 图表索引

#### Figure F-001 Calculated VCCINT inductor ripple baseline

- Purpose: 比较不同频率和总输出电流下的每相电感纹波。
- Type: comparison
- Evidence: calculated
- Data source: [vccint_calculated_baseline.csv](data/vccint_calculated_baseline.csv)
- Generation: Python、Matplotlib、[sci_style.py](../../../../../../Users/Ashin/.copilot/skills/engineering-report-generator/scripts/sci_style.py)，命令 `python scripts/plot_baseline.py`
- Parameters: 325/375/450/550 kHz，0.27 µH，50/60 A，理想均流
- Coordinates and units: x = total output current (A)，y = per-phase inductor ripple current (A p-p)
- Samples and uncertainty: n = 8 calculated operating points，uncertainty N/A
- Reproducibility: available，source CSV and script included
- Export: PDF and PNG，PNG 300 dpi，actual 149.2 × 85.9 mm
- Conclusion: 550 kHz、0.27 µH 在 60 A 下的 calculated ripple 约 5.32 A p-p，不能替代 PSpice 结果。

![F-001](figures/F-001_inductor_ripple_baseline.png)

#### Figure F-004 Input-corner load-step envelope

- Purpose: 比较 50 A → 60 A 阶跃在输入电压角和 COUT 配置下的 VOUT 极值。
- Type: comparison
- Evidence: simulated, averaged equivalent model
- Data source: [vccint_ngspice_sweep.csv](data/vccint_ngspice_sweep.csv)
- Generation: Python、Matplotlib、sci_style.py，命令 `python scripts/plot_sweep_summary.py`
- Parameters: LT-001，10.8/12.0/13.2 V，COUT-A/B
- Coordinates and units: x = input voltage (V)，y = VOUT (V)
- Samples and uncertainty: n = 6 plotted configurations，model uncertainty not quantified
- Reproducibility: available，CSV and script included
- Export: PDF and PNG，PNG 300 dpi，actual 150.8 × 89.5 mm
- Conclusion: fixed-duty averaged model shows line-voltage sensitivity. Closed-loop IC behavior remains unverified.

![F-004](figures/F-004_input_corner_load_step.png)

#### Figure F-003 Averaged equivalent load-step simulation

- Purpose: 观察固定平均占空比两相等效功率级在 50 A → 60 A 负载阶跃下的 VOUT 和相电流。
- Type: time series
- Evidence: simulated, averaged equivalent model
- Data source: [vccint_two_phase_averaged.csv](data/vccint_two_phase_averaged.csv)
- Generation: NGSpice 41，Python、Matplotlib、sci_style.py，命令 `ngspice -b data/vccint_two_phase_averaged.cir` 和 `python scripts/plot_simulated_waveform.py`
- Parameters: 0.27 µH/相，2.2 mF 输出电容，1 mΩ 等效相串联电阻，1 µs 最大步长，2.0 ms 施加 50 A → 60 A 阶跃
- Coordinates and units: x = time (ms)，upper y = VOUT (V)，lower y = phase current (A)
- Samples and uncertainty: n = 4028 time points，solver uncertainty not quantified
- Reproducibility: available，netlist、raw CSV 和 plotting script included
- Export: PDF and PNG，PNG 300 dpi，actual 173.0 × 134.0 mm
- Conclusion: the fixed-average model has a large VOUT excursion of approximately 0.515–0.871 V in the 2.0–2.2 ms window. This is a model-level observation and is not an IC-level TPS546D24A conclusion.

![F-003](figures/F-003_averaged_load_step.png)

#### Figure F-002 Calculated ripple ratio at 60 A total output

- Purpose: 比较 60 A 总输出时不同频率的每相纹波比例。
- Type: comparison
- Evidence: calculated
- Data source: [vccint_calculated_baseline.csv](data/vccint_calculated_baseline.csv)
- Generation: Python、Matplotlib、sci_style.py，命令 `python scripts/plot_baseline.py`
- Parameters: 0.27 µH，60 A total output，理想均流
- Coordinates and units: x = switching frequency (kHz)，y = inductor ripple / phase current (%)
- Samples and uncertainty: n = 4 calculated operating points，uncertainty N/A
- Reproducibility: available，source CSV and script included
- Export: PDF and PNG，PNG 300 dpi，actual 148.5 × 85.7 mm
- Conclusion: 550 kHz、0.27 µH 在 60 A 下的 calculated ripple ratio 为 17.73%（原 375 kHz 为 26.0%）。

![F-002](figures/F-002_ripple_ratio_60A.png)

## 风险、限制与未验证项

1. **芯片级 PSpice 仿真未执行**。NGSpice 已运行平均等效功率级模型，但 TI TPS546D24A 的 `.DSN` 不能直接由 NGSpice 执行，因此芯片级控制环、启动和保护结果仍为 TBD。
2. **旧 `.prb` 不适用**。工程中已有 2019 年的旧结果文件，不能证明当前 0.85 V、550 kHz、0.27 µH 工况。
3. **输入容差已建立第一轮边界**。采用 10.8 V / 12.0 V / 13.2 V 作为仿真角，11.4–12.6 V 作为暂定常规服务器验收边界。目标服务器规范仍需最终确认。
4. **负载阶跃已建立第一轮工程矩阵，但仍需平台工作负载确认**。采用 50→60 A / 1 µs 作为 nominal，40→60 A / 1 µs 和 30→60 A / 100 ns 作为 stress。允许瞬时偏差暂按 ±20 mV，恢复到 ±1% VOUT 暂按 ≤100 µs。
5. **补偿和 PMBus 未锁定**。`COMPENSATION_CONFIG`、地址、OCP、软启动和 NVM 策略需要根据实际 Cout、L 和启动窗口确认。
6. **电感料号未锁定**。0.27 µH 仅为 nominal design point，饱和曲线、DCR 和热额定值 TBD。
7. **远端采样寄生未建模**。PCB 铜箔、过孔、ESL、采样走线和分支滤波尚未进入模型。
8. **热结果未验证**。器件、电感、输入电容、输出电容和 PCB 温升均为 TBD。
9. **550 kHz 为引脚配置基线**。数据手册 Table 7-8 支持 550 kHz；MSEL1 Rbot 26.1 kΩ 到 AGND、top open 即可上电为 550 kHz / COMPENSATION_CONFIG #18，无 PMBus 主控也能启动（375 kHz 不在引脚配置表内，已取消作为基线）。550 kHz 自定义补偿为 COUT-A `22 14 48 2C 84`、COUT-B `22 18 46 2C 84`，可由 PMBus 选择性写入；计算器 10 A 阶跃估算偏差 COUT-A 24.6 mV、COUT-B 20.2 mV，仍需 PSpice/样机复核。外部电路参数、引脚连接、封装和 PSpice 参数映射见 [VCCINT 外部电路与原理图设计包](../../vccint-schematic-design-package.md)。

## 复现步骤

1. 在可运行 TI PSpice 的环境中打开 `resource/TPS546D24A/simulation/slum708/TPS546D24A_PSPICE_2PHASE_TRANS/TPS546D24A_TRANS.OPJ`。
2. 确认模型库 `TPS546D24A_TRANS.LIB` 和器件库 `TPS546D24ARVF_TRANS.OLB` 已正确关联。
3. 将两相参数设为 550 kHz、每相 0.27 µH、总输出目标 0.85 V（PSpice 模型 `PINSTRAP=0`，`FREQUENCY=550K`，补偿参数见第 9 节映射表）。
4. 设置输入 12 V，并明确仿真温度、输入容差和负载阶跃参数。
5. 运行 SIM-001 至 SIM-008，保存原始波形、收敛日志和工程版本。
6. 将仿真导出的 CSV 或波形文件放入 `data/`，更新本报告中的 Simulated 结果表。
7. 运行 `python scripts/run_ngspice_sweep.py`，复现 30 个平均模型矩阵工况。
8. 运行 `python scripts/run_mismatch_sweep.py`，复现 9 个两相参数不匹配工况。
9. 运行 `python scripts/plot_baseline.py` 和 `python scripts/plot_sweep_summary.py` 重新生成图表。
10. 为实测/芯片级仿真波形增加独立脚本和图表记录。
8. 复核中英文报告的数字、图 ID、状态和结论一致性。

## 附件与图表索引

- [VCCINT 第一轮设计输入冻结表](../../vccint-design-inputs.md)
- [VCCINT 外部电路与原理图设计包](../../vccint-schematic-design-package.md)
- [VCCINT 两相 Capture 工程（0.85 V，50 A，待运行）](pspice/TPS546D24A_TRANS.opj)
- [VCCINT PSpice 仿真计划与操作步骤](pspice-simulation-plan.md)
- [PSpice 工况矩阵](data/pspice_case_matrix.csv)
- [VCCINT BOM](../../../bom/vccint-bom.csv)
- [VCCINT 引脚连接表](../../../schematic/vccint/vccint-pin-connections.csv)
- [计算基线 CSV](data/vccint_calculated_baseline.csv)
- [平均等效模型网表](data/vccint_two_phase_averaged.cir)
- [平均等效模型波形 CSV](data/vccint_two_phase_averaged.csv)
- [NGSpice smoke test](data/ngspice_smoke.cir)
- [NGSpice 参数扫描脚本](scripts/run_ngspice_sweep.py)
- [NGSpice 参数扫描结果](data/vccint_ngspice_sweep.csv)
- [NGSpice 参数扫描汇总](data/vccint_ngspice_sweep_summary.md)
- [两相不匹配扫描脚本](scripts/run_mismatch_sweep.py)
- [两相不匹配结果](data/vccint_ngspice_mismatch.csv)
- [输入角负载阶跃图脚本](scripts/plot_sweep_summary.py)
- [绘图脚本](scripts/plot_baseline.py)
- [F-001 PDF](figures/F-001_inductor_ripple_baseline.pdf)
- [F-001 PNG](figures/F-001_inductor_ripple_baseline.png)
- [F-002 PDF](figures/F-002_ripple_ratio_60A.pdf)
- [F-002 PNG](figures/F-002_ripple_ratio_60A.png)
- [TPS546D24A 仿真工程](../../resource/TPS546D24A/simulation/slum708/TPS546D24A_PSPICE_2PHASE_TRANS/TPS546D24A_TRANS.OPJ)

## 假设与 TBD

| ID | 假设/TBD | 依据 | 影响 | 验证方法 | 状态 |
|---|---|---|---|---|---|
| A-001 | 两相理想均流 | 设计初算 | 真实均流误差未覆盖 | PSpice 和样机测量 | open |
| A-002 | 12 V 为 nominal 输入 | 用户确认 | 最坏输入未覆盖 | 锁定板级输入范围 | open |
| A-003 | 0.27 µH 为两相 nominal 电感 | 用户确认 | 饱和和 DCR 未覆盖 | 锁定料号并导入寄生 | open |
| A-004 | 550 kHz 为固定开关频率（MSEL1 引脚配置，Rbot 26.1 kΩ、top open） | 用户确认（2026-12-21） | 频率配置和损耗未验证 | 样机测量频率并复核热/效率 | open |
| A-005 | 远端采样位于 XCZU15EG 负载端 | 设计约束 | PCB 寄生未覆盖 | 原理图和 PCB 审查 | open |
| A-006 | PMBus 开启 | 用户确认 | 地址、上拉和启动写入时序 TBD | 总线测试和故障注入 | open |

## 变更记录

| 版本 | 日期 | 作者 | 变更 |
|---|---|---|---|
| v0.1 | 2026-12-20 | Engineering | 建立 calculated baseline、仿真工况和 preliminary 报告 |
| v0.2 | 2026-12-21 | Engineering | 基线改为 550 kHz（引脚可配置），更新 calculated 纹波/峰值/RMS、图 F-001/F-002、配置码和风险项 |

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