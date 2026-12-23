# Schematic

原理图设计目录。

建议存放内容：

- 原理图源工程（按工具建立子目录，如 `kicad/`、`altium/`）
- 导出的 PDF 原理图（便于评审与归档）
- 层次划分说明与网络命名规范

当前已建立的连接表与草稿：

- [VCCINT 两相 TPS546D24A 引脚连接表](vccint/vccint-pin-connections.csv)（U1 master / U2 slave，共 82 行）
- [VCCINT 无源器件连接表](vccint/vccint_passives.csv)
- [VCCINT 板级原理图草稿（SVG）](vccint/vccint_board_draft.svg)

对应的外部电路参数、封装与设计说明见 [VCCINT 原理图设计包](../powerdesign/vccint-schematic-design-package.md)。

状态：连接表、无源器件表与板级原理图草稿已建立；P0-000 仿真稳压和均流未通过，暂缓设计冻结；正式 EDA 源工程待创建。
