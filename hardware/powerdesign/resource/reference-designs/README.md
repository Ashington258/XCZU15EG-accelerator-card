# XCZU15EG 参考设计资料

## 已整理内容

- [HW_F25 9EG/15EG 参考设计资料包索引](HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/README.md)（文件名乱码已修复为中文，目录已拍平）
- [数据手册 Markdown 索引](../datasheet-md/README.md)（重点数据手册已用 MinerU 转成 AI 可读 Markdown）
- [核心模块电源分析](core-module-power-analysis.md)
- [核心模块 Power Tree](Power_Tree_Reference_Core_Module.drawio)
- [开发底板电源分析](baseboard-power-analysis.md)
- [开发底板 Power Tree](Power_Tree_Reference_Baseboard.drawio)
- [社区参考 DDR4 电源分析](reference-ddr4-power-analysis.md)
- [TI PMP12004-HE 参考设计资料](PMP12004-HE/README.md)
- [开源社区原理图和网表](open-source-netlist/)
- [参考 Power Tree 图片](images/reference-power-tree.png)

## 两份原理图

### 核心模块原理图

原始文件位于参考设计资料包 `02_原理图` 目录：
[MLK-CM05-9EG-15EG-IOMAX核心模块原理图-20220629.pdf](HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/02_原理图/MLK-CM05-9EG-15EG-IOMAX核心模块原理图-20220629.pdf)。电源页为 P21–P23。它负责 XCZU15EG 核心模块的 VCCINT、PS、PL、DDR 和 MGT 相关电源。

### 开发底板原理图

原始文件位于参考设计资料包 `02_原理图` 目录：
[MLK-F25-CM05-9EG-15EG-开发底板原理图-20230215.pdf](HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/02_原理图/MLK-F25-CM05-9EG-15EG-开发底板原理图-20230215.pdf)。电源页为 P27。它主要负责底板外设电源，未在该页显示 XCZU15EG 的 VCCINT 主电源。

## 原始压缩包

原始压缩包和 TI 资料压缩包统一放在上级目录的 [archives](../archives/) 中。仿真模型和计算工具按器件归档在 [TPS546D24A](../TPS546D24A/) 下。
