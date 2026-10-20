# XCZU15EG Accelerator Card

基于 AMD Xilinx **Zynq UltraScale+ XCZU15EG** 的加速卡（Accelerator Card）硬件工程。

## 概述

本仓库用于存放加速卡的完整设计资料，包括电源设计、原理图、PCB、BOM 与固件/参考设计。

| 项目 | 说明 |
| --- | --- |
| 主控 | XCZU15EG（Zynq UltraScale+ MPSoC，EG 器件） |
| 电源方案 | TI TPS6508640（预编程，适配 ZU6–ZU15）+ TPS544C25 / 并联功率模块 |
| 核心电压 | VCCINT 0.85 V，30–50 A |
| 状态 | 设计阶段（规划中） |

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

- [TI TPS544C25EVM-681](https://www.ti.com/tool/TPS544C25EVM-681)
- [TI PMP12004-HE 参考设计](https://www.ti.com/tool/PMP12004-HE#design-products)
