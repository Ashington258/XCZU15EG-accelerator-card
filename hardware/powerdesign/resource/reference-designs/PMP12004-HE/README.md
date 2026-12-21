# TI PMP12004-HE 参考设计资料

## 来源

- [PMP12004-HE 产品页](https://www.ti.com/tool/PMP12004-HE)
- [测试报告](https://www.ti.com/lit/ug/tidubm0a/tidubm0a.pdf)
- [TI 设计文件页面](https://www.ti.com/tool/PMP12004-HE#design-products)

## 已下载文件

- [TIDUBM0A 测试报告](TIDUBM0A_PMP12004-HE_test-report.pdf)
- [TIDRL68 原理图](TIDRL68_PMP12004-HE_schematic.pdf)
- [TIDRL69 BOM](TIDRL69_PMP12004-HE_BOM.pdf)
- [TIDRL70 装配图](TIDRL70_PMP12004-HE_assembly.pdf)

## 后端器件识别

PMP12004-HE 的 BOM 和原理图识别出：

| 功能 | 器件 | 结论 |
| --- | --- | --- |
| PMIC | `TPS6508640A0RSKR` | 多路 Buck、LDO、PG/EN 和 I²C 管理 |
| 主高电流降压 | `TPS544C25RVF` | 30 A 级 PMBus 降压器 |
| 低噪声后级 LDO | `TPS74901RGWT`，U3/U4 | 3 A 可调 LDO，用于参考设计中的低噪声后级支路 |
| 同步 Buck 功率级 | `CSD87331Q3D` | TPS544C25 配套功率 MOSFET |

该参考设计没有使用 TPS51200 作为 DDR4 VTT 终端器件。它的价值在于展示 TPS6508640 之后使用低噪声、可调 LDO 作为后端电源的做法。

`TPS74901` 不是 TPS6508640 的必备外围器件。它只有在某一路负载对纹波、PSRR 或噪声有较高要求，并且允许通过 LDO 承受压差和功耗时才需要。PCIe 或光口本身不自动要求使用 TPS74901，是否使用应由 FPGA MGT 电源噪声预算、光模块电源规范和实测验证决定。

## 与当前项目的对齐结论

- 当前项目保留 `2 × TPS546D24A` 作为 VCCINT 主电源，不能直接替换回 TPS544C25。
- 当前项目保留 TPS6508640 作为辅助 PMIC。
- DDR4 PL DDR 的 VTT/VTTREF 仍建议采用独立 TPS51200。
- MGTAVCC、MGTAVTT、VMGTVCCAUX 是否需要 TPS74901 类低噪声 LDO，取决于是否启用高速收发器和 AMD 的噪声要求。
- TPS74901 不能自动视为 DDR VTT 器件。它适合低噪声 source-only 后级，DDR VTT 必须使用具备 source/sink 特性的终端电源器件。
- PMP12004-HE 的输出电流和输出映射属于其专用设计，不能直接作为 TPS6508640A0 的通用 OTP 映射。
