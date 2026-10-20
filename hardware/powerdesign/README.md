# 电源设计（Power Design）

## 方案概要

XCZU15EG 需要多路独立电源域，核心（VCCINT）电流需求较大，因此采用 **PMIC + 大电流 DC/DC** 的组合方案：

| 电源域 | 电压 | 方案 | 备注 |
| --- | --- | --- | --- |
| VCCINT（PL 核心） | 0.85 V | TPS544C25 或并联功率模块 | 30–50 A，需按实际功耗预算确认 |
| 其他 MPSoC 电源域 | 由 PMIC 预编程输出 | TPS6508640 | 预编程版本适配 ZU6–ZU15，需核对具体型号后缀 |

## 关键器件

- **TI TPS6508640**：面向 Zynq UltraScale+ ZU6–ZU15 的预编程 PMIC，提供多路降压/线性输出及电源时序控制。
- **TI TPS544C25**：单路大电流降压转换器，用于 VCCINT 等高电流轨；可多相/并联扩展。

## 参考资料

- TPS544C25EVM-681 评估板：<https://www.ti.com/tool/TPS544C25EVM-681>
- PMP12004-HE 参考设计：<https://www.ti.com/tool/PMP12004-HE#design-products>
- 本地资料笔记：[resource/设计资料.md](resource/设计资料.md)

## 待办

- [ ] 核对 TPS6508640 预编程版本与 XCZU15EG 电源域的对应关系
- [ ] 完成各电源域电流预算，确认 VCCINT 载流能力（30 A vs 50 A）
- [ ] 输出电源时序图（上电 / 掉电顺序）
- [ ] 评估散热与 PCB 铜厚 / 过孔方案
