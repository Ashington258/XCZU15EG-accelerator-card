# 数据手册 Markdown（MinerU 转换）

用本机 `mineru-doc-parse`（MinerU 3.4.4，pipeline 后端，CPU）把电源设计相关的重点数据手册/参考设计资料转成 Markdown，供 AI 读取与检索。

- 每个子目录对应一份源 PDF 的页码范围，目录内是 `<名称>.md` 和 `images/`（MinerU 裁出的插图/表格图，md 中以相对路径引用）。
- 页码为**源 PDF 的 1-based 物理页码**；转换时按页范围抽取后再送入 MinerU，因此 md 中的页序从 1 开始，不代表源 PDF 的原始页码。
- 表格由 MinerU 转成 HTML `<table>`，公式为 `$...$` / `$$...$$`。

## 已转换清单

| 目录 / Markdown | 源 PDF | 源页码 | 页数 | 内容 |
| --- | --- | --- | ---: | --- |
| [ds925-zynq-ultrascale-plus-addc-p1-21](ds925-zynq-ultrascale-plus-addc-p1-21/ds925-zynq-ultrascale-plus-addc-p1-21.md) | [06_芯片手册/01_FPGA/ds925-zynq-ultrascale-plus-addc.pdf](../reference-designs/HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/06_芯片手册/01_FPGA/ds925-zynq-ultrascale-plus-addc.pdf) | P1–P21 | 21 | Zynq UltraScale+ 数据手册 DC 章节：绝对最大额定值、推荐工作条件、速度等级与工作电压、DC 特性、输入过冲/下冲、静态电流、PS/PL 上电掉电时序、DC 输入输出电平（含 LVDS） |
| [ug583-ultrascale-pcb-design-ch1-p16-48](ug583-ultrascale-pcb-design-ch1-p16-48/ug583-ultrascale-pcb-design-ch1-p16-48.md) | [06_芯片手册/01_FPGA/ug583-ultrascale-pcb-design.pdf](../reference-designs/HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/06_芯片手册/01_FPGA/ug583-ultrascale-pcb-design.pdf) | P16–P48 | 33 | UG583 第 1 章 Power Distribution System in UltraScale Devices（电源分配、去耦、PDN 设计） |
| [tps546d24a-p1-47](tps546d24a-p1-47/tps546d24a-p1-47.md) | [TPS546D24A/datasheet/tps546d24a.pdf](../TPS546D24A/datasheet/tps546d24a.pdf) | P1–P47 | 47 | 特性、引脚配置、规格（绝对最大额定值/推荐工作条件/热信息/电气特性/典型特性）、详细说明（控制、AVIN/PVIN、UVLO、启停、差分采样、VOUT/AVS、预偏置、软停止、PGOOD、频率/同步、主从检测、均流、遥测、保护、PMBus 地址与连接、主/从模式、pin strapping） |
| [tps546d24a-p149-168](tps546d24a-p149-168/tps546d24a-p149-168.md) | [TPS546D24A/datasheet/tps546d24a.pdf](../TPS546D24A/datasheet/tps546d24a.pdf) | P149–P168 | 20 | 应用与实现：典型应用设计流程、两相应用（频率、电感、输入/输出电容、旁路、自举、R-C 吸收、VSEL、MSEL1 补偿、MSEL2 软启动/OCP/堆叠、EN/UVLO、VSHARE、SYNC、VOSNS、从机悬空引脚）、四相应用、电源建议、Layout |
| [tps650864-p1-62](tps650864-p1-62/tps650864-p1-62.md) | [TPS6508640/datasheet/tps650864.pdf](../TPS6508640/datasheet/tps650864.pdf) | P1–P62 | 62 | 特性、器件对比表、引脚、规格（各电源轨电气特性、I²C/数字信号、时序）、详细说明（TPS6508640/86401/8641/86470 设计设置与 OTP 概要、SMPS/LDO/负载开关、PG/GPO、上下电时序、工作模式、I²C 接口、寄存器映射概要） |
| [tps650864-p106-120](tps650864-p106-120/tps650864-p106-120.md) | [TPS6508640/datasheet/tps650864.pdf](../TPS6508640/datasheet/tps650864.pdf) | P106–P120 | 15 | 应用与布局：典型应用设计流程、应用曲线、Layout、VIN 5 V 应用、电源耦合与 Bulk 电容、Dos and Don'ts、修订历史、封装信息 |
| [mlk-cm05-core-hardware-manual](mlk-cm05-core-hardware-manual/mlk-cm05-core-hardware-manual.md) | [01_硬件手册/MLK-CM04-CM05-9EG-15EG-1156核心模块硬件使用手册-20220621.pdf](../reference-designs/HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/01_硬件手册/MLK-CM04-CM05-9EG-15EG-1156核心模块硬件使用手册-20220621.pdf) | P1–P41 | 41 | 核心模块硬件使用手册全文（概述、DDR、QSPI、eMMC、时钟、上电复位、电源管理、电源、连接器定义、等长说明、BANK 分布、尺寸、命名规则） |
| [mlk-f25-baseboard-hardware-manual](mlk-f25-baseboard-hardware-manual/mlk-f25-baseboard-hardware-manual.md) | [01_硬件手册/MLK-F25-CM05-9EG-15EG-1156开发板硬件使用手册-20230215.pdf](../reference-designs/HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/01_硬件手册/MLK-F25-CM05-9EG-15EG-1156开发板硬件使用手册-20230215.pdf) | P1–P45 | 45 | 开发底板硬件使用手册全文（外设与接口、BANK 分布、尺寸、命名规则） |
| [mlk-cm05-adj-voltage-note](mlk-cm05-adj-voltage-note/mlk-cm05-adj-voltage-note.md) | [07_ADJ改电压说明（必读）/MLK_CM05-ADJ改电压说明-20231211.pdf](../reference-designs/HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/07_ADJ改电压说明（必读）/MLK_CM05-ADJ改电压说明-20231211.pdf) | P1–P4 | 4 | BANK66/BANK67 ADJ 电压（1.2 V / 1.8 V）配置说明（磁珠与电阻选焊） |
| [mlk-cm05-core-schematic-p21-23](mlk-cm05-core-schematic-p21-23/mlk-cm05-core-schematic-p21-23.md) | [02_原理图/MLK-CM05-9EG-15EG-IOMAX核心模块原理图-20220629.pdf](../reference-designs/HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/02_原理图/MLK-CM05-9EG-15EG-IOMAX核心模块原理图-20220629.pdf) | P21–P23 | 3 | 核心模块原理图电源页 |
| [mlk-f25-baseboard-schematic-p27](mlk-f25-baseboard-schematic-p27/mlk-f25-baseboard-schematic-p27.md) | [02_原理图/MLK-F25-CM05-9EG-15EG-开发底板原理图-20230215.pdf](../reference-designs/HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/02_原理图/MLK-F25-CM05-9EG-15EG-开发底板原理图-20230215.pdf) | P27 | 1 | 开发底板原理图 P27 POWER 页 |

## 未转换（按需补转）

以下资料体量大或当前阶段暂不需要，整本转换成本高（CPU pipeline 约 1 分钟/页），需要时按页范围补转：

- **TPS546D24A PMBus 寄存器详解**：源 PDF P48–P148（`INTERLEAVE`、`STACK_CONFIG`、`USER_DATA_01/05`、`VOUT_COMMAND` 等寄存器）。当前只转了寄存器映射之前的说明与后面的应用章节。
- **TPS650864 I²C 寄存器详解**：源 PDF P63–P105（BUCK/LDO VID、PG/GPO、故障掩码等寄存器）。
- **UG583 其余章节**：P49 起（存储器接口 PCB 指南、PS 接口、SelectIO、PCB 工艺基础等）。
- **UG1075 封装引脚**（216p）：做 1156 封装管脚分配时按器件/章节转。
- **UG1085 TRM**（1178p）：不要整本转，按章节抽取。
- **参考设计 02_POWER 的 10 份电源芯片手册**：`LD39100PUR`、`MAX8902BATA_V+T`、`MIC2544_1YM`、`TPS54327DDAR`、`XC6206P182MR`、`tps51206`、`tps54821`、`tps7a85`、`tps82130`、`tpsm846c24`。
- **03_DDR 颗粒手册**：`MT40A256M16GE_083E`、`MT40A512M16LY-062E ITE`（注意：项目锁定的 DDR 是 `MT40A1G16TB-062E:F`，不在参考设计包内，需另行获取）。
- **其余接口/外设器件手册**：`06_芯片手册` 下 `04_QSPI` 至 `18_其他`。
- **原理图其他页、DXF、连接器封装库、BOM**：非文本手册，按需查阅原文件。

## 补转命令

```powershell
# 先拷出所需页码范围（可选），再调用包装脚本；页码为 0-based 闭区间
powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\.copilot\skills\mineru-doc-parse\scripts\mineru-parse.ps1" "<pdf 路径>" -StartPage <起始页> -EndPage <结束页> -Method txt -OutputDir "<输出目录>"
```

- 已有同名结果默认复用，重转加 `-Force`。
- 产物目录为 `<输出目录>/<文档名>/txt/<文档名>.md`，附带 `images/`、`_content_list.json`、`_middle.json` 等；本目录只保留 `<名称>.md` 与 `images/`，中间文件（`_origin.pdf`、`_layout.pdf`、`_span.pdf`、`_middle.json`、`_model.json`）已清理。
