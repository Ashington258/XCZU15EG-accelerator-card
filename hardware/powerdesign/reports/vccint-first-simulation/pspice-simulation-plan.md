# VCCINT PSpice 仿真计划

| 字段 | 内容 |
|---|---|
| 类型 | simulation plan |
| 对象 | XCZU15EG `-1` VCCINT，`2 × TPS546D24A` 两相 stack |
| 设计基线 | 12 V（仿真角 10.8 / 12.0 / 13.2 V）→ 0.85 V，**550 kHz**（MSEL1 引脚配置，COMPENSATION_CONFIG #18），0.27 µH/相，50 A / 60 A；COUT-A / COUT-B |
| PSpice 环境 | Cadence **PSpice for TI 23.1.0**（`C:\Cadence\PSpiceTI\tools\bin\pspice.exe`，Windows） |
| 依据 | [VCCINT 设计输入冻结表](../../vccint-design-inputs.md)、[VCCINT 原理图设计包](../../vccint-schematic-design-package.md) 第 9 节、[计算器结果](../../calculator-results/vccint-calculator-results.md)、[仿真报告 v0.2](report_zh.md) |
| 日期 / 状态 | 2026-12-23 / 原厂两相稳态工程求解完成，VCCINT 工况尚未验证 |

## 1. 环境预检（2026-12-23，本机实测）

| 检查项 | 结果 | 结论 |
|---|---|---|
| PSpice 安装 | **PSpice for TI 23.1.0**（30 Jan 2024），`C:\Cadence\PSpiceTI` | 可用 |
| 命令行启动 | `pspice.exe /r <file.cir>` 可加载并运行；`pspice.exe -b ...` 不是批处理选项（直接返回 -1）；`/r` 会打开 PSpice GUI 窗口并在结束后保持打开 | 自动化方式：`/r` 启动 → 轮询 `.out`/`.json` → 结束进程 |
| 输出文件 | `<case>.out`（文本日志）、`.json`（求解状态）、`.dat`（二进制波形）、`.csd`（`.PROBE/CSDF` 时的 ASCII 波形） | 用 `.PROBE/CSDF` 导出可解析的文本波形 |
| 普通网表 | RC 瞬态测试 `Total job time = 0.00 s`，`JOB CONCLUDED` | PSpice 引擎正常 |
| TI 加密模型（示例） | PSpice 自带 TI 示例 `LMZM23601_PSPICE_TRANS` 网表可正常求解（`SimSrvr` 持续计算，无崩溃） | 本机支持 TI 加密模型 |
| TI 加密模型（TPS546D24A） | `.LIB` 可被读取：生成 `TPS546D24A_TRANS.ind`（94 项索引），网表读取/检查无错误（`Circuit read in and checked, no errors`，导入模型被识别）；**但**实例化 `TPS546D24A_TRANS` 后，`SimSrvr`（orSimSetup64）在开始分析后崩溃：`ACCESS_VIOLATION`，`orPSP_ENG64.dll` 的 `SMIErrorDisplay`（栈：`PSpiceDoAnalysis` → `PSpiceResume` → `SetAppendDatMode` → `SMIErrorDisplay`），生成 `%TEMP%\orSimSetup*\crashdump.dmp` | **执行前必须先解决**（见 §8 R-1） |
| 试过的参数组合 | `PINSTRAP=0` 默认参数、仅覆盖 `FREQUENCY/VOUT_COMMAND/TON_RISE`、加 `STEADY_STATE` 全局参数、加 `ADVCONV`/`ITL` 选项、斜坡 VIN/EN 源 | 均在分析阶段崩溃（读取阶段无错误） |
| 模型说明（LIB 头） | 模型为 2019-12-17 / PSpice 16.6 / Final 1.00；不建模 `COMPENSATION_CONFIG` 的 MSEL1 引脚位、`VOSL`/`VOUT_MAX`/`VOUT_MIN` 的 VSEL 引脚位、`SLAVE_ADDRESS`（ADRSEL）、工作/关断电流、温度相关特性；PMBus 未实现（用参数替代） | 参数化仿真可行，但效率/温升只能估算 |

> **复核结果**　上表崩溃仅在早期手写网表复现。相同版本的模型通过 Capture 校验后，原厂两相工程完成偏置点求解并进入瞬态分析。不能据此认定 23.1 与该模型不兼容。原始崩溃转储已清理，无法从旧栈确定唯一原因。见 §6。

## 2. 仿真目标

1. **确认 550 kHz、0.27 µH、COUT-A/B 的稳态性能**：输出电压、开关频率、各相电流、纹波、相位交错和均流。
2. **验证启动和预偏置启动**：3 ms 软启动（`TON_RISE=3M`）、单调性、过冲、PGOOD 时序。
3. **验证负载阶跃**：LT-001 ~ LT-006，检查过冲/下冲、恢复时间和是否误触发保护。
4. **验证保护行为**：OCP、OVP、UVP、EN 关断与重启。
5. 比较两组参数化补偿与电容方案，保留无主控启动的 #18 默认配置，待样机验证后冻结。
6. **损耗估算**：由 Pin − Pout 估算两相器件损耗（模型无温度特性，仅作估算）。

不在本轮范围：PCB 寄生/远端采样走线精细模型、热网络、PMBus 数字时序、磁件饱和的非线性模型（后续与样机验证）。

## 3. 测试平台（testbench）

### 3.1 拓扑

按数据手册 Figure 8-11（两相应用）和 [VCCINT 引脚连接表](../../../schematic/vccint/vccint-pin-connections.csv) 搭建：

- **U1（master，PHASE=0）**：`GOSNS_SLAVE` 接 GND（经 49.9 Ω），`VOSNS` 接负载端电压经 49.9 Ω，`VOSNS–GOSNS` 间 100 pF。
- **U2（slave，堆叠配置产生 180° 交错）**：`GOSNS_SLAVE` 经 10.0 kΩ 接 `BP1V5_U2`；`VOSNS` 悬空；`VSEL/ADRSEL/MSEL1` 接 PGND；`MSEL2` 经 0 Ω 接 PGND thermal pad。
- **共用**：`VSHARE`（两器件互连，各 33 pF 到 AGND）、`SYNC`、`BCX_CLK`、`BCX_DAT`、`EN/UVLO`、`PMBUS_DATA/CLK`（4.7 kΩ 上拉到 3.3 V）、`SMB_ALERT`、`PGOOD`（10 kΩ 上拉到 VDD5）。
- **每相**：PVIN 4 × 22 µF + 2 × 10 nF + 0.1 µF（1210/0402）；AVIN 10 Ω + 1 µF；VDD5 4.7 µF；BP1V5 2.2 µF（只接 DRTN）；BOOT 0.1 µF + 0 Ω；SW 吸收 1 nF + 1 Ω；L = 0.27 µH（含 DCR，按料号设定）；PGND/PAD 接地。
- **输出**：COUT bank + ESR/ESL（COUT-A：4 × 470 µF 聚合物 + 8 × 47 µF 陶瓷 + 4 × 0.1 µF；COUT-B：6 × 470 µF + 10 × 47 µF）；负载为电流源 PWL（便于 1 µs / 100 ns 阶跃）。
- **输入**：12 V / 10.8 V / 13.2 V 理想电压源 + 输入线阻/感（按需加 10–50 mΩ、10–50 nH 表示母线）。

### 3.2 模型参数（`PINSTRAP=0`，两个实例分别设置；模型 Usage Notes 见 LIB 头）

| 参数 | U1 / U2（COUT-A） | U1 / U2（COUT-B） | 说明 |
|---|---:|---:|---|
| `PINSTRAP` | 0 | 0 | 0 = 用参数（模型不支持 COMPENSATION_CONFIG 的引脚位） |
| `FREQUENCY` | 550K | 550K | 对应 MSEL1 引脚配置 550 kHz |
| `VOUT_COMMAND` | 0.85 | 0.85 | 输出目标 |
| `VOSL` | 0.5 | 0.5 | VOUT_SCALE_LOOP |
| `TON_RISE` | 3M | 3M | 软启动 3 ms（MSEL2 float 档位） |
| `TON_DELAY` | 0.4M | 0.4M | 模型默认，按数据手册启动时序复核 |
| `GMI` / `GMV` | 100U / 100U | 100U / 100U | 跨导 |
| `RVI` | 55K | 55K | 电流环电阻（计算器选定 55 kΩ） |
| `CZI` | 53.28P | 53.28P | 电流环积分电容 |
| `CPI` | 6.4P | 6.4P | 电流环滤波电容 |
| `RINTI` | 800K | 800K | 模型默认 |
| `RVV` | 25K | 30K | 电压环电阻（COUT-A / COUT-B） |
| `CZV` | 500P | 500P | 电压环积分电容 |
| `CPV` | 25P | 18.75P | 电压环滤波电容 |
| `CSGAIN` | 6.155M | 6.155M | 电流采样增益 |
| `IOUT_OC_FAULT_LIMIT` | 52 | 52 | A（MSEL2 float 档位；按最终规格复核） |
| `IOUT_OC_WARN_LIMIT` | 40 | 40 | A |
| `PHASE` | U1=0，U2=180 | U1=0，U2=180 | 180° 交错（SYNC 为输入时生效；模型说明） |
| `FAULT_IGNORE` | 0 | 0 | 做保护仿真时不忽略故障；稳态可先设 1 便于收敛后再设 0 |

> 550 kHz pin-strap #18（ILOOP 5、VLOOP 2）是引脚默认行为，模型不支持其引脚位，因此统一用上表的参数化补偿（即 550 kHz 的 PMBus 优化值）仿真；如需评估 pin-strap #18 的保守性，需在后面的样机或新版本模型中复核。

### 3.3 求解设置

- 稳态/负载阶跃：设 `STEADY_STATE=1` 并使用适当的初始条件（`VOUT≈0.85 V`、`VSHARE` 等）跳过 3 ms 启动，见模型说明 C.2。
- 启动/预偏置启动：`STEADY_STATE=0`，从 VIN/EN 斜坡或阶跃开始。
- 最大步长：稳态纹波和阶跃边缘 `tmax = 10–20 ns`（550 kHz 周期 1.818 µs）；长启动仿真可用 `tmax = 50 ns`，收敛困难时再收紧。
- 选项（TI 生成网表所用，参考 LMZM23601 示例）：`.OPTIONS ADVCONV`、`.OPTIONS ABSTOL=10n ITL1=1000 ITL2=400 ITL4=400`。
- 波形：`.PROBE/CSDF V([...]) I(...)`（输出 ASCII `.csd`，便于后处理）；GUI 查看用 `.dat`。
- 关键探针：`VOUT`、`SW1/SW2`、`I(L1)/I(L2)`、`VSHARE`、`V(PGOOD)`、`V(VDD5)`、`V(BP1V5)`、`I(VIN)`、`V(EN)`、`V(PVIN)`（引脚处）。
- 每次仿真保存：`.cir`、`.out`、`.csd`、模型库版本、运行时间。

## 4. 工况矩阵

完整矩阵见 [data/pspice_case_matrix.csv](data/pspice_case_matrix.csv)（44 个工况，`priority` 列 P0 = 必须先过，P1 = 主工况，P2 = 补充）。按优先级分成 4 批：

### 批次 1：冒烟与稳态（SIM-000 / 002 / 003）

| 用例 ID | 条件 | 目的 |
|---|---|---|
| P0-000 | 12 V，50 A，COUT-A，稳态 | testbench 冒烟：Vout≈0.85 V、fsw=550 kHz、SW1/SW2 相差 180°、VSHARE 正常、PGOOD 高 |
| P2-012-50A-A | 12 V，50 A，COUT-A | 稳态纹波、相电流（目标 25 A/相、纹波 5.32 A p-p、峰值 27.66 A） |
| P2-012-60A-A | 12 V，60 A，COUT-A | 稳态纹波、相电流（30 A/相、峰值 32.66 A、RMS 30.04 A） |
| P2-012-60A-B | 12 V，60 A，COUT-B | 同上，比较 COUT-B |
| P2-108-60A-A/B | 10.8 V，60 A，COUT-A/B | 输入低压角：VIN 纹波、相位、Vout 调整 |
| P2-132-60A-A/B | 13.2 V，60 A，COUT-A/B | 输入高压角：纹波/开关节点 |

### 批次 2：启动与预偏置（SIM-001 / 005）

| 用例 ID | 条件 | 目的 |
|---|---|---|
| P1-012-0A-A | 12 V，空载/轻载，COUT-A，`STEADY_STATE=0` | 软启动 3 ms、单调性、过冲、PGOOD 延迟、SW 振铃 |
| P1-012-50A-A / P1-012-60A-A | 12 V，50 A / 60 A，COUT-A | 带载启动 |
| P1-108-60A-A / P1-132-60A-A | 10.8 V / 13.2 V，60 A，COUT-A | 输入角启动 |
| P1-012-50A-B | 12 V，50 A，COUT-B | COUT-B 启动（更长充电时间） |
| P5-030/040/060 | 12 V，预偏置 0.3 / 0.4 / 0.6 V，空载，COUT-A | 预偏置启动：单调、不倒灌、不 OV |

### 批次 3：负载阶跃与均流（SIM-004 / 006）

| 用例 ID | 阶跃 | 条件 | 目的 |
|---|---|---|---|
| P4-LT001-A/B | 50 → 60 A / 1 µs | 12 V，COUT-A/B | 标称阶跃：偏差/恢复 |
| P4-LT002-A/B | 60 → 50 A / 1 µs | 12 V，COUT-A/B | 卸载 |
| P4-LT003-A/B | 40 → 60 A / 1 µs | 12 V，COUT-A/B | 33% 阶跃压力 |
| P4-LT004-A/B | 30 → 60 A / 100 ns | 12 V，COUT-A/B | 快速边沿压力 |
| P4-LT005-A/B | 0 → 60 A / 1 µs（启动完成后） | 12 V，COUT-A/B | 输出电容/恢复压力 |
| P4-LT006-A | 50 ↔ 60 A，100 kHz × 10 cycles | 12 V，COUT-A | 控制环重复性 |
| P4-LT001-corner | 50 → 60 A / 1 µs | 10.8 / 13.2 V × COUT-A/B | 输入角包络 |
| P6-mismatch-* | 稳态 60 A | L/DCR ±10% 组合（5 组） | 两相不均流校核 |
| P6-interleave | 稳态 60 A | 12 V，COUT-A | 180° 交错、SYNC/BCX 工作 |

### 批次 4：保护与损耗（SIM-007 / 008）

| 用例 ID | 条件 | 目的 |
|---|---|---|
| P7-001 | 12 V，负载升到 110 A 以上 / 短路 | OCP 触发与故障恢复（注意 `IOUT_OC_FAULT_LIMIT=52`） |
| P7-002 | 输出电压被抬到 OV 限值以上 | OVP：关断/保护、PGOOD 拉低 |
| P7-003 | 输出跌到 UV 限值以下 | UVP：关断/恢复 |
| P7-004 | EN 拉低再拉高 | 关断（软停）与重启、PGOOD 时序 |
| P8-001 | 由稳态 12 V 60 A 计算 | Pin−Pout 损耗估算（模型无温度特性，标注估算） |

## 5. 判定标准

| 指标 | 目标（首轮） | 状态 |
|---|---:|---|
| 稳态 VOUT | 0.85 V ± 1%（含纹波前） | preliminary |
| 开关频率 | 550 kHz ± 5% | target |
| 每相电感纹波 | ≈ 5.32 A p-p @ 60 A（计算值） | calculated |
| 输出纹波 | TBD（计算器估算 8.04 mV；暂按 ≤ 1% VOUT 观察） | TBD |
| 负载阶跃偏差 | ±20 mV（暂定，需系统规范确认） | assumed |
| 恢复时间 | ≤ 100 µs 到 ±1% VOUT | assumed |
| 启动 | 单调上升；过冲上限 TBD；PGOOD 在稳压后拉高 | preliminary |
| 均流 | 记录两相电流差；首轮目标 ≤ ±10%（TBD） | assumption |
| OCP / OVP / UVP | 按 `IOUT_OC_FAULT_LIMIT=52`、`VOUT_OV_LIMIT`、`VOUT_UV_LIMIT` 行为验证；无误触发 | preliminary |
| 相位交错 | 180° ± 小偏差 | target |

> 判定门槛（±20 mV、100 µs）是当前工程假设，[vccint-design-inputs.md](../../vccint-design-inputs.md) 第 4 节已标注需与 AMD/系统规范确认。

## 6. 执行顺序

| 步骤 | 内容 | 预计工况数 | 前置条件 |
|---|---|---:|---|
| 0 | **解决模型崩溃**：见 §8 R-1 | — | PSpice for TI 环境 |
| 1 | 批次 1（冒烟 + 稳态） | 1 + 8 | 步骤 0 |
| 2 | 批次 2（启动 + 预偏置） | 6 + 3 = 9 | 批次 1 通过 |
| 3 | 批次 3（负载阶跃 + 均流） | 10 + 2 + 4 + 5 = 21 | 批次 1/2 通过 |
| 4 | 批次 4（保护 + 损耗） | 4 + 1 | 批次 3 通过 |
| 5 | 更新报告、计算器冻结、BOM/原理图参数更新 | — | 全部分析完成 |

### 步骤 0 原厂对照与复现（2026-12-23）

**原厂稳态求解已完成**。12:30:49 至 12:44:14，Solver 1 报告 804.17 s，输出 `JOB CONCLUDED`，Probe 显示 `ORPROBE-3190 Simulation complete`。DAT 为 18,463,197 字节。只确认求解完成，未提取末段波形。OUT 中的初始偏置功率不可用于效率分析。手写网表的单一崩溃诱因仍未隔离。该对照不计入 44 个设计工况。

- `Buck_steady.out` SHA-256 `B2EECAE4FED2AE8C69675BF46DFA5FE73936B88C0C934F39C2EE3B0CF3A217D6`
- `Buck_steady.dat` SHA-256 `F650ED242808A498D87EF16A6A988EEDB6F9D56B8B48ABE79ED7D33DB610A349`
- `Steady_State_2Phase.net` SHA-256 `A90AC1BBC422EBC9FCD596C9318BE0B045AB587CE62D948FFCE1CC9C1C05CC1F`

1. 复制 [TI 两相工程目录](../../resource/TPS546D24A/simulation/slum708/TPS546D24A_PSPICE_2PHASE_TRANS/)，在 Capture 打开副本的 OPJ。库签名日志为 `Signature valid.`，校验前后 LIB 的 SHA-256 均为 `D25D2E36AD42C315D4CABD7CE95C750EA48754ECAC863447CABDB2F9A4FB0B52`。保留 Capture 配套生成的 `.libsig`，未单独验证它对崩溃的影响。
2. 顶部 Active Profile 选 `Steady_State_2Phase-Buck_steady`，打开对应 PAGE1，执行 PSpice → Run。选中工程树里的配置名不保证切换活动配置。检查 `Steady_State_2Phase.net` 和 `Buck_steady/Buck_steady.cir` 是否依次生成。
3. 原厂参考为 12 V → 0.8 V、20 mΩ 电阻负载（额定 40 A）、每相 150 nH / 0.15 mΩ。全局 `STEADY_STATE=1`，两个实例都传 `SS={STEADY_STATE}`、`PINSTRAP=1`、`PHASE=0`、`FAULT_IGNORE=1`。此时频率和相位参数被引脚模式覆盖，不能直接从 `FREQUENCY=550k` 推断实际频率。参考工况不验证保护。
4. 保留本地模型库、`nom_pspti.lib` 和 `nom.lib` 的加载顺序，以及 `ADVCONV`、`FILEMODELSEARCH`、`ABSTOL=1n`、`ITL1/2/4=500/50/40` 和 `.PROBE64`。`.TRAN 0 0.2m 0.19m 15n` 只保存最后 10 µs，前 190 µs 内 DAT 为零字节不能判为失败。
5. 首次建索引出现 `ORPSIM-15423/15422`。`ORPSIM-15195 Model type unknown` 出现在索引日志的 `Mbreakp PMOS_SIMPLE` 附近，随后电路检查通过，GMIN 和电源步进完成，生成 `.1OP`。警告未阻止进入瞬态，尚未查明其对结果的影响。

[prepare_reference.ps1](scripts/prepare_reference.ps1) 用 Capture 生成的网表在工程副本根目录创建独立诊断入口。执行 `powershell -File .\scripts\prepare_reference.ps1 -ProjectDir <工程副本目录> -Stage Reference`，其余阶段替换 `-Stage`。每个阶段单独运行，不覆盖旧输出。脚本只生成文件，需在 PSpice 中运行相应 CIR。

| 阶段 | 相对参考的改动 | 用途 |
|---|---|---|
| Reference | 原样引用 Capture NET，保留原厂求解设置 | 对比独立 CIR 与 Capture 调用路径 |
| Parameters | 两相 `PINSTRAP=0`，U2 `PHASE=0`，由 MSEL2 stack strap 产生 180° 交错，保留 0.8 V / 40 A 与原厂补偿 | 排查参数模式与交错设置，需从 SW 波形确认实际相位 |
| COUT-A / COUT-B | 参数模式，0.85 V / 17 mΩ、270 nH / 1.5 mΩ、等效输出电容、§3.2 补偿、恢复保护 | 仅用于 50 A 工作点调试。保留原厂输入、引脚网络及默认 OV/UV 限值，不能替代最终板级工况 |

若某阶段失败，保留 CIR、NET、OUT、签名日志及该次崩溃记录，回退到上一成功阶段逐项比较。独立入口仅做静态核对，原厂工程的结果不能外推到这些入口。

### P0-000 首选入口 · Capture 工程

1. 用 PSpice for TI 的 **File → Open → Project** 打开 [TPS546D24A_TRANS.opj](pspice/TPS546D24A_TRANS.opj)。原厂工程与设计副本同名，确认路径位于本报告的 `pspice` 子目录。保留同目录的 DSN、OLB、LIB、LIBsig 及整个 `TPS546D24A_TRANS-PSpiceFiles` 文件夹。
2. 展开 **Design Resources → TPS546D24A_TRANS.DSN → Steady_State_2Phase → PAGE1**，双击 PAGE1。若视图空白，使用 **View → Zoom → All**。顶部 **Active Profile** 应为 `Steady_State_2Phase-Buck_steady`。选错时在 Simulation Profiles 下右键该配置选 Make Active。
3. 执行 **PSpice → Run**。稳态分析 300 µs，保存 200–300 µs，最大步长 15 ns。刚开始 DAT 为空时看 Output Window 的进度。用 `JOB CONCLUDED`、非空 DAT 和波形判断运行结果。原厂 Probe 配置保留了 VOUT、负载电流、两相电感电流、SW、SW_P2 和 PVIN。稳态通过后再切换 `Startup_2phase-STARTUP`，该配置从 0 跑到 5 ms，保存全程。
4. 在 [稳态结果目录](pspice/TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady/) 查看 `Buck_steady.out` 和 `Buck_steady.dat`。在 `pspice` 目录执行 `powershell -NoProfile -File .\check_netlist.ps1` 可检查 Capture 生成的稳态 NET，启动配置加 `-Schematic Startup_2phase`。脚本检查参数及实例数量，不判定波形。

工程基于 TI SLUM708 两相拓扑，直接修改了二进制 DSN 副本的属性和缓存。已静态回读两页属性、核对项目引用，并用合成输入测试检查脚本。尚未由 Capture 打开、重建网表或求解该副本。不要从原始 OLB 更新设计缓存，否则可能恢复原厂补偿默认值。

| 项目 | Capture 工程设置 |
|---|---|
| 输入与负载 | 12 V → 0.85 V，`Rload={VOUT/ILOAD}`，50 A 标称即 17 mΩ。启动时负载电流随输出电压变化 |
| 开关与补偿 | 每相 550 kHz、270 nH、1.5 mΩ，`PINSTRAP=0`，U1/U2 `PHASE=0`，由堆叠配置产生 180° 交错、`FAULT_IGNORE=0`，§3.2 的 COUT-A 优化补偿，需以 SW 波形确认相位 |
| 输出电容 | 原图 30 个并联 CESR 支路各设 50 µF / 45 mΩ，合计 1.50 mF / 1.5 mΩ。仅代表有效容量和 ESR，不能据此采购 30 颗电容 |
| 时序与限制 | TON_RISE、TOFF_FALL 均为 3 ms，TON_DELAY 为 0.4 ms。保留原厂输入、使能及部分引脚网络。参数模式不验证 #18 或引脚软启动档位，不能替代无主控冷启动测试 |

### 早期独立 CIR 对照入口

直接打开 [P0-000.cir](pspice/P0-000.cir)。该独立网表从 `nom_pspti.lib` 加载本机 TI 库中的 `TPS546D24A_TRANS`，本机模型哈希与原厂对照一致。无需临时工程或配套 NET。它使用原厂模型的简化接线、理想输入源、合并输入电容、直接供电的 AVIN、参数化补偿和 17 mΩ 电阻负载。电感初值各 25 A，输出电容初值 0.85 V。该用例不验证冷启动、完整板级接线或 #18 引脚补偿。

检查同目录下的 OUT 日志和 CSD 波形。只保存 200–300 µs，建议检查末 20 个周期的 VOUT、SW、SW_P2、I(L1)、I(L2)、PGOOD 和 VSHARE。无输出时先确认任务是否启动，不能将缺少弹窗记为模型崩溃。

## 7. 数据与文件

- 本计划：[pspice-simulation-plan.md](pspice-simulation-plan.md)
- 工况矩阵：[data/pspice_case_matrix.csv](data/pspice_case_matrix.csv)
- 运行后建议目录：`reports/vccint-first-simulation/pspice/<case_id>/`（`.cir`、`.out`、`.csd`），解析后的 CSV 放 `data/`，图放 `figures/`。
- 记录项：PSpice 版本、模型库版本/校验和、日期、`.out` 中 `JOB STATISTICS SUMMARY` 的求解时间、是否收敛。
- 将已完成工况的仿真结果及限制同步到 [report_zh.md](report_zh.md) 和 [report_en.md](report_en.md)，标记为 simulated。

## 8. 风险与待决

| ID | 事项 | 影响 | 处理 |
|---|---|---|---|
| R-1 | 早期手写网表触发 `SMIErrorDisplay` ACCESS_VIOLATION | 独立网表尚未验证 | 保留 Capture 生成的原厂工程作为对照，按 §6 分阶段定位 |
| R-2 | 模型不支持 COMPENSATION_CONFIG 的 MSEL1 引脚位、VSEL/VOSL 引脚位、ADRSEL 地址 | pin-strap #18 本身无法在模型中直接验证 | 用 550 kHz 参数化补偿（PMBus 值）仿真；pin-strap #18 作为上电默认值另行样机确认 |
| R-3 | 模型无温度/工作电流/效率特性，PSpice 结果不代表热性能 | 损耗/温升只能估算 | 用 Pin−Pout 做损耗估算，标注 model-limited；热性能留给 EVM/样机 |
| R-4 | 3 ms 启动 + 550 kHz 开关 → 瞬态步数多，单次仿真时间长 | 40 个工况耗时 | 先用 `STEADY_STATE=1` + IC 做稳态/阶跃；启动仅在需要时跑；必要时缩短启动测试（例如 TON_RISE=1 ms 做机理检查，最终用 3 ms） |
| R-5 | 输出电容/电感最终料号未定（ESR/ESL/DC bias/饱和/非线性） | 仿真精度受限 | 先用本文件电容 bank 与 0.27 µH 标称 + 合理 DCR/ESR，料号确定后更新 |
| R-6 | 判定门槛（±20 mV、≤100 µs、纹波、均流）仍为 assumed | 无法给出最终 pass/fail | 与系统/AMD 规范确认后更新 §5 |

## 9. 首轮设计取值（工程假设）

- 保留 550 kHz 无主控上电和 #18 默认补偿要求。参数模式比较两组优化值，不能证明 #18 的动态性能。样机断开主控，冷启动复测稳态与负载阶跃。
- COUT-A 作为对照，COUT-B 优先用于瞬态评估。按计算器保守输入取有效容量 1.50 / 2.20 mF、整组 ESR 1.5 mΩ，首轮忽略 ESL。计算器预测 10 A 阶跃偏差分别为 24.6 / 20.2 mV，两者均未证明满足 20 mV。选料后补入偏压、温度及寄生参数。
- 每相 270 nH、DCR 1.5 mΩ（选型上限），优先 Isat ≥45 A、Irms ≥35 A。60 A 均流时按 30 A/相估算铜损为 1.35 W/相，选型时优先降低 DCR。±10% 失配作为压力测试。
- 稳态取末尾连续 20 个完整周期，平均电压 0.8415–0.8585 V，峰峰纹波 ≤8.5 mV。均流按各相平均值相对两相平均的偏差 ≤10% 筛查。以相邻上升沿测频率及相差，目标 550 kHz ±5%、180° ±10°。
- 50 ↔ 60 A / 1 µs 在负载端记录相对 0.85 V 的最大绝对偏差，初筛 ≤20 mV。从边沿结束计时，100 µs 内回到 ±8.5 mV 且连续保持 10 个周期。更大阶跃单列压力结果。以上门槛用于方案筛选，整板验收仍须核对 AMD 供电范围和系统预算。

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

In the PSpice model, U1/U2 `PINSTRAP=0`, `PHASE=0` and explicit compensation are diagnostic model controls. The stack strap selects the 180deg interleave. They do not replace board MSEL1/MSEL2, BCX or pin-strap behavior. P0-001 changes only the MSEL2 stack configuration. Compensation and magnetics remain unfrozen until it passes.