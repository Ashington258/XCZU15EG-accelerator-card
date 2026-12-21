版本信息：版本 REV2022时间 12/28/2022

# MLK-F25-CM05-9EG-15EG 开发板硬件使用手册此开发板兼容9EG/15EG IOMAX(09B/15B)

电子版自学资料

常州一二三电子科技有限公司常州米联客电子科技有限公司版权所有

米联客 FPGA|SOC 生态 QQ 群 05(XILINX)(新群):554101168

米联客 FPGA|SOC 生态 QQ 群 04(XILINX)(已满):516869816

米联客 FPGA|SOC 生态 QQ 群 03(XILINX)(已满):543731097

米联客 FPGA|SOC 生态 QQ 群 02(XILINX)(已满):86730608

米联客 FPGA|SOC 生态 QQ 群 01(XILINX)(已满):34215299

如果 QQ 群全满无法加入，请登录网址: https://www.uisrc.com/f-380.html 查看最新可以加入的 QQ 群

# 微信扫码注册米联客技术论坛 www.uisrc.com免费享受更多资源

![](images/667b64a1307255f6150a402f450c29fd069173014bc059d3a1e735a42f4051d5.jpg)

扫码关注微信公众平台“米联客(MILIANKE)”掌握更多信息动态

![](images/a4dba70657f19f4163f4e7264e2c48397c90b7287cd0e5ba4ecdbf45751b34c8.jpg)

常州一二三/常州米联客电子科技有限公司 米联客（MILIANKE）www.uisrc.com www.milianke.com MLK-F25系列开发平台硬件手册
<table><tr><td rowspan=1 colspan=1>版本</td><td rowspan=1 colspan=1>时间</td><td rowspan=1 colspan=1>描述</td></tr><tr><td rowspan=1 colspan=1>Rev2022 V1.0</td><td rowspan=1 colspan=1>2022-12-28</td><td rowspan=1 colspan=1>初版</td></tr><tr><td rowspan=1 colspan=1>Rev2023 V1.1</td><td rowspan=1 colspan=1>2023-05-05</td><td rowspan=1 colspan=1>增加 15EG 芯片-1 速度等级</td></tr></table>

## 目录

用户须知—使用必看.  
1 整体概述 ...... ............................................................................................................................................................... 5  
2 硬件参数概述 .......................................................................................................................................................................... 5  
3 核心模块 ........ ....................................................................................................................................................................... 7  
4 功能底板. .... 8  
1: ZYNQ SOC.... .................................................................................................................................................................. 9  
2: DDR 内存...  
5:SD 卡 ...... ... 16  
9:以太网 .... ...................................................................................................................  
10:PS USB3.0/2.0 接口 . ... 22  
11:PS DP 接口 .....  
13:PL PCIE M.2 接口 ........................................................................................................................................................ 26  
14:USB UART...  
15:CAN .....  
17: RS485 ....... ........................................................................................................................................................ 31  
.......32  
20:FEP ..  
24:LED .... ……………… .. 39  
25:JTAG ... ... 40  
27:风扇及散热片 ..... ...................................................................................................................................... 41  
7 尺寸图 ........ ........................................................................................................................................................ 43  
8 命名规则...  
1：核心模块命名规则 ...... 44  
附录 1:常见问题.... ………………………………………………………………………………………………………………………………………………………………………………………………………  
2 售后 ....... ...... 45  
...... 45  
常州一二三/常州米联客电子科技有限公司 米联客（MILIANKE）www.uisrc.com www.milianke.com MLK-F25系列开发平台硬件手册  
4在线视频 .45  
5软件下载. .45

## 用户须知—使用必看

## 开发板使用人员：

您好！感谢您使用我公司产品，为避免在开发过程中遇到问题，请您在使用前阅读以下几点内容。

1、硬件手册对开发板参数说明来源于开发板原理图，如有疑问请查看原理图 或联系销售、技术支持。

2、请使用稳压电源供电，不要使用纹波较大的电源供电。

3、请不要对核心板上的元件进行改动，如有必要，请联系客服或技术支持。

4、未联系客服或技术支持，对开发板进行改动，造成开发板损坏，不在质保范围，需使用者自行承担。

常州一二三电子科技有限公司/常州米联电子科技有限公司

技术服务部

## 1 整体概述

MLK-F25-CM05-9EG/15EG（09B/15B）是米联客电子 Zynq UltraScale+系列开发平台的全新高端产品。其核心模块集成电源管理：0.85V 核心电源，最大输出 48A。用户基于核心模块设计功能底板（提供功能底板设计方案）。降低项目功能底板设计难度和生产成本，加速项目开发。其应用领域包含高速通信；机器视觉、伺服系统、视频采集、消费电子；项目研发前期验证；电子类相关专业开发人员学习。

## 2 硬件参数概述

<table><tr><td rowspan=1 colspan=4>MLK-CM05-9EG/15EG IOMAX 核心板硬件参数</td></tr><tr><td rowspan=1 colspan=1>芯片型号</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>XCZU9EG-2FFVB1156IIOMAX</td><td rowspan=1 colspan=1>XCZU15EG-1/2FFVB1156IIOMAX</td></tr><tr><td rowspan=14 colspan=1>FPGA主要参数</td><td rowspan=1 colspan=1>构架</td><td rowspan=1 colspan=1>Zynq UltraScale+</td><td rowspan=1 colspan=1>Zynq UltraScale+</td></tr><tr><td rowspan=1 colspan=1>APU</td><td rowspan=1 colspan=1>Quad-core ARM Cortex-A53 1333Mhz</td><td rowspan=1 colspan=1>Quad-core ARM Cortex-A53 1333Mhz</td></tr><tr><td rowspan=1 colspan=1>RPU</td><td rowspan=1 colspan=1>Dual-core ARM Cortex-R5 533Mhz</td><td rowspan=1 colspan=1>Dual-core ARM Cortex-R5 533Mhz</td></tr><tr><td rowspan=1 colspan=1>GPU</td><td rowspan=1 colspan=1>Mali-400MP2 600Mhz</td><td rowspan=1 colspan=1>Mali-400MP2 600Mhz</td></tr><tr><td rowspan=1 colspan=1>VCU</td><td rowspan=1 colspan=1>不支持</td><td rowspan=1 colspan=1>不支持</td></tr><tr><td rowspan=1 colspan=1>速度等级</td><td rowspan=1 colspan=1>-2</td><td rowspan=1 colspan=1>-2</td></tr><tr><td rowspan=1 colspan=1>逻辑单元(Logic Cells)</td><td rowspan=1 colspan=1>600K</td><td rowspan=1 colspan=1>747K</td></tr><tr><td rowspan=1 colspan=1>Block RAM</td><td rowspan=1 colspan=1>32.1Mb</td><td rowspan=1 colspan=1>26.2Mb</td></tr><tr><td rowspan=1 colspan=1>DSP(DSP slices)</td><td rowspan=1 colspan=1>2520</td><td rowspan=1 colspan=1>3528</td></tr><tr><td rowspan=1 colspan=1>CLB Flip-Flops</td><td rowspan=1 colspan=1>548K</td><td rowspan=1 colspan=1>682K</td></tr><tr><td rowspan=1 colspan=1>CLB LUTs</td><td rowspan=1 colspan=1>274K</td><td rowspan=1 colspan=1>341K</td></tr><tr><td rowspan=1 colspan=1>UltraRAM</td><td rowspan=1 colspan=1>不支持</td><td rowspan=1 colspan=1>31.5Mb</td></tr><tr><td rowspan=1 colspan=1>GTH Transceiver</td><td rowspan=1 colspan=1>24对（6个BANK）</td><td rowspan=1 colspan=1>24对（6个BANK）</td></tr><tr><td rowspan=1 colspan=1>GTR Transceiver</td><td rowspan=1 colspan=1>4对</td><td rowspan=1 colspan=1>4对</td></tr><tr><td rowspan=1 colspan=2>PSDDR4</td><td rowspan=1 colspan=1>4GB DDR4（单片 1GB*4 片）数据带宽 2400MHz*64bit</td><td rowspan=1 colspan=1>4GB DDR4（单片 1GB*4 片）数据带宽 2400MHz*64bit</td></tr><tr><td rowspan=1 colspan=2>PLDDR4</td><td rowspan=1 colspan=1>4GB DDR4（单片 1GB*4片）数据带宽 2400MHz*64bit</td><td rowspan=1 colspan=1>4GB DDR4（单片 1GB*4 片）数据带宽 2400MHz*64bit</td></tr><tr><td rowspan=1 colspan=2>FLASH</td><td rowspan=1 colspan=1>512Mbit QSPI FLASH速度 4bit*125Mbps</td><td rowspan=1 colspan=1>512Mbit QSPI FLASH速度 4bit*125Mbps</td></tr><tr><td rowspan=1 colspan=2>EMMC</td><td rowspan=1 colspan=1>8GB bit</td><td rowspan=1 colspan=1>8GB bit</td></tr><tr><td rowspan=1 colspan=2>时钟管理</td><td rowspan=1 colspan=1>PS:33.333333MHZ   PL：100MHZ</td><td rowspan=1 colspan=1>PS:33.333333MHZ   PL：100MHZ</td></tr><tr><td rowspan=1 colspan=2>按键</td><td rowspan=1 colspan=1>4个</td><td rowspan=1 colspan=1>4个</td></tr><tr><td rowspan=1 colspan=2>板载连接器</td><td rowspan=1 colspan=1>FX10A-140P/14-SVx2FX10A-168P-SV x2</td><td rowspan=1 colspan=1>FX10A-140P/14-SVx2FX10A-168P-SV x2</td></tr><tr><td rowspan=1 colspan=2>电源</td><td rowspan=1 colspan=1>DC-12V</td><td rowspan=1 colspan=1>DC-12V</td></tr><tr><td rowspan=1 colspan=2>Boot 模式</td><td rowspan=1 colspan=1>QSPI/SD/EMMC/JTAG</td><td rowspan=1 colspan=1>QSPI/SD/EMMC/JTAG</td></tr><tr><td rowspan=1 colspan=2>功耗</td><td rowspan=1 colspan=1>最大功耗：35W</td><td rowspan=1 colspan=1>最大功耗：35W</td></tr><tr><td rowspan=1 colspan=2>尺寸</td><td rowspan=1 colspan=1>80mm*90mm*11.5mm</td><td rowspan=1 colspan=1>80mm*90mm*11.5mm</td></tr><tr><td rowspan=1 colspan=2>重量</td><td rowspan=1 colspan=1>70.5g（不带散热片）</td><td rowspan=1 colspan=1>70.5g（不带散热片）</td></tr></table>

常州一二三/常州米联客电子科技有限公司 米联客（MILIANKE）www.uisrc.com www.milianke.com MLK-F25系列开发平台硬件手册
<table><tr><td rowspan=1 colspan=2>MLK-F25-CM05-9EG/15EG底板硬件参数</td></tr><tr><td rowspan=1 colspan=1>HDMI_IN_4K</td><td rowspan=1 colspan=1>HDMI 2.0 最高支持 4K 60fps 视频输入</td></tr><tr><td rowspan=1 colspan=1>HDMI OUT 4K</td><td rowspan=1 colspan=1>HDMI 2.0 最高支持 4K 60fps 视频输出</td></tr><tr><td rowspan=1 colspan=1>HDMI IN 1080P</td><td rowspan=1 colspan=1>1 路 1080P HDMI 视频输入</td></tr><tr><td rowspan=1 colspan=1>QSFP</td><td rowspan=1 colspan=1>四通道 SFP 接口，可以用作 40G 以太网</td></tr><tr><td rowspan=1 colspan=1>SFP+</td><td rowspan=1 colspan=1>4 路 SFP+</td></tr><tr><td rowspan=1 colspan=1>DP视频输出</td><td rowspan=1 colspan=1>DP 接口最高支持 2K60fps 或者 4K30fps</td></tr><tr><td rowspan=1 colspan=1>PL NVME</td><td rowspan=1 colspan=1>2路 M.2接口（PCIEx4）</td></tr><tr><td rowspan=1 colspan=1>PS NVME</td><td rowspan=1 colspan=1>1 路 M.2接口（PCIEx1）</td></tr><tr><td rowspan=1 colspan=1>PS 以太网</td><td rowspan=1 colspan=1>1 路 10/100/1000 以太网，最高 1000Mbit/s</td></tr><tr><td rowspan=1 colspan=1>USB3.0</td><td rowspan=1 colspan=1>4 路 USB3.0/2.0</td></tr><tr><td rowspan=1 colspan=1>CAN</td><td rowspan=1 colspan=1>2 路 CAN</td></tr><tr><td rowspan=1 colspan=1>RS485</td><td rowspan=1 colspan=1>2 路 RS485</td></tr><tr><td rowspan=1 colspan=1>PS UART</td><td rowspan=1 colspan=1>1 路 PS UART</td></tr><tr><td rowspan=1 colspan=1>PL UART</td><td rowspan=1 colspan=1>1 路 PLUART</td></tr><tr><td rowspan=1 colspan=1>TF 卡座</td><td rowspan=1 colspan=1>插入 SD卡，SD卡存储启动文件</td></tr><tr><td rowspan=1 colspan=1>HEP接口</td><td rowspan=1 colspan=1>FEPx2；48GPIO/24 对差分对；1 路 GTH（4 对 TX/RX+2 对 CLK）</td></tr><tr><td rowspan=1 colspan=1>FEP接口</td><td rowspan=1 colspan=1>FEPx2；48GPIO/24 对差分对</td></tr><tr><td rowspan=1 colspan=1>JTAG 接口</td><td rowspan=1 colspan=1>使用下载器进行调试和下载</td></tr><tr><td rowspan=1 colspan=1>按键</td><td rowspan=1 colspan=1>按键4个，核心板2个，底板2个</td></tr><tr><td rowspan=1 colspan=1>LED</td><td rowspan=1 colspan=1>LED8个，核心板4个，底板4个</td></tr><tr><td rowspan=1 colspan=1>外形</td><td rowspan=1 colspan=1>核心板 80*90*11.5(mm)；底板 220*160 (mm)</td></tr><tr><td rowspan=1 colspan=1>重量</td><td rowspan=1 colspan=1>309g（不含核心板散热片）</td></tr><tr><td rowspan=1 colspan=1>板载连接器</td><td rowspan=1 colspan=1>FX10A-140P/14-SVx1、FX10A-168P-SV x2</td></tr><tr><td rowspan=1 colspan=1>电源</td><td rowspan=1 colspan=1>DC-12V</td></tr></table>

注意：F25 底板只支持 IOMAX 版本，不支持 DDRMAX；

## 3 核心模块

注意：示意图只标注芯片位置，并不代表实物，使用者请根据实际使用的核心模块进行开发

<table><tr><td colspan="4">9EGIOMAX 核心板正面 XCZU9EG-2FFVB1156I</td></tr><tr><td colspan="4">MPSOC</td></tr><tr><td colspan="4">MZUXEG-IOMAY</td></tr><tr><td colspan="4">100MHz 差分时钟</td></tr><tr><td colspan="4"></td></tr><tr><td colspan="4"></td></tr><tr><td colspan="4">按键×2 PL端 2GB DDR4</td></tr><tr><td colspan="4">PS端 4GB DDR4</td></tr><tr><td colspan="4">15EGIOMAX 核心板正面 XCZU15EG-2FFVB1156I</td></tr><tr><td colspan="4"></td></tr><tr><td colspan="4">MPSOC</td></tr><tr><td colspan="4" rowspan="3">模式开关</td></tr><tr><td>XILINX。 MZUXEG-IOMAX ZYNQ 8GB EMMC UltraScale+</td></tr><tr><td>XCZU15EG TAIWANAN FLASH</td></tr><tr><td colspan="3"></td></tr><tr><td colspan="4"></td></tr><tr><td colspan="4">按键×2 PL端 2GB DDR4 PS端 4GB DDR4</td></tr><tr><td colspan="4"></td></tr><tr><td colspan="4"></td></tr><tr><td colspan="4"></td></tr><tr><td colspan="4"></td></tr><tr><td colspan="4"></td></tr><tr><td colspan="4"></td></tr><tr><td colspan="4"></td></tr><tr><td colspan="4"></td></tr><tr><td colspan="4"></td></tr><tr><td colspan="4"></td></tr><tr><td colspan="4"></td></tr></table>

## 4 功能底板

注意：示意图只标注芯片位置，并不代表实物，使用者请根据实际使用的功能底板进行开发注意：09B 和 15B仅 FPGA 型号不一致，其他硬件配置完全相同

![](images/520c1b6827323235ae2437fac836a13ccfd646d966525c875da1f59e401f27a5.jpg)

## 5 硬件详细描述

## 1: ZYNQ SOC

![](images/c7f7745cd6b7d86831534f5fc73013b12f8238265bdd4f6d27414f10f54070d4.jpg)

核心模块搭载一颗 Xilinx Ultrascale+FPGA 芯片，型号：XCZU9EG/15EG-1/2FFVB1156I。此芯片封装是FFVB1156，速度等级是-2，温度等级是工业级。

<table><tr><td rowspan=1 colspan=1>核心模块</td><td rowspan=1 colspan=3>MLK-CM05-9EG/15EG</td></tr><tr><td rowspan=15 colspan=1>FPGA 主要参数</td><td rowspan=1 colspan=1>型号</td><td rowspan=1 colspan=1>XCZU9EG-2FFVB1156I</td><td rowspan=1 colspan=1>XCZU15EG-1/2FFVB1156I</td></tr><tr><td rowspan=1 colspan=1>构架</td><td rowspan=1 colspan=1>Zynq UltraScale+</td><td rowspan=1 colspan=1>Zynq UltraScale+</td></tr><tr><td rowspan=1 colspan=1>温度等级</td><td rowspan=1 colspan=1>工业级</td><td rowspan=1 colspan=1>工业级</td></tr><tr><td rowspan=1 colspan=1>速度等级</td><td rowspan=1 colspan=1>-2</td><td rowspan=1 colspan=1>-2</td></tr><tr><td rowspan=1 colspan=1>APU</td><td rowspan=1 colspan=1>Quad-core ARM Cortex-A53 1333Mhz</td><td rowspan=1 colspan=1>Quad-core ARM Cortex-A53 1333Mhz</td></tr><tr><td rowspan=1 colspan=1>RPU</td><td rowspan=1 colspan=1>Dual-core ARM Cortex-R5 533Mhz</td><td rowspan=1 colspan=1>Dual-core ARM Cortex-R5 533Mhz</td></tr><tr><td rowspan=1 colspan=1>GPU</td><td rowspan=1 colspan=1>Mali-400MP2 600Mhz</td><td rowspan=1 colspan=1>Mali-400MP2 600Mhz</td></tr><tr><td rowspan=1 colspan=1>VCU</td><td rowspan=1 colspan=1>不支持</td><td rowspan=1 colspan=1>不支持</td></tr><tr><td rowspan=1 colspan=1>Logic Cells</td><td rowspan=1 colspan=1>600K</td><td rowspan=1 colspan=1>747K</td></tr><tr><td rowspan=1 colspan=1>Block RAM</td><td rowspan=1 colspan=1>32.1Mb</td><td rowspan=1 colspan=1>26.2Mb</td></tr><tr><td rowspan=1 colspan=1>DSP Slices</td><td rowspan=1 colspan=1>2520</td><td rowspan=1 colspan=1>3528</td></tr><tr><td rowspan=1 colspan=1>CLB Flip-Flops</td><td rowspan=1 colspan=1>548K</td><td rowspan=1 colspan=1>682K</td></tr><tr><td rowspan=1 colspan=1>CLB LUTs</td><td rowspan=1 colspan=1>274K</td><td rowspan=1 colspan=1>341K</td></tr><tr><td rowspan=1 colspan=1>GTH Transceiver</td><td rowspan=1 colspan=1>24对（6个BANK）</td><td rowspan=1 colspan=1>24对（6个BANK）</td></tr><tr><td rowspan=1 colspan=1>GTR Transceiver</td><td rowspan=1 colspan=1>4对</td><td rowspan=1 colspan=1>4对</td></tr></table>

引出 IO:

<table><tr><td rowspan=1 colspan=1>核心模块</td><td rowspan=1 colspan=1>MLK-CM05-9EG/15EG IOMAX</td></tr><tr><td rowspan=1 colspan=1>引出 GTR</td><td rowspan=1 colspan=1>4对 GTR</td></tr><tr><td rowspan=1 colspan=1>引出 GTH</td><td rowspan=1 colspan=1>24对 GTH（6 个 BANK)</td></tr><tr><td rowspan=1 colspan=1>引出 MIO</td><td rowspan=1 colspan=1>61GPIO（仅支持1.8V）</td></tr><tr><td rowspan=1 colspan=1>引出 IO</td><td rowspan=1 colspan=1>HP：96GPIO 48对差分对 BANK66/67(支持 ADJ)HD：72GPIO 36对差分对 BANK47/48/50(仅支持1V8)</td></tr></table>

注意：F25 底板只支持 IOMAX 版本，不支持 DDRMAX；

注意：15EG 芯片分 XCZU15EG-2FFV1156I 和 XCZU15EG-1FFV1156I 两种型号仅速度等级不同其他完全相同；

9EG/15EG IOMAX 核心模块搭载了 6 片镁光（Micron）的工业级 DDR4 内存。单片内存大小为 1GB, 数据接口 16bit，内存数据主频高达 2400MHz；

<table><tr><td rowspan=1 colspan=1>芯片型号</td><td rowspan=1 colspan=1>XCZU9EG/15EG-1/2FFVB1156I IOMAX</td></tr><tr><td rowspan=1 colspan=1>DDR型号</td><td rowspan=1 colspan=1>MT40A512M16LY-062E-IT-E</td></tr><tr><td rowspan=1 colspan=1>DDR 内存大小</td><td rowspan=1 colspan=1>1GB/PCS</td></tr><tr><td rowspan=1 colspan=1>PSDDR（片）</td><td rowspan=1 colspan=1>4片</td></tr><tr><td rowspan=1 colspan=1>PLDDR（片）</td><td rowspan=1 colspan=1>2片</td></tr></table>

核心模块根据市场供货，以及商业及工业级会选用以下几种型号进行量产：

MT40A256M16GE\_083E(商业级 DDR 用于商业级核心模块)

MT40A512M16LY-062E(商业级 DDR 用于商业级核心模块)

MT40A512M16LY-062E-IT-E(工业级 DDR 用于工业级核心模块)

![](images/15c1dbe272434f32eb10cb3136ce517895637083bb2473ea649cdbd33692359e.jpg)

PSDDR4 芯片接 FPGA 芯片的 BANK504，供电电压为 1.2V；

![](images/dd45e2495f279f77c578ef851d2f606e8fe6d649debf47ee5ceb54efdc147482.jpg)

核心模块单独为 PSDDR 提供一路 VTT 电源，保证系统稳定工作；

注：PS DDR无需进行 PIN 脚约束，使用的时候只需要对 ZYNQ IP 的 DDR 配置部分正确设置相关参数。

## 注意：F25 底板只支持 IOMAX 版本，不支持 DDRMAX；

![](images/1906f1ba6a20e07558a319d1688cdb4d045e809aa2eb4f94fe89d8d54fefeeec.jpg)

PSDDR4 部分 IO 分配如上图所示：开发板采用高速布线，PSDDR4 的硬件设计需要严格考虑信号完整性，开发板的电路及 PCB 设计已经充分考虑了匹配电阻/终端电阻，走线阻抗控制，走线等长控制，以确保 PSDDR4 稳定工作。

PLDDR 部分  
![](images/6f3259d972305bd2cddfb8ef8fc60033c79dd034cc4cfd799b04394e20d781c0.jpg)

核心模块单独为 PLDDR 提供一路 VTT 电源，保证系统稳定工作。

<table><tr><td rowspan="15">PL DDR4 DQ0 PL_DDR4_DQ1</td><td>G2 DQ0</td><td>U7 MT40A512M16LY-062E-IT-E</td><td>2.5V_PLVPP</td><td></td> rowspan="15">VCCO_1V2</td><td></td></tr><tr><td>F7</td><td></td><td>B1 VPP R9</td><td></td></tr><tr><td>H3 DQ1 H7 DQ2 DQ3</td><td>VPP</td><td>B3 B9</td><td>PL DDR4 DQ2 PL_DDR4_DQ3</td></tr><tr><td>DQ6</td><td>VDD</td><td></td><td>PL_DDR4_DQ4 W</td></tr><tr><td>H2 H8 DQ4 DQ5</td><td>VDD</td><td></td><td>PL_DDR4_DQ5</td></tr><tr><td>J3</td><td>VDD</td><td>D1</td><td>PL_DDR4_DQ6</td></tr><tr><td>J7 DQ7</td><td>VDD</td><td>G7</td><td>PL_DDR4_DQ7</td></tr><tr><td></td><td>VDD VDD</td><td>J1 J9</td><td>PL DDR4 DQS0 P</td></tr><tr><td>G3 F3</td><td>VDD</td><td>L1</td><td>PL_DDR4_DQS0_N</td></tr><tr><td>W</td><td>VDD</td><td>L9</td><td></td></tr><tr><td>E7 《</td><td>VDD VDD</td><td>R1 T9</td><td>PL_DDR4_DM0</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td></td><td>VDDQ</td><td>A1</td><td></td></tr><tr><td>A3</td><td>VDDQ</td><td>A9</td><td></td></tr><tr><td>B8</td><td>VDDQ</td><td>C1 D9</td><td>PL_DDR4_DQ8</td></tr><tr><td>C3</td><td>VDDQ</td><td>F2</td><td>PL DDR4_DQ9</td></tr><tr><td>C7</td><td>VDDQ</td><td>F8</td><td>PL_DDR4_DQ10</td></tr><tr><td>C2</td><td>VDDQ</td><td>G1</td><td>PL_DDR4_DQ11 PL_DDR4_DQ12</td></tr><tr><td>C8</td><td>VDDQ</td><td>G9 J2</td><td>PL_DDR4_DQ13</td></tr><tr><td>D3</td><td>VDDQ VDDQ</td><td>J8</td><td>PL_DDR4_DQ14 PL_DDR4_DQ15</td></tr><tr><td>w D7</td><td>VDDQ</td><td></td><td></td></tr><tr><td>W B7 A7</td><td></td><td>B2</td><td>PL DDR4 DQS1 P PL_DDR4_DQS1_N</td></tr><tr><td>E2 </td><td>VSS VSS</td><td>E1</td><td>PL_DDR4_DM1</td></tr><tr><td></td><td>VSS</td><td>E9 G8</td><td></td></tr><tr><td></td><td>VSS</td><td>K1</td><td></td></tr><tr><td></td><td>VSS</td><td></td><td></td></tr><tr><td>PL DDR4 A0 P3</td><td></td><td>K9</td><td>PL_DDR4_A0</td></tr><tr><td>PL DDR4 A1 P7</td><td>VSS</td><td>M9</td><td></td></tr><tr><td>PL DDR4 A2 R3</td><td>VSS</td><td>N1</td><td>PL DDR4_A1</td></tr><tr><td>PL DDR4 A3</td><td>VSS</td><td>T1</td><td>PL_DDR4_A2</td></tr><tr><td>N7</td><td>VSS</td><td></td><td>PL_DDR4_A3</td></tr><tr><td>PL DDR4 A4 N3</td><td></td><td>A2</td><td>PL DDR4 A4</td></tr><tr><td>PL DDR4 A5 P8</td><td>VSSQ</td><td>A8</td><td>PL_DDR4_A5</td></tr><tr><td>PL DDR4_A6 P2</td><td>VSSQ</td><td>C9</td><td>PL_DDR4_A6</td></tr><tr><td>PL DDR4 A7 R8</td><td>VSSQ</td><td>D2 D8</td><td>PL DDR4 A7</td></tr><tr><td>PL DDR4 A8 R2</td><td>VSSQ</td><td>VCCO_1V2 E3</td><td>PL_DDR4_A8</td></tr><tr><td>PL_DDR4 A9 R7</td><td>VSSQ</td><td>E8</td><td>PL_DDR4_A9</td></tr><tr><td>PL DDR4 A10 M3</td><td>VSSQ</td><td>F1</td><td>PL_DDR4_A10</td></tr><tr><td>PL_DDR4_A11 T2</td><td>VSSQ</td><td>H1</td><td>PL_DDR4_A11</td></tr><tr><td>PL DDR4_A12 M7</td><td>VSSQ</td><td>H9</td><td>PL_DDR4_A12</td></tr><tr><td>PL_DDR4_A13 T8</td><td>VSSQ</td><td></td><td>PL_DDR4_A13 PL_DDR4_WE_N</td></tr><tr><td>PL DDR4 WE_N L2</td><td>VSSQ</td><td></td><td>PL_DDR4_CAS_N PL_DDR4_RAS_N</td></tr><tr><td>PL_DDR4_CAS N M8 PL_DDR4_RAS_N L8 PL DDR4 A17</td><td></td><td></td><td>PL_DDR4_A17</td></tr><tr><td>T7</td><td></td><td></td><td>PL_DDR4_BA0</td></tr><tr><td>PL DDR4 BA0 N2 PL_DDR4_BA1 N8</td><td></td><td>M1 VREFCA</td><td>PL_DDR4_BA1</td></tr><tr><td>PL_DDR4 _BG0 M2</td><td></td><td></td><td>PL_DDR4_BG0</td></tr><tr><td></td><td></td><td></td><td>PL_DDR4_CS0_N</td></tr><tr><td>PL_DDR4_CS0_N L7</td><td></td><td></td><td>PL DDR4 CLK0 P</td></tr><tr><td>PL_DDR4_CLK0_P K7 K8 L DDR4 CLK0 N</td><td></td><td>ZQ F9</td><td>PL_DDR4_CLK0_N</td></tr><tr><td>PL_DDR4_CKE0 K2</td><td></td><td></td><td>PL_DDR4_CKE0</td></tr><tr><td></td><td></td><td></td><td>PL_DDR4_ODT0</td></tr><tr><td>PL_DDR4_ODTO K3</td><td></td><td></td><td>PL_DDR4_PARITY</td></tr><tr><td>PL_DDR4_PARITY T3</td><td></td><td></td><td>PL_DDR4_ACT_B</td></tr><tr><td>L3 PL_DDR4_ACT_B</td><td></td><td></td><td></td></tr><tr><td>PL_DDR4_RSSET_B P1</td><td></td><td></td><td>PL_DDR4_RSSET_B</td></tr><tr><td></td><td></td><td></td><td>PL_DDR4_TEN</td></tr><tr><td>PL_DDR4_TEN N9</td><td></td><td></td><td>PL_DDR4_ALERT_B</td></tr><tr><td>PL_DDR4_ALERT_B P9</td><td></td><td></td><td></td></tr></table>

![](images/3c3c150b309500c9376c9a3793b266eab08bd03fe2b546c72a0a54244bb666d8.jpg)

![](images/b3ba8aab8de9393001dd470b078a71ede6d5b49a08cb050a843462dbcefc7b21.jpg)

PLDDR4 部分 IO 分配如上图所示：开发板采用高速布线，PLDDR4 的硬件设计需要严格考虑信号完整性，开发板的电路及 PCB 设计已经充分考虑了匹配电阻/终端电阻，走线阻抗控制，走线等长控制，以确保 PLDDR4稳定工作。

注：PL 部分 DDR需要使用到 MIG 配置，PIN 脚约束需要在 MIG 中定义。通过阅读原理图，可以快速正确定位 FPGA 的 PIN 脚号；

## 3:PROM SPI FALSH

核心模块具有 1 片 4bit SPI FLASH，目前型号是 MT25QU512ABB1EW9-0SIT。FLASH 可用于保存数据和代码，初始化 PS 和 PL 部分子系统。

MT25QU512ABB1EW9-0SIT 主要技术参数

• 512Mbit

• x1, x2, and x4 支持

• 工作于 1.8V

注意：核心板模块的 QSPI FLASH 型号根据市场货源而定，目前米联客使用以下 3 种型号，客户购买板卡的时候如果需要知道型号可以问下客服，一般编程可以不需要知道型号。

MT25QU256ABA1EW9-0SIT

MT25QU512ABB1EW9-0SIT

IS25WP256D-JLLE

以下为IO 部分原理图：PS 部分的 FLASH IO 在 ZYNQ IP 中配置，通过阅读原理图，可以快速正确定位 FLASH所在的 MIO 的位置

![](images/0b2e649897cc10091f87a47c47146c2c87b86105ce657153470dbabeba29a530.jpg)  
如上图所示：核心模块具有 1片 FLASH，电平电压为 1.8V接 PS 侧 BANK500;

## 4:EMMC

此核心模块焊接了8GB 大容量的EMMC，EMMC 连接到了ZU的PS 端接口，接口采用SD模式。EMMC具备体积小，容量大，使用方便，速度快等优点，数据时钟可以达到50MHZ。由于直接焊接在核心板上，因此可以使用在震动或者环境相对恶劣的场合。

注：由于芯片价格波动较大，具体型号见实物；

EMMC 根据应用场合供货情况会选择不同的兼容型号目前已经量产过的 EMMC 型号如下：

KLM8G1GESD

MTFC8GAKAJCN-4M IT

目前使用型号：KLM8G1GESD

以下为IO 部分原理图：PS 部分的 EMMC IO 在 ZYNQ IP 中配置，通过阅读原理图，可以快速正确定位 EMMC所在的 MIO 的位置