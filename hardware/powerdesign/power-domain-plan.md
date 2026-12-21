# XCZU15EG 电源域规划

> 官方电源域与电压结论见 [xczu15eg-power-domain-conclusion.md](xczu15eg-power-domain-conclusion.md)。

## 目的

在锁定原理图之前，先明确 XCZU15EG 每个电源域的电压来源、时序责任、负载对象和验证方法。当前输入为 12 V，器件为 XCZU15EG `-1`，VCCINT 按 0.85 V、50–60 A 连续设计点规划。DDR 颗粒确定为 **Micron MT40A1G16TB-062E:F DDR4 x16**。

## 当前供电责任

| 电源域类别 | 代表电源 | 当前供电器件 | 状态 |
| --- | --- | --- | --- |
| PL/核心高电流 | VCCINT | 2 × TPS546D24A 堆叠 | 已确定为 0.85 V，按 50–60 A 连续设计点 |
| BRAM 核心 | VCCBRAM、VCCINT_IO | VCCINT 主电源分支 | 0.85 V，VCCINT_IO 必须连接到 VCCBRAM，分支处独立去耦和过滤 |
| PS 核心 | VCC_PSINTLP、VCC_PSINTFP、VCC_PSINTFP_DDR | VCCINT 主电源分支 | 0.85 V，VCC_PSINTFP_DDR 必须连接到 VCC_PSINTFP |
| PS 辅助与监测 | VCC_PSAUX、VCC_PSADC、VCC_PSDDR_PLL | TPS6508640 1.8 V 输出组 | 1.8 V，按 AMD 要求过滤 |
| PS PLL | VCC_PSPLL | TPS6508640 1.2 V 输出组 | 1.2 V，独立测试点和过滤 |
| PS MGT | VPS_MGTRAVCC、VPS_MGTRAVTT | TPS6508640 或独立低噪声后级 | 0.85 V / 1.8 V，按 MGT 使用和噪声要求确认 |
| PL 辅助 | VCCAUX、VCCAUX_IO | TPS6508640 1.8 V 输出组 | 1.8 V，VCCAUX_IO 必须连接到 VCCAUX |
| PL I/O | 各 VCCO_PL bank | TPS6508640 输出或独立负载点 | 电压由 PCIe、以太网和扩展 IO 接口决定，每个电压独立成轨 |
| PS MIO I/O | VCCO_PSIO | TPS6508640 输出或独立负载点 | 由 MIO 外设电平决定 |
| PL DDR4 | VCCO、VDDQ、VPP、VTT、VREF | DDR_1V2 + 独立 TPS51200 + 2.5 V VPP 电源 | VDD/VDDQ = 1.2 V，VPP = 2.5 V，PL_DDRVTT/PL_VTTREF = 0.6 V nominal |
| PS DDR4 | VCCO_PSDDR、VDDQ、VPP、VTT、VREF | TPS6508640 DDR 电源组或独立负载点 | VCCO_PSDDR = 1.2 V，颗粒 VDD/VDDQ = 1.2 V，VPP = 2.5 V，PS DDR VTT/VREF 单独核算 |
| PL MGT | VMGTAVCC、VMGTAVTT、VMGTVCCAUX、VMGTAVTTRCAL | 12 V→约 1.26 V Buck + 两路低噪声后级 + 1.8 V 过滤支路 | 0.9 V / 1.2 V / 1.8 V / 1.2 V，首版按 0.9 V/4 A、1.2 V/4 A 级能力预留，最终由 Vivado/XPE 校核 |
| 系统监测 | VCCADC、VREFP | 1.8 V 低噪声电源 + 1.25 V 精密参考 | 不能在 Power Tree 中省略，按 System Monitor 使用情况确认 |
| PCIe / 光模块供电 | 3V3_OPT、模块管理电源 | TPS6508640 3.3 V 输出或独立 12 V→3.3 V Buck，再接 eFuse/负载开关 | SFP/QSFP 类模块通常需要 3.3 V，热插拔限流和 PG 按模块数据手册确认 |

## 已锁定的设计输入

1. XCZU15EG 使用 `-1` 速度等级，核心电压按 0.85 V 设计。
2. DDR 颗粒为 Micron **MT40A1G16TB-062E:F**，DDR4 x16，VDD/VDDQ 按 1.2 V，VPP 按 2.5 V。
3. 板级主输入为 12 V。
4. 两颗 TPS546D24A 负责核心 0.85 V 主电源。
5. TPS6508640 负责辅助电源、PG/EN 和系统时序，实际 OTP 输出映射仍需与 TI 资料核对。

## 仍需补齐的输入

1. XCZU15EG 的完整封装型号。
2. PCIe、以太网、扩展 IO、时钟和收发器使用的 I/O bank。
3. 每个 VCCO bank 的目标电压。
4. DDR4 颗粒数量、PS DDR/PL DDR 拓扑和每个接口的终端电流。
5. TPS6508640 的完整料号、OTP 配置和输出映射。
6. 板级上电、复位、POR、PS_POR_B、PL 复位和系统控制器之间的关系。

## 推荐的电源树结构

```text
12 V 输入
├─ 输入保护、热插拔/限流、浪涌和 EMI 滤波
├─ 2 × TPS546D24A 堆叠
│  └─ VCCINT，目标 0.85 V，暂按 50–60 A 连续设计
└─ TPS6508640 / 独立低噪声负载点
   ├─ PS 辅助、ADC 和 DDR PLL：1.8 V
   ├─ PS PLL：1.2 V
   ├─ PL 辅助和辅助 I/O：1.8 V
   ├─ PS MIO / PL I/O bank 电源：按接口电平
   ├─ DDR4 VDD/VDDQ：1.2 V
   ├─ PS DDR VPP：2.5 V
   ├─ PL DDR VPP：2.5 V
   ├─ PS DDR VTT/VREF：独立 DDR 终端电源组
   ├─ PL DDR VTT/VREF：TPS51200，0.6 V nominal
   ├─ MGTAVCC：0.9 V，必要时采用独立降压 + 低噪声 LDO
   ├─ MGTAVTT：1.2 V，必要时采用独立低噪声 LDO
   ├─ MGTAVCCAUX：1.8 V，独立过滤
   └─ VCCADC / VREFP：1.8 V / 1.25 V，按 System Monitor 配置
```

## 规划原则

- VCCINT 只由 TPS546D24A 堆叠电源提供，TPS6508640 不与其并接。
- 每个 XCZU15EG 电源域必须有唯一的供电来源、明确的 PG/故障来源和可测量测试点。
- I/O 电源按 bank 分配。不同电压的 bank 不能共用同一条 VCCO。
- DDR4 不能只看 VCCO_DDR。MT40A1G16TB-062E:F 的 VDD/VDDQ 为 1.2 V，VPP 为 2.5 V。VTT 和 VREF 需要按 DDR4 规范及 AMD PS/PL DDR 拓扑实现，VTT/VREF nominal 为 0.6 V，终端电流和控制器选型单独核算。
- 低噪声模拟/PLL/MGT 电源需要核对滤波和布局要求，不能仅凭额定电流合并到普通数字电源。PCIe 和光口启用后，MGT 电源应预留低噪声后级位置，但不预先固定 TPS74901。
- TPS74901 是 3 A source-only 低噪声 LDO，可由 TPS7N49、TPS7A84A 或小电流场景的 TPS7A91/TLV759P 参与成本和性能比较。
- TPS51200 用于 DDR4 VTT/VTTREF 终端。TPS74901、TPS7N49 和普通 LDO 都不能替代 DDR VTT 的 source/sink 终端功能。
- TPS6508640 的高电流 Buck 控制器需要外部上下 MOSFET。参考网表中的 Q1/Q2/Q3 为 `CSD87381P`，这些 MOSFET 属于 PMIC Buck 功率级，不能省略后直接让 TPS6508640 工作。
- TPS546D24A 的 PMBus 与 TPS6508640 的 I²C 分开规划地址、上拉和调试接口。

## 执行顺序

采用并行路线推进，避免两个极端。不要等所有负载电流都测出来才开始 VCCINT，也不要在电源域未锁定前把 TPS6508640 的 OTP 输出映射定死。

### 阶段 1：建立电源域约束表

XCZU15EG `-1`、12 V 输入和 MT40A1G16TB-062E:F DDR4 已经锁定。现在只需要补齐封装、I/O bank、电压和时序依赖，确定 TPS6508640 需要覆盖哪些域，以及哪些域必须使用独立稳压器。

### 阶段 2：并行完成 VCCINT 两颗 TPS546D24A 的初版设计

输入已经按 12 V 确定，可以立即使用 SLURB01、SLUC686 和两相瞬态模型完成开关频率、电感、输出电容、补偿、软启动、OCP、PMBus 和 stack 连接的初版设计。负载未知时采用 50–60 A 连续设计点，并用负载阶跃场景覆盖启动和动态裕量。

具体任务、输出物和评审门槛见 [VCCINT 设计计划](vccint-design-plan.md)。第一轮输入边界见 [VCCINT 第一轮设计输入冻结表](vccint-design-inputs.md)。

### 阶段 3：根据已确定的电源域配置 TPS6508640

现在可以开始将 1.8 V、1.2 V、DDR4 1.2 V/2.5 V 以及部分 I/O 电源映射到 TPS6508640 的候选输出，随后核对实际 OTP 版本、每路电流、PG/EN 和上电顺序。若输出数量、电流或噪声指标不足，应加入独立负载点，而不是强行复用 PMIC 输出。

### 阶段 4：合并时序和系统接口

将 VCCINT 的 PGOOD、TPS6508640 的 PG/FAULT、PS/PL 复位和系统控制器合并成完整时序图，同时分开 PMBus 和 I²C 的地址、上拉和测试接口。

### 阶段 5：仿真、原理图和样机验证

先完成两相 VCCINT 的瞬态和热设计，再完成辅助电源时序仿真和原理图审查。样机阶段验证启动、纹波、负载阶跃、均流、遥测、保护和温升。

## 定版前检查表

- [x] 从 AMD 官方电源表提取 XCZU15EG 全部电源域和推荐电压。
- [ ] 根据封装和接口使用情况完成 VCCO bank 表。
- [x] 完成 DDR4 基本电源域：VDD/VDDQ 1.2 V、VPP 2.5 V、VTT/VREF 0.6 V nominal。
- [ ] 根据 PS DDR/PL DDR 拓扑完成 DDR 终端电流和控制器分配。
- [ ] 将每路典型、峰值、启动和关断电流填入功耗预算。
- [ ] 将每个电源域映射到 TPS6508640 的实际输出或独立稳压器。
- [ ] 校核 TPS6508640 OTP 配置与输出映射。
- [ ] 输出完整上电/掉电/复位时序图。
- [x] 更新 [Power Tree](Power_Tree_XCZU15EG.drawio) 中已确定的核心域和 DDR4 电源项。
- [ ] 根据 I/O bank 和 TPS6508640 OTP 映射更新剩余 TBD 项。
