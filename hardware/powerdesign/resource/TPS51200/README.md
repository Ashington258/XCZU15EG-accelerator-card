# TPS51200 资料

## 当前项目用途

TPS51200 用于 DDR4 终端电源，建议作为 PL DDR 的独立 VTT/VREF 后端器件：

```text
DDR_1V2
└─ TPS51200
   ├─ PL_DDRVTT = 0.6 V nominal
   └─ PL_VTTREF = 0.6 V nominal
```

它的作用是提供 DDR4 所需的 VTT 终端电源和缓冲参考电压。VTT 需要具备 source/sink 能力，不能用普通只会 source 的 LDO 直接代替。

## 已下载资料

- [TPS51200 数据手册](TPS51200_datasheet.pdf)
- [TI TPS51200 产品页](https://www.ti.com/product/TPS51200)
- [TI TPS51200 数据手册页面](https://www.ti.com/lit/gpn/TPS51200)

## 与当前架构的关系

- TPS6508640 负责系统辅助电源、部分 DDR 电源和上电时序。
- TPS51200 负责 PL DDR 的 VTT/VTTREF 后端。
- DDR4 VDD/VDDQ 仍为 1.2 V。
- DDR4 VPP 仍为 2.5 V，需要独立核对来源和负载能力。
- PS DDR 的 `PSDDR_VTT` 是否由 TPS6508640 直接提供，必须根据实际 PS DDR 拓扑和 OTP 输出能力确认。

## 原理图检查项

- [ ] `VLDOIN` 使用干净的 DDR_1V2 输入。
- [ ] `VTT` 与 `VTTREF` 分开命名、分别布线。
- [ ] VTT 输出连接 DDR4 地址/命令终端网络。
- [ ] VTTREF 连接 DDR4 控制器和颗粒规定的参考节点。
- [ ] VTT 输出保留 source/sink 电流测试点。
- [ ] 使能、PG、软启动和放电按数据手册处理。
- [ ] 输入和输出电容按实际 DDR 拓扑、终端电阻数量和瞬态要求计算。

## 不应混淆的网络

- `DDR_1V2` 是 VDD/VDDQ 电源，不是 VTT。
- `DDR_2V5` 或 `DDR_VPP` 是 DDR4 VPP 电源，不是 VTT。
- `VTTREF` 是参考电压，不应与 VTT 输出直接短接。
- PS DDR 和 PL DDR 的 VTT/VREF 网络应分别核对，不能因为电压相同就直接并联。
