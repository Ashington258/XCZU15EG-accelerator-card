# VCCINT 第一轮设计输入冻结表

## 1. 目的和证据边界

本表用于驱动第一轮 TPS546D24A 两相 stack 计算、PSpice/NGSpice 参数扫描和原理图初版。表中区分了器件/手册约束、工程计算值和为了推进仿真而采用的假设。`assumed` 项在服务器平台电源规格、XCZU15EG 实际功耗和样机测试完成前不能作为量产承诺。

## 2. 已确认的器件和负载基线

| 项目 | 采用值 | 证据标签 | 依据 | 状态 |
| --- | ---: | --- | --- | --- |
| FPGA/MPSoC | XCZU15EG `-1` | target | 工程配置 | locked |
| VCCINT | 0.85 V nominal | target | AMD DS925 与用户确认 | locked |
| 主转换器 | 2 × TPS546D24A | target | 用户确认 | locked |
| 拓扑 | 2-device stack、current sharing | target | TPS546D24A 数据手册 | locked in architecture |
| 转换器 PVIN 能力 | 2.95–16 V | target | TPS546D24A 数据手册 | device limit |
| 总连续设计点 | 50 A、60 A | assumed/target | 当前加速卡功耗预算 | preliminary |
| 每相连续电流 | 25 A、30 A | calculated | $I_{phase}=I_{OUT}/2$ | ideal sharing |
| 开关频率 | 550 kHz | target | 用户确认（2026-12-21），MSEL1 引脚可配置，免 PMBus 频率配置 | simulation baseline |
| 每相电感 | 0.27 µH nominal | assumed | TI 计算器初算 | simulation baseline |
| 采样 | 负载端差分远端采样 | target | 系统设计约束 | schematic requirement |
| 管理接口 | PMBus enabled | target | 系统设计约束 | address/config TBD |

## 3. 输入电压范围

服务器 12 V 母线的最终范围必须以目标服务器/机箱电源规范为准。当前没有目标平台的电源规范文件，因此采用两层边界：

| 工况 | 输入范围 | 证据标签 | 用途 |
| --- | ---: | --- | --- |
| 服务器常规验收边界 | 11.4–12.6 V | assumed | 12 V ±5% 的常规平台假设 |
| 第一轮设计和仿真边界 | 10.8–13.2 V | assumed | 12 V ±10% 的保守输入包络 |
| nominal | 12.0 V | target | 标称工况 |
| TPS546D24A 绝对工作范围 | 2.95–16 V | target | 器件限制，不等同于服务器母线规格 |

**采用决定**：第一轮仿真矩阵使用 10.8 V、12.0 V 和 13.2 V。若服务器电源规范最终只保证 11.4–12.6 V，再把 10.8/13.2 V 作为设计裕量结果保留，不删除。

## 4. 负载阶跃矩阵

XCZU15EG 数据手册不给出本板 VCCINT 的固定负载阶跃波形。50–60 A 也属于当前板级设计包络，不是 AMD 对该器件的通用 VCCINT 电流保证。因此采用分层验证矩阵：

| ID | 总负载变化 | 边沿 | 重复/窗口 | 证据标签 | 用途 |
| --- | ---: | ---: | ---: | --- | --- |
| LT-001 | 50 A → 60 A | 1 µs | 单次 | assumed | nominal 20% load step |
| LT-002 | 60 A → 50 A | 1 µs | 单次 | assumed | load release |
| LT-003 | 40 A → 60 A | 1 µs | 单次 | assumed | 33% step stress |
| LT-004 | 30 A → 60 A | 100 ns | 单次 | assumed | 50% fast-edge stress |
| LT-005 | 0 A → 60 A | 1 µs | 启动后单次 | assumed | recovery and output-cap stress |
| LT-006 | 50 A ↔ 60 A | 100 kHz equivalent repetition | 10 cycles | assumed | control-loop repeatability |

**采用决定**：补偿和输出电容初选以 LT-001 为 nominal target，同时必须通过 LT-003 和 LT-004。LT-005 作为压力测试，不能替代软启动测试。

### 负载阶跃判定门槛

在没有系统正式电压容差文件前，使用以下 preliminary 门槛：

- VOUT nominal target：0.85 V。
- 负载阶跃的瞬时偏差目标：±20 mV，约 ±2.35% VOUT。
- 负载阶跃后恢复到 ±1% VOUT 的时间：≤ 100 µs，作为第一轮工程目标。
- 不允许触发 OCP、UVP、OVP、PGOOD 丢失或非预期重启。
- 以上门槛是 `assumed`，需要结合 AMD 电源完整性要求、板级系统时序和样机波形复核。

## 5. 输出电容和补偿输入

TI 计算器的 550 kHz、两相、0.85 V 初算表明，输出电容受负载阶跃和控制环带宽共同决定。按工作簿公式，在总阶跃 10 A、允许偏差 20 mV 时，控制环相关的有效电容下限约为 0.72 mF。30 A、20 mV 的压力阶跃对应的计算值约为 2.17 mF。

### 采用的第一轮候选

| 配置 | 标称总容量 | 设计使用的有效容量 | ESR 目标 | 用途 |
| --- | ---: | ---: | ---: | --- |
| COUT-A | 2.2 mF | ≥ 1.5 mF after derating | ≤ 1.5 mΩ | nominal first pass |
| COUT-B | 3.3 mF | ≥ 2.2 mF after derating | ≤ 1.5 mΩ | fast-edge/stress comparison |

`COUT-A` 作为第一轮默认仿真输入，`COUT-B` 用于敏感性对比。实际电容数量、额定电压、DC-bias 后容量、温度曲线、ESR、ESL 和纹波电流必须由最终料号确认。不能把 2.2 mF 标称值直接当作 2.2 mF 有效值。

### 计算器回填顺序

1. `Pvin = 12 V`，额外运行 10.8 V 和 13.2 V corners。
2. `Vout = 0.85 V`。
3. `Iout = 50 A` 和 `60 A`。
4. `# of phases = 2`。
5. `FREQUENCY_SWITCH = 550 kHz`（MSEL1 引脚可配置；PMBus 可再改写）。
6. `Lout = 0.27 µH` per phase，并使用 DC-bias 后有效电感。
7. 输入 COUT-A 和 COUT-B 的有效容量、ESR、数量和最大标称容量。
8. 输入 LT-001、LT-003、LT-004 的阶跃幅度和允许偏差。
9. 由 `slurb01` 得到 current-loop、voltage-loop 和输出阻抗结果。
10. 由 `sluc686a` 选择 `COMPENSATION_CONFIG`、MSEL 电阻、软启动、OCP、OVP、UVP 和 PMBus 参数。

## 6. 电感、电流和均流边界

以 550 kHz、0.27 µH、0.85 V、12 V 为例，理想均流计算如下：

| 总电流 | 每相平均 | 每相纹波 | 纹波比例 | 每相峰值 | 每相 RMS |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 50 A | 25.00 A | 5.32 A p-p | 21.3% | 27.66 A | 25.05 A |
| 60 A | 30.00 A | 5.32 A p-p | 17.7% | 32.66 A | 30.04 A |

实际电感选型至少需要满足：

- DC-bias 后有效电感仍满足控制器计算范围。
- 饱和电流高于峰值电流，并留出均流误差和瞬态裕量。
- RMS 热额定值高于 30.04 A，并按环境温度降额。
- 两相电感 DCR、有效电感和热阻尽量匹配。

均流仿真必须加入至少 ±10% 的电感参数和 DCR 不匹配扫描。±10% 是第一轮工程压力假设，最终应按选定料号数据表和采购公差替换。

## 7. 两颗 TPS546D24A 必须确认的器件级参数

以下项目不能由通用 buck 公式代替：

- MSEL1 的 `COMPENSATION_CONFIG` 和频率配置。
- MSEL2 的软启动、OCP/IOC 警告与故障阈值、stack 器件数量。
- Master 与 Slave 的 GOSNS/SLAVE 连接。
- Slave GOSNS 到 BP1V5 的推荐电阻。
- VSHARE 的本地旁路和均流连接。
- EN/UVLO 的共同连接。
- SYNC、BCX_CLK、BCX_DAT 和 stack 控制网络。
- VOSNS/GOSNS 的负载端差分采样。
- 两相 stack 共用主器件 PMBus 地址（0x24h），从机通过 `(04h) PHASE` 访问；不是两颗独立地址。
- PMBus 默认启动值、NVM 写入顺序、故障清除和遥测校验。

## 8. 计算器回填文件

- [TI sluc686a 回填结果与 CSV/JSON](calculator-results/vccint-calculator-results.md)
- [VCCINT 外部电路与原理图设计包](vccint-schematic-design-package.md)
- [COUT-A 50 A sluc686a](calculator-results/cout-a_50A_sluc686a.xlsx)
- [COUT-A 60 A sluc686a](calculator-results/cout-a_60A_sluc686a.xlsx)
- [COUT-B 50 A sluc686a](calculator-results/cout-b_50A_sluc686a.xlsx)
- [COUT-B 60 A sluc686a](calculator-results/cout-b_60A_sluc686a.xlsx)
- 对应的 `slurb01` 回填副本位于同一目录，文件名以 `_slurb01.xlsx` 结尾。

### 8.1 2026-12-21 复核补充

- TI 工作簿回填已重算并统一切换到 550 kHz：修正了 `slurb01` 输出纹波单位、补偿元件合法档位和 VSEL 浮点查表问题。
- **550 kHz 可以通过 MSEL1 引脚配置**（数据手册 Table 7-8）：MSEL1 Rbot 26.1 kΩ 到 AGND、top open → 550 kHz / COMPENSATION_CONFIG #18（ILOOP 5、VLOOP 2）。系统没有主控时也能自主启动并稳压；PMBus 仍可用于遥测、改写和 NVM 固化。
- 550 kHz 下 0.27 µH 的每相纹波从 375 kHz 的 7.80 A 降到 5.32 A p-p（60 A 时 17.7%），纹波比例和开关损耗同时改善；输入纹波（88 µF 有效）从 128.8 mV 降到 87.8 mV。
- 550 kHz 下的计算器自定义补偿：COUT-A `COMPENSATION_CONFIG = 22 14 48 2C 84`，COUT-B `22 18 46 2C 84`；10 A 阶跃估算偏差：COUT-A 24.6 mV（2.89%）、COUT-B 20.2 mV（2.38%），较 375 kHz 明显改善，但仍需 PSpice/样机确认 ±20 mV 目标。
- 375 kHz 不在引脚可配置频率表内（只能 PMBus），已作为历史/备选记录保留；外部电路参数、封装、引脚连接和 PSpice 参数映射见 [vccint-schematic-design-package.md](vccint-schematic-design-package.md)。

## 9. 当前冻结结论

### 可直接用于第一轮仿真

- 12 V nominal、10.8/13.2 V corners。
- 0.85 V output。
- 550 kHz（MSEL1 引脚配置；PMBus 可改写）。
- 0.27 µH per phase。
- 50 A、60 A steady-state。
- LT-001、LT-003、LT-004 load steps。
- COUT-A 2.2 mF nominal with ≥1.5 mF effective capacity.
- COUT-B 3.3 mF nominal with ≥2.2 mF effective capacity.
- ±10% inductor/DCR mismatch stress scan.

### 仍需最终料号或官方规格确认

- 服务器实际 12 V operating specification。
- XCZU15EG 实际 VCCINT typical/peak current from Vivado/XPE and workload.
- Output capacitor part number, effective capacitance, ESR, ESL, ripple rating.
- Inductor part number, DC-bias curve, saturation current, DCR and thermal rating.
- Exact `COMPENSATION_CONFIG` and MSEL resistor values.
- PMBus addresses and NVM initialization sequence.
- OCP/OVP/UVP exact thresholds.
- Final transient acceptance limits and recovery-time requirement.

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
