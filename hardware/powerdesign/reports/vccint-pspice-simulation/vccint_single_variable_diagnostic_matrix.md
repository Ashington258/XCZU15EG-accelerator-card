# VCCINT 单变量诊断矩阵

本矩阵保留 P0-000 原始失败网表，不覆盖 Capture 工程。每个诊断只能改变一组列出的参数，使用 12 V、50 A、COUT-A、`.TRAN 0 60u 40u 15n` 先做短时筛选。短时通过后再运行完整 300 µs。

| ID | 仅改变项 | 诊断目的 | 通过条件 |
|---|---|---|---|
| D0 | P0-000 原始参数 | 重现基线 | VOUT 与原始趋势一致 |
| D1 | U1/U2 `PINSTRAP=1`，保留当前 550 kHz 外部配置能力限制 | 判断参数模式与引脚配置路径 | VOUT、PGOOD、两相电流明显恢复 |
| D2 | 仅 `FAULT_IGNORE=1` | 排除模型保护逻辑造成的停相 | L2 不再反向，PGOOD 恢复 |
| D3 | 仅恢复原厂补偿 `RVI=40k, CZI=240p, CPI=9.6p, GMV=50u, RVV=40k, CZV=750p, CPV=18.75p` | 判断补偿导致的控制环异常 | 输出回到 0.85 V 且均流 |
| D4 | 仅恢复原厂功率级 `L=150n, DCR=0.15m` 与原厂输出电容 | 判断 270 nH / 1.5 mΩ / 等效电容抽象影响 | 输出和均流恢复 |
| D5 | 仅 U2 `PHASE=0`，其他保持失败参数 | 判断显式相位参数是否与堆叠模型冲突 | SW2 相位或均流行为改变 |
| D6 | 在 D3 或 D4 的唯一通过基线上恢复 `PINSTRAP=0` | 分离 pin-strap 与补偿因素 | 记录哪一项重新触发失败 |

## 当前最可能的解释

失败网表不是一个单变量变化。它同时从健康原厂工况改成了 `PINSTRAP=0`、新的补偿、`L=270 nH`、DCR=1.5 mΩ、COUT-A、0.85 V / 50 A、`TON_RISE=3 ms` 和 `FAULT_IGNORE=0`。因此不能直接把负 L2 电流归因于电感或频率。

优先级按以下顺序执行。

1. D0 重现当前失败结果。
2. D3 先恢复原厂补偿。补偿是最可能改变主从控制环相位和均流的单项。
3. D4 恢复原厂功率级，判断 270 nH 高 DCR 是否放大了异常。
4. D1 与 D6 分离 `PINSTRAP` 影响。模型说明 `PINSTRAP=1` 会禁用参数化 `PHASE`、`VOUT_COMMAND`、`TON_RISE` 和过流参数，不能把 D1 当作生产配置。
5. 最后才使用 D2。`FAULT_IGNORE=1` 只能用于定位保护逻辑，不能作为设计结论。

## 当前阻塞

PSpice `SimSrvr` 的已存在实例仍由打开的 Capture 会话持有。新的命令行短跑未生成输出文件。没有终止该实例，也没有覆盖原始工程。关闭 Capture 或结束当前仿真后，可在独立 ASCII 目录运行：

```powershell
Set-Location C:\Temp\vccint_diag_20261223
& 'C:\Cadence\PSpiceTI\tools\bin\pspice.exe' -r D0_baseline.cir
```

生成 `.DAT` 后，用报告目录中的 `vccint_pspice_simulation_plots.py` 按同一列名提取。D0–D6 的短跑网表已保存在 `C:\Temp\vccint_diag_20261223`，其内容来自实际 Capture 网表的文本副本。