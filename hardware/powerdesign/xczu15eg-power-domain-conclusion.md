# XCZU15EG 电源域配置结论

## 结论摘要

当前方案 **2 × TPS546D24A + TPS6508640 + 12 V 输入** 已锁定为 XCZU15EG `-1` 版本的设计基线。DDR 颗粒确定为 **Micron MT40A1G16TB-062E:F DDR4 x16**。

- XCZU15EG `-1` 核心电源按 **0.85 V** 设计。
- DDR4 VDD/VDDQ 按 **1.2 V** 设计，VPP 按 **2.5 V** 设计。
- DDR4 VTT/VREF 按 **0.6 V nominal** 设计，终端电流和控制器选型需要结合 PS DDR/PL DDR 拓扑继续核算。

`-3E` 的 0.9 V 分支不再作为当前设计目标，只保留在资料中作为器件变更时的复核条件。

## AMD 官方电源域

依据 AMD/Xilinx DS925 的 Recommended Operating Conditions，XCZU15EG 相关电源域如下。

| 电源域 | XCZU15EG -1 典型值 | 当前规划 |
| --- | ---: | --- |
| VCCINT | 0.85 V | TPS546D24A 主电源 |
| VCCBRAM | 0.85 V | 与 VCCINT 同电压，使用独立去耦和过滤 |
| VCCINT_IO | 0.85 V | **必须连接到 VCCBRAM** |
| VCC_PSINTFP | 0.85 V | 与核心电源同源，分支过滤 |
| VCC_PSINTLP | 0.85 V | 与核心电源同源，分支过滤 |
| VCC_PSINTFP_DDR | 0.85 V | **必须连接到 VCC_PSINTFP** |
| VCC_PSAUX | 1.80 V | 1.80 V | TPS6508640 或低噪声后级 |
| VCC_PSADC | 1.80 V | 1.80 V | 1.8 V 模拟电源，按 AMD 要求过滤 |
| VCC_PSPLL | 1.20 V | 1.20 V | TPS6508640 或独立低噪声电源 |
| VPS_MGTRAVCC | 0.85 V | 0.85 V | 0.9 V 级别 MGT 电源，独立过滤，最终按器件资料确认 |
| VPS_MGTRAVTT | 1.80 V | 1.80 V | 独立 MGT 终端电源 |
| VCCO_PSDDR | 1.20 V | 由 MT40A1G16TB-062E:F DDR4 方案确定 |
| DDR4 VDD/VDDQ | 1.20 V | MT40A1G16TB-062E:F 电源 |
| DDR4 VPP | 2.50 V | MT40A1G16TB-062E:F 电源 |
| PS DDR4 VTT/VREF | 0.60 V nominal | 与 PS DDR 终端网络绑定，按 TPS6508640/独立终端方案核算 |
| PL DDR4 VTT/VREF | 0.60 V nominal | 使用独立 TPS51200 类终端器件，VTT 与 VREF 分开布线 |
| VCC_PSDDR_PLL | 1.80 V | 1.80 V | TPS6508640 或独立低噪声电源 |
| VCCO_PSIO | 1.8/2.5/3.3 V 等 | 由 PS I/O 使用决定 | 按 MIO bank 电平规划 |
| VCC_PSBATT | 1.2–1.5 V | 1.2–1.5 V | 未使用时可按 DS925 连接到 GND 或 VCC_PSAUX |
| VCCAUX | 1.80 V | 1.80 V | 1.8 V 辅助电源 |
| VCCAUX_IO | 1.80 V | 1.80 V | **必须连接到 VCCAUX** |
| PL VCCO | 由 bank 和接口决定 | 由 bank 和接口决定 | 每个不同电压 bank 独立规划 |
| VMGTAVCC | 0.90 V | 0.90 V | 低噪声、独立过滤 |
| VMGTAVTT | 1.20 V | 1.20 V | 低噪声、独立过滤 |
| VMGTVCCAUX | 1.80 V | 1.80 V | 低噪声、独立过滤 |
| VMGTAVTTRCAL | 1.20 V | 1.20 V | 按 MGT 用户指南确认连接 |
| VCCINT_VCU | 0.90 V | 0.90 V | 仅在使用 VCU 时纳入负载和电源预算 |
| VCCADC | 1.80 V | 1.80 V | PL System Monitor 供电 |
| VREFP | 1.25 V | 1.25 V | 参考电压，按 System Monitor 设计要求处理 |

## 电源分组建议

### 1. TPS546D24A 主电源组

两颗 TPS546D24A 组成一个堆叠输出，目标为：

```text
12 V
└─ 2 × TPS546D24A stack
   └─ CORE_0V85
      ├─ VCCINT
      ├─ VCCBRAM → VCCINT_IO
      ├─ VCC_PSINTFP → VCC_PSINTFP_DDR
      └─ VCC_PSINTLP
```

这里的 `CORE_0V85` 是当前架构名称。是否所有分支都直接使用同一铜箔网络，需要结合 UG583 的过滤、远端采样和布局要求处理。推荐采用一个主输出加分支滤波和独立测试点，不要在芯片引脚附近把所有电源域无条件硬短接。

两颗 TPS546D24A 的设计任务可以立即开始：

- 按 0.85 V、12 V 输入、50–60 A 连续设计点仿真。
- PMBus 保留 VOUT 调整能力，用于样机调试和裕量测试。当前不按 -3E 的 0.9 V 方案设计。
- 在原理图中把 VCCINT、VCCBRAM、VCCINT_IO、VCC_PSINTFP、VCC_PSINTFP_DDR 和 VCC_PSINTLP 的分支关系画清楚。
- VCCINT_IO 与 VCCBRAM、VCC_PSINTFP_DDR 与 VCC_PSINTFP 的硬连接关系必须按 DS925 实现。

### 2. TPS6508640 主辅助电源组

TPS6508640 适合承担以下类别：

- 1.8 V 辅助域，包括 VCC_PSAUX、VCC_PSADC、VCC_PSDDR_PLL、VCCAUX、VCCAUX_IO、VMGTVCCAUX 的候选供电。
- 1.2 V 类电源，包括 VCC_PSPLL、VMGTAVTT、VMGTAVTTRCAL 的候选供电。
- VCCO_PSDDR、VCCO_PSIO 和部分 PL VCCO 的候选供电。
- PS DDR VTT、负载开关、PG、EN 和系统时序控制。
- VCCADC 1.8 V 与 VREFP 1.25 V 的 System Monitor 供电和参考电压。

米联客参考设计还使用了独立的 MGT 二级电源链路。若本项目启用 PL MGT/GTH/GTY 或对应高速接口，应在 TPS6508640 之外预留：

- MGTAVCC 0.9 V 的独立降压或低噪声 LDO。
- MGTAVTT 1.2 V 的独立低噪声电源。
- VMGTVCCAUX 1.8 V 的独立过滤支路。
- 必要时增加 1.2 V 前级和 LDO 后级，以满足噪声和压差要求。

若当前版本不使用这些 MGT 资源，可以在原理图中保留“未装/不使用”的条件支路，并按 DS925 对未使用电源引脚处理。
- PL DDR 的 VTT/VREF 建议采用独立 TPS51200 类终端器件。

这些候选分组需要分别加滤波和测试点。不同噪声要求、不同负载和不同上电依赖的电源不能只因为电压相同就直接合并。

TPS6508640 的具体 OTP/预编程版本必须在输出映射定版前锁定。通用 TPS650864 数据手册不能替代实际 TPS6508640 料号的 OTP 配置表。

### 3. 外部辅助电源候选

以下电源不建议强行塞入 TPS6508640，需根据功耗和噪声单独评估：

- VMGTAVCC 0.9 V
- VCCINT_VCU 0.9 V
- 高负载或低噪声要求较高的 VMGTAVTT、VMGTVCCAUX
- DDR 颗粒的 VDDQ、VTT 和 VREF
- 多组不同电压的 PL VCCO

如果 TPS6508640 的输出数量、电流能力或噪声指标不够，增加独立降压器和低噪声 LDO 是正常的架构选择。

## 是否可以开始后续设计

### 可以立即开始

1. 两颗 TPS546D24A 的 stack、均流、相位、补偿和 PMBus 原理图。
2. 12 V 输入保护、旁路、热设计和输入电流估算。
3. 0.85 V VCCINT 的 PSpice 两相瞬态仿真。
4. `CORE_0V85` 到 VCCINT、VCCBRAM、VCCINT_IO、PSINTFP、PSINTFP_DDR 和 PSINTLP 的分支图。
5. TPS6508640 的候选输出分组和 PMIC 原理图框架。

### 必须先锁定后才能定版

1. XCZU15EG 的完整封装型号。
2. PS DDR/PL DDR 的接口拓扑、颗粒数量和终端电流。
3. PS MIO 和 PL I/O bank 的电压分配。
4. 是否使用 VCU、GTH/GTY 资源和 PS-GTR。
5. TPS6508640 的实际 OTP/预编程型号和输出映射。
6. 每个电源域的典型、峰值和启动电流。

## 最终判断

**可以开始后续设计。当前 VCCINT 设计基线固定为 0.85 V，DDR4 电源基线固定为 1.2 V VDD/VDDQ、2.5 V VPP 和 0.6 V nominal VTT/VREF。**

TPS6508640 的 OTP 映射仍需根据实际订货型号确认，但电源域和目标电压已经可以写入原理图设计。

## 官方资料

- [AMD DS925 Zynq UltraScale+ MPSoC Data Sheet](https://docs.amd.com/r/en-US/ds925-zynq-ultrascale-plus-device-overview)
- [AMD UG583 UltraScale Architecture PCB Design User Guide](https://docs.amd.com/r/en-US/ug583-ultrascale-pcb-design)
- [AMD UG1085 Zynq UltraScale+ Device Technical Reference Manual](https://docs.amd.com/r/en-US/ug1085-zynq-ultrascale-trm)
- [TI TPS546D24A](https://www.ti.com/product/TPS546D24A)
- [TI TPS650864](https://www.ti.com/product/TPS650864)
