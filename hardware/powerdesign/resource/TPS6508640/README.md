# TPS6508640 资料

## 在本项目中的用途

TPS6508640 作为 XCZU15EG 的辅助 PMIC，负责 VCCINT 以外的 MPSoC 电源域、PG/EN 信号和上电时序。VCCINT 由两颗 TPS546D24A 独立承担。

TPS6508640 的具体 OTP/预编程后缀必须在下单前锁定。通用 TPS650864 数据手册只能作为器件族资料，不能单独证明某个 TPS6508640 变体已经完成 XCZU15EG 的输出映射。

## 官方资料

- [TI TPS650864 产品页](https://www.ti.com/product/TPS650864)
- TPS650864 数据手册 [Markdown](datasheet/tps650864.md) · [PDF](datasheet/tps650864.pdf) · [TI 官网](https://www.ti.com/lit/gpn/TPS650864)
- [TI PSpice for TI](https://www.ti.com/tool/PSPICE-FOR-TI)
- [TI 参考设计搜索](https://www.ti.com/reference-designs/index.html)
- [TI 电源管理产品搜索](https://www.ti.com/power-management/overview.html)
- [TI PMP12004-HE 参考设计](../reference-designs/PMP12004-HE/README.md)

## 已核对的关键参数

| 项目 | 结论 |
| --- | --- |
| 输入电压 | 5.6–21 V，12 V 板级输入可用 |
| 电源功能 | 多路降压、LDO、负载开关、PG、EN 和电源时序 |
| 控制接口 | I²C，最高支持 1 MHz，具体配置由器件版本和系统软件确定 |
| 配置方式 | 工厂 OTP/预编程，部分功能可软件配置 |
| 适用范围 | TI 标注面向 Xilinx FPGA 和 Zynq UltraScale+，具体输出仍需逐路核对 |
| 设计重点 | OTP 型号、输出映射、电流余量、时序、PG/RESET、未使用输出处理 |

## 必须取得的资料

- 实际采购型号的完整料号和订单可编程信息。
- 对应 OTP 配置表或 TI 提供的设计确认资料。
- 每一路输出的默认电压、最大电流、启动顺序、PG 归属和 EN 归属。
- XCZU15EG 电源域与 TPS6508640 输出的逐路映射表。
- 外部电感、电容、反馈和输入旁路器件的推荐值及容差要求。

## 原理图设计检查表

- [ ] 用实际 TPS6508640 料号核对输入范围、OTP 配置和输出映射。
- [ ] 将 XCZU15EG 的 VCCINT、VCCBRAM、VCCAUX、各 VCCO、PLL/模拟电源、DDR/外部器件电源逐路列入功耗表。
- [ ] 确认哪些电源由 TPS6508640 直接提供，哪些电源需要独立负载点或外部稳压器。
- [ ] 核对每一路输出的电压、电流、纹波、启动和关断时序。
- [ ] 明确 PG、EN、RESET/中断到 XCZU15EG 和系统控制器的连接。
- [ ] I²C 总线单独布线，确认地址、上拉电压、电平兼容和总线恢复方案。
- [ ] 按数据手册处理所有未使用的输出、控制脚和测试脚。

## PCB 和验证检查表

- [ ] 输入旁路和每路输出滤波器按数据手册布局，缩短高 di/dt 回路。
- [ ] 对 PMIC 关键输出保留测试焊盘，便于测量启动顺序和负载纹波。
- [ ] 验证各路输出的启动顺序、PG、掉电顺序和故障传播。
- [ ] 在低温、常温和高温条件下核对输出电压和保护阈值。
- [ ] 通过 I²C 读取状态寄存器，确认过流、欠压、过温和时序故障可观测。
- [ ] 确认 TPS6508640 不被错误配置为 VCCINT 主电源，避免与 TPS546D24A 输出冲突。

## 仿真文件放置约定

由设计者从 TI 官方页面下载后放入本目录，例如：

```text
TPS6508640/
├─ README.md
├─ simulation/       # PSpice/WEBENCH 文件，由设计者下载
├─ datasheet/        # 数据手册 PDF、Markdown 和插图
└─ reference-design/ # 参考设计文件，由设计者下载
```

建议在下载文件旁记录实际 TPS6508640 后缀、OTP 版本、TI 页面、文件版本和下载日期。
