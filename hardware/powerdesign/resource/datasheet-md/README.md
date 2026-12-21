# 数据手册 Markdown（MinerU 转换）

状态：**全部完成**（更新于 2026-12-20 23:26）

用本机 `mineru-doc-parse`（MinerU 3.4.4，pipeline 后端，CPU）把 XCZU15EG 电源设计相关的重点数据手册转成 Markdown，供 AI 读取与检索。

- 每个子目录对应一份源 PDF 的页码范围，目录内为 `<名称>.md` 和 `images/`（MinerU 裁出的插图/表格图片，md 中以相对路径引用）。
- 页码均为**源 PDF 的 1-based 物理页码**；片段是抽取后单独送入 MinerU 的，md 中不体现原 PDF 页码，请按本表页码对应原 PDF。
- 表格由 MinerU 转为 HTML `<table>`，公式为 `$...$` / `$$...$$`。
- 完整机器可读清单见 [_manifest.json](_manifest.json)。

## 已转换内容

### TI TPS546D24A

- 源文件：[tps546d24a.pdf](../TPS546D24A/datasheet/tps546d24a.pdf)（179 页）— 同步降压转换器，用于本项目 2 × TPS546D24A 堆叠 VCCINT 0.85 V 主电源
- 已转换：179 / 179 页（P1–P179）

| 片段 | 源页码 | 页数 | 字符数 | 插图 | 内容（md 标题） |
| --- | --- | ---: | ---: | ---: | --- |
| [tps546d24a-p1-8](tps546d24a-p1-8/tps546d24a-p1-8.md) | P1–P8 | 8 | 33,769 | 13 | TPS546D24A 2.95-V to 16-V, 40-A, Up to 4× Stackable, PMBus® Buck Converter；1 Features；2 Applications |
| [tps546d24a-p9-15](tps546d24a-p9-15/tps546d24a-p9-15.md) | P9–P15 | 7 | 37,580 | 41 | 6.6 Typical Characteristics |
| [tps546d24a-p16-18](tps546d24a-p16-18/tps546d24a-p16-18.md) | P16–P18 | 3 | 2,342 | 17 |  |
| [tps546d24a-p19-28](tps546d24a-p19-28/tps546d24a-p19-28.md) | P19–P28 | 10 | 21,742 | 16 | 7 Detailed Description；7.1 Overview；7.2 Functional Block Diagram |
| [tps546d24a-p29-38](tps546d24a-p29-38/tps546d24a-p29-38.md) | P29–P38 | 10 | 50,391 | 10 | 7.3.10 Power Good (PGOOD)；7.3.11 Set Switching Frequency；7.3.12 Frequency Synchronization |
| [tps546d24a-p39-47](tps546d24a-p39-47/tps546d24a-p39-47.md) | P39–P47 | 9 | 49,767 | 16 | Note；7.5.2.1 Programming MSEL1；7.5.2.2 Programming MSEL2 |
| [tps546d24a-p48-56](tps546d24a-p48-56/tps546d24a-p48-56.md) | P48–P56 | 9 | 23,043 | 21 | 7.6.2 (01h) OPERATION；7.6.3 (02h) ON\_OFF\_CONFIG；7.6.4 (03h) CLEAR\_FAULTS |
| [tps546d24a-p57-64](tps546d24a-p57-64/tps546d24a-p57-64.md) | P57–P64 | 8 | 22,312 | 22 | 7.6.10 (1Bh) SMBALERT\_MASK；7.6.11 (1Bh) SMBALERT\_MASK\_VOUT；SMBALERT\_MASK bits for the STATUS\_VOUT command |
| [tps546d24a-p65-73](tps546d24a-p65-73/tps546d24a-p65-73.md) | P65–P73 | 9 | 24,625 | 22 | 7.6.18 (20h) VOUT\_MODE；Changing VOUT\_MODE；7.6.19 (21h) VOUT\_COMMAND |
| [tps546d24a-p74-82](tps546d24a-p74-82/tps546d24a-p74-82.md) | P74–P82 | 9 | 32,023 | 27 | 7.6.25 (29h) VOUT\_SCALE\_LOOP；Data Validity；7.6.26 (2Bh) VOUT\_MIN |
| [tps546d24a-p83-92](tps546d24a-p83-92/tps546d24a-p83-92.md) | P83–P92 | 10 | 33,958 | 27 | 7.6.33 (40h) VOUT\_OV\_FAULT\_LIMIT；Hardware Support and Value Mapping；7.6.34 (41h) VOUT\_OV\_FAULT\_RESPONSE |
| [tps546d24a-p93-99](tps546d24a-p93-99/tps546d24a-p93-99.md) | P93–P99 | 7 | 22,498 | 18 | Command Resolution and NVM Store/Restore Behavior；7.6.43 (50h) OT\_FAULT\_RESPONSE；7.6.44 (51h) OT\_WARN\_LIMIT |
| [tps546d24a-p100-105](tps546d24a-p100-105/tps546d24a-p100-105.md) | P100–P105 | 6 | 20,519 | 18 | 7.6.48 (60h) TON\_DELAY；7.6.50 (62h) TON\_MAX\_FAULT\_LIMIT；7.6.52 (64h) TOFF\_DELAY |
| [tps546d24a-p106-115](tps546d24a-p106-115/tps546d24a-p106-115.md) | P106–P115 | 10 | 33,857 | 27 | 7.6.54 (78h) STATUS\_BYTE；7.6.55 (79h) STATUS\_WORD；7.6.56 (7Ah) STATUS\_VOUT |
| [tps546d24a-p116-126](tps546d24a-p116-126/tps546d24a-p116-126.md) | P116–P126 | 11 | 32,293 | 33 | 7.6.63 (88h) READ\_VIN；PHASE Behavior；7.6.65 (8Ch) READ\_IOUT |
| [tps546d24a-p127-135](tps546d24a-p127-135/tps546d24a-p127-135.md) | P127–P135 | 9 | 41,715 | 19 | 7.6.74 (B1h) USER\_DATA\_01 (COMPENSATION\_CONFIG)；7.6.75 (B5h) USER\_DATA\_05 (POWER\_STAGE\_CONFIG)；7.6.76 (D0h) MFR\_SPECIFIC\_00 (TELEMETRY\_CONFIG) |
| [tps546d24a-p136-143](tps546d24a-p136-143/tps546d24a-p136-143.md) | P136–P143 | 8 | 26,648 | 22 | 7.6.79 (DCh) MFR\_SPECIFIC\_12 (STATUS\_PHASE)；7.6.81 (ECh) MFR\_SPECIFIC\_28 (STACK\_CONFIG)；7.6.82 (EDh) MFR\_SPECIFIC\_29 (MISC\_OPTIONS) |
| [tps546d24a-p144-148](tps546d24a-p144-148/tps546d24a-p144-148.md) | P144–P148 | 5 | 15,269 | 11 | 7.6.86 (F1h) MFR\_SPECIFIC\_33 (SIMULATE\_FAULT)；7.6.87 (FCh) MFR\_SPECIFIC\_44 (FUSION\_ID0)；7.6.88 (FDh) MFR\_SPECIFIC\_45 (FUSION\_ID1) |
| [tps546d24a-p149-168](tps546d24a-p149-168/tps546d24a-p149-168.md) | P149–P168 | 20 | 60,692 | 52 | 8 Application and Implementation；Note；8.1 Application Information |
| [tps546d24a-p169-179](tps546d24a-p169-179/tps546d24a-p169-179.md) | P169–P179 | 11 | 12,809 | 13 | 11 Device and Documentation Support；11.1 Device Support；11.1.1 Third-Party Products Disclaimer |

### TI TPS6508640

- 源文件：[tps650864.pdf](../TPS6508640/datasheet/tps650864.pdf)（129 页）— PMIC，用于本项目 XCZU15EG 辅助电源域与时序
- 已转换：129 / 129 页（P1–P129）

| 片段 | 源页码 | 页数 | 字符数 | 插图 | 内容（md 标题） |
| --- | --- | ---: | ---: | ---: | --- |
| [tps650864-p1-10](tps650864-p1-10/tps650864-p1-10.md) | P1–P10 | 10 | 35,987 | 12 | TPS650864 Configurable Multirail PMU for Xilinx® MPSoCs and FPGAs；1 Features；2 Applications |
| [tps650864-p11-20](tps650864-p11-20/tps650864-p11-20.md) | P11–P20 | 10 | 52,317 | 23 | 6.6 Electrical Characteristics: Reference and Monitoring System；6.6 Electrical Characteristics: Reference and Monitoring System (continued)；6.7 Electrical Characteristics: Buck Controllers |
| [tps650864-p21-30](tps650864-p21-30/tps650864-p21-30.md) | P21–P30 | 10 | 14,581 | 13 | 7 Detailed Description；7.1 Overview；7.2 Functional Block Diagram |
| [tps650864-p31-40](tps650864-p31-40/tps650864-p31-40.md) | P31–P40 | 10 | 16,978 | 18 | 7.4.1 TPS65086401 OTP Summary；7.5 TPS6508641 Design and Settings；Figure 7-10. TPS6508641 Full Power Domain Flexibility Power Map Example |
| [tps650864-p41-50](tps650864-p41-50/tps650864-p41-50.md) | P41–P50 | 10 | 39,576 | 18 | 7.6.1 TPS65086470 OTP Summary；7.7 SMPS Voltage Regulators；7.7.1 Controller Overview |
| [tps650864-p51-60](tps650864-p51-60/tps650864-p51-60.md) | P51–P60 | 10 | 17,069 | 13 | 7.8 LDOs and Load Switches；7.8.1 VTT LDO；7.8.2 LDOA1–LDOA3 |
| [tps650864-p61-70](tps650864-p61-70/tps650864-p61-70.md) | P61–P70 | 10 | 58,357 | 36 | 7.13 Register Maps；7.13.1 Register Map Summary；7.13.4 IRQ: PMIC Interrupt Register (offset = 02h) [reset = 0000 0000] |
| [tps650864-p71-80](tps650864-p71-80/tps650864-p71-80.md) | P71–P80 | 10 | 43,784 | 29 | 7.13.18 DISCHCTRL1: 1st Discharge Control Register (offset = 40h) [reset = X]；7.13.19 DISCHCTRL2: 2nd Discharge Control Register (offset = 41h) [reset = X]；7.13.20 DISCHCTRL3: 3rd Discharge Control Register (offset = 42h) [reset = X] |
| [tps650864-p81-90](tps650864-p81-90/tps650864-p81-90.md) | P81–P90 | 10 | 45,376 | 21 | 7.13.32 LDOA3VID: LDOA3 VID Register (offset = 9Bh) [reset = X]；7.13.33 BUCK123CTRL: BUCK1-3 Control Register (offset = 9Ch) [reset = X]；7.13.34 PG\_DELAY2: 2nd Power Good Delay Register (offset = 9Dh) [reset = X] |
| [tps650864-p91-100](tps650864-p91-100/tps650864-p91-100.md) | P91–P100 | 10 | 47,983 | 22 | 7.13.42 GPO4PG\_CTRL1: 1st GPO4 PG Control Register (offset = A6h) [reset = X]；7.13.43 GPO4PG\_CTRL2: 2nd GPO4 PG Control Register (offset = A7h) [reset = X]；7.13.44 GPO2PG\_CTRL1: 1st GPO2 PG Control Register (offset = A8h) [reset = X] |
| [tps650864-p101-110](tps650864-p101-110/tps650864-p101-110.md) | P101–P110 | 10 | 28,094 | 18 | 8 Applications, Implementation, and Layout；Note；8.1 Application Information |
| [tps650864-p111-120](tps650864-p111-120/tps650864-p111-120.md) | P111–P120 | 10 | 22,845 | 8 | 8.2.2.1.3 Selecting the FETs；8.2.2.1.4 Bootstrap Capacitor；8.2.2.1.5 Setting the Current Limit |
| [tps650864-p121-129](tps650864-p121-129/tps650864-p121-129.md) | P121–P129 | 9 | 22,176 | 12 | PACKAGING INFORMATION |

### AMD DS925 Zynq UltraScale+ MPSoC Data Sheet

- 源文件：[ds925-zynq-ultrascale-plus-addc.pdf](../reference-designs/HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/06_芯片手册/01_FPGA/ds925-zynq-ultrascale-plus-addc.pdf)（102 页）— Zynq UltraScale+ 数据手册（电源域电压、时序、DC/AC 特性）
- 已转换：102 / 102 页（P1–P102）

| 片段 | 源页码 | 页数 | 字符数 | 插图 | 内容（md 标题） |
| --- | --- | ---: | ---: | ---: | --- |
| [ds925-p1-10](ds925-p1-10/ds925-p1-10.md) | P1–P10 | 10 | 60,204 | 14 | Zynq UltraScale+ MPSoC Data Sheet: DC and AC Switching Characteristics；Summary；DC Characteristics |
| [ds925-p11-20](ds925-p11-20/ds925-p11-20.md) | P11–P20 | 10 | 81,643 | 16 | Quiescent Supply Current；Power Supply Sequencing；PS Power-On/Off Power Supply Sequencing |
| [ds925-p21-30](ds925-p21-30/ds925-p21-30.md) | P21–P30 | 10 | 73,227 | 20 | LVDS DC Specifications (LVDS\_25)；LVDS DC Specifications (LVDS)；AC Switching Characteristics |
| [ds925-p31-40](ds925-p31-40/ds925-p31-40.md) | P31–P40 | 10 | 58,966 | 23 | PS Configuration；PS Interface Specifications；PS Quad-SPI Controller Interface |
| [ds925-p41-50](ds925-p41-50/ds925-p41-50.md) | P41–P50 | 10 | 68,758 | 21 | PS-GTR Transceiver；PS System Monitor Specifications；Programmable Logic (PL) Performance Characteristics |
| [ds925-p51-60](ds925-p51-60/ds925-p51-60.md) | P51–P60 | 10 | 171,000 | 14 | IOB High Performance (HP) Switching Characteristics；IOB 3-state Output Switching Characteristics；Input Delay Measurement Methodology |
| [ds925-p61-70](ds925-p61-70/ds925-p61-70.md) | P61–P70 | 10 | 60,045 | 14 | Block RAM and FIFO Switching Characteristics；UltraRAM Switching Characteristics；Input/Output Delay Switching Characteristics |
| [ds925-p71-80](ds925-p71-80/ds925-p71-80.md) | P71–P80 | 10 | 73,027 | 23 | Package Parameter Guidelines；GTH Transceiver Specifications；GTH Transceiver DC Input and Output Levels |
| [ds925-p81-90](ds925-p81-90/ds925-p81-90.md) | P81–P90 | 10 | 75,390 | 19 | GTH Transceiver Electrical Compliance；GTY Transceiver Specifications；GTY Transceiver DC Input and Output Levels |
| [ds925-p91-100](ds925-p91-100/ds925-p91-100.md) | P91–P100 | 10 | 55,671 | 18 | GTY Transceiver Electrical Compliance；Integrated Interface Block for Interlaken；Integrated Interface Block for 100G Ethernet MAC and PCS |
| [ds925-p101-102](ds925-p101-102/ds925-p101-102.md) | P101–P102 | 2 | 7,878 | 1 | Please Read: Important Legal Notices；AUTOMOTIVE APPLICATIONS DISCLAIMER |

### AMD UG583 UltraScale Architecture PCB Design

- 源文件：[ug583-ultrascale-pcb-design.pdf](../reference-designs/HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/06_芯片手册/01_FPGA/ug583-ultrascale-pcb-design.pdf)（320 页）— UltraScale PCB 设计指南（重点转第 1 章电源分配与 PS 接口章节）
- 已转换：45 / 320 页（P16–P48, P178–P189）

| 片段 | 源页码 | 页数 | 字符数 | 插图 | 内容（md 标题） |
| --- | --- | ---: | ---: | ---: | --- |
| [ug583-ch1-p16-26](ug583-ch1-p16-26/ug583-ch1-p16-26.md) | P16–P26 | 11 | 68,597 | 16 | Power Distribution System in UltraScale Devices；Introduction to UltraScale Architecture；Introduction |
| [ug583-ch1-p27-37](ug583-ch1-p27-37/ug583-ch1-p27-37.md) | P27–P37 | 11 | 44,382 | 13 | Notes:；VCC\_PSDDR\_PLL Supply；Video Codec Unit (MPSoC EV Devices Only) |
| [ug583-ch1-p38-48](ug583-ch1-p38-48/ug583-ch1-p38-48.md) | P38–P48 | 11 | 24,788 | 16 | Always On: Optimized for Power and/or Efficiency (-1L and -2L Devices)；Always On: Optimized for PL Performance (-3 Devices)；Notes: |
| [ug583-ch4-ps-interface-p178-189](ug583-ch4-ps-interface-p178-189/ug583-ch4-ps-interface-p178-189.md) | P178–P189 | 12 | 17,864 | 11 | PCB Guidelines for the PS Interface in the Zynq UltraScale+ MPSoC；Boot Mode；CAN |

### MLK-CM05 核心模块硬件使用手册

- 源文件：[MLK-CM04-CM05-9EG-15EG-1156核心模块硬件使用手册-20220621.pdf](../reference-designs/HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/01_硬件手册/MLK-CM04-CM05-9EG-15EG-1156核心模块硬件使用手册-20220621.pdf)（41 页）— 参考设计核心模块硬件手册（电源管理 P18–P24）
- 已转换：41 / 41 页（P1–P41）

| 片段 | 源页码 | 页数 | 字符数 | 插图 | 内容（md 标题） |
| --- | --- | ---: | ---: | ---: | --- |
| [mlk-cm05-core-manual-p1-14](mlk-cm05-core-manual-p1-14/mlk-cm05-core-manual-p1-14.md) | P1–P14 | 14 | 21,864 | 23 | MLK-CM04-CM05-9EG-15EG-1156 核心模块硬件使用手册此文档汇总9EG/15EG DDRMAX及IOMAX；注：目前仅15EG有-1速度等级芯片可选；微信扫码注册米联客技术论坛 www.uisrc.com免费享受更多资源 |
| [mlk-cm05-core-manual-p15-28](mlk-cm05-core-manual-p15-28/mlk-cm05-core-manual-p15-28.md) | P15–P28 | 14 | 31,770 | 36 | 4:EMMC；5:系统时钟；6:上电复位 |
| [mlk-cm05-core-manual-p29-41](mlk-cm05-core-manual-p29-41/mlk-cm05-core-manual-p29-41.md) | P29–P41 | 13 | 26,804 | 11 | 注：J4 连接器中的 BANK66 仅 IOMAX 版本有引出；；14:等长描述；DDRMAX版本 |

### MLK-F25 开发板硬件使用手册

- 源文件：[MLK-F25-CM05-9EG-15EG-1156开发板硬件使用手册-20230215.pdf](../reference-designs/HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/01_硬件手册/MLK-F25-CM05-9EG-15EG-1156开发板硬件使用手册-20230215.pdf)（45 页）— 参考设计开发底板硬件手册
- 已转换：45 / 45 页（P1–P45）

| 片段 | 源页码 | 页数 | 字符数 | 插图 | 内容（md 标题） |
| --- | --- | ---: | ---: | ---: | --- |
| [mlk-f25-baseboard-manual-p1-15](mlk-f25-baseboard-manual-p1-15/mlk-f25-baseboard-manual-p1-15.md) | P1–P15 | 15 | 20,696 | 19 | MLK-F25-CM05-9EG-15EG 开发板硬件使用手册此开发板兼容9EG/15EG IOMAX(09B/15B)；微信扫码注册米联客技术论坛 www.uisrc.com免费享受更多资源；目录 |
| [mlk-f25-baseboard-manual-p16-30](mlk-f25-baseboard-manual-p16-30/mlk-f25-baseboard-manual-p16-30.md) | P16–P30 | 15 | 6,483 | 43 | 5:SD 卡；6:系统时钟；7:上电复位 |
| [mlk-f25-baseboard-manual-p31-45](mlk-f25-baseboard-manual-p31-45/mlk-f25-baseboard-manual-p31-45.md) | P31–P45 | 15 | 12,592 | 55 | 17: RS485；18: HDMI IN 1080P；19:HDMI 4K |

### MLK_CM05 ADJ 改电压说明

- 源文件：[MLK_CM05-ADJ改电压说明-20231211.pdf](../reference-designs/HW_F25_9EG_15EG/HW_F25_20230215_CM05_9EG_15EG_1156_20220629_FB/07_ADJ改电压说明（必读）/MLK_CM05-ADJ改电压说明-20231211.pdf)（4 页）— 核心板 BANK66/BANK67 ADJ 电压配置（必读）
- 已转换：4 / 4 页（P1–P4）

| 片段 | 源页码 | 页数 | 字符数 | 插图 | 内容（md 标题） |
| --- | --- | ---: | ---: | ---: | --- |
| [mlk-cm05-adj-voltage-note](mlk-cm05-adj-voltage-note/mlk-cm05-adj-voltage-note.md) | P1–P4 | 4 | 1,294 | 2 | 此文档说明适用于 9EG/15EG IOMAX 核心板 |

## 未转换（供参考，不在本轮队列）

- 参考设计 `06_芯片手册/02_POWER` 的 10 份电源芯片手册（LD39100、MAX8902、MIC2544、TPS54327、XC6206、tps51206、tps54821、tps7a85、tps82130、tpsm846c24）
- `03_DDR` 的 `MT40A256M16GE` / `MT40A512M16LY-062E`（注意：项目锁定的 DDR 颗粒为 `MT40A1G16TB-062E:F`，本资料包内没有）
- `06_芯片手册` 下 `04_QSPI` 至 `18_其他` 的接口/外设器件手册
- UG1075（封装引脚，216p）、UG1085（TRM，1178p）、UG583 其余章节（存储器接口、SelectIO、PCB 工艺等）
- 原理图（PDF 原文件可直接查看；矢量文字层完好）及 DXF / 封装库 / BOM

## 补转命令

```powershell
# 若需补转，按页范围调用包装脚本（页码 0-based 闭区间）
powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\.copilot\skills\mineru-doc-parse\scripts\mineru-parse.ps1" "<pdf 路径>" -StartPage <起始页> -EndPage <结束页> -Method txt -OutputDir "<输出目录>"
```
