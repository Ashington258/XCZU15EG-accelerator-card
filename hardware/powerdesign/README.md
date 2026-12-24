# 电源设计（Power Design）

## VCCINT 仿真入口

| Capture 工程 | 稳态工况 | 用途 |
|---|---|---|
| [TI 官方例程](sim/ti-reference/TPS546D24A_TRANS.opj) | 12 V → 0.8 V，40 A | SLUM708 原始 DSN，历史稳态运行已完成，保留作对照 |
| [VCCINT 自研工程](sim/vccint/TPS546D24A_TRANS.opj) | 12 V → 0.85 V，17 mΩ，标称 50 A | 日常修改与仿真，550 kHz/相，270 nH/相，COUT-A。最近一次初始偏置点未收敛 |

在 PSpice for TI 23.1 中使用 **File → Open → Project**，按上表选目录。两个工程保留同名 OPJ 和 DSN，一次只打开一个。确认根原理图为 `Steady_State_2Phase`，活动配置为 `Steady_State_2Phase-Buck_steady`，执行 **PSpice → Run**。启动分析另选 `Startup_2phase-STARTUP` 并切换根原理图。

稳态输出在各自工程的 `TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Buck_steady/`。检查本次 OUT 无错误、有 `JOB CONCLUDED`，并确认 DAT 可以读取目标时间段的波形。自研工程生成 NET 后可运行 [check_netlist.ps1](sim/vccint/check_netlist.ps1) 检查参数。

[历史结果与报告](reports/vccint-pspice-simulation/) 独立于工程。该报告下的原始波形 `raw/ti-reference/`、`raw/p0-000/` 和原始 TI 发布包 `resource/archives/slum708.zip` 仅保存在本机，不随 Git 同步。

## 2026-12-24 工作记录

- 将 TI SLUM708 和自研工程统一到 `sim/`，保留各自的稳态与启动配置。清理重复工程和独立诊断入口，修正官方配置的网表文件名。旧目录已在本机仓库外归档，166 个文件逐一通过 SHA-256 校验。
- 现场处理打印机进程干扰后，PSpice 已能启动并读入电路。自研稳态分析仍在初始偏置点中断，尚无有效的新波形。迁移后已核对工程引用和迁移前生成的自研 NET，尚未重新求解。
- 相对 [P0-000 网表](reports/vccint-pspice-simulation/att_002_capture.net)，自研工程将 U1 MSEL2 悬空、U2 MSEL1 接地，模型保留 `PINSTRAP=0` 和 `PHASE=0/180`。这两处引脚变化尚不能解释此前的均流异常。
- 下次先验证偏置点收敛，单独试验 `PTRANABSTOL=1e-5` 和 `PTRANVNTOL=1e-4` 这组伪瞬态判据。稳态配置仍保留原值。求解完成后再检查 VOUT、两相电感电流和 PGOOD。

## 方案概要

- [XCZU15EG 电源域配置结论](xczu15eg-power-domain-conclusion.md)
- [电源域规划与执行顺序](power-domain-plan.md)
- [VCCINT 设计计划](vccint-design-plan.md)
- [VCCINT 第一轮设计输入冻结表](vccint-design-inputs.md)
- [VCCINT TI 计算器回填结果](calculator-results/vccint-calculator-results.md)
- [VCCINT 外部电路与原理图设计包](vccint-schematic-design-package.md)（外部参数、引脚连接、封装、配置码和仿真参数映射）
- [TPS546D24A 两相堆叠引脚配置与原理图设计指南](tps546d24a_pin_configuration_guide_zh.md)（逐引脚定义、TI 参考设计引导和本项目 U1/U2 目标连接）
- [VCCINT PSpice 仿真计划](reports/vccint-first-simulation/pspice-simulation-plan.md)（PSpice for TI 23.1 环境预检、测试平台、工况矩阵）
- [VCCINT 第一轮两相 Stack 仿真报告](reports/vccint-first-simulation/report_zh.md)
- [VCCINT 两相稳态 PSpice 仿真核对报告（P0-000）](reports/vccint-pspice-simulation/vccint_pspice_simulation_report_zh.md)（求解完成，稳压和均流未通过）
- [VCCINT BOM](../bom/vccint-bom.csv)
- [VCCINT 引脚连接表](../schematic/vccint/vccint-pin-connections.csv)
- [TPS74901 与低噪声 LDO 选型](resource/TPS74901/README.md)
- [PCIe 与光模块 MGT 电源链分析](mgt-power-chain-analysis.md)

XCZU15EG 采用“高电流核心电源 + 专用 MPSoC PMIC”的架构。VCCINT 由两颗 TPS546D24A 堆叠供电，TPS6508640 负责其余低、中电流电源域和系统时序。

| 电源域 | 目标电压 | 方案 | 规划要点 |
| --- | --- | --- | --- |
| VCCINT（PL/核心主电源） | 0.85 V，最终值按器件电源表确认 | 2 × TPS546D24A 堆叠 | 两相均流，单颗 40 A 级别，总能力 80 A 级别，按热和瞬态降额 |
| 其余 MPSoC 电源域 | 以 XCZU15EG 电源表为准 | TPS6508640 | 使用匹配的 OTP/预编程版本，逐路核对电压、电流、时序和 PG |
| 外部存储器、收发器及接口辅助电源 | 由实际器件确定 | TPS6508640 可用输出或独立负载点 | 不得默认占用 PMIC 输出，需做完整负载预算 |

## 推荐连接关系

```text
12 V 输入
  ├─ 输入保险/热插拔/浪涌和 EMI 滤波
  ├─ TPS546D24A #0 ─┐
  │                  ├─ VCCINT 0.85 V，两相堆叠输出
  └─ TPS546D24A #1 ─┘

12 V 输入 ── TPS6508640 ── XCZU15EG 其余电源域
```

### VCCINT 主电源

- 两颗 TPS546D24A 必须按数据手册的 stack、current sharing、相位交错、地址和 PMBus 配置要求连接，不能把两个独立输出直接并接。
- 采用一个共同的 VOUT 和差分远端采样点。远端采样应放在 XCZU15EG 负载端，回路避开大电流开关节点。
- 每相单独配置输入旁路、电感和输出电容，功率回路尽量短且对称。两颗器件应靠近 VCCINT 负载区，底部散热焊盘和铜箔按热仿真及实测校核。
- 先按 50–60 A 连续、负载阶跃和启动预偏置条件设计。80 A 是器件级别的理论总能力，不能直接作为 PCB 或整卡连续额定值。
- PMBus 需要引出 SDA、SCL、地和可选告警/控制信号。建议保留独立调试连接器或测试焊盘，并为每颗器件预留可验证的地址和 MSEL 配置。

### TPS6508640 辅助电源

TPS6508640 负责辅助电源和时序，但 Power Tree 不能只画出 PMIC 本体。米联客参考设计表明，以下二级电源也需要显式画出：

- PL DDR 的 TPS51200 类 VTT/VREF 终端器件。
- DDR4 的 2.5 V VPP 电源。若 PMIC 输出能力或 OTP 映射不满足，增加独立 2.5 V 稳压器。
- MGT 的 0.9 V、1.2 V 和 1.8 V 低噪声支路。参考设计采用降压前级加低噪声 LDO，只有启用对应 MGT 资源时才装配。
- VCCADC 1.8 V 和 VREFP 1.25 V 的 System Monitor 小电源。
- 不同 VCCO bank 的独立电源和必要的负载开关。

先锁定 XCZU15EG 对应的 TPS6508640 预编程型号和输入电压范围，再分配每个降压、LDO、负载开关和 VTT 输出。
- 由 TPS6508640 产生的 PG、EN、RESET/中断信号应与 XCZU15EG 的 POR、PS、复位和系统控制逻辑建立明确关系。
- TPS6508640 的 I²C 总线与 TPS546D24A 的 PMBus 分开布线和寻址。若系统控制器需要访问两条总线，应在原理图上明确主控、上拉电压、地址和故障隔离方式。
- 对所有未使用输出按数据手册要求处理，不能悬空或自行短接。

## 时序和保护策略

1. 板级输入稳定后，先满足 TPS6508640 的 VIN、使能和预设启动条件。
2. TPS6508640 先建立 XCZU15EG 所需的辅助电源，再按器件电源表释放相关 PG/EN。
3. TPS546D24A 的启动条件、软启动、VOUT、OV/UV、OCP 和 PMBus 默认值必须在上电前固定，并确认与 XCZU15EG 的 VCCINT 上电窗口匹配。
4. 所有关键电源的 PG 进入系统级复位/故障逻辑。任一核心电源欠压或过流时，禁止继续释放 FPGA/MPSoC 复位。
5. 关断顺序应按照 XCZU15EG 数据手册和实际负载依赖关系验证，不能只依赖器件的默认关断顺序。

## 设计输出和验证清单

- [ ] 根据 XCZU15EG 电源表完成各电源域的典型、峰值和启动电流预算。
- [ ] 锁定 TPS6508640 的具体 OTP/预编程版本，并逐项核对输出映射。
- [ ] 完成 TPS546D24A 两相 stack、均流、相位、PMBus 地址和 MSEL 原理图。
- [ ] 使用 TI 设计工具和数据手册确定电感、开关频率、补偿、输入/输出电容和电流限制。
- [ ] 完成 VCCINT 负载端差分采样、铜箔、过孔、热焊盘和散热器设计。
- [ ] 输出上电、掉电、复位和故障时序图。
- [ ] 在样机上验证启动波形、负载阶跃、纹波、均流、PMBus 遥测、过流保护和热裕量。
- [ ] 对 PMBus 和 TPS6508640 I²C 分别验证地址冲突、上拉、电平、总线恢复和掉线行为。

## 参考资料

- [TPS546D24A 产品页](https://www.ti.com/product/TPS546D24A)
- [TPS546D24A 数据手册](https://www.ti.com/lit/gpn/TPS546D24A)
- [TPS650864 产品页](https://www.ti.com/product/TPS650864)
- [TPS544C25EVM-681 评估板](https://www.ti.com/tool/TPS544C25EVM-681)
- [PMP12004-HE 参考设计](https://www.ti.com/tool/PMP12004-HE#design-products)
- 本地资料笔记：[resource/设计资料.md](resource/设计资料.md)
