# PCIe 与光模块 MGT 电源链分析

## 结论

当前加速卡明确包含 PCIe 和光模块接口，因此 MGT 电源链应作为必选设计块保留。米联客参考设计给出了比当前 Power Tree 更具体的实现：

```text
12 V_VIN
└─ TPS54821
   └─ 1.26 V MGT 前级，约 8 A
      ├─ TPS7A8500 U30 → 0.9V_MGTAVCC，约 4 A
      └─ TPS7A8500 U31 → 1.2V_MGTAVTT，约 4 A

VCCAUX / 1.8 V 辅助电源
└─ 1.8V_MGTVCCAUX

XCZU15EG GTH / MGT
├─ VMGTAVCC = 0.9 V
├─ VMGTAVTT = 1.2 V
├─ VMGTVCCAUX = 1.8 V
└─ VMGTAVTTRCAL = 1.2 V，按 AMD 连接要求处理
```

## 米联客器件和输出

从核心模块原理图电源页识别到：

| 功能 | 器件 | 输出 | 参考设计作用 |
| --- | --- | --- | --- |
| MGT 前级 Buck | `TPS54821` U29 | `1.26 V`，约 `8 A` | 为后级 MGT 低噪声 LDO 提供较小压差的输入 |
| MGTAVCC 后级 | `TPS7A8500` U30 | `0.9 V_MGTAVCC`，约 `4 A` | 给 GTH/MGT AVCC 供电 |
| MGTAVTT 后级 | `TPS7A8500` U31 | `1.2 V_MGTAVTT`，约 `4 A` | 给 GTH/MGT AVTT 供电 |
| MGT 辅助 | VCCAUX 1.8 V 支路 | `1.8 V_MGTVCCAUX` | 由 1.8 V 辅助域经滤波提供 |

参考设计的电源总结页明确标出了：

```text
VCCO_3V3 → 1.26 V → 0.9 V_MGTAVCC → 1.2 V_MGTAVTT
```

原理图详细页中，`TPS54821` 的输入为 `12V_VIN`，输出网络为 `1.26 V`。两颗 `TPS7A8500` 的输入均为 `1.26 V`，分别输出 `0.9 V` 和 `1.2 V`。

## TI PMP12004-HE 的对应关系

PMP12004-HE 不是 XCZU15EG PCIe + SFP28/QSFP 的专用 MGT 电源参考。TI 页面给出的是 TPS6508640 PMIC 的通用 Zynq UltraScale+ 电源方案，输出选项中包含 0.9 V、1.2 V、1.8 V 和 3.3 V，并且参考板 BOM 使用两颗 `TPS74901RGWT` 作为 3 A 可调低噪声 LDO 后级。

因此，TI 参考提供的是器件级和电源组织级参考：

- TPS6508640 可提供多路辅助输出。
- 3 A 可调低噪声 LDO 可用于后级滤波和降压。
- 0.9 V、1.2 V、1.8 V rails 可以组织在同一 PMIC 方案中。

TI 资料没有给出针对当前 `XCZU15EG + PCIe + SFP28/QSFP` 的完整 MGT 管脚、电流、布局和时序方案。当前项目应以 AMD DS925、UG583 和实际启用的 GTH/MGT 数量为最终约束。

## XCZU15EG 的电流判断

AMD DS925 给出了 MGT 电压和时序约束，但没有为所有 XCZU15EG 使用场景提供一个固定的 MGT 电流值。实际电流取决于：

- 启用的 GTH/GTY Quad 数量和通道数量
- PCIe 代际、线速率和链路宽度
- 光口协议和线速率
- TX/RX 是否同时工作
- PLL、参考时钟和终端配置
- 低功耗状态和上电阶段

因此当前应区分“芯片实际负载电流”和“电源级设计能力”。米联客原理图给出的 `0.9 V_MGTAVCC = 4 A`、`1.2 V_MGTAVTT = 4 A` 是其电源级额定能力和设计裕量参考，不能直接解释为 XCZU15EG 必然消耗 4 A。

### 当前架构级电流建议

在尚未完成 Vivado/XPE 配置前，可采用以下保守架构目标：

| 电源轨 | AMD 标称电压 | 米联客参考能力 | 当前架构目标 | 结论 |
| --- | ---: | ---: | ---: | --- |
| `VMGTAVCC` | 0.9 V | 约 4 A | 先按 4 A 级电源链预留 | 合理，最终按通道和速率校核 |
| `VMGTAVTT` | 1.2 V | 约 4 A | 先按 4 A 级电源链预留 | 合理，启动/关断要按 DS925 时序 |
| `VMGTVCCAUX` | 1.8 V | 由辅助电源支路提供 | 先按 1 A 级独立过滤支路预留 | 需按 Quad/PLL 使用情况核算 |
| `VMGTAVTTRCAL` | 1.2 V | 按列校准要求连接 | 纳入 1.2 V MGT 支路 | 不应遗漏，按 AMD 推荐连接 |

这个表用于首版电源架构和器件封装预留。它不是最终功耗报告。

### DS925 的时序约束

DS925 推荐为降低 MGT 电源瞬态电流，采用以下上电顺序之一：

```text
VCCINT → VMGTAVCC → VMGTAVTT
或
VMGTAVCC → VCCINT → VMGTAVTT
```

`VMGTVCCAUX` 没有强制的推荐先后顺序。掉电顺序取反。若没有按推荐顺序执行，`VMGTAVTT` 在上电或掉电期间可能出现高于正常规格的电流，因此 4 A 设计值不能只按稳态负载判断。

### 米联客方案是否合理

合理，原因有三点：

1. `TPS54821` 先将 12 V 降到约 1.26 V，降低后级 LDO 的压差和热耗散。
2. 两路独立 `TPS7A8500` 分别服务 0.9 V 和 1.2 V，避免把 MGTAVCC 与 MGTAVTT 直接共用一个后级。
3. 1.8 V `VMGTVCCAUX` 单独从辅助域引出，并在负载端去耦和过滤。

米联客方案的 4 A 级后级能力对于当前 PCIe + 光模块的初版架构是合理的。最终是否需要完整 4 A、是否可以降到 2 A 或更低，必须由 Vivado/XPE 的 MGT 配置功耗和样机负载测试决定。

## 当前项目推荐基线

主架构不变：

```text
12 V
├─ 2 × TPS546D24A → VCCINT = 0.85 V
├─ TPS6508640 → PS/PL 辅助、DDR、VCCO、时序
├─ TPS51200 → PL DDR VTT/VTTREF
└─ MGT 电源链
   ├─ 外部 Buck 前级 → 约 1.2–1.3 V
   ├─ 低噪声 LDO → VMGTAVCC = 0.9 V
   ├─ 低噪声 LDO 或独立 Buck → VMGTAVTT = 1.2 V
   └─ 1.8 V 辅助滤波 → VMGTVCCAUX = 1.8 V
```

首版原理图可以先按照米联客的两级结构预留：

- 一路 12 V → 1.2–1.3 V 的 MGT Buck
- 两路低噪声后级，分别面向 0.9 V 和 1.2 V
- 1.8 V MGT AUX 独立磁珠和去耦
- 每路独立 PG、测试点和负载端滤波

器件不需要立即锁定为 `TPS54821 + 2 × TPS7A8500`。当前项目可以对比：

- `TPS54821` 或更新的 8 A 级 Buck 作为前级
- `TPS7N49`、`TPS7A84A` 或 `TPS74901` 作为 3 A 低噪声后级
- 如果 MGT 电流较小，可以使用 1 A 级低噪声 LDO

## 光模块 3.3 V 电源

SFP28/QSFP 类可插拔光模块通常需要独立的 `3V3_OPT` 电源。它与 FPGA 的 MGTAVCC、MGTAVTT 不是同一路电源。

```text
12 V 或 TPS6508640 3.3 V 输出
└─ 3V3_OPT = 3.3 V
   └─ eFuse / 限流负载开关
      └─ SFP28 / QSFP 光模块
```

建议预留：

- 3.3 V 电源测试点
- 负载开关 EN
- Power Good 或故障信号
- 过流保护
- 模块管理接口的 3.3 V I²C 上拉
- `MOD_ABS`、`TX_DISABLE`、`TX_FAULT`、`RX_LOS` 等控制和状态信号

具体器件要等 SFP28/QSFP 型号确定后，根据最大电流、启动浪涌、热插拔要求和管理电压选定。

## 设计限制

- 不应把 `3V3_OPT` 直接等同于 `VMGTVCCAUX`。
- 不应把 TPS51200 放入 MGT 电源链。TPS51200 只处理 DDR VTT/VTTREF。
- 不应把 12 V 直接接到低噪声 LDO 输入。
- 0.9 V 后级 LDO 的输入应接约 1.2–1.3 V 前级，避免热耗散过大。
- MGT 的每组电源需要按实际启用的 GTH/MGT 数量重新计算电流和去耦。
