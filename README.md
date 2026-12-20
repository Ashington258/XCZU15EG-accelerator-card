# XCZU15EG Accelerator Card

基于 AMD Xilinx **Zynq UltraScale+ XCZU15EG** 的加速卡（Accelerator Card）硬件工程。

## 概述

本仓库用于存放加速卡的完整设计资料，包括电源设计、原理图、PCB、BOM 与固件/参考设计。

| 项目 | 说明 |
| --- | --- |
| 主控 | XCZU15EG（Zynq UltraScale+ MPSoC，EG 器件） |
| 主输入 | 规划为 12 V 板级电源，最终范围按整卡接口和瞬态预算确认 |
| 核心电源 | 两颗 TPS546D24A 堆叠为两相 VCCINT，XCZU15EG -1 目标 0.85 V，按 50–60 A 连续负载设计 |
| DDR | Micron MT40A1G16TB-062E:F DDR4 x16，VDD/VDDQ 1.2 V，VPP 2.5 V |
| 辅助电源 | TPS6508640，负责 XCZU15EG 的其余电源域、监控和上电时序 |
| 管理接口 | TPS546D24A 使用 PMBus，TPS6508640 使用 I²C，两条接口分别规划地址和隔离策略 |
| 状态 | 电源架构重新规划中 |

## 电源架构

```text
板级 12 V
   ├─ 输入保护、滤波、热插拔/限流（按整卡接口确定）
   ├─ TPS546D24A #0 ─┐
   │                  ├─ 两相堆叠输出：VCCINT 0.85 V
   └─ TPS546D24A #1 ─┘

板级 12 V ── TPS6508640 ── XCZU15EG 其余电源域、PG、EN 和时序

主控/调试器 ── PMBus ── 两颗 TPS546D24A
主控/调试器 ── I²C ──── TPS6508640
```

两颗 TPS546D24A 作为一个两相堆叠输出使用，目标总额定能力为 80 A 级别，实际连续电流应按热设计和降额确定。VCCINT 采用差分远端采样，功率级、电感和输出电容按两相均流布局。TPS6508640 不再承担 VCCINT 主负载，具体辅助输出电压和电流必须以 XCZU15EG 电源表、TPS6508640 预编程版本和器件数据手册逐项核对。

## 目录结构

```text
.
├─ docs/                      # 总体设计文档与设计决策记录
├─ hardware/
│  ├─ powerdesign/            # 电源方案设计与选型资料
│  │  └─ resource/            # 数据手册、参考设计、设计资料笔记
│  ├─ schematic/              # 原理图
│  ├─ pcb/                    # PCB 工程文件
│  ├─ bom/                    # 物料清单
│  └─ datasheet/              # 器件数据手册
├─ firmware/                  # 固件 / 逻辑参考设计（Vivado 工程、PetaLinux 配置）
└─ README.md
```

## 快速开始

- 电源设计说明：[hardware/powerdesign/README.md](hardware/powerdesign/README.md)
- 原始设计资料笔记：[hardware/powerdesign/resource/设计资料.md](hardware/powerdesign/resource/设计资料.md)
- 文档索引：[docs/README.md](docs/README.md)

## 参考资料

- [TI TPS546D24A 产品页](https://www.ti.com/product/TPS546D24A)
- [TI TPS546D24A 数据手册](https://www.ti.com/lit/gpn/TPS546D24A)
- [TI TPS650864 产品页](https://www.ti.com/product/TPS650864)
- [TI TPS544C25EVM-681](https://www.ti.com/tool/TPS544C25EVM-681)
- [TI PMP12004-HE 参考设计](https://www.ti.com/tool/PMP12004-HE#design-products)
