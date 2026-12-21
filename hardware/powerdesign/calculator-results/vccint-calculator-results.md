# VCCINT TI 计算器回填结果

| 字段 | 内容 |
|---|---|
| 工具 | TI `sluc686a`（TPS546x24A Compensation & Pin-Strap Calculator）与 `slurb01`（Schematic / Layout Calculator） |
| 设计点 | 12 V → 0.85 V，**550 kHz（MSEL1 引脚可配置）**，两相，0.27 µH/相，50 A / 60 A，COUT-A / COUT-B |
| 更新 | 2026-12-21：修正回填文件、重算；按用户决定切换基线到 550 kHz |
| 状态 | preliminary；550 kHz/0.27 µH 下每相纹波 5.32 A p-p；计算器 10 A 阶跃估算偏差 COUT-A 24.6 mV、COUT-B 20.2 mV，需 PSpice/样机复核 |

## 1. 本轮修正与基线变更

1. **基线切换为 550 kHz**：用户确认采用 550 kHz，MSEL1 引脚配置（Rbot 26.1 kΩ 到 AGND、top open → 550 kHz / COMPENSATION_CONFIG #18），系统没有 PMBus 主控也能自主启动。550 kHz 相对 375 kHz 把每相纹波从 7.80 A 降到 5.32 A（60 A 时 17.7%），输入纹波（88 µF 有效）从 128.8 mV 降到 87.8 mV。
2. **375 kHz 不再作为基线**：375 kHz 不在 Table 7-8 的 MSEL1 引脚可配置频率表内（只有 275/325/450/550/650/900/1100/1500 kHz），只能 PMBus 写。原 375 kHz 数据作为历史记录保留在本文件末尾。
3. **`slurb01` 输入单位**：`Device Calculator!C13`（输出纹波目标）按 mV 使用；修正为 12.75 mV 后 `Cout Ripple` 正确。
4. **补偿元件回填**：按 550 kHz 重新计算目标并选择合法档位，`COMPENSATION_CONFIG` 有效（COUT-A `22 14 48 2C 84`，COUT-B `22 18 46 2C 84`）。
5. **VSEL 精确匹配**：`Pin Detect Programming!C10` 写入与 `Resistor References!X10` 相同的数值，`VSEL` 得到 Rbot code 7、17.8 kΩ。
6. **`Bode Plot` 页**：当输出陶瓷数量为 0 时该页会 `#DIV/0!`，本次没有使用该页结果；环路带宽以 `Device Calculator` 的环估算为准。

## 2. 设计输入

| 参数 | 数值 | 证据标签 |
|---|---:|---|
| PVIN | 12 V（10.8 / 12.0 / 13.2 V 仿真角） | target / assumed |
| VOUT | 0.85 V | target |
| IOUT | 50 A / 60 A | assumed / target |
| Phases | 2 | target |
| FREQUENCY_SWITCH | **550 kHz**（MSEL1 引脚配置；PMBus 可改写） | target |
| L per phase | 0.27 µH | assumed |
| Load step input | 10 A（50 → 60 A） | assumed |
| Transient deviation input | 20 mV | assumed |
| COUT-A | 2200 µF nominal / 1500 µF effective / 1.5 mΩ | assumed |
| COUT-B | 3300 µF nominal / 2200 µF effective / 1.5 mΩ | assumed |
| Cin(cer) selected | 88 µF effective | assumed |

## 3. 功率级与输出电容结果（550 kHz）

| 参数 | COUT-A 50 A | COUT-A 60 A | COUT-B 50 A | COUT-B 60 A |
|---|---:|---:|---:|---:|
| 每相电流 (A) | 25.00 | 30.00 | 25.00 | 30.00 |
| 电感 Volt-second (V·µs) | 1.436 | 1.436 | 1.436 | 1.436 |
| 电感纹波 (A p-p) | 5.32 | 5.32 | 5.32 | 5.32 |
| 纹波比例 | 21.3% | 17.7% | 21.3% | 17.7% |
| 每相峰值 (A) | 27.66 | 32.66 | 27.66 | 32.66 |
| 每相 RMS (A) | 25.05 | 30.04 | 25.05 | 30.04 |
| Cout 纹波下限 (µF) | 94.80 | 94.80 | 94.80 | 94.80 |
| Cout 下限 @10 A / 20 mV (µF) | 723 | 723 | 723 | 723 |
| Cout 下限 @30 A / 20 mV (µF) | 2170 | 2170 | 2170 | 2170 |
| Cout-Max (µF) | 2200 | 2200 | 3300 | 3300 |
| Cout(total) 有效 (µF) | 1500 | 1500 | 2200 | 2200 |
| Fco(Cout-max) (kHz) | 23.507 | 23.507 | 15.671 | 15.671 |
| Zout(Fsw) (mΩ) | 1.512 | 1.512 | 1.506 | 1.506 |
| Vout 纹波估算 (mV) | 8.04 | 8.04 | 8.01 | 8.01 |
| Qin (µC) | 6.439 | 7.727 | 6.439 | 7.727 |
| Cin(cer) 下限 (µF) | 25.76 | 30.91 | 25.76 | 30.91 |
| Vin 纹波 @88 µF (mV) | 73.17 | 87.81 | 73.17 | 87.81 |
| Irms(Cin) (A) | 15.78 | 18.93 | 15.78 | 18.93 |

## 4. 补偿与 COMPENSATION_CONFIG（550 kHz）

| 参数 | COUT-A | COUT-B | 说明 |
|---|---:|---:|---|
| GMI / GMV (µS) | 100 / 100 | 100 / 100 | 代码 2 / 2 |
| ILOOP 目标 | 5.857 | 5.857 | $1.7/(G_{cc}\cdot CSA/1000)\cdot\pi$ |
| RVI 目标 / 选定 (kΩ) | 58.57 / **55** | 58.57 / **55** | 选择 ≤ 目标的合法档位 |
| CZI_MULT | 80 | 80 | 代码 0 |
| CZI 目标 / 选定 (pF) | 63.14 / **53.28** | 63.14 / **53.28** | 代码 2（26.64 pF/step） |
| CPI 目标 / 选定 (pF) | 5.26 / **6.4** | 5.26 / **6.4** | 代码 2（3.2 pF/step） |
| ILOOP 中频增益 | 5.5 | 5.5 | RVI × GMI |
| fzi / fpi 实际 (kHz) | 54.31 / 452.1 | 54.31 / 452.1 | |
| BW ILOOP (kHz) | 129.1 | 129.1 | 目标 137.5 kHz |
| VLOOP 目标 | 2.519 | 3.085 | |
| RVV 目标 / 选定 (kΩ) | 25.19 / **25** | 30.85 / **30** | 选择 ≤ 目标的合法档位 |
| CZV 目标 / 选定 (pF) | 347.2 / **500** | 522.2 / **500** | |
| CPV 目标 / 选定 (pF) | 23.15 / **25** | 19.29 / **18.75** | |
| VLOOP 中频增益 | 2.5 | 3.0 | RVV × GMV |
| fzv / fpv 实际 (kHz) | 12.73 / 254.6 | 10.61 / 282.9 | |
| BW VLOOP (kHz) | 54.59 | 53.48 | |
| ILOOP / VLOOP 比例 | 2.37 | 2.41 | 建议 ≥ 2 |
| Zout @ VLOOP BW (mΩ) | 2.46 | 2.02 | |
| 10 A 阶跃偏差估算 (mV / %) | **24.6 / 2.89%** | **20.2 / 2.38%** | 均仍略高于暂定 20 mV 目标；建议按实际 bank 有效容量复核 |
| **COMPENSATION_CONFIG（5 字节，Byte0 在前）** | **22 14 48 2C 84** | **22 18 46 2C 84** | 十六进制字符串 `2214482C84` / `2218462C84` |

> `COMPENSATION_CONFIG` 的十六进制字符串直接取自 TI 工作簿（Byte 0 在前）。写入 PMBus 时按数据手册 `(B1h)` 块写格式使用；使能状态下写入不会更新硬件，需按数据手册先关转换或 `STORE_USER_ALL` + 清 `PIN_DETECT_OVERRIDE` + 重启 AVIN。上电默认的 pin-strap #18 本身已可独立运行，PMBus 写入只是可选优化。

## 5. 引脚配置（Pin-Strap，工作簿核对值）

| 引脚 | 器件 | 配置 | Rbot (pin→AGND) | Rtop (pin→BP1V5) | 结果 |
|---|---|---|---:|---:|---|
| MSEL1 | U1 master | **当前基线：550 kHz** | **26.1 kΩ** | **Open** | 550 kHz，COMPENSATION_CONFIG #18（ILOOP 5, VLOOP 2） |
| MSEL1 | U1 master | 325 kHz（效率优先备选） | 17.8 kΩ | 44.2 kΩ | 325 kHz，COMPENSATION_CONFIG #7（ILOOP 3, VLOOP 1） |
| MSEL1 | U1 master | 450 kHz（备选） | 46.4 kΩ | 71.5 kΩ | 450 kHz，COUT-A #12 / COUT-B #13 |
| MSEL1 | U1 master | 1100 kHz（高频候选） | 21.5 kΩ | 5.90 kΩ | 1100 kHz，COMPENSATION_CONFIG #8（ILOOP 3, VLOOP 2） |
| MSEL2 | U1 master | Float | DNP | DNP | 3 ms，1 slave（2-phase），OC 40/52 A |
| VSEL | U1 master | VOUT 0.50–1.25 V @ 0.05 V，0.85 V | 17.8 kΩ | Open | VOUT_COMMAND = 0.85 V（bottom code 7） |
| ADRSEL | U1 master | Float | DNP | DNP | PMBus 地址 0x24h，SYNC auto-detect |
| MSEL2 | U2 slave | Short | 0 Ω | — | Device 1，2-phase，OC 40/52 A |

> 550 kHz 工作簿核对结果：`Pin Detect Programming!C4=18, C5=550, E4=9, E5=Open, C16=9, D16=Open, F16=26100, G16=Open`；`C18=7, F18=17800`。

## 6. 文件

- [vccint_calculator_results.csv](vccint_calculator_results.csv)
- [vccint_calculator_results.json](vccint_calculator_results.json)
- `cout-a_50A_sluc686a.xlsx` / `cout-a_60A_sluc686a.xlsx`
- `cout-b_50A_sluc686a.xlsx` / `cout-b_60A_sluc686a.xlsx`
- `cout-a_50A_slurb01.xlsx` / `cout-a_60A_slurb01.xlsx`
- `cout-b_50A_slurb01.xlsx` / `cout-b_60A_slurb01.xlsx`

## 7. 1100 kHz 高频候选速记（未冻结）

用同一工作簿在 fsw=1100 kHz、L=0.08 µH（约 30% 纹波）下复算，仅作为候选，未替换当前 550 kHz 基线：

| 参数 | COUT-A | COUT-B |
|---|---:|---:|
| 每相纹波 / 峰值 / RMS | 8.97 A p-p / 34.49 A / 30.11 A | 同左 |
| Cin 下限 / Cout 下限 @10 A,20 mV | 15.45 µF / 362 µF | 同左 |
| 引脚配置 | MSEL1 divider code 12，#8：Rbot 21.5 kΩ，Rtop 5.90 kΩ | 同左 |
| 补偿（选定） | RVI 30k, CZI 53.28p, CPI 6.4p；RVV 30k, CZV 500p, CPV 12.5p | RVI 30k, CZI 53.28p, CPI 6.4p；RVV 35k, CZV 500p, CPV 6.25p |
| ILOOP / VLOOP 带宽 / 10 A 偏差估算 | 237.7 / 95.6 kHz / 18.7 mV | 237.7 / 102.4 kHz / 16.6 mV |
| COMPENSATION_CONFIG（Byte0 在前） | `22 18 44 18 84` | `22 1C 42 18 84` |

注意：1100 kHz 是数据手册两相 stack 的推荐上限；开关损耗/温升相对 550 kHz 约 2 倍（按 325 kHz 效率曲线估算），PSpice 模型不含温度/效率特性，需 EVM 或样机验证。完整对比见 [../vccint-schematic-design-package.md](../vccint-schematic-design-package.md) 第 10 节。

## 8. 原 375 kHz 基线（历史记录）

原 375 kHz/0.27 µH 下：每相纹波 7.80 A p-p（60 A 时 26.0%）、峰值 33.90 A、RMS 30.08 A；COUT-A/B 自定义补偿 `22 0C 92 1D 48` / `22 14 4A 1D 48`；10 A 阶跃估算偏差 39.2 / 24.6 mV。因 375 kHz 不能引脚配置且纹波/瞬态更差，已被 550 kHz 取代。

外部电路参数、引脚连接、封装和仿真参数映射见 [../vccint-schematic-design-package.md](../vccint-schematic-design-package.md)。
