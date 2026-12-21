# 参考设计一：MZU15 CORE IOMAX 电源域分析

## 资料来源

- 原理图 PDF：`HW_F25_9EG_15EG/.../02_原理图/MLK-CM05-9EG-15EG-IOMAX核心模块原理图-20220629.pdf`
- 该 PDF 中的电源页为 P21–P23。
- 对应 Power Tree：[Power_Tree_Reference_Core_Module.drawio](Power_Tree_Reference_Core_Module.drawio)

文件名在原始压缩包中包含中文字符，部分工具显示时可能出现编码替代字符。

## 总体架构

该核心模块采用“高电流核心电源 + 多路独立辅助电源”的结构。核心电源使用两颗并联/堆叠的 **MYMGM1R824EL45RP** 电源模块，原理图标注为约 0.85 V、40 A 级别，并明确标注：

> VCCINT 和 VCC_PSINTLP/FP 共用一个电源

这与本项目使用两颗 TPS546D24A 组成 VCCINT 主电源的思路相近，但不能直接复制器件和连接方式。两颗 TPS546D24A 必须按照其自身数据手册的 stack 和 current sharing 方案设计。

## 电源域和器件分工

| 电源域 | 原理图中的目标值 | 供电器件/来源 | 识别结论 |
| --- | --- | --- | --- |
| VCCINT | 0.85 V | U12 + U33，MYMGM1R824EL45RP | 两个高电流模块输出并接到同一 VCCINT 网络，带远端采样 |
| VCC_PSINTLP / VCC_PSINTFP | 与 VCCINT 共源 | VCCINT 高电流网络 | 原理图明确采用共享核心电源，需要重新核对 XCZU15EG 电源表是否允许此配置 |
| VCC_PSPLL | 1.2 V，约 3 A | TPS82130，U13 | EN 受 VCCINT_PG 影响，属于 PS PLL 电源 |
| VCC_PSAUX | 1.8 V | 原理图 P21/P22 的独立辅助电源 | 供给 PS 辅助和后级 MGT LDO，具体上游器件需结合完整 P21/P22 页核对 |
| VCCO_PSDDR | 1.2 V，约 3 A | TPS82130，U21 | 由独立降压模块产生 |
| PS DDR VTT/VREF | `PSDDR_VTT` / `PSDDR_VREFA/B/C/D` | TPS6508640 相关 DDR 电源组，具体 OTP 待确认 | PS DDR 终端和参考网络单独核算，不能只看 VDDQ |
| PL DDR VTT/VREF | `PL_DDRVTT` / `PL_VTTREF` | TPS51200DRCR，U9 | 从 `DDR_1V2` 生成 PL DDR VTT 和 VTTREF，独立于 PS DDR |
| VCCO_3V3 | 3.3 V，约 3 A | TPS82130，U26 | 作为 I/O 或辅助电源，具体 bank 归属需查看原理图网络名 |
| VCCO_1V2 | 1.2 V | 可能由 VCCO_PSDDR 或独立轨提供 | 原理图出现该网络，需在完整 bank 连接中确认 |
| VCCO_ADJ | 可调 | TPS82130 类独立电源 | 由接口电压和 bank 分配决定 |
| VCC_MGTRAVCC | 0.85 V，约 1 A | LD39100，U19 | 由 VCC_PSAUX 后级 LDO 生成，面向 MGTAVCC |
| VCC_MGTRAVTT | 1.8 V，约 1 A | LD39100，U20 | 上游标注为 VCC2V8，需在完整电源页确认 VCC2V8 来源 |
| 1.26 V MGT 前级 | 1.26 V，约 8 A | TPS54821，U29 | 给 MGT 线性后级提供前级电压 |
| 0.9 V MGTAVCC | 0.9 V，约 4 A | TPS7A8500，U30 | 由 1.26 V 前级经低噪声 LDO 生成 |
| 1.2 V MGTAVTT | 1.2 V，约 4 A | TPS7A8500，U31 | 由 1.26 V 前级经低噪声 LDO 生成 |

## MGT 电源链具体实现

米联客核心模块原理图的电源页进一步给出了 MGT 后端的具体链路：

```text
12V_VIN
└─ TPS54821 U29 → 1.26 V，约 8 A
   ├─ TPS7A8500 U30 → 0.9V_MGTAVCC，约 4 A
   └─ TPS7A8500 U31 → 1.2V_MGTAVTT，约 4 A

VCCAUX / 1.8 V 辅助支路
└─ 1.8V_MGTVCCAUX
```

这是一条“开关降压前级 + 两路低噪声 LDO 后级”的 MGT 供电链。`1.26 V` 前级让 0.9 V LDO 的压差较小，从而降低热耗散。当前项目的 PCIe 和光模块接口会启用 MGT，因此建议在首版原理图中预留同类链路。米联客标注的 0.9 V 和 1.2 V 后级约 4 A 应作为电源级能力和设计裕量参考，不能直接视为 XCZU15EG 的固定实际消耗。器件可以先按该拓扑设计，再根据实际 MGT 数量、电流和采购成本比较 `TPS7N49`、`TPS7A84A`、`TPS74901` 等后级 LDO。

## 时序特点

原理图显示的主要依赖关系为：

```text
12 V
 └─ VCCINT 0.85 V
    ├─ VCCINT_PG → VCC_PSPLL 1.2 V
    ├─ VCCINT / PSINTLP / PSINTFP 共用核心电源
    └─ 相关 PG/EN 继续释放 PS、DDR 和 MGT 电源
```

原理图另有文字说明，部分 MGT 辅助电源不参与主时序，需要以 XCZU15EG 官方电源时序要求重新核对，不能直接照搬。

## 对本项目的借鉴

米联客的 DDR 供电拓扑可以作为当前项目的参考基线，但应按当前 DDR 颗粒数量重新计算电流和输出容量。建议保持以下结构：

- `DDR_1V2` 作为 PS DDR 和 PL DDR 的 VDD/VDDQ 主电源。
- PS DDR 保留 `PSDDR_VPP`、`PSDDR_VTT` 和各组 `PSDDR_VREF` 网络。
- PL DDR 保留独立的 TPS51200 类器件，生成 `PL_DDRVTT` 和 `PL_VTTREF`。
- PL DDR 的 `DDR_2V5` 采用独立 2.5 V 电源，不从 VTT 或 VDDQ 派生。
- PS DDR 和 PL DDR 的 VTT、VREF 不能合并为一条无区分的网络。

可以借鉴其将 VCCINT 和 PS 核心域集中到高电流电源的思路。
- 可以借鉴 MGT 电源采用“开关降压 + 低噪声 LDO”的结构。
- 网表确认 PL DDR 使用 TPS51200DRCR U9 处理 `PL_DDRVTT` 和 `PL_VTTREF`，PS DDR 则使用 `PSDDR_VTT` 与 `PSDDR_VREFA/B/C/D` 网络。当前项目应将两套终端电源分开设计。
- 可以借鉴 TPS51200/TPS51206 处理 PL DDR VTT/VREF 的方法，但不能把参考设计中的器件型号直接替换为当前项目的最终选型。
- 不应直接复制其“VCCINT 与 PSINTLP/FP 共用”的结论，需要以 XCZU15EG 具体封装、速度等级和 AMD 电源表确认。
- 本项目必须把两颗 TPS546D24A 的 stack、均流、PMBus 和远端采样连接单独按 TI 数据手册设计。

## 需要复核的原理图风险

- MYMGM1R824EL45RP 的两个输出模块是否为明确的均流并联/主从关系，需要查看器件手册和完整网络。
- `VCC2V8` 的来源在当前电源页截取中不完整。
- VCCO_1V2、VCCO_3V3、VCCO_ADJ 的具体 bank 映射必须结合 FPGA bank 页检查。
- MGT 电源的 0.9 V、1.2 V 和 1.26 V 之间存在前后级关系，需复核负载端压降和 LDO 热耗散。
- 原理图中的“40 A”是参考设计标注值，不能作为 XCZU15EG 的通用负载结论。
