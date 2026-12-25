# TPS546D24A 资料

## 在本项目中的用途

两颗 TPS546D24A 组成一个 VCCINT 堆叠输出，目标为 0.85 V。暂按 50–60 A 连续负载进行设计，最终连续和峰值能力由功耗、热设计和负载阶跃验证确定。

## 官方资料

- [TI 产品页](https://www.ti.com/product/TPS546D24A)
- 数据手册 [Markdown](datasheet/tps546d24a.md) · [PDF](datasheet/tps546d24a.pdf) · [TI 官网](https://www.ti.com/lit/gpn/TPS546D24A)
- [TI WEBENCH Power Designer](https://webench.ti.com/wb5/)
- [TI PSpice for TI](https://www.ti.com/tool/PSPICE-FOR-TI)
- [TI 参考设计搜索](https://www.ti.com/reference-designs/index.html)

## 已核对的关键参数

| 项目 | 结论 |
| --- | --- |
| 输入电压 | PVIN 2.95–16 V，AVIN 可覆盖 12 V 输入条件 |
| 输出电压 | 引脚配置和 PMBus 可设置，覆盖 0.85 V 目标 |
| 输出能力 | 单颗 40 A 级别 |
| 堆叠 | 支持 2、3、4 颗堆叠和电流均流，需严格按数据手册连接 |
| 管理接口 | PMBus，支持电压、电流、温度遥测和裕量调节 |
| 采样 | 支持差分远端采样 |
| 设计重点 | stack、current sharing、相位交错、MSEL、地址、热路径和负载端采样 |

## 原理图设计检查表

- [ ] 确认两颗器件的 master/slave 或 stack 配置方式。
- [ ] 确认电流均流线、相位交错和同步信号的连接方式。
- [ ] 确认两颗器件的 PMBus 地址和 MSEL 默认配置。
- [ ] 按数据手册设置 VOUT、软启动、OCP、OVP、UVP、频率和 PMBus 写保护。
- [ ] 两相功率回路使用对称布局，禁止把两个独立反馈回路直接并接成一个输出。
- [ ] VCCINT 采用负载端差分远端采样，采样线避开 SW 节点和大电流回流路径。
- [ ] 为 PMBus、PG/FAULT 和关键测试节点保留连接器或测试焊盘。

## PCB 和验证检查表

- [ ] 输入旁路电容紧贴每颗器件的 PVIN/PGND 回路。
- [ ] 电感、输出电容和两颗器件按均流和热对称性布局。
- [ ] 暴露焊盘、热过孔和内层铜箔按热设计计算。
- [ ] 校核 12 V 输入瞬态、输出纹波、启动过冲和预偏置启动。
- [ ] 在 50–60 A 设计点进行负载阶跃和均流测试，并保留更高电流保护验证。
- [ ] 读取 PMBus 的 VOUT、IOUT、温度和故障状态，确认与示波器/电流探头结果一致。

## 仿真文件放置约定

由设计者从 TI 官方页面下载后放入本目录，例如：

```text
TPS546D24A/
├─ README.md
├─ simulation/       # PSpice/WEBENCH 文件，由设计者下载
├─ datasheet/        # 数据手册 PDF、Markdown 和插图
└─ reference-design/ # 参考设计文件，由设计者下载
```

建议在下载文件旁记录 TI 页面、器件型号、文件版本和下载日期。
