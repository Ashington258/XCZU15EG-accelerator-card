# TPS546D24A 两相堆叠引脚配置与原理图设计指南

| 字段 | 内容 |
|---|---|
| 文档类型 | 器件引脚配置与原理图设计指南 |
| 文档 ID | `tps546d24a_pin_configuration_guide` |
| 目标对象 | XCZU15EG `-1` VCCINT，2 × TPS546D24A 两相堆叠 |
| 设计目标 | `VIN=12V` nominal，`VOUT=0.85V`，`ILOAD=50A` nominal，`60A` stress，`550kHz`，`270nH/phase` |
| 主要依据 | TI TPS546D24A datasheet revision A，2020-11，工程引脚连接表，TI PSpice reference design |
| 当前状态 | preliminary，原理图连接需按本指南修订后重新生成网表并仿真 |

## 0. 先明确本项目的设计目标

本项目不是两颗独立 Buck 输出的简单并联，而是一个由两颗 TPS546D24A 组成的单输出两相堆叠电源。

```text
12 V input
   ├── TPS546D24A U1 master ── L1 ──┐
   │                                  ├── VCCINT = 0.85 V ── XCZU15EG
   └── TPS546D24A U2 slave  ── L2 ──┘
```

目标设计的关键属性如下。

| 项目 | 目标值 | 证据类别 | 设计含义 |
|---|---:|---|---|
| 输入电压 | 12V nominal，第一轮角点 10.8/13.2V | target / assumed | 两颗器件共用 PVIN 输入，最终范围以服务器电源规格为准 |
| 输出电压 | 0.85V | target | U1 主机负责远端反馈，U2 从机通过堆叠控制跟随 |
| 输出电流 | 50A nominal，60A stress | target / assumed | 两相理想均流约 25A / 30A 每相 |
| 开关频率 | 550kHz | target | U1 MSEL1 采用 26.1kΩ 到 AGND，top resistor open |
| 相位关系 | U1 = 0°，U2 = 180° | target | U2 MSEL2 配置为两相 slave |
| 电感 | 270nH 每相 | assumed | 需要用最终料号 DC-bias、饱和电流和温升复核 |
| 输出电容 | COUT-A，约 1.5mF 有效容量 | assumed | 需要根据实际料号的 DC-bias、ESR、ESL 和温度复核 |
| 控制方式 | U1 master + U2 slave | target | 通过 GOSNS、SYNC、VSHARE、BCX_CLK 和 BCX_DAT 建立堆叠 |
| PMBus | 仅 U1 接系统 PMBus | target | U2 的 PMBus 引脚按从机连接表隔离 |

**重要结论**：对于这个目标设计，`BCX_CLK`、`BCX_DAT`、`SYNC`、`VSHARE`、`GOSNS/SLAVE`、`MSEL2` 和 `ADRSEL` 共同决定两相堆叠能否启动。不能只连接电源、反馈和电感后把两颗芯片视为独立转换器。

## 1. 数据手册中的器件功能分区

TPS546D24A 是 40-pin LQFN-CLIP 器件，另有一个与 PGND 内部连接的 thermal pad。引脚可以分为以下几组。

| 功能组 | 引脚 | 作用 |
|---|---|---|
| PMBus / 状态 | 1–3、6 | PGOOD、PMBus、SMBus 告警 |
| 内部低压电源 | 4–5、28 | BP1V5、DRTN、VDD5 |
| 功率开关 | 7–25、41 | BOOT、SW、PGND、PVIN、thermal pad |
| 启动和配置 | 27、29–32 | EN/UVLO、MSEL2、VSEL、ADRSEL、MSEL1 |
| 远端反馈和均流 | 33–35 | VOSNS、GOSNS/SLAVE、VSHARE |
| 同步和堆叠通信 | 38–40 | SYNC、BCX_CLK、BCX_DAT |
| 模拟地 | 37 | AGND |
| NC | 36 | 内部未连接，按数据手册接 PGND thermal pad |

## 2. 每个引脚的详细定义和作用

### 2.1 Pin 1–6：状态、PMBus 和内部 1.5V 电源

| Pin | 名称 | 方向 | 数据手册定义 | 独立器件连接 | 本项目 U1 主机 | 本项目 U2 从机 |
|---:|---|---|---|---|---|---|
| 1 | `PGD/RST_B` | I/O | 默认是开漏 power-good，也可以通过 PMBus 配置为 RESET# | 10kΩ 上拉到逻辑电源，输出到系统 | 10kΩ 上拉到 `VDD5_U1` 或按系统电平上拉，输出 `VCCINT_PGOOD` | 按 Table 7-5 作为从机处理，可接 PGND 或按 Figure 8-11 保持 NC，必须与最终配置一致 |
| 2 | `PMB_DATA` | I/O | PMBus 数据线 | 接系统 PMBus，配上拉 | 接 `PMBUS_DATA`，4.7kΩ 上拉到 3.3V，master only | 不接系统 PMBus，按从机连接策略接 PGND 或隔离 |
| 3 | `PMB_CLK` | I | PMBus 时钟线 | 接系统 PMBus，配上拉 | 接 `PMBUS_CLK`，4.7kΩ 上拉到 3.3V，master only | 不接系统 PMBus，按从机连接策略接 PGND 或隔离 |
| 4 | `BP1V5` | O | 内部 1.5V regulator 输出，为数字电路供电 | 最小 1µF X5R 到 DRTN | `BP1V5_U1`，使用 2.2µF 到 `DRTN_U1` | `BP1V5_U2`，使用 2.2µF 到 `DRTN_U2` |
| 5 | `DRTN` | — | BP1V5 的数字旁路回流，内部接 AGND | 只作为 BP1V5 电容回流 | 只接 `C_BP1V5` 负端，不能接 PGND | 只接 `C_BP1V5` 负端，不能接 PGND |
| 6 | `SMB_ALRT` | O | SMBus alert 输出 | 按系统是否使用告警决定 | 4.7kΩ 上拉到 3.3V，接 `SMB_ALERT` | 从机隔离，按 Table 7-5 接本地地或保持不接系统总线 |

**DRTN 注意事项**：数据手册明确指出 DRTN 不要连接到 PGND 或外部 AGND。它在芯片内部与 AGND 有关系，但外部布局必须把 BP1V5 电容直接回到 DRTN，避免把数字旁路电流带入功率地回路。

### 2.2 Pin 7–12：BOOT 和 SW

| Pin | 名称 | 方向 | 数据手册定义 | 本项目连接 |
|---:|---|---|---|---|
| 7 | `BOOT` | I | 高侧驱动器 bootstrap 输入 | `C_BOOT=100nF` 从 BOOT 接到对应 `SW`，可串联 0Ω，必要时改为不超过约 8Ω 的阻尼电阻 |
| 8–12 | `SW` | I/O | 内部功率开关节点，五个 SW pin 必须作为一个低阻抗功率节点 | U1 五个 pin 并接为 `SW_U1`，连接 L1、BOOT 电容和 SW snubber。U2 同理连接为 `SW_U2` |

SW 节点是高 di/dt 节点。五个 SW pin 不应分散走线，也不应连接到远端反馈或控制网络。BOOT 电容、输入高频旁路和 snubber 应尽量靠近器件。

### 2.3 Pin 13–20：PGND

| Pin | 名称 | 方向 | 数据手册定义 | 本项目连接 |
|---:|---|---|---|---|
| 13–20 | `PGND` | — | 功率级地，内部连接 thermal pad | 连接本相输入旁路电容、VDD5 旁路和功率回流。与 pin 41 thermal pad 形成低阻抗大电流回路 |

PGND 是功率地，不应与远端 VOSNS/GOSNS 负端随意共走。AGND 与 PGND 的连接应遵循数据手册布局和单点回流原则，不能通过长控制线连接。

### 2.4 Pin 21–25：PVIN

| Pin | 名称 | 方向 | 数据手册定义 | 本项目连接 |
|---:|---|---|---|---|
| 21–25 | `PVIN` | I | 功率级输入 | U1/U2 共用 `PVIN_12V`。每相靠近 pin 21–25 配置 22µF 陶瓷电容、10nF 高频电容和 0.1µF 旁路 |

数据手册要求 PVIN 到 PGND 低阻抗旁路。至少应配置 X5R 或更高等级陶瓷电容，并在 PVIN/PGND pin 附近放置 2.2nF–10nF 高频电容。电容的有效容量必须按 12V DC-bias 和温度计算，不能使用标称容量直接替代。

### 2.5 Pin 26–28：AVIN、EN/UVLO 和 VDD5

| Pin | 名称 | 方向 | 数据手册定义 | 本项目目标连接 |
|---:|---|---|---|---|
| 26 | `AVIN` | I | 控制器输入电源 | `PVIN_12V → R_AVIN=10Ω → AVIN_U1/U2`，每颗 AVIN 配 1µF 到 AGND |
| 27 | `EN/UVLO` | I | PMBus CONTROL 或外部使能/输入 UVLO | U1/U2 pin 27 互连成 `VCCINT_EN`。可由系统 EN 驱动，也可用 UVLO 分压。目标 12V 下应稳定高于启动门槛 |
| 28 | `VDD5` | O | 内部 5V regulator 输出，驱动功率级 | 每颗使用至少 4.7µF X5R 到本相 PGND，低阻抗回流 |

12V 同时接 AVIN/PVIN 在电压范围上是允许的，但数据手册建议 AVIN 使用 1–10Ω 和至少 10µs RC 滤波来降低 PVIN 开关噪声。当前目标原理图应保留独立 AVIN 网络，不要把 AVIN 直接等同于 PVIN 网络名。

### 2.6 Pin 29–32：MSEL2、VSEL、ADRSEL、MSEL1

| Pin | 名称 | 作用 | 配置方法 |
|---:|---|---|---|
| 29 | `MSEL2` | 软启动时间、过流阈值、多相设备数和从机相位信息 | 通过 BP1V5 到 AGND 的电阻配置。作为从机时使用专门的 slave MSEL2 配置 |
| 30 | `VSEL` | 上电默认反馈分压和输出电压范围 | 通过 BP1V5 到 AGND 的电阻配置。U1 主机设置 0.85V，U2 从机不负责独立输出设定 |
| 31 | `ADRSEL` | PMBus 地址、SYNC 输入/输出和同步模式 | 通过 BP1V5 到 AGND 的电阻配置。U1 可使用 auto-detect，U2 必须按从机连接策略固定 |
| 32 | `MSEL1` | 开关频率和内部补偿配置 | 通过 BP1V5 到 AGND 的电阻分压配置。当前 U1 使用 26.1kΩ bottom、top open 得到 550kHz/#18 |

本项目目标设置如下。

| 引脚 | U1 Master | U2 Slave |
|---|---|---|
| MSEL2 | float，预留 DNP，目标为 3ms、two-phase、40/52A | 0Ω 到 AGND，Device 1、two-phase、180° |
| VSEL | 17.8kΩ 到 AGND，目标 0.85V | 按 Table 7-5 接 PGND，跟随 master 配置 |
| ADRSEL | float，auto-detect / PMBus 0x24h 候选 | 接 PGND，固定从机配置 |
| MSEL1 | 26.1kΩ 到 AGND，top open，550kHz/#18 | 接 PGND，使用从机配置 |

`PINSTRAP` 是 PSpice 模型参数，不是芯片引脚。模型使用 `PINSTRAP=0` 时，`FREQUENCY`、`VOUT_COMMAND`、`PHASE`、`TON_RISE` 和过流参数使用模型参数。真实原理图仍然必须按 MSEL1/MSEL2/VSEL/ADRSEL 的数据手册配置完成。

### 2.7 Pin 33–35：VOSNS、GOSNS/SLAVE、VSHARE

| Pin | 名称 | U1 Master | U2 Slave |
|---:|---|---|---|
| 33 | `VOSNS` | 接负载端正采样 `VCCINT_SNS_P`，建议 49.9Ω 串联和差分滤波 | 从机不参与输出反馈，可以悬空。若用于监测其他电压，必须按数据手册使用小于 1kΩ 分压并限制到 ≤0.75V |
| 34 | `GOSNS/SLAVE` | 接负载端负采样 `VCCINT_SNS_N`，通过 49.9Ω 进入 | 通过 10kΩ 拉到本地 BP1V5，明确识别为 loop slave |
| 35 | `VSHARE` | 与 U2 VSHARE 互连，33pF 到 AGND | 与 U1 VSHARE 互连，33pF 到 AGND |

GOSNS 是两相堆叠的角色识别引脚。拉到输出地表示 loop master，拉到 BP1V5 表示 loop slave。它不能只作为普通反馈负端使用。

VSHARE 是均流控制信号。两颗器件的 VSHARE 必须互连。独立器件时 VSHARE 可以悬空，但本项目是两相堆叠，不能悬空或分成两个独立网络。

### 2.8 Pin 36–40：NC、AGND、SYNC 和 BCX

| Pin | 名称 | 数据手册定义 | 本项目连接 |
|---:|---|---|---|
| 36 | `NC` | 内部未连接 | 按数据手册接 PGND thermal pad，不要把它当作信号引脚 |
| 37 | `AGND` | 控制器模拟地 | 直接连接到 thermal pad 附近的 AGND/参考地，避免大电流功率回路穿过此点 |
| 38 | `SYNC` | 频率同步输入或输出，可由 ADRSEL/PMBus 配置 | U1/U2 `SYNC_STACK` 互连。U1 auto-detect，U2 作为同步从机 |
| 39 | `BCX_CLK` | 堆叠器件 back-channel clock | U1 pin 39 与 U2 pin 39 直接互连 |
| 40 | `BCX_DAT` | 堆叠器件 back-channel data | U1 pin 40 与 U2 pin 40 直接互连 |
| — | `Thermal pad` | 内部接 PGND，承担散热和功率回流 | 充分焊接到 PGND，布置热过孔阵列 |

**最重要的原理图规则**：

- 独立器件不使用 BCX 时，BCX 可按 Table 7-5 接 PGND
- 两相堆叠时，U1/U2 的 BCX_CLK 必须互连
- 两相堆叠时，U1/U2 的 BCX_DAT 必须互连
- 当前异常网表把两者写成 `NC NC`，这不是目标两相设计的正确连接

## 3. TI 参考设计的正确引导

TI 参考设计应按数据手册 Figure 8-11 的两相应用理解，而不是按单颗 Buck 的最小连接理解。

### 3.1 TI 参考设计的拓扑特征

1. 两颗器件共用同一个输出电压和输出电容组。
2. 每颗器件有独立的 SW 节点和电感。
3. U1 是 loop master，U2 是 loop slave。
4. U1 的 VOSNS/GOSNS 负责负载端差分反馈。
5. U2 的 GOSNS/SLAVE 拉到 BP1V5，VOSNS 不用于主反馈。
6. U1/U2 的 VSHARE 互连，用于电流均衡。
7. U1/U2 的 SYNC 互连，用于相位同步。
8. U1/U2 的 BCX_CLK 和 BCX_DAT 互连，用于堆叠器件通信。
9. U1 和 U2 的输入旁路、VDD5、BP1V5、BOOT 和 PGND 回路分别就近闭合。
10. 系统 PMBus 通常连接到 master，slave 不直接并入系统 PMBus 总线。

### 3.2 TI 参考设计与本项目的关键差异

| 项目 | TI 参考设计引导 | 本项目目标 |
|---|---|---|
| 输入 | 参考设计按器件推荐输入网络布置 | 12V，共用 PVIN，AVIN 每颗独立 RC 滤波 |
| 输出 | 参考设计按示例电容和电感工作点 | 0.85V，50A nominal，60A stress |
| 频率 | 由参考设计 MSEL1/参数决定 | 550kHz，U1 MSEL1=26.1kΩ bottom、top open |
| 相位 | 两相交错 | U1=0°，U2=180° |
| 反馈 | master 远端采样，slave 不调节主输出 | U1 负载端差分采样，U2 VOSNS 悬空 |
| 堆叠通信 | BCX_CLK/DAT 连接 master 和 slave | 必须连接，不能为 NC |
| 均流 | VSHARE 连接 | 两颗 VSHARE 同网并各放 33pF 到 AGND |
| 从机识别 | GOSNS/SLAVE 拉到 BP1V5 | U2 pin 34 通过 10kΩ 拉到 BP1V5 |
| PMBus | master 作为系统接口 | U1 接 3.3V PMBus，U2 隔离 |
| 保护和软启动 | 由 MSEL2 / PMBus 配置 | U1/U2 目标 3ms、40/52A 筛选阈值，需与最终料号复核 |

### 3.3 参考设计的正确复用方式

可以复用 TI 参考设计的结构和连接关系，包括：

- master/slave 角色
- GOSNS/SLAVE 识别
- VSHARE 互连
- SYNC 互连
- BCX_CLK/DAT 互连
- U1 远端反馈、U2 不参与主反馈
- 每相独立的 PVIN、VDD5、BOOT 和 SW 回路
- PMBus 仅由 master 接入系统

不能直接照搬而不重新计算的项目包括：

- 输出电压设定电阻
- MSEL1/MSEL2 电阻
- 输出电容有效容量和 ESR
- 电感值、DCR、饱和电流和温升
- 补偿配置
- OCP/OVP/UVP 阈值
- 启动和负载阶跃验收标准

## 4. 本项目目标原理图的逐引脚连接方案

### 4.1 U1 Master 连接表

| Pin | 网络 | 目标连接和设计理由 |
|---:|---|---|
| 1 | `VCCINT_PGOOD` | 10kΩ 上拉到 `VDD5_U1`，开漏 PG 输出到系统 |
| 2 | `PMBUS_DATA` | 4.7kΩ 上拉到 3.3V，系统 PMBus 数据 |
| 3 | `PMBUS_CLK` | 4.7kΩ 上拉到 3.3V，系统 PMBus 时钟 |
| 4 | `BP1V5_U1` | 2.2µF 到 `DRTN_U1`，只供芯片内部使用 |
| 5 | `DRTN_U1` | 只回 BP1V5 电容，不连接 AGND/PGND |
| 6 | `SMB_ALERT` | 4.7kΩ 上拉到 3.3V，按系统需求使用 |
| 7 | `BOOT_U1` | 100nF 到 `SW_U1`，串 0Ω 预留阻尼位置 |
| 8–12 | `SW_U1` | 五脚并接，短接到 L1、BOOT 和 snubber |
| 13–20 | `PGND` | 接 power ground 和 thermal pad |
| 21–25 | `PVIN_12V` | 12V 功率输入，每相就近放输入旁路 |
| 26 | `AVIN_U1` | PVIN 经 10Ω 后进入，1µF 到 AGND |
| 27 | `VCCINT_EN` | 与 U2 pin 27 互连，接系统 EN 或 UVLO 分压 |
| 28 | `VDD5_U1` | 4.7µF 到 PGND |
| 29 | `MSEL2_U1` | float / DNP，目标 master two-phase、3ms、40/52A |
| 30 | `VSEL_U1` | 17.8kΩ 到 AGND，目标 0.85V |
| 31 | `ADRSEL_U1` | float / DNP，目标 master auto-detect |
| 32 | `MSEL1_U1` | 26.1kΩ 到 AGND，top open，550kHz/#18 |
| 33 | `VCCINT_SNS_P` | 49.9Ω 串联到负载端正采样，差分滤波到 pin 34 |
| 34 | `VCCINT_SNS_N` | 49.9Ω 串联到负载端负采样 |
| 35 | `VSHARE` | 与 U2 pin 35 互连，33pF 到 AGND |
| 36 | `PGND` | 接 thermal pad |
| 37 | `AGND` | 接模拟参考地和 thermal pad 附近的地 |
| 38 | `SYNC_STACK` | 与 U2 pin 38 互连 |
| 39 | `BCX_CLK` | 与 U2 pin 39 互连，不能 NC |
| 40 | `BCX_DAT` | 与 U2 pin 40 互连，不能 NC |
| 41 | `PGND` | thermal pad 充分焊接和打热过孔 |

### 4.2 U2 Slave 连接表

| Pin | 网络 | 目标连接和设计理由 |
|---:|---|---|
| 1 | `PGND` 或按 Figure 8-11 处理 | 从机状态脚，按 Table 7-5 与最终原理图选择一致方案 |
| 2 | `PGND` / isolate | 不接系统 PMBus 数据 |
| 3 | `PGND` / isolate | 不接系统 PMBus 时钟 |
| 4 | `BP1V5_U2` | 2.2µF 到 `DRTN_U2` |
| 5 | `DRTN_U2` | 只回 BP1V5 电容 |
| 6 | `PGND` / isolate | 不接系统 SMB alert |
| 7 | `BOOT_U2` | 100nF 到 `SW_U2`，串 0Ω 预留阻尼位置 |
| 8–12 | `SW_U2` | 五脚并接，短接到 L2、BOOT 和 snubber |
| 13–20 | `PGND` | 接 power ground 和 thermal pad |
| 21–25 | `PVIN_12V` | 与 U1 共用 12V 输入，但旁路电容就近布置 |
| 26 | `AVIN_U2` | PVIN 经 10Ω 后进入，1µF 到 AGND |
| 27 | `VCCINT_EN` | 与 U1 pin 27 互连 |
| 28 | `VDD5_U2` | 4.7µF 到 PGND |
| 29 | `MSEL2_U2` | 0Ω 到 AGND，配置 two-phase slave、180°、40/52A |
| 30 | `PGND` | 从机 VSEL 不用于独立设压，按 Table 7-5 接地并预留 DNP |
| 31 | `PGND` | 从机 ADRSEL 不用于主机地址，接地以固定从机配置 |
| 32 | `PGND` | 从机 MSEL1 不独立选频，接地以固定从机配置 |
| 33 | `NC` | 从机不参与主反馈，保持悬空。若做遥测，必须使用符合 ≤0.75V 限制的分压 |
| 34 | `GOSNS_SLAVE_U2` | 10kΩ 到 `BP1V5_U2`，这是从机识别关键连接 |
| 35 | `VSHARE` | 与 U1 pin 35 互连，33pF 到 AGND |
| 36 | `PGND` | 接 thermal pad |
| 37 | `AGND` | 接模拟参考地和 thermal pad 附近的地 |
| 38 | `SYNC_STACK` | 与 U1 pin 38 互连 |
| 39 | `BCX_CLK` | 与 U1 pin 39 互连，不能 NC |
| 40 | `BCX_DAT` | 与 U1 pin 40 互连，不能 NC |
| 41 | `PGND` | thermal pad 充分焊接和打热过孔 |

## 5. 当前网表与目标连接的差异

当前生成的 `Steady_State_2Phase.net` 存在以下关键差异。

| 检查项 | 目标 | 当前网表 | 判定 |
|---|---|---|---|
| U1 BCX_CLK/DAT | 与 U2 对应引脚互连 | `NC NC` | failed |
| U2 BCX_CLK/DAT | 与 U1 对应引脚互连 | `NC NC` | failed |
| U2 ADRSEL | 接 PGND | `ADRSEL_P2` 悬空 | failed |
| 稳态输入源 | DC 12V | `PULSE 12 12 10u 10u` | needs correction |
| U1 MSEL1 | 26.1kΩ 到 AGND | 已存在 | pass for target |
| U1 VSEL | 17.8kΩ 到 AGND | 已存在 | pass for target |
| U1/U2 GOSNS | master ground / slave BP1V5 | 已有 49.9Ω / 10kΩ 方向 | pass directionally |
| U1/U2 VSHARE | 同网 | 已同网，各 33pF | pass directionally |
| U1/U2 SYNC | 同网 | 已同网 | pass directionally |
| U1/U2 PINSTRAP | 参数模式 0 | `PINSTRAP=0` | pass for PSpice model mode |

## 6. 原理图设计检查清单

### 6.1 连接完整性

- [ ] U1/U2 的 BCX_CLK 已互连
- [ ] U1/U2 的 BCX_DAT 已互连
- [ ] U1/U2 的 SYNC 已互连
- [ ] U1/U2 的 VSHARE 已互连
- [ ] U1 GOSNS 为 master 负载端采样
- [ ] U2 GOSNS 通过 10kΩ 拉到 BP1V5
- [ ] U2 ADRSEL 已按从机规则接 PGND
- [ ] U2 MSEL2 使用正确的 slave 电阻配置
- [ ] U1 MSEL1 26.1kΩ 到 AGND、top open
- [ ] U1 VSEL 17.8kΩ 到 AGND
- [ ] U2 VOSNS 不被误接到主反馈
- [ ] DRTN 只回 BP1V5 旁路电容

### 6.2 电源和布局

- [ ] 每颗器件的 PVIN/PGND 旁路在 pin 附近闭合
- [ ] AVIN 有独立 RC 滤波和 1µF 旁路
- [ ] VDD5 至少 4.7µF 到 PGND
- [ ] BOOT 电容直接跨 BOOT-SW
- [ ] 五个 SW pin 低阻抗并接
- [ ] thermal pad 完整焊接，热过孔阵列充足
- [ ] 远端采样从负载端取样，不从电感前或功率开关节点取样
- [ ] SYNC/VSHARE/BCX 远离 SW 高噪声节点
- [ ] BCX_CLK/DAT 保持短、成对、连续参考地

### 6.3 仿真文件

- [ ] steady-state 使用明确 DC 12V 源
- [ ] startup 单独使用完整 PULSE 源
- [ ] 重新生成 `.net` 和 `.cir`
- [ ] 检查 `PINSTRAP=0` 与显式模型参数一致
- [ ] 检查 U1/U2 的 `PHASE=0/180`
- [ ] 检查 `VOUT_COMMAND=0.85`
- [ ] 检查 `FREQUENCY=550k`
- [ ] 检查所有关键节点无 `NC` 误用
- [ ] 先通过 bias-point convergence，再进行稳态统计
- [ ] 导出 VOUT、SYNC、VSHARE、I(L1)、I(L2)、SW、PVIN 波形

## 7. 推荐的验证顺序

1. 完成原理图中 BCX、ADRSEL、MSEL2 和 AVIN 修订。
2. 重新生成 Capture netlist，运行网表静态检查。
3. 使用 12V DC 输入、低负载和 0.85V 目标验证初始偏置。
4. 确认 U1/U2 的 VDD5、BP1V5、EN、SYNC 和 VSHARE 正常。
5. 确认两路 SW 节点有开关动作，且相位差约为 180°。
6. 恢复 50A nominal 负载。
7. 检查两相电感平均电流是否接近 25A。
8. 运行 60A stress、输入角点和负载阶跃。
9. 只有在没有 convergence error 的情况下，才统计输出电压误差、纹波、均流误差、效率和恢复时间。

## 8. 依据文件

- [TPS546D24A 数据手册](resource/TPS546D24A/datasheet/tps546d24a.pdf)
- [VCCINT 引脚连接表](../schematic/vccint/vccint-pin-connections.csv)
- [VCCINT 外部电路与原理图设计包](vccint-schematic-design-package.md)
- [TI PSpice 参考工程](sim/ti-reference/TPS546D24A_TRANS.opj)
- [当前 VCCINT PSpice 工程](sim/vccint/TPS546D24A_TRANS.opj)
- [当前稳态网表](sim/vccint/TPS546D24A_TRANS-PSpiceFiles/Steady_State_2Phase/Steady_State_2Phase.net)
- [TPS546D24A PSpice 模型](sim/vccint/TPS546D24A_TRANS.LIB)

## 9. 未决项目

| ID | 项目 | 影响 | 关闭条件 |
|---|---|---|---|
| TBD-001 | U2 pin 1、2、3、6 在原理图中选择 PGND 还是按 Figure 8-11 保持 NC | 影响从机状态和系统总线隔离 | 对照最终数据手册版本和 TI 参考 DSN 确认一个方案 |
| TBD-002 | U2 VSEL/ADRSEL/MSEL1 是直接接 PGND 还是保留 DNP | 影响生产 BOM 和 pin detect | 按 Table 7-5 固定并在 ERC 中锁定 |
| TBD-003 | `COUT-A` 最终料号和有效容量 | 影响补偿和瞬态 | 完成 DC-bias、ESR、温度和纹波电流复核 |
| TBD-004 | 50A/60A 是系统规格还是工程压力假设 | 影响电感和热设计 | 用 XPE/实测功耗和平台规格确认 |
| TBD-005 | PMBus 上电写入顺序 | 影响运行时设定和遥测 | 确认是否完全依赖 pin strap，或由主控写入 NVM |

## 10. 版本记录

| 版本 | 日期 | 作者 | 变更 |
|---|---|---|---|
| v0.1 | 2026-12-24 | Codex | 建立 TPS546D24A 两相堆叠引脚配置与目标原理图指南 |
