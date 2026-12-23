# VCCINT 两相 TPS546D24A 外部电路与原理图设计包

| 字段 | 内容 |
|---|---|
| 对象 | XCZU15EG `-1` VCCINT，`2 × TPS546D24A` 两相 stack |
| 设计基线 | 12 V（仿真角 10.8 / 12.0 / 13.2 V）→ 0.85 V，550 kHz（MSEL1 引脚可配置），0.27 µH/相，50–60 A 总输出 |
| 输入依据 | [vccint-design-inputs.md](vccint-design-inputs.md)、[vccint-design-plan.md](vccint-design-plan.md) |
| 计算依据 | TI `sluc686a` / `slurb01`（已修正并重算，见 [calculator-results/vccint-calculator-results.md](calculator-results/vccint-calculator-results.md)） |
| 状态 | preliminary：外部参数、引脚连接、封装和 BOM 结构已给出；器件最终料号、PMBus 阈值和瞬态限值仍待确认 |

> **P0-000 未通过**。见[实跑报告](reports/vccint-pspice-simulation/vccint_pspice_simulation_report_zh.md)。550 kHz 和 #18 是上电设计目标，稳压、均流及无主控冷启动仍待验证。

## 1. 先回答：TI 计算器到底给了什么

| 项目 | TI `sluc686a` / `slurb01` 是否给出 | 说明 |
|---|---|---|
| 电感、输入/输出电容的计算值和下限 | 给出 | 只是数值，不含料号、DC-bias 有效容量、封装 |
| MSEL1 / MSEL2 / VSEL / ADRSEL 引脚配置 | 给出 | 通过 Pin Detect Programming 页给出 Rbot/Rtop 和配置码 |
| `COMPENSATION_CONFIG` 十六进制 | 给出 | `Design Worksheet!B136`（5 字节 block，Byte 0 在前） |
| 原理图 | **不给出** | 需要按数据手册 Table 5-1、Figure 8-1、Figure 8-11（两相应用）绘制 |
| 器件引脚号和网络连接 | **不给出** | 数据手册 Table 5-1 / Table 7-5 给出；本文件整理成 [vccint-pin-connections.csv](../schematic/vccint/vccint-pin-connections.csv) |
| PCB 封装/焊盘 | **不给出** | 数据手册 RVF0040A 封装图（5.0 × 7.0 mm，40 pin，0.5 mm pitch，带散热焊盘） |
| 原理图/布局检查清单 | 给出 | `Schematic Checklist`、`Layout Checklist` 两个页签，是检查表而不是图纸 |
| 仿真模型 | 另给 | TI PSpice 工程 `TPS546D24A_TRANS.OPJ` / `.LIB` / `.OLB`；`.DSN` 是二进制原理图，NGSpice 不能执行 |

因此后续流程是：**本文件的外部参数表 + 引脚连接表 + 数据手册 Figure 8-11 拓扑 → 画原理图 → 用封装图建 RVF0040A 封装和选无源器件封装 → 按第 9 节把参数填进 PSpice 工程**。

## 2. 核心设计数据

| 参数 | 计算值 | 依据 |
|---|---:|---|
| 每相电流（50 A / 60 A 总输出） | 25.00 / 30.00 A | $I_{OUT}/2$ |
| 电感 Volt-second（550 kHz，0.27 µH） | 1.436 V·µs | 计算器 |
| 每相电感纹波（550 kHz，0.27 µH） | 5.32 A p-p（21.3% / 17.7%） | 计算器 |
| 每相峰值电流（50 A / 60 A） | 27.66 / 32.66 A | 计算器 |
| 每相 RMS 电流（50 A / 60 A） | 25.05 / 30.04 A | 计算器 |
| 输入电荷 $Q_{in}$（50 A / 60 A） | 6.44 / 7.73 µC | 计算器 |
| 输入陶瓷电容下限（50 A / 60 A） | 25.76 / 30.91 µF 有效 | 计算器 |
| 输入纹波（按 88 µF 有效，50 A / 60 A） | 73.2 / 87.8 mV | 计算器 |
| 输入电容 RMS 电流（50 A / 60 A） | 15.78 / 18.93 A | 计算器（未计两相纹波抵消） |
| 输出电容下限（纹波 12.75 mV） | 94.8 µF | 计算器 |
| 输出电容下限（10 A 阶跃 / 20 mV，Fco=1/10 fsw） | 723 µF | 计算器 |
| 输出电容下限（30 A 阶跃 / 20 mV） | 3183 µF | 计算器（压力工况，不作为首轮标称） |
| COUT-A 有效容量 / ESR | 1500 µF / 1.5 mΩ（标称 2200 µF） | 设计输入 |
| COUT-B 有效容量 / ESR | 2200 µF / 1.5 mΩ（标称 3300 µF） | 设计输入 |
| 开关频率处输出阻抗 / 纹波估算（COUT-A / B） | 1.512 / 1.506 mΩ；8.04 / 8.01 mV | 计算器 |

> **当前基线选择 550 kHz**：数据手册 Table 7-8 的引脚配置频率包含 550 kHz，MSEL1 Rbot 26.1 kΩ 到 AGND、top open 即可上电工作（COMPENSATION_CONFIG #18），不需要 PMBus 主控；PMBus 仍可用于遥测和改写。550 kHz 相对 375 kHz 把纹波从 7.80 A 降到 5.32 A，且 375 kHz 本身不在引脚配置频率表中（只能 PMBus）。原 375 kHz 资料作为历史/备选保留在附录和第 10 节。

## 3. 外部电路参数表（每相 / 公共）

| 功能 | 位号建议 | 参数 | 建议封装/额定 | 数量 | 说明 |
|---|---|---|---:|---:|---|
| 主控 | U1, U2 | `TPS546D24ARVFR` | LQFN-CLIP RVF（RVF0040A），40 pin，5.0 × 7.0 × 1.52 mm，0.5 mm pitch，散热焊盘 3.3 × 5.3 mm | 2 | U1 = master，U2 = slave；180° 交错由 U2 MSEL2 堆叠配置选择 |
| 功率电感 | L1, L2 | 0.27 µH ±20%，$I_{sat}$ ≥ 45 A，$I_{rms}$ ≥ 35 A，DCR ≤ 1.5 mΩ | 屏蔽模压电感，约 10 × 10 mm 级，2 焊盘 | 2 | 0.27 µH 为标称；需按 DC-bias 曲线和 85 °C 温升复核料号。TI 两相参考设计使用 Coilcraft SLC1480-151ML（150 nH）；0.27 µH 对应系列料号需重新确认 |
| PVIN 陶瓷主电容 | C_PVIN_22U | 22 µF / 25 V / X7R（≥1.5 × 13.2 V），12 V 下有效容量按 ≥ 50% 估 | 1210（3225 metric） | 每相 4（共 8） | 两相共 8 × 22 µF = 176 µF 标称，按 55% 有效约 97 µF，大于 30.91 µF 下限（60 A）；实际以料号 DC-bias 曲线为准 |
| PVIN 高频旁路 | C_PVIN_10N | 10 nF / 50 V / X7R | 0402 | 每相 2（共 4） | 紧贴 PVIN–PGND 引脚/散热焊盘 |
| PVIN 0.1 µF 旁路 | C_PVIN_100N | 0.1 µF / 25 V / X7R | 0402 或 0603 | 每相 1–2 | 与 10 nF 并联，靠近 pin 21–25 |
| 输入 bulk | C_IN_BULK | 100 µF / 25 V（或 35 V）聚合物/低 ESR 电解 | 7343 或插件 | 2（公共入口） | 位于两相公共输入入口，不替代器件引脚旁路 |
| AVIN 滤波电阻 | R_AVIN | 10 Ω ±1% | 0603 | 每相 1 | PVIN → AVIN，形成 RC 滤波 |
| AVIN 旁路电容 | C_AVIN | 1 µF / 25 V / X7R | 0603 | 每相 1 | AVIN 到 AGND（不要到 PGND） |
| VDD5 旁路 | C_VDD5 | 4.7 µF / 16 V / X5R | 0603 或 0805 | 每相 1 | VDD5（pin 28）到 PGND（散热焊盘），低阻抗 |
| BP1V5 旁路 | C_BP1V5 | 2.2 µF / 10 V / X5R（数据手册最小 1 µF） | 0402 或 0603 | 每相 1 | BP1V5（pin 4）→ DRTN（pin 5），**负极只能接 DRTN，不得接 AGND/PGND** |
| 自举电容 | C_BOOT | 0.1 µF / 25 V / X7R | 0603 | 每相 1 | BOOT（pin 7）→ SW（pin 8–12） |
| 自举串联电阻 | R_BOOT | 0 Ω 占位（最大可用到 8 Ω） | 0402 或 0603 | 每相 1 | 预留 SW 振铃抑制 |
| SW 吸收 | C_SNB / R_SNB | 1000 pF / 50 V / C0G + 1.0 Ω（0805，按功耗选瓦数） | 0805 | 每相 1 组 | SW → PGND，紧贴器件 |
| 远端采样串阻 | R_VOSNS / R_GOSNS | 49.9 Ω ±1% | 0603 | 主器件各 1 | VOSNS（pin 33）/ GOSNS（pin 34）到负载端差分对 |
| 采样差分电容 | C_SENSE | 100 pF / 16 V / C0G | 0402 | 主器件 1 | 紧贴 pin 33/34；参考值，最终按采样滤波时间常数复核 |
| 从机 SLAVE 上拉 | R_GOSNS_SLV | 10.0 kΩ ±1% | 0402 | U2 1 | U2 的 pin 34 → BP1V5_U2，标识为 loop slave |
| VSHARE 旁路 | C_VSHARE | 33 pF / 50 V / C0G | 0402 | 每相 1 | VSHARE → AGND；两颗 VSHARE 互连 |
| 输出 bulk（COUT-A） | C_OUT_BULK | 470 µF / 4 V（或 2.5 V）聚合物，ESR ≤ 10 mΩ | EIA 7343（7.3 × 4.3 mm） | 4 | 标称 1880 µF；按 90% 有效约 1692 µF |
| 输出陶瓷（COUT-A） | C_OUT_CER | 47 µF / 6.3 V / X5R，0.85 V 下有效按 ≥ 75% | 1210 或 0805 | 8 | 标称 376 µF，有效约 282 µF；与 bulk 合计约 2.26 mF 标称 / 1.97 mF 有效，覆盖 COUT-A 1.5 mF 有效目标 |
| 输出高频（COUT-A） | C_OUT_HF | 0.1 µF / 16 V / X7R | 0402 或 0603 | 4 | 靠近负载 |
| 输出 bulk（COUT-B 备选） | C_OUT_BULK | 同上 | 7343 | 6 | 标称 2820 µF，有效约 2538 µF |
| 输出陶瓷（COUT-B 备选） | C_OUT_CER | 同上 | 1210 或 0805 | 10 | 标称 470 µF，有效约 352 µF；合计约 3.29 mF 标称 / 2.89 mF 有效，覆盖 COUT-B 2.2 mF 有效目标 |

> COUT-A / COUT-B 的 470 µF 与 47 µF 数量是满足“标称容量 + 有效容量 + ESR ≤ 1.5 mΩ”的工程建议，**不是冻结料号**。最终必须用所选电容在 0.85 V、目标温度下的 DC-bias 曲线重新计算有效容量，并把 ERS/ESL 与纹波电流额定值代入 PSpice。

### 3.1 引脚配置与上拉电阻

| 位号建议 | 连接 | 参数 | 封装 | 说明 |
|---|---|---|---:|---|
| R_MSEL1_U1 | U1 pin 32 (MSEL1) → AGND | 26.1 kΩ ±1% | 0402 | **当前设计工作点 / 打样默认**：无上拉（top open），配置 550 kHz / COMPENSATION_CONFIG #18（ILOOP 5, VLOOP 2）。这是 550 kHz 下计算器判定的最高有效绿色组合，无需 PMBus 主控即可 550 kHz 稳压 |
| R_MSEL1_TOP_U1 | U1 MSEL1 → BP1V5 | DNP（预留 0402 焊盘） | 0402 | 若改用 325 kHz / 450 kHz 引脚配置，需要同时装下表和上拉 |
| R_MSEL2_U1 | U1 pin 29 (MSEL2) → AGND | DNP（float） | 0402 | 两相 stack（1 slave）、3 ms 软启动、OC 40/52 A 档 |
| R_MSEL2_TOP_U1 | U1 MSEL2 → BP1V5 | DNP | 0402 | 预留 |
| R_VSEL_U1 | U1 pin 30 (VSEL) → AGND | 17.8 kΩ ±1% | 0402 | VOUT 范围 0.50–1.25 V @ 0.05 V；VOUT_COMMAND = 0.85 V（bottom code 7） |
| R_ADRSEL_U1 | U1 pin 31 (ADRSEL) → AGND / BP1V5 | DNP（float） | 0402 | PMBus 地址 0x24h（36d），SYNC auto-detect |
| R_MSEL2_U2 | U2 pin 29 (MSEL2) → AGND | 0 Ω | 0402 | 从机：Device 1, 2-phase，OC 40/52 A（数据手册 Table 7-16） |
| R_UNUSED_U2 | U2 pin 30/31/32 → PGND | 0 Ω ×3（或按 Figure 8-11 悬空） | 0402 | 数据手册 Table 7-5 建议从机 VSEL/ADRSEL/MSEL1 短接到 PGND；Figure 8-11 为悬空。建议按 Table 7-5 接地并保留 DNP 选项 |
| R_PGOD | VDD5_U1 → U1 pin 1 (PGD/RST_B) | 10.0 kΩ ±1% | 0402 | 开漏 PGOOD 上拉到 VDD5（5 V，≤5.5 V max），网络输出到系统 PG |
| R_PMB_DATA / R_PMB_CLK | PMBUS_DATA / PMBUS_CLK → 3.3 V | 4.7 kΩ ±1% | 0402 | 上拉电压按主控电平确认；仅 U1 接系统总线 |
| R_SMB_ALRT | SMB_ALERT → 3.3 V | 4.7 kΩ ±1% | 0402 | 可选告警，按系统需要 |
| C_EN | VCCINT_EN → AGND | 0.1 µF（可选） | 0402 | 滤除 EN 毛刺 |
| R_EN_TOP / R_EN_BOT（可选 UVLO） | PVIN_12V → VCCINT_EN → AGND | 8.45 kΩ / 931 Ω ±1% | 0402 | 仅当没有系统 EN 控制时使用：$V_{ON} \approx 10.58$ V，$V_{OFF} \approx 9.78$ V（N=2，$I_{ENHYS}=5.5\,\mu A$ 按数据手册复核） |

### 3.2 三种 MSEL1 引脚配置方案对比

| 方案 | MSEL1 Rbot（pin→AGND） | MSEL1 Rtop（pin→BP1V5） | 上电频率 / 配置码 | COMPENSATION_CONFIG 等效 | 何时使用 |
|---|---:|---:|---|---|---|
| **A（当前基线，打样默认）** | 26.1 kΩ | Open | 550 kHz / #18 | pin-strap #18 | 单电阻、上电即 550 kHz 稳压；无需 PMBus 主控；PMBus 可选写入自定义补偿 |
| B（325 kHz 启动） | 17.8 kΩ | 44.2 kΩ | 325 kHz / #7 | pin-strap #7 | 效率优先备选；若 PMBus 改到 375 kHz，补偿档位需重新核对 |
| C（450 kHz 启动/备选） | 46.4 kΩ | 71.5 kΩ | 450 kHz / #12（COUT-A）或 #13（COUT-B） | pin-strap #12/#13 | 效率与尺寸折中备选；需重新做 450 kHz 计算器/仿真 |
| — | — | — | 375 kHz | — | **不可行**：375 kHz 不是 MSEL1 引脚可选频率，只能 PMBus 写入 |

> 方案 A 的 550 kHz/#18 是“550 kHz、0.27 µH、对应 COUT”条件下计算器最高有效绿色码；方案 B/C 的配置码同理是在对应频率下重新计算的。表中数值已通过 TI 工作簿 `Pin Detect Programming` 的 Resistor Selection 表核对（R2G code / divider code → Rbot/Rtop）。

## 4. 引脚连接表（摘要，完整 CSV 见 [vccint-pin-connections.csv](../schematic/vccint/vccint-pin-connections.csv)）

### U1（Master，PHASE = 0）

| Pin | 名称 | 网络 | 外围/说明 |
|---:|---|---|---|
| 1 | PGD/RST_B | `VCCINT_PGOD` | R_PGOD 10.0 kΩ 上拉到 VDD5_U1；开漏输出到系统 PG |
| 2 | PMB_DATA | `PMBUS_DATA` | 4.7 kΩ 上拉到 3.3 V，仅 U1 |
| 3 | PMB_CLK | `PMBUS_CLK` | 4.7 kΩ 上拉到 3.3 V，仅 U1 |
| 4 | BP1V5 | `BP1V5_U1` | C_BP1V5 2.2 µF → DRTN_U1 |
| 5 | DRTN | `DRTN_U1` | 仅接 C_BP1V5 的回流端；**不得接 AGND/PGND** |
| 6 | SMB_ALRT | `SMB_ALERT` | 4.7 kΩ 上拉到 3.3 V |
| 7 | BOOT | `BOOT_U1` | R_BOOT 0 Ω + C_BOOT 0.1 µF → `SW_U1` |
| 8–12 | SW | `SW_U1` | 5 脚并接 → L1、C_BOOT、吸收网络 |
| 13–20 | PGND | `PGND` | 与散热焊盘（pin 41）直接连接 |
| 21–25 | PVIN | `PVIN_12V` | 每相 4×22 µF + 2×10 nF + 0.1 µF 旁路 |
| 26 | AVIN | `AVIN_U1` | R_AVIN 10 Ω 来自 `PVIN_12V`；C_AVIN 1 µF → AGND |
| 27 | EN/UVLO | `VCCINT_EN` | 与 U2 的 pin 27 短接；可选 0.1 µF 到 AGND；可选 UVLO 分压 |
| 28 | VDD5 | `VDD5_U1` | C_VDD5 4.7 µF → PGND |
| 29 | MSEL2 | `MSEL2_U1` | 悬空（float）：3 ms、2-phase、OC 40/52 A；预留 DNP 焊盘 |
| 30 | VSEL | `VSEL_U1` | R_VSEL 17.8 kΩ → AGND |
| 31 | ADRSEL | `ADRSEL_U1` | 悬空（float）：PMBus 0x24h，SYNC auto-detect |
| 32 | MSEL1 | `MSEL1_U1` | R_MSEL1 26.1 kΩ → AGND，top open（方案 A） |
| 33 | VOSNS | `VCCINT_SENSE_P` | R_VOSNS 49.9 Ω → 负载端 `VCCINT_SNS_P`；C_SENSE 100 pF 到 pin 34 |
| 34 | GOSNS/SLAVE | `VCCINT_SENSE_N` | R_GOSNS 49.9 Ω → 负载端 `VCCINT_SNS_N`；与 pin 33 间 C_SENSE 100 pF |
| 35 | VSHARE | `VSHARE` | 与 U2 pin 35 互连；C_VSHARE 33 pF → AGND |
| 36 | NC | `PGND` | 接散热焊盘（PGND） |
| 37 | AGND | `AGND` | 直接接散热焊盘/模拟地；与 PGND 单点汇合于散热焊盘 |
| 38 | SYNC | `SYNC_STACK` | 与 U2 pin 38 互连；U1 ADRSEL=float → auto-detect |
| 39 | BCX_CLK | `BCX_CLK` | 与 U2 pin 39 互连 |
| 40 | BCX_DAT | `BCX_DAT` | 与 U2 pin 40 互连 |
| 41 | Thermal pad | `PGND` | 充分焊接；散热过孔阵列 |

### U2（Slave，两相堆叠配置）

| Pin | 名称 | 网络 | 外围/说明 |
|---:|---|---|---|
| 1 | PGD/RST_B | `PGND`（或 NC） | 数据手册 Table 7-5：从机短接到 PGND；Figure 8-11 悬空 |
| 2 | PMB_DATA | `PGND` | 从机按 Table 7-5 接本地散热焊盘，隔离系统总线 |
| 3 | PMB_CLK | `PGND` | 从机按 Table 7-5 接本地散热焊盘，隔离系统总线 |
| 4 | BP1V5 | `BP1V5_U2` | C_BP1V5 2.2 µF → DRTN_U2 |
| 5 | DRTN | `DRTN_U2` | 仅接 C_BP1V5 回流端 |
| 6 | SMB_ALRT | `PGND` | 从机按 Table 7-5 接本地散热焊盘，隔离系统总线 |
| 7 | BOOT | `BOOT_U2` | R_BOOT 0 Ω + C_BOOT 0.1 µF → `SW_U2` |
| 8–12 | SW | `SW_U2` | 5 脚并接 → L2、C_BOOT、吸收网络 |
| 13–20 | PGND | `PGND` | 与散热焊盘直接连接 |
| 21–25 | PVIN | `PVIN_12V` | 每相 4×22 µF + 2×10 nF + 0.1 µF 旁路 |
| 26 | AVIN | `AVIN_U2` | R_AVIN 10 Ω 来自 `PVIN_12V`；C_AVIN 1 µF → AGND |
| 27 | EN/UVLO | `VCCINT_EN` | 与 U1 pin 27 短接 |
| 28 | VDD5 | `VDD5_U2` | C_VDD5 4.7 µF → PGND |
| 29 | MSEL2 | `MSEL2_U2` | R_MSEL2_U2 0 Ω → AGND：Device 1、2-phase、OC 40/52 A |
| 30 | VSEL | `PGND` | 从机不使用；按 Table 7-5 短接 PGND（Figure 8-11 悬空） |
| 31 | ADRSEL | `PGND` | 从机不使用；短接 PGND |
| 32 | MSEL1 | `PGND` | 从机不使用；短接 PGND |
| 33 | VOSNS | NC / 可选监测分压 | 从机不使用；若用 PHASE READ_VOUT 监测其它电压，按数据手册加 <1 kΩ 分压到 ≤0.75 V |
| 34 | GOSNS/SLAVE | `GOSNS_SLAVE_U2` | R 10.0 kΩ → `BP1V5_U2`（标识为 loop slave） |
| 35 | VSHARE | `VSHARE` | 与 U1 pin 35 互连；C_VSHARE 33 pF → AGND |
| 36 | NC | `PGND` | 接散热焊盘 |
| 37 | AGND | `AGND` | 直接接散热焊盘 |
| 38 | SYNC | `SYNC_STACK` | 与 U1 pin 38 互连 |
| 39 | BCX_CLK | `BCX_CLK` | 与 U1 pin 39 互连 |
| 40 | BCX_DAT | `BCX_DAT` | 与 U1 pin 40 互连 |
| 41 | Thermal pad | `PGND` | 充分焊接；散热过孔阵列 |

### 功率级和输出网络

```text
PVIN_12V ──┬── U1 PVIN(21-25) ── U1 SW(8-12) ── L1 ──┐
           │                                        ├── VCCINT_0V85 ── CORE_0V85 负载/去耦
           └── U2 PVIN(21-25) ── U2 SW(8-12) ── L2 ──┘        │
                                                             ├── VCCINT_SNS_P / VCCINT_SNS_N（负载端差分取样）
                                                             └── 测试点
```

- 两路输出在电感后、输出电容组处汇合为 `VCCINT_0V85`；U1/U2 的输出不能各自独立成两个电源。
- L1/L2 的开关节点 `SW_U1` / `SW_U2` 尽量短、铜皮小；吸收网络和自举电容紧贴器件。
- 输出电容组按负载端/器件端分布：陶瓷靠近电感/器件，大容量 polymer 靠近负载入口；远端采样从**负载端**输出电容组取差分对。
- SIM/原理图拆分建议：`VCCINT_INPUT`、`VCCINT_PHASE_A`、`VCCINT_PHASE_B`、`VCCINT_STACK_CONTROL`、`VCCINT_OUTPUT`（与 [vccint-design-plan.md](vccint-design-plan.md) 一致）。

## 5. 封装与焊盘

### TPS546D24A（RVF0040A）

| 项目 | 数值 |
|---|---|
| 封装类型 | LQFN-CLIP，40 pin，塑料四方扁平无引脚（RVF0040A，图纸 4222989/B） |
| 本体尺寸 | 5.0 × 7.0 mm（min 4.9/6.9，max 5.1/7.1） |
| 厚度 | 1.32–1.52 mm |
| 引脚节距 | 0.5 mm（40×） |
| 引脚尺寸（标称） | 0.3 × 0.2 mm（宽 × 长），引脚数分布 1–12 / 13–20 / 21–32 / 33–40 |
| 散热焊盘（pin 41） | 3.3 × 5.3 mm（±0.1），必须焊接到 PCB 散热焊盘 |
| 推荐焊盘（example board layout） | 40 个 0.25 × 0.6 mm 焊盘，0.5 mm pitch；散热焊盘下方 6×1.4 mm / 2×1.12 mm 等过孔阵列；`Ø0.2` 过孔 |
| 阻焊 | Non-Solder-Mask-Defined（优先）焊盘，四周 0.07 mm max 扩展 |
| 热阻 | $R_{\theta JB}$ 4.1 °C/W，$R_{\theta JC(bot)}$ 1.0 °C/W（8 层 2 oz EVM） |

### 无源器件封装建议

| 器件 | 建议封装 | 备注 |
|---|---|---|
| 22 µF 输入陶瓷 | 1210（3225 metric） | 25 V X7R；也可用多颗 1206 并联，按有效容量计算 |
| 10 nF / 0.1 µF 高频旁路 | 0402 / 0603 | 紧贴 PVIN–PGND 引脚 |
| AVIN 1 µF、VDD5 4.7 µF | 0603 / 0805 | VDD5 回路低阻抗到散热焊盘 |
| BP1V5 2.2 µF、自举 0.1 µF | 0402 / 0603 | 自举电容 0603（数据手册建议 0603 以减小 derating） |
| 配置电阻 / 采样电阻 / 上拉 | 0402（或 0603） | 1% 薄膜，靠近引脚和 AGND |
| 吸收电容/电阻 | 0805 | 电阻按 SW 振铃功耗选 1/8 W 或 1/4 W |
| 470 µF 聚合物输出电容 | EIA 7343（7.3 × 4.3 mm）或按选定料号 | ESR ≤ 10 mΩ；低 ESL 布线 |
| 47 µF 输出陶瓷 | 1210 或 0805 | 6.3 V X5R；按 0.85 V DC-bias 复核 |
| 0.27 µH 功率电感 | 约 10 × 10 mm 屏蔽模压 | 2 焊盘；焊盘/散热需按大电流设计 |

## 6. COMPENSATION_CONFIG、PMBus 与配置码

### 6.1 550 kHz 下的计算器推荐值（PMBus 优化）

| 项目 | COUT-A（1500 µF 有效） | COUT-B（2200 µF 有效） |
|---|---:|---:|
| GMI / GMV | 100 µS / 100 µS | 100 µS / 100 µS |
| RVI（target / 选定） | 58.57 kΩ / **55 kΩ** | 58.57 kΩ / **55 kΩ** |
| CZI_MULT / CZI（target / 选定） | 80 / 63.14 pF / **53.28 pF** | 80 / 63.14 pF / **53.28 pF** |
| CPI（target / 选定） | 5.26 pF / **6.4 pF** | 5.26 pF / **6.4 pF** |
| RVV（target / 选定） | 25.19 kΩ / **25 kΩ** | 30.85 kΩ / **30 kΩ** |
| CZV（target / 选定） | 347.2 pF / **500 pF** | 522.2 pF / **500 pF** |
| CPV（target / 选定） | 23.15 pF / **25 pF** | 19.29 pF / **18.75 pF** |
| 电流环 fzi / fpi / BW | 54.31 kHz / 452.1 kHz / 129.1 kHz | 54.31 kHz / 452.1 kHz / 129.1 kHz |
| 电压环 fzv / fpv / BW | 12.73 kHz / 254.6 kHz / 54.6 kHz | 10.61 kHz / 282.9 kHz / 53.5 kHz |
| ILOOP/VLOOP 比例 | 2.37 | 2.41 |
| VLOOP 交越处 Zout / 10 A 阶跃估算偏差 | 2.46 mΩ / **24.6 mV（2.89%）** | 2.02 mΩ / **20.2 mV（2.38%）** |
| **COMPENSATION_CONFIG（5 字节，Byte0 在前）** | **22 14 48 2C 84**（0x2214482C84） | **22 18 46 2C 84**（0x2218462C84） |

> 550 kHz 下计算器的 10 A 阶跃估算偏差：COUT-A 24.6 mV、COUT-B 20.2 mV，较 375 kHz 的 39.2/24.6 mV 明显改善；COUT-A 仍超过当前暂定的 ±20 mV 目标，COUT-B 仅略超。若采用本文件建议的 COUT-A 实际 bank（约 1.97 mF 有效，大于计算器的 1.5 mF）或 COUT-B（约 2.89 mF 有效，大于 2.2 mF），实际偏差预计更小，但必须用 PSpice 芯片模型和样机确认。

### 6.2 上电默认（Pin-Strap）与 PMBus 流程

- 方案 A 的引脚配置：上电为 **550 kHz / COMPENSATION_CONFIG #18**。**这就是当前设计的工作点**；即使没有 PMBus 主控，系统也能以 550 kHz 自主启动并稳压。
- 如果系统有上电后可由 FPGA/SoC 或 BMC 访问的 PMBus 主控，可选择性写入以下参数做优化或固化：
  1. `(B1h) USER_DATA_01 (COMPENSATION_CONFIG)` = `22 14 48 2C 84`（COUT-A）或 `22 18 46 2C 84`（COUT-B）——这是 550 kHz 下的自定义补偿（计算器优化值）；
  2. `(21h) VOUT_COMMAND` / `(29h) VOUT_SCALE_LOOP` / `(61h) TON_RISE` / `(4Ah) IOUT_OC_WARN_LIMIT` / `(46h) IOUT_OC_FAULT_LIMIT` 等，按最终系统值写入前先与数据手册和计算器核对；
  3. 如需改频（例如 375 kHz），再用 `(33h) FREQUENCY_SWITCH` 写入，并同步核对补偿参数。
- **注意**：`COMPENSATION_CONFIG` 的写入生效需要先关闭转换（或按数据手册写 `(15h) STORE_USER_ALL`、清 `(EEh) PIN_DETECT_OVERRIDE` 并重启 AVIN）；在转换使能时写入会被阻塞，不能把“上电后立刻写”当作保证稳定的前提。因此打样默认的 550 kHz/#18 本身必须可独立稳定运行。
- 从机 PMBus 地址不是独立分配：两相 stack 共用一个 PMBus 地址（主 0x24h），对从机的访问通过 `(04h) PHASE` 命令由主器件转发（数据手册 7.3.20）。“两颗独立固定地址”的旧表述应改为“主地址 0x24h + PHASE 选择”。

### 6.3 引脚配置、PMBus 和“免 PMBus 频率配置”的含义

- **MSEL1 电阻分压决定的是上电默认值**：POR 时引脚检测（Pin Detection）把 `(33h) FREQUENCY_SWITCH` 和 `(B1h) COMPENSATION_CONFIG` 锁存为默认值。没有 PMBus 主控也能按该频率启动并稳压——这就是“免 PMBus 频率配置”。
- **PMBus 仍然完全可用，不是二选一**：上电后主控仍可通过 PMBus 读遥测/状态、改 `VOUT_COMMAND`、改频率/补偿、改保护阈值和写 NVM。两者关系是“引脚配置 = 上电默认，PMBus = 运行时改写/固化”。
- **运行时改写的注意点**：对 `FREQUENCY_SWITCH` 和 `COMPENSATION_CONFIG`，若转换使能，PMBus 写入会被 ACK，但硬件更新被阻塞；需先关转换，或写后执行 `(15h) STORE_USER_ALL` + `(16h) RESTORE_USER_ALL`，或让 AVIN 跌到 UVLO 以下再上电。转换关闭状态下可 on-the-fly 更新。
- **量产流程**：数据手册提示引脚检测对助焊剂/湿气/污染敏感，建议量产时把引脚配置值写入用户 NVM，并把 `(EEh) PIN_DETECT_OVERRIDE` 写 `0000h`、再发 `(15h) STORE_USER_ALL`，等待 ≥100 ms 完成烧写，之后不再依赖引脚电阻。
- **哪些频率“免 PMBus”**：MSEL1 引脚可编程频率只有 275 / 325 / 450 / 550 / 650 / 900 / 1100 / 1500 kHz；**375 kHz 不在表内**，只能由 PMBus 写。1500 kHz 虽然在表中，但数据手册说明 >1100 kHz 不建议用于 stacked multi-phase。

## 7. 输入/输出电容组核对

### 输入侧

- 每相有效输入陶瓷下限 25.76 µF（50 A）/30.91 µF（60 A），这是按 $Q_{in}=I_{out}\cdot D/f_{sw}$ 和 250 mV 输入纹波得到的最小值（550 kHz 下比 375 kHz 的 45.33 µF 明显减小）。
- 本设计建议 8 × 22 µF/25 V X7R 1210（两相各 4 颗）。按 12 V 下 55% 有效容量估算约 97 µF，输入纹波约 87.8 mV（60 A），小于 250 mV 的边界；同时加 0.1 µF 和 10 nF 高频旁路，2 × 100 µF bulk 位于公共入口。若后续进一步优化面积，可评估减到 6 × 22 µF（仍约 73 µF 有效、输入纹波约 117 mV），但需重新计算和验证。
- 输入电容 RMS 电流按计算器不计交错抵消为 18.93 A（60 A）；两相交错会降低实际值，但电容组必须按“单颗额定 RMS 的 50% 以下使用”降额选型，并靠近 PVIN/PGND 引脚。

### 输出侧

| 配置 | 组成建议 | 标称 | 估算有效容量 | 等效 ESR | 备注 |
|---|---|---:|---:|---:|---|
| COUT-A | 4 × 470 µF 聚合物 + 8 × 47 µF X5R 陶瓷 + 4 × 0.1 µF | 2.26 mF | ≈1.97 mF | ≈0.33 mΩ | 覆盖 1.5 mF 有效目标；ESR 目标 ≤1.5 mΩ |
| COUT-B | 6 × 470 µF 聚合物 + 10 × 47 µF X5R 陶瓷 | 3.29 mF | ≈2.89 mF | ≈0.25 mΩ | 覆盖 2.2 mF 有效目标 |

> 以上有效容量按聚合物 90%、陶瓷 75% 的示例 derating 估算，**必须用实际料号的 DC-bias/温度曲线替换**。电容 ESL、过孔阻抗和平面寄生需要在 PSpice/PCB 阶段补充。

## 8. BOM 与封装清单

- [VCCINT BOM（含位号、参数、封装、额定值和状态）](../bom/vccint-bom.csv)
- [VCCINT 引脚连接表（U1/U2 共 82 行）](../schematic/vccint/vccint-pin-connections.csv)

物料状态说明：`fixed` 表示已有数据和封装要求（TPS546D24A、配置电阻、阻容值）；`proposed` 表示本轮建议值，料号/DC-bias 曲线需采购或样機复核；`tbd` 表示仍需系统规格或实验确定（电感、输出电容最终料号、PMBus 阈值等）。

## 9. 填进 PSpice 仿真的参数映射

现有 TI PSpice 工程：`resource/TPS546D24A/simulation/slum708/TPS546D24A_PSPICE_2PHASE_TRANS/TPS546D24A_TRANS.OPJ`，模型子电路为 `TPS546D24A_TRANS`（见 `TPS546D24A_TRANS.LIB`）。模型说明指出：要使用参数方式而不是引脚配置，设 `PINSTRAP=0`。

| PSpice 模型参数 | COUT-A（60 A/550 kHz 工况） | COUT-B | 说明 |
|---|---:|---:|---|
| `PINSTRAP` | 0 | 0 | 0 用参数；1 用 MSEL 引脚配置（模型不支持 COMPENSATION_CONFIG/VOSL 的引脚配置） |
| `FREQUENCY` | 550K | 550K | 与 `(33h)` 对应；当前设计用 MSEL1 引脚配置 550 kHz |
| `VOUT_COMMAND` | 0.85 | 0.85 | 输出目标 |
| `VOSL` | 0.5 | 0.5 | VOUT_SCALE_LOOP |
| `TON_RISE` | 3M | 3M | 软启动 3 ms |
| `GMI` / `GMV` | 100U / 100U | 100U / 100U | 跨导 |
| `RVI` | 55K | 55K | 电流环电阻 |
| `CZI` | 53.28P | 53.28P | 电流环积分电容 |
| `CPI` | 6.4P | 6.4P | 电流环滤波电容 |
| `RINTI` | 800K | 800K | 模型默认 |
| `RVV` | 25K | 30K | 电压环电阻 |
| `CZV` | 500P | 500P | 电压环积分电容 |
| `CPV` | 25P | 18.75P | 电压环滤波电容 |
| `CSGAIN` | 6.155M | 6.155M | 电流采样增益 |
| `IOUT_OC_WARN_LIMIT` | 40 | 40 | MSEL2 float 档位；每相/阈值需按数据手册确认 |
| `IOUT_OC_FAULT_LIMIT` | 52 | 52 | 同上 |
| `PHASE`（从机） | 180（模型用法见 LIB 注释） | 180 | 主机器件 0° |
| `FAULT_IGNORE` | 0（做保护仿真时） | 0 | 先做稳态/阶跃时按工况设置 |

在原理图/PSpice 顶层中仍按第 4 节连接外围器件：每相 4 × 22 µF + 10 nF + 0.1 µF 输入、L = 0.27 µH、输出电容按 COUT-A 或 COUT-B、AVIN 10 Ω + 1 µF、VDD5 4.7 µF、BP1V5 2.2 µF（到 DRTN）、BOOT 0.1 µF + 0 Ω、SW 吸收 1 nF + 1 Ω、VOSNS/GOSNS 49.9 Ω + 100 pF、从机 GOSNS 10 kΩ 到 BP1V5、VSHARE 33 pF、PGD 10 kΩ 到 VDD5、PMBus 上拉 4.7 kΩ 到 3.3 V。
注意：NGSpice 不能执行 TI 的加密 `.LIB`；本仓库当前 NGSpice 只能跑平均等效模型（见 [report_zh.md](reports/vccint-first-simulation/report_zh.md)）。芯片级启动/控制环/保护必须在可运行 PSpice 的环境中执行。

本机 PSpice for TI 23.1 已完成 TI 原厂两相稳态工程的瞬态求解。早期手写网表触发的 `SimSrvr` 崩溃原因待定位。原厂 0.8 V / 40 A 对照、参数化诊断步骤及 44 个 VCCINT 工况见 [PSpice 仿真计划](reports/vccint-first-simulation/pspice-simulation-plan.md)。

## 10. 开关频率候选对比（含 1100 kHz 评估）

> 本节是对“既然频率可以很高，为什么不直接用 1100 kHz 缩小电感”的评估。**当前冻结基线已改为 550 kHz（MSEL1 引脚配置、免 PMBus 频率配置）**；1100 kHz 仍是合法候选，但需要按下面的代价和验证项决定是否进一步提升。原 375 kHz 候选仅在历史记录中保留（375 kHz 不在引脚可配置表内，只能 PMBus 写）。

### 10.1 1100 kHz 是可行的，但 550 kHz 已经在“免 PMBus + 性能/热”之间取得平衡

- 数据手册 Table 7-8 的引脚配置频率包含 **550 kHz 和 1100 kHz**（1100 kHz 为 divider code 12/13），两者都可纯引脚配置。
- 数据手册 `(33h) FREQUENCY_SWITCH` 注释：**大于 1100 kHz 不建议用于 Stacked Multi-phase**（且 >1100 kHz 可能需要外部 VDD5 源）。1100 kHz 正是两相 stack 的上限，没有频率裕量。
- 最小可控脉宽 `tON(min) = 20 ns`（typ）；550 kHz 时标称导通时间 129 ns，1100 kHz 时 64.4 ns，均高于最小脉宽；但软启动初期（`Vout < ~0.24 V`）在 1100 kHz 下导通时间 < 20 ns，会出现 pulse skipping（启动纹波变大），550 kHz 下裕量更大。
- 本设计已经选择 550 kHz：纹波从 375 kHz 的 7.80 A 降到 5.32 A（60 A 时 17.7%），开关损耗仍在合理范围；若进一步提升到 1100 kHz，电感可再缩小，但代价见 10.3。

### 10.2 TI 计算器在 550 kHz 与 1100 kHz 下的结果（已用工作簿重算）

条件：12 V → 0.85 V，两相，60 A；550 kHz 用 L = 0.27 µH（当前设计），1100 kHz 用 L = 0.08 µH（约 30% 纹波，L30 计算值 0.0798 µH）；COUT-A 1500 µF 有效。

| 参数 | 550 kHz（当前基线，0.27 µH） | 1100 kHz（0.08 µH） |
|---|---:|---:|
| 每相纹波 (A p-p) | 5.32 | 8.97 |
| 每相峰值 (A) | 32.66 | 34.49 |
| 每相 RMS (A) | 30.04 | 30.11 |
| 输入电荷 $Q_{in}$ (µC) | 7.73 | 3.86 |
| 输入陶瓷下限 (µF) | 30.91 | 15.45 |
| Cout 纹波下限 (µF) | 94.8 | 80.0 |
| Cout 下限 @10 A / 20 mV (µF) | 723 | 362 |
| 引脚配置频率 | 可（MSEL1 Rbot 26.1 kΩ，top open，#18） | 可（MSEL1 divider code 12，#8：Rbot 21.5 kΩ，Rtop 5.90 kΩ） |
| ILOOP / VLOOP 目标（计算器） | 5.86 / 2.52（COUT-A），5.86 / 3.09（COUT-B） | 3.47 / 3.45（COUT-A），3.47 / 3.76（COUT-B） |
| 补偿选定（COUT-A） | RVI 55k, CZI 53.28p, CPI 6.4p；RVV 25k, CZV 500p, CPV 25p | RVI 30k, CZI 53.28p, CPI 6.4p；RVV 30k, CZV 500p, CPV 12.5p |
| ILOOP / VLOOP 带宽 (kHz) | 129.1 / 54.6（COUT-A）；129.1 / 53.5（COUT-B） | 237.7 / 95.6（COUT-A）；237.7 / 102.4（COUT-B） |
| 10 A 阶跃偏差估算 | 24.6 mV（2.89%）COUT-A；20.2 mV（2.38%）COUT-B | 18.7 mV（2.20%）COUT-A；16.6 mV（1.95%）COUT-B |
| COMPENSATION_CONFIG（Byte0 在前） | `22 14 48 2C 84` / `22 18 46 2C 84` | `22 18 44 18 84`（COUT-A）/ `22 1C 42 18 84`（COUT-B） |

### 10.3 代价：为什么没有直接定 1100 kHz

| 因素 | 影响 | 依据/说明 |
|---|---|---|
| 开关/栅极驱动/Coss 损耗 | 约按频率线性增加；1100 kHz 相对 550 kHz 约 2.0 倍 | 数据手册只有 325 kHz 的 12 V/0.8 V 效率曲线（30 A 约 88%）。按该曲线拆分：单相总损耗约 3.1 W，其中导通损耗约 0.9 W、电感 DCR 约 0.14 W，剩余约 1.9 W 为开关相关；线性外推：550 kHz 约 4.4 W/相（效率约 85%），1100 kHz 约 7.4 W/相（效率约 77%）。**这是估算，必须用样机或 PSpice 热模型确认** |
| 热 | 两颗器件的损耗合计可能从约 9 W（550 kHz）增加到约 15 W（1100 kHz）；LQFN-CLIP 的 EVM 热阻 $R_{\theta JA}$ 仅 8.1 °C/W（8 层 2 oz 板），温升可能再增加 40–60 °C | 封装散热焊盘、铜箔和过孔面积可能需要增加，抵消一部分面积收益 |
| PSpice 模型边界 | TI 模型说明明确“工作电流、关断电流和温度相关特性未建模” | 所以计算器和 PSpice 都不会自动暴露 1100 kHz 的效率/热问题；不能只看计算器就定频 |
| 面积收益 | 电感可从约 10 × 10 mm 级降到约 6–7 mm 级（2 颗约省 100–150 mm²）；输入陶瓷可从 8 颗 22 µF 减到 2–3 颗；但输出电容 bank、连接器和散热铜箔占主导，输出电容是否能按计算器缩小取决于 1 µs 负载阶跃的 ESR/ESL 和环路带宽，不能直接按公式缩 | 1100 kHz 的增益/带宽估算假设 Fcov = fsw/10 = 110 kHz，实际受采样噪声、远端采样和 PCB 寄生限制；30 A/100 ns 压力工况也需要复核 |
| 电感饱和/温升 | 峰值仍约 34.5 A（±10% 均流误差时约 37.5 A）；小尺寸 80 nH 电感仍需 $I_{sat} \ge 45$ A、低 DCR 且在 1.1 MHz 下低损耗 | 需要实际料号，不能只看封装尺寸 |
| EMI | 1100 kHz 落在 AM 广播频段（530–1710 kHz）；高频开关谐波、SW 振铃和输入回路 di/dt 更敏感 | 需要 EMI 预兼容和吸收网络评估 |
| 余量 | 1100 kHz 是 stack 推荐上限，频率随温度的漂移、器件容差没有向上余量 | 数据手册 Figure 6-16 给出频率随结温变化 |

### 10.4 折中建议

- **当前基线 550 kHz**：已满足“免 PMBus 频率配置、上电即工作”，同时纹波从 375 kHz 的 7.80 A 降到 5.32 A，损耗/热仍在合理范围，电感保持 0.27 µH（约 10 × 10 mm 级）。
- **若进一步优先效率/热余量**：可评估 450 kHz（引脚可配置；0.27 µH 对应 Rbot 46.4 kΩ、Rtop 71.5 kΩ，#12）或 325 kHz，但纹波和电感/电容尺寸会增加。
- **若进一步优先面积**：可评估 650–900 kHz（同为引脚可配置）；例如 650 kHz 的 L30 约 0.135 µH、输入陶瓷下限约 26 µF，损耗估算位于 550 kHz 与 1100 kHz 之间，需重新做计算器和热评估。
- **若一定要 1100 kHz**：可行，但按 1100 kHz 更新设计输入，电感按 0.08 µH（或 0.10–0.12 µH 以降低 ripple）、输入电容按 ≥15.5 µF 有效重选，MSEL1 用 Rbot 21.5 kΩ + Rtop 5.90 kΩ（#8）；同时必须补做效率/热评估（PSpice 模型不包含温度特性，最终需 EVM/样机）并把启动 pulse skipping、EMI 和 30 A/100 ns 压力阶跃列入验证。

### 10.5 频率候选定量对比（60 A，L 取 30% 纹波，COUT-A）

| FSW (kHz) | L30 (µH) | 每相纹波 (A p-p) | Cin 下限 (µF) | Cout @10 A/20 mV (µF) | 引脚可配 | 单相损耗估算 (W) | 效率估算 |
|---:|---:|---:|---:|---:|---|---:|---:|
| 325 | 0.270 | 9.0 | 52.3 | 1224 | 是 | 3.1 | ~89% |
| 375 | 0.234 | 9.0 | 45.3 | 1061 | **否** | 3.4 | ~88% |
| 550 | 0.160 | 9.0 | 30.9 | 723 | 是 | 4.4 | ~85% |
| 650 | 0.135 | 9.0 | 26.2 | 612 | 是 | 5.0 | ~84% |
| 900 | 0.098 | 9.0 | 18.9 | 442 | 是 | 6.4 | ~80% |
| 1100 | 0.080 | 9.0 | 15.5 | 362 | 是 | 7.4 | ~77% |

> 损耗/效率列为按数据手册 325 kHz、12 V、0.8 V 效率曲线估算（假设开关相关损耗 ∝ fsw，导通损耗按 30 A、D=0.85/12、RDS(on) 3.2/0.85 mΩ、DCR 0.15 mΩ 计算），不是 PSpice 或实测结果；仅用于判断趋势。当前 550 kHz 基线用 0.27 µH（5.32 A 纹波，17.7%），比表中 550 kHz/0.16 µH（9 A 纹波）纹波更低，效率略好。

### 10.6 两相堆叠的频率推荐

- **硬约束**：两相 stack 推荐上限 1100 kHz；>1100 kHz 数据手册不建议用于 stacked multi-phase，且可能需要外部 VDD5 源。
- **TI 参考**：数据手册两相应用例（5–16 V → 0.8 V、80 A、150 nH）使用 550 kHz；评估板为 2 相 EVM。
- **本设计（12 V → 0.85 V、60 A）已采用 550 kHz**：
  - **当前基线：550 kHz**。可纯引脚配置；在 0.27 µH 下纹波约 5.32 A p-p（17.7%）、峰值约 32.66 A，开关损耗约为 325 kHz 的 1.4 倍（估算单相约 4.4 W、效率约 85%）。MSEL1 26.1 kΩ/Open（#18）就是 550 kHz / COMPENSATION_CONFIG #18。
  - 效率/热优先备选：325–450 kHz（均可引脚配置）；0.27 µH 在 450 kHz 的引脚配置为 divider code 4、R2G code 12：Rbot 46.4 kΩ、Rtop 71.5 kΩ（#12）。
  - 面积优先备选：650–900 kHz（可引脚配置，L≈0.135/0.098 µH，需评估热）；1100 kHz 仅在完成效率/热验证后考虑。
  - 375 kHz 仅 PMBus 可设，已不作为当前基线；如果系统上电后才有 PMBus 主控（FPGA 未上电前无法配置 VCCINT），上电默认必须落在引脚可配置频率上——当前就是 550 kHz。

## 11. 待决事项和风险

| ID | 事项 | 影响 | 建议 |
|---|---|---|---|
| D-001 | **已解决**：基线改为 550 kHz（MSEL1 26.1 kΩ/Open，#18），可免 PMBus 自主启动；原 375 kHz 不能引脚配置，已取消 | 无（上电即 550 kHz） | 保持 550 kHz；样机确认 550 kHz 启动、纹波和温升 |
| D-002 | 550 kHz 计算器瞬态估算：COUT-A 24.6 mV、COUT-B 20.2 mV（目标 ±20 mV） | COUT-A 仍超过暂定负载阶跃限值；COUT-B 仅略超 | 用 PSpice 复核；若为硬约束，优先 COUT-B 或增加有效输出电容，必要时提高 RVV/CPV 设置但不得超出数据手册推荐范围 |
| D-003 | 电感和输出电容最终料号未锁定 | 有效容量、饱和电流、DCR、热阻和 ESL 都随料号变化 | 按第 3 节要求询价并导入 DC-bias/饱和曲线；更新计算器和 PSpice |
| D-004 | PMBus 上拉电平和地址/阈值 | 与主控或 TPS6508640 I²C 冲突，或 OCP 阈值不合适 | 确认系统 PMBus 主控电平（3.3 V/1.8 V）、地址 0x24h、OC 警告/故障阈值和 NVM 写入流程 |
| D-005 | EN/UVLO 来源未定 | 可能出现过早使能或欠压重启 | 默认由系统 `VCCINT_EN` 控制；若没有系统控制，采用 8.45 kΩ/931 Ω 分压并复核阈值 |
| D-006 | 远端采样和改进的 2-phase 模型寄生未进入仿真 | 实际纹波/瞬态和均流误差可能变差 | 在 PSpice 中加入采样走线、ESL、DCR 和 ±10% 不匹配，并做 PCB 评审 |
| D-007 | 更高频率候选（650–1100 kHz）未冻结 | 1100 kHz 可进一步减小电感和输入陶瓷，但相对 550 kHz 开关损耗/温升约 2 倍，且 1100 kHz 是 stack 上限 | 当前 550 kHz 已是平衡点；只有当面积成为主要矛盾时，再做 650/900/1100 kHz 的效率-热对比（EVM/样机；PSpice 模型不含热特性）后决定是否改设计输入 |

## 12. 相关文件

- [VCCINT 设计输入冻结表](vccint-design-inputs.md)
- [VCCINT 设计计划](vccint-design-plan.md)
- [VCCINT TI 计算器回填结果](calculator-results/vccint-calculator-results.md)
- [VCCINT 引脚连接表](../schematic/vccint/vccint-pin-connections.csv)
- [VCCINT BOM](../bom/vccint-bom.csv)
- [TI TPS546D24A 数据手册（PDF）](resource/TPS546D24A/datasheet/tps546d24a.pdf)
- [TI 两相 PSpice 工程](resource/TPS546D24A/simulation/slum708/TPS546D24A_PSPICE_2PHASE_TRANS/TPS546D24A_TRANS.opj)
- [第一轮仿真报告](reports/vccint-first-simulation/report_zh.md)

## 2026-12-23 两相参数收束

数据手册 Table 7-5 与 §8.3.12 优先于旧 Capture 参考工程属性。两相生产连接锁定为：

| 项目 | U1 主机 | U2 从机 |
|---|---|---|
| 开关频率 | MSEL1 26.1 kΩ 到 AGND，top open，550 kHz / #18 | MSEL1 不使用，按 Table 7-5 短 PGND |
| MSEL2 | 悬空，选择 3 ms、两相堆叠和最高电流阈值 | 短 PGND，选择从机和 180° 交错 |
| VSEL | 17.8 kΩ 到 AGND，0.85 V 候选 | 短 PGND，从 BCX 接收主机设置 |
| ADRSEL | 悬空，主 PMBus 地址候选 0x24 | 短 PGND |
| GOSNS | 输出调节点地，Kelvin 返回 | 10 kΩ 到 BP1V5 |
| PMB_CLK / PMB_DATA / SMB_ALRT / PGOOD | 按系统接口连接 | 短 PGND，不能接到主机系统总线 |
| EN/UVLO、SYNC、VSHARE、BCX_CLK、BCX_DAT | 与 U2 形成堆叠连接 | 接主机对应信号 |

P0-001 只把原始失败网表中的 U1 MSEL2 分压 `21.5 kΩ / 4.64 kΩ` 删除，以 1 MΩ 到 BP1V5 表示数据手册允许的悬空等效，并把模型中的 U2 `PHASE` 恢复为 0，让从机堆叠配置负责交错。550 kHz、270 nH、COUT-A、补偿参数和保护参数均保持不变。该用例用于隔离堆叠配置，不能把 1 MΩ 直接作为生产 BOM 器件。
