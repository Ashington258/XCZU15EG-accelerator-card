# 社区参考设计 DDR4 电源分析

## 参考器件和 FPGA 料号

开源网表中的 FPGA 为：

- `XCZU15EG-2FFVB1156I`
- 封装：`FFVB1156`
- 速度等级：`-2`

网表中的 DDR4 为 6 颗：

- `U2/U3/U6/U7`：4 × `MT40A512M16LY-062E IT:E`，连接 PS DDR
- `U8/U15`：2 × `MT40A512M16LY-062E IT:E`，连接 PL DDR

这与当前项目已经记录的 `MT40A1G16TB-062E:F` 不同。当前项目可以借鉴供电拓扑，但 DDR 颗粒数量、容量、封装和负载电流必须按当前选定颗粒重新计算。

## 参考设计的 DDR 电源树

```text
12 V
└─ TPS6508640
   ├─ DDR_1V2
   │  ├─ PS DDR U2/U3/U6/U7 的 VDD/VDDQ
   │  ├─ PL DDR U8/U15 的 VDD/VDDQ
   │  └─ TPS51200 的 VLDOIN
   ├─ PSDDR_VPP
   │  └─ PS DDR U2/U3/U6/U7 的 VPP
   ├─ PSDDR_VTT
   │  └─ PS DDR 终端网络
   ├─ PMIC_DDR_EN / PMIC_DDR_SEL
   │  └─ DDR 电源启用和配置控制
   └─ PMIC_3V3_BUCK1
      └─ SPX3819 → DDR_2V5
         └─ PL DDR U8/U15 的 VPP

DDR_1V2
└─ TPS51200 U9
   ├─ PL_DDRVTT
   └─ PL_VTTREF
```

## PS DDR 配置

### 颗粒

参考设计使用 4 颗 `MT40A512M16LY-062E IT:E`，网络名为 `PS_DDR4_*`。四颗组成 PS DDR 数据总线，所有颗粒共用：

- `DDR_1V2` 作为 VDD/VDDQ
- `PSDDR_VPP` 作为 VPP
- `PSDDR_VTT` 作为地址/控制终端电源
- `PSDDR_VREFA`、`PSDDR_VREFB`、`PSDDR_VREFC`、`PSDDR_VREFD` 作为对应数据组参考电压

### 供电器件

网表显示 TPS6508640 U28 的相关网络包括：

- `DDR_1V2`
- `PSDDR_VPP`
- `PSDDR_VTT`
- `PMIC_DDR_EN`
- `PMIC_DDR_SEL`

因此参考设计将 PS DDR 的 1.2 V、VPP 和 VTT 纳入 TPS6508640 的 DDR 电源功能。PS DDR 的具体 VREF 网络连接到 DDR 器件和控制器，必须以完整原理图核对，不能把 VREF 当作普通大电流电源输出。

## PL DDR 配置

参考设计使用 2 颗 `MT40A512M16LY-062E IT:E`，网络名为 `PL_DDR4_*`。这两颗使用：

- `DDR_1V2` 作为 VDD/VDDQ
- `DDR_2V5` 作为 VPP
- `PL_DDRVTT` 作为终端电源
- `PL_VTTREF` 作为 VREF

PL DDR 的 VTT/VREF 由 U9 `TPS51200DRCR` 生成。其连接关系为：

- 输入端使用 `DDR_1V2`
- VTT 输出为 `PL_DDRVTT`
- VTTREF 输出为 `PL_VTTREF`
- 逻辑供电为 `VCC_3V3`

PL DDR 的 2.5 V VPP 由 U16 `SPX3819M5-L-2-5` 生成。U16 的输入来自 `PMIC_3V3_BUCK1`，输出网络为 `DDR_2V5`。

## 参考设计和当前项目的差异

| 项目 | 社区参考设计 | 当前项目 |
| --- | --- | --- |
| FPGA | XCZU15EG-2FFVB1156I | 按用户指定的 15EG 参考封装规划，完整料号需保持一致 |
| FPGA 速度等级 | `-2I` | `-1` |
| PS DDR | 4 × MT40A512M16LY | 按当前 MT40A1G16TB-062E:F 数量重新计算 |
| PL DDR | 2 × MT40A512M16LY | 按当前 MT40A1G16TB-062E:F 数量重新计算 |
| DDR VDD/VDDQ | DDR_1V2 | 1.2 V |
| PS DDR VPP | PSDDR_VPP | 2.5 V |
| PL DDR VPP | DDR_2V5 | 2.5 V |
| PS DDR VTT | TPS6508640 输出网络 | 需要核对 TPS6508640 OTP 和电流能力 |
| PL DDR VTT/VREF | TPS51200 | 建议保留独立 DDR 终端器件 |

## 对当前 TPS6508640 方案的结论

当前设计不应把所有 DDR 电源都直接交给 TPS6508640。推荐采用以下分工：

1. TPS6508640 负责 `DDR_1V2`，供 PS DDR 和 PL DDR 的 VDD/VDDQ。
2. TPS6508640 负责 `PSDDR_VPP` 或提供 2.5 V 前级，具体取决于实际 OTP 输出和负载能力。
3. PS DDR 的 `PSDDR_VTT` 必须确认 TPS6508640 相关输出是否满足终端电流和瞬态要求。
4. PL DDR 使用独立 TPS51200，输入来自 `DDR_1V2`，输出 `PL_DDRVTT` 和 `PL_VTTREF`。
5. DDR4 VPP 为 2.5 V。若 TPS6508640 没有足够的 2.5 V 输出能力，使用独立 2.5 V 稳压器或低噪声后级。
6. PS DDR 和 PL DDR 的 VTT/VREF 网络必须分开命名、分开测量和分别验证。

## 设计注意事项

- `DDR_1V2` 可以作为共同的 1.2 V 源，但 PS DDR 和 PL DDR 在负载端应分别布线、分别去耦，并核对 AMD 的过滤要求。
- VTT 是终端电源，既需要 source 又需要 sink 能力。不能用普通只会 source 的 LDO 代替 TPS51200 类终端器件。
- VREF 是参考电压，布线和噪声要求高，不能与 VTT 输出直接短接。
- VPP 是 DDR4 的 2.5 V 电源，不能误接到 1.2 V VDD/VDDQ。
- 当前选择的 `MT40A1G16TB-062E:F` 与参考设计颗粒不同，必须根据该颗粒的 VPP、VDD/VDDQ、VREF、容量和封装数据手册重新计算电容、VPP 电流和终端负载。
