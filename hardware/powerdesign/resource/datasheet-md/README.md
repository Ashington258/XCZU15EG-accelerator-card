# 数据手册与参考设计手册

每份原始文档对应一个 Markdown 文件。页码按 PDF 物理页从 1 起算，可在文档顶部按页段跳转。MinerU 3.4.4 转换的表格和公式可能有识别误差，设计参数请核对原件。

| Markdown | 转换时的 PDF 页码 | 完整 PDF 或原文件名 |
| --- | --- | --- |
| [TI TPS546D24A](../TPS546D24A/datasheet/tps546d24a.md) | P1–179 | [tps546d24a.pdf](../TPS546D24A/datasheet/tps546d24a.pdf) |
| [TI TPS650864 系列](../TPS6508640/datasheet/tps650864.md) | P1–129 | [tps650864.pdf](../TPS6508640/datasheet/tps650864.pdf) |
| [AMD DS925 Zynq UltraScale+ MPSoC 数据手册](../XCZU15EG/datasheet/ds925.md) | v1.14 P1–102 | [DS925 v1.30（113 页）](../XCZU15EG/datasheet/ds925-zynq-ultrascale-plus.pdf) |
| [AMD UG583 PCB 设计指南（节选）](../XCZU15EG/datasheet/ug583.md) | v1.14 P16–48、P178–189 | [UG583 v1.29（381 页）](../XCZU15EG/datasheet/ug583-ultrascale-pcb-design.pdf) |
| [MLK-CM05 核心模块硬件使用手册](../reference-designs/MLK-CM05/datasheet/mlk-cm05.md) | P1–41 | `MLK-CM04-CM05-9EG-15EG-1156核心模块硬件使用手册-20220621.pdf` |
| [MLK-CM05 ADJ 改电压说明](../reference-designs/MLK-CM05/datasheet/adj-voltage.md) | P1–4 | `MLK_CM05-ADJ改电压说明-20231211.pdf` |
| [MLK-F25 开发板硬件使用手册](../reference-designs/MLK-F25/datasheet/mlk-f25.md) | P1–45 | `MLK-F25-CM05-9EG-15EG-1156开发板硬件使用手册-20230215.pdf` |

[转换清单](_manifest.json) 保留各页段的原始统计和跳转路径。[_sources](_sources/) 仅存放部分 PDF 切片。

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
