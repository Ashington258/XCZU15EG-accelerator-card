# MLK-F25 开发板硬件使用手册

原文 `MLK-F25-CM05-9EG-15EG-1156开发板硬件使用手册-20230215.pdf`

PDF 页码导航　[P1–15](#p1-15) · [P16–30](#p16-30) · [P31–45](#p31-45)

## P1-15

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

## P16-30

![](images/86d50c2cdd3feea395ddbf309a7ac74b6c7290b30d1f9a13a7489c15d8ae0459.jpg)  
如上图所示：核心模块具有 1 片 EMMC 芯片，IO 电平电压为 1.8V 接 PS 侧 BANK501;

## 5:SD 卡

![](images/9d21ad5bf3a7d04f029d826953bd62ce98a24437c16f50a8c0892d1f198987ad.jpg)

开发板 TF-CARD 与主芯片 PS BANK500 的 IO 信号相连，支持 SDIO 模式。TF-CARD 可以用来保存数据和程序，如 LIUNX 操作系统。PS 部分相关的引脚是 MIO[13-16，21-22，24]，其中包含了 TF 卡检测信号。 TF 卡由于没有写保护功能，因此写保护不起作用。

由于 TF 卡工作在 3.3V ，而 PS 侧 IO 工作于 1.8V ，因此使用了 MAX13035E 作为电平桥接芯片使电平电压保

持一致

![](images/de784ab84a65f63b8fc48107e6f01c8ac16f45f3cd6b4eb1ac7c970fdded8919.jpg)

![](images/f69ffc6b2821c8a63eb94f71a20cdb276edeaa17461e810909e1bedb1ab3412e.jpg)

![](images/023c1b28bc986561e75f39538a71e4565a8cf889efa90c5681b263bc2bcfa832.jpg)

## 6:系统时钟

核心模块上具备一颗 33.333333MHZ 的时钟，输入到 PS 端；一颗 100MHZ 差分时钟，输入到 PL 端；

核心模块 PS 系统时钟：PS 侧 33.333333MHz 单端时钟

![](images/873bd8ae3ec6523f81e7e2cec1be6655f083a0cb4a971dc67bf5764bd7b0568f.jpg)

核心模块 PL 差分时钟：PL 侧 100MHz 差分时钟

![](images/5cb8abbb5f28c825a86a9808f057c75ef03ad25daf0495f785902e0ab8d6e868.jpg)

## 7:上电复位

芯片支持上电复位，复位整个芯片。其中 PS\_POR\_B 管脚为上电复位管脚。此复位信号接到上电复位芯片TPS3106K33DNVR。MR 管脚接按钮，按下按钮接地则芯片复位；

![](images/2822a7685a2d3816dda36b37491a0a219d7535c770e4011074147e5ea008653e.jpg)

![](images/751a89a916430e85e0cb2f2274f34d52afa5e8fcc5b1aa53a47baf695187ac7e.jpg)  
PS\_POR\_B 上电复位管脚接 PS 侧 BANK503；电平电压为 1.8V；

注意：核心板未集成 MR 管脚对应的按钮，MR 接入板级连接器至底板；

![](images/be6ff8d7949a4616f8c58c980682b85275ae5102375cfa38d212351207808c6c.jpg)

## 8:模式开关

![](images/39edfbbea82a52d72523d385b9f463a9b64857624e965a125e13c043765d5774.jpg)

核心模块支持五种启动模式。可以通过模式开关来配置ZU 的启动模式，该模式开关位于核心板上。当 MDOE 为 0000 时，开发板支持 JTAG 调试模式。 当 MDOE 为 0101 时，开发板支持 SD1（EMMC） 启动模式。 当 MDOE 为 0011 时， 支持 SD0(SD 卡)启动模式。当 MDOE 为 0111，支持 USB3.0 启动模式。当 MDOE 为 0010，启动模式是 QSPI 模式。

![](images/80a3226afd2ad57986ad65bdb4ef2596b47fbce4c801874896f16646fc603984.jpg)

<table><tr><td rowspan=1 colspan=1>启动模式</td><td rowspan=1 colspan=1>开关状态</td></tr><tr><td rowspan=1 colspan=1>JTAG 调试模式</td><td rowspan=1 colspan=1>开关1-ON开关2-ON开关3-ON开关 4-ON</td></tr><tr><td rowspan=1 colspan=1>SD1 启动(EMMC)</td><td rowspan=1 colspan=1>开关1-ON 开关 2-OFF 开关 3-ON 开关 4-OFF</td></tr><tr><td rowspan=1 colspan=1>SD0 启动（SD 卡）</td><td rowspan=1 colspan=1>开关1-ON开关2-ON开关3-OFF 开关 4-OFF</td></tr><tr><td rowspan=1 colspan=1>USB3.0 启动</td><td rowspan=1 colspan=1>开关 1- ON 开关 2- OFF 开关 3- OFF 开关 4-OFF</td></tr><tr><td rowspan=1 colspan=1>QSPI FLASH 启动</td><td rowspan=1 colspan=1>开关1-ON开关 2-ON开关 3-OFF 开关 4-ON</td></tr></table>

注意：模式开关必须断电操作，否则可能击穿芯片；

## 9:以太网

![](images/4c1c35dc90cd8290bff40169f1232b88e9c6e348aac82374becfc10db56f4b3f.jpg)

开发板集成 1 路千兆以太网。PS 侧以太网 RGMII 接口在 ZYNQ IP 中配置，通过阅读原理图，可以快速确定 RGMII 管脚位置。

![](images/e9f0c428b827607edbc547a98f18b1b147b60e7d5c81727ec0478a13b37eb4c9.jpg)

以太网芯片使用一颗单独的为 25M单端时钟，确保时钟的稳定性。

![](images/5e7e87863f0680f7df6a6d91bac72d720adab599637b9008b031fbb2da2494f7.jpg)

## 10:PS USB3.0/2.0 接口

![](images/50a93f43307c5634608a3bae3fcd9a28568f73825ac0e61f1321c25bbce4c10a.jpg)  
USB2.0 使用 USB3320 芯片连接 FPGA 的 MIO[52-63]，转换出 2.0 信号 DM/P 接出至 HUB 芯片。

![](images/2da10cc12ff6020771f2717cdc20c8be38d0d33ba21f0ce4ecaa833b05962311.jpg)  
USB3320 芯片使用 24M 无源晶振：

![](images/08cba58e30930d5125863e9840ca3ce34f91591c1ba3a7f4f6903de830386de2.jpg)

开发板上通过 USB Hub 芯片（GL3523）拓展出 4 路 USB3.0 /2.0 接口，其中 USB2.0 信号由 USB3320 芯片转出，USB3.0 信号由 FPGA 的 GTR 信号直接提供。

![](images/937b5dd035949f5dbdb82ec4540205d7759ac1ca7b7ce80e0df90f4848b7843a.jpg)

GL3523 芯片使用 25M 无源晶振：  
![](images/bf8e52595601d1aed8a077e83e6a0fb6ed319c73bb3e4ea1fd209340b090172b.jpg)

USB3.0 的时钟需要使用一颗单独的差分时钟提供时钟信号，信号接 FPGA 的 GTR CLK1。

![](images/b2203f6c236a79c7b08354fe36cc98b6e1b4714d54bdcf5781460488cf0789cf.jpg)

## 11:PS DP 接口

![](images/67eed1fd64880bd0a3367f96717d66409ed3b127b77cf2f935ab24dc64a259c2.jpg)

开发板带有 1 路标准的 DisplayPort 输出显示接口，用于视频图像的显示。最高支持 2K@60fps 或者 4K@30fps输出， DisplayPort 由 FPGA GTR 端的 BANK505 MGT 驱动输出。

![](images/4caf2366b4e1025556580e7b604f15e1c8cbe1e56e30da5cf354b367b522cd7b.jpg)

![](images/b077f213bc83ed86ac03b975dee6e59ba92b643443c74bed1e8952bb370034d4.jpg)

![](images/9312f141c6ecac5f78b03b5614635ddb14b5b8e41716c56097eea1fce8204023.jpg)

DP的时钟需要使用一颗单独的差分时钟提供时钟信号，信号接 FPGA 的 GTR CLK2。

![](images/17cdc276fce1e472a7e96361de4ffb8aa40285a81e22b4d65f28179847289b10.jpg)

## 12:PS PCIE M.2 接口

![](images/b3e9c3b72675b617de39679348bbf8566205e86f5634bdb3ccbb7936a52b7af1.jpg)

开发板 PS 端配备了 1 个 PCIE 标准的 M.2 接口，用于连接 M .2 的 SSD 固态硬盘。PS 端的 M.2 接口只支持PCIEx1。

![](images/debbe9b5e0a5ff234c783e26e5b92a19c4b9b7b6f97f79d2698dfe6d05401091.jpg)  
NVME 的时钟需要使用一颗单独的差分时钟芯片提供时钟信号，信号接 FPGA 的 GTR CLK0。

![](images/00fc47713f4f28f50e4f0ece0797bb84afd2e65f063c34dad5e06cbc3c01abef.jpg)  
米联客 开发板 Zynq UltraScale+ MPSoC 系列

## 13:PL PCIE M.2 接口

![](images/b7720f75a80da7f4fe6b730737c796a090ff8e741bfcca01443a4c7c1fb65241.jpg)

开发板 PL 端配备了 2 个 PCIE 标准的 M.2 接口，用于连接 M .2 的 SSD 固态硬盘。PL 端的 M.2 接口可支持PCIEx4。

![](images/ed70bded2ddaf914423d8e95eee4c2575e805670788c8c14b526a8ef09d1bfbb.jpg)

![](images/5498f7a6f872d96b9854568bff2b20eb7177a8e35bde52e97164cca02bf639e6.jpg)

NVME 的时钟需要使用一颗单独的差分时钟芯片提供时钟信号，信号接 FPGA 的 GTH CLK。

![](images/4035cdbbcbee587bcd3bb6d0c723453b6b1028b64c1457304e58d5607d6ac631.jpg)

![](images/d1f0d80035ccbee9fd466115b288ec737145d8a5ed11838edd90d33ecc25e162.jpg)

## 14:USB UART

开发板上集成了 2 路 USB 转串口，1 路 PS,1 路 PL。ZYNQ ARM UART 通过 CP2104 USB 转串口芯片实现和电脑通信，用于信息调试。

读者需要注意，这的 UART\_TXD 实际上是从 UART 芯片到 ZYNQ 芯片，UART\_RXD 数据是从ZYNQ 芯片到UART 芯片。

![](images/c043f8baa0d21e783217d4370894dafc74e98876839ef68f4fd22d3cad819c94.jpg)

![](images/3f4303a8bdfaf96ed0fae7a6a65efc195f5a7d54e047c499e2a3a6d8e093e1dd.jpg)

CP2104芯片 IO 电压为 1.8V，电源部分来自主机输入。  
客户插上串口线无需给开发板上电即可识别串口芯片。

![](images/a21bba58f1b54c6f0b1e1479a33f427c46bf91da8992d7fd82d8026968839a55.jpg)

开发板上有 2 路 CAN 通信接口，连接在 PS 系统端 BANK500 的 MIO 接口上。CAN 收发芯片选用了 TI 公司的 SN65HVD232DR 芯片。

![](images/ff1960aeb2c12ef3340d4fb14f65e22d7c1ed0a6921b06adbcb003c2b8f8b201.jpg)

由于 CAN 芯片的电平电压为 3.3V而 FPGAIO 电压为 1.8V，所以此处使用 TXS0104EPWR 电平转换芯片使两端电平匹配。

![](images/613b385e758f317f9fc46a7c63dd1c7d02d519077fbd615f67bfce3fe1cbc818.jpg)

## 16: RTC 和 EEPROM

DS1337 是一款低功耗，具有 56 字节非失性 RAM 的全 BCD 码时钟日历实时时钟芯片。

![](images/7a37edc799ad38015e5cc217e394eed816142d1673a23aac8760e59d546cc812.jpg)

M24C02 是基于 I2C 总线的存储器件，遵循二线制协议，它具有接口方便，体积小，数据掉电不丢失等特点。

![](images/4d06b0d1e67bf56c27cc56074106778716257a5fa7b25699c5f8e3eee91d296b.jpg)

由于 RTC 和 EEPROM 的电平电压为 3.3V 而 FPGA IO 电压为 1.8V，所以此处使用 TXS0104EPWR 电平转换芯片使两端电平匹配。

![](images/362623b2d2efea8cf4314f7e3f7c8be8d726b23fce18683c6b02f3070d8c667f.jpg)

## P31-45

## 17: RS485

![](images/59cf266b2c857fb9d08fefea2faf35750e932ea3ec160333e2c8d950c347e30d.jpg)

开发板上有 2 路 485通信接口，485通信端口连接在 PL 端 BANK47的 IO 接口上。

![](images/dd15a3814eae8a9840d75c57be3b5a0c7d6d137973e91fffa0ab90b777789662.jpg)

![](images/0990fed6956f462ec2e549f6bf9b9f98cb692e51abbc89f03a15fa5eb19b2ea3.jpg)

![](images/5ce0239a245f21175f29f5cd226f8131b71575f8d81765b3460dab36227d0137.jpg)

由于 RS485 芯片的电平电压为 3.3V 而 FPGA IO 电压为 1.8V，所以此处使用 TXS0108EPWR 电平转换芯片使两端电平匹配。

![](images/8b467d9c9c3874631d20ac2b00f6d1e8f1ece1821799a61fc56ec46db8531749.jpg)

## 18: HDMI IN 1080P

![](images/f28a6eadd5eb6ea82cfe3823f9ac0d3af4b79f17433a7c0ce6d6928b4d95edc7.jpg)

开发板扩展板上有 1路 HDMI 1080PIN 接口；HDMI 输入使用 ADV7611解码芯片，实现 HDMI 输入功能，输入可以达到 1080P @60HZ。

HDMI IN 通信端口连接在 PL 端 BANK48/50 的 IO 接口上。由于 ADV7611BSWZ-P 芯片工作在 3.3V，而BANK48/50 的 IO 工作于 1.8V，因此使用了 SN74AVC16T245 作为电平桥接芯片。

![](images/8142c8aea14ee9129a74767153bcc6fdac72f50e4570dc62728e8340f1d798ca.jpg)

![](images/07b990196583f911036f63f926d42e55ac509a4ec8ee1266e22ba81ba3b5595a.jpg)

![](images/462d6ea1e4df82a8d41b3071289ae8727ccaceb20b821e487f951aae599b9217.jpg)

ADV7611 的时钟使用一颗 28.63636MHZ 无源晶振：

![](images/d3fac86f84a238edde69d384fc9af46842537b1cb1ed10f8f7ce977f3fec8e48.jpg)

## 19:HDMI 4K

![](images/379f69021ed3d5d3d99f1daef1b6e2ffcf16b7f6ee753f7e881954bbc20b4d49.jpg)

开发板扩展板上有 1 路 HDMI 2.0 IN 和 1 路 HDMI 2.0OUT 接口，HDMI IN 通信端口连接在 GTH 高速收发器BANK230 的上，数据信号和时钟信号经过 TMDS181IRGZT 芯片连接至 HDMI 4K 连接器，输入最高可以支持4096x2160 @60H

![](images/3b8e76e51177dc03830ae46bf8442fd448abeaadbb65fd1c57f16611c3fcdfaa.jpg)

HDMI OUT 通信端口连接在 GTH 高速收发器 BANK230 上，数据信号和时钟信号经过 SN65DP159RGZ 芯片连接至 HDMI 4K连接器，输出最高可以支持到 4096x2160 @60HZ 高清传输。

![](images/30f0600ecf75ec5049ade3a916ad5e4cf486a24c3c1665ca79801f967b568500.jpg)

![](images/ad74c9d3d2c311d0bdea52247e8bedee919ad13987e6e8dedc7123017258caaa.jpg)  
注意：由于 HDMI 4K部分设计图过大无法截全，这边只截取主要部分示意，具体见原理图 PDF。

![](images/4131a7aaaa2145acd1032d0847a0cdd47bfe7b7cf880f0809be8ad6bb1133de3.jpg)  
HDMI 4K 使用 SI5319C 提供对应的时钟频率。

## 20:FEP

![](images/88b72f147ba2eb10e5aea65f87a272ab8411b10c2148a3dcb32e465b5a47d33f.jpg)

开发板板载 1 路 HEP 接口。HEP 接口接出 44GPIO/22 对差分对+1 路 GTH；接出 GPIO 电压为 ADJ（不包含GTH）；IO 为差分对形式接出且全部做等长；接出 BANK 为 BANK67;BANK67 是 HP BANK；

注意：1 路 GTH 接口=4 对 RX/TX+2 对 CLK

注意：BANK67 缺少的 2 对差分对被 HDMI 4K使用（资源不够）

注意：HEP 和 FEP 的区别为：HEP 有 GT BANK，FEP 没有 GT BANK

![](images/fd45c1bb39e0f6984862c4de065b14f7faec19afd9d83fb294805eda6483c2f1.jpg)

![](images/76399d8da456e24ee43f88f5d2d33de98938228c32c05c215a4c4aa51112de97.jpg)

开发板板载 1 路 FEP 接口。FEP 接口接出 48GPIO/24对差分对；接出 GPIO 电压为 ADJ；IO 为差分对形式接出且全部做等长；接出 BANK 为 BANK66;BANK66 是 HP BANK；

![](images/b28097a792bc9ff8c7c9aaf7d335350fbae0eb0182d6b04d59ba3fe17c3f85bd.jpg)

![](images/5fba1887bd9ddd80d9aa86abcd871ba2c4df85bd90a03f1f4b4c42bc032f0429.jpg)

注意：调节 ADJ 电压时请务必断电操作！  
![](images/c34313cec0c4c3ad5bdad82ed306abb7fec1137d8e8837deb1055fc974fc6d51.jpg)

注意：ADJ 电压由跳线帽控制，客户可选择 1.8V 或 1.2V 电平电压。FEP 默认电压为 1.8V，客户可根据开发板上丝印去调节想要的电压。

## 21:SFP+

![](images/7fedb93883e91df9b62e7151d27e74a7ec0ed107c1c6bd5d6743dba2e114226e.jpg)

开发板具有 24 对 GTH 收发器，其中 4 对用于 SFP+接口。可接市场上通用的光模块，用于高速信号传输。SFP+接口可以接千兆光模块，做千兆光纤通信；SFP+接口可以接万兆光模块，做万兆光纤通信。SFP+接口可以接千兆电口模块，实现千兆以太网通信；SFP+接口可以接万兆电口模块，实现万兆以太网通信。

![](images/574ae93fbe8fe7955f2b6348e4ebcf37573cdec5c6bef07747c523529216c809.jpg)

![](images/70c0caaf3f6ae49df482b74b2d7c9fdffaf28183ebfe7094ab3a1310526430dd.jpg)

![](images/7da544b5d17737a67112f66178749b73ec3f69576176787f416aeeb38fc18ff6.jpg)

![](images/d52d5835c805a016666b8b1329939077ce909c6a3835ece48e44f6c35ce6c998.jpg)

由于 SFP+的 DIS 信号电平电压为 3.3V 而 FPGA IO 电压为 1.8V，所以此处使用 TXS0104EPWR 电平转换芯片使两端电平匹配。

![](images/e658efe1d297777696573a99a2b694336836b694eff392e56cf904fd37055f4a.jpg)

SFP+模块使用 CDC61002可编程时钟芯片，客户可根据需要调节输出的时钟频率。  
![](images/bc04c8122fcb043fcc3f0e3abe49abc46f030622d660481e16868b7943830d22.jpg)  
时钟芯片输出频率调节方式见下表：

<table><tr><td rowspan=1 colspan=1>PrescaleDivider</td><td rowspan=1 colspan=1>FeedbackDivider</td><td rowspan=1 colspan=1>PR1/PR0</td><td rowspan=1 colspan=1>VCOMHZ</td><td rowspan=1 colspan=1>OutputDivider</td><td rowspan=1 colspan=1>OD2/OD1/ODO</td><td rowspan=1 colspan=1>OutputMHZ</td><td rowspan=1 colspan=1>Application</td></tr><tr><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>20</td><td rowspan=1 colspan=1>11</td><td rowspan=1 colspan=1>2000</td><td rowspan=1 colspan=1>8</td><td rowspan=1 colspan=1>111</td><td rowspan=1 colspan=1>62.5</td><td rowspan=1 colspan=1>GigE</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>24</td><td rowspan=1 colspan=1>00</td><td rowspan=1 colspan=1>1800</td><td rowspan=1 colspan=1>8</td><td rowspan=1 colspan=1>111</td><td rowspan=1 colspan=1>75</td><td rowspan=1 colspan=1>SATA</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>24</td><td rowspan=1 colspan=1>00</td><td rowspan=1 colspan=1>1800</td><td rowspan=1 colspan=1>6</td><td rowspan=1 colspan=1>101</td><td rowspan=1 colspan=1>100</td><td rowspan=1 colspan=1>PCIE</td></tr><tr><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>20</td><td rowspan=1 colspan=1>11</td><td rowspan=1 colspan=1>2000</td><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>011</td><td rowspan=1 colspan=1>125</td><td rowspan=1 colspan=1>Gige</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>24</td><td rowspan=1 colspan=1>00</td><td rowspan=1 colspan=1>1800</td><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>011</td><td rowspan=1 colspan=1>150</td><td rowspan=1 colspan=1>SATA</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>25</td><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=1>1875</td><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>011</td><td rowspan=1 colspan=1>156.25</td><td rowspan=1 colspan=1>10GigE</td></tr><tr><td rowspan=1 colspan=1>5</td><td rowspan=1 colspan=1>15</td><td rowspan=1 colspan=1>01</td><td rowspan=1 colspan=1>1875</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>001</td><td rowspan=1 colspan=1>187.5</td><td rowspan=1 colspan=1>12GigE</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>24</td><td rowspan=1 colspan=1>00</td><td rowspan=1 colspan=1>1800</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>010</td><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>PCIE</td></tr><tr><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>20</td><td rowspan=1 colspan=1>11</td><td rowspan=1 colspan=1>2000</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>001</td><td rowspan=1 colspan=1>250</td><td rowspan=1 colspan=1>GigE</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>25</td><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=1>1875</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>001</td><td rowspan=1 colspan=1>312.5</td><td rowspan=1 colspan=1>XGMII</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>25</td><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=1>1875</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>000</td><td rowspan=1 colspan=1>625</td><td rowspan=1 colspan=1>10GigE</td></tr></table>

## 22:QSFP

![](images/09528109fbdf35c937fdb480ff5a770ccecf1385f6aec67aa821163e7261a54f.jpg)

开发板具备 24对 GTH 收发器，其中 4 对用于 QSFP 接口,可用于 40G 以太网技术方案。

![](images/66b87615578492f0fb4bec9d6010598efecbdb7340d3919ff77ada1851580d3e.jpg)

由于 QSFP 的配置线信号电平电压为 3.3V 而 FPGAIO 电压为 1.8V，所以此处使用 TXS0108EPWR 电平转换芯片使两端电平匹配。

![](images/fc18389f72e2aa3fb586a3783e743cde08698cef7bd5b3e9da59b45f51c2f6f3.jpg)

## 23:按键

![](images/1a4686e7bb5cc9f543b6b5abf993ed463f990d693cc75f624dd49dec8e29a365.jpg)

核心模块（IOMAX）具备 2 个（可用）按键输入，默认上拉，当按键按下时，接 GND。  
核心模块按键由 BANK44 控制。底板具备 2个（可用）按键输入，1 个接 PS 侧一个接 PL 侧，默认上拉，当按键按下时，接 GND。  
PS 侧按键接 MIO45。

![](images/f1b00e15b9a0f244add2de7e2462f4c09873e8609eb1e4e428e14d0083566301.jpg)

![](images/cef8425f6da53a612d7cc0257748922c111fa9bf8babf9a2e39257e8437b23e9.jpg)

## 24:LED

![](images/f314a5b358edae3593d6e57bc7e9e3c745a1457fd656344374027a308953ed6c.jpg)

核心模块具有 4个（可用）LED。

核心模块 LED 由 BANK44 控制。

![](images/d36b85bd9c1905f026bccc43856e5d1bf57750a820500e9b9621b5a42bf1b4b6.jpg)

底板具有 2个 PS 侧（可用）LED。

PS\_LED1 接 MIO38；PS\_LED2 接 MIO36；

![](images/feaada57a68af1836d135435c60838643d407ba0235641316ad6fd38fc13fc17.jpg)  
米联客 开发板 Zynq UltraScale+ MPSoC 系列

![](images/0375b6e8bfce37eec5e69306ed8d287ede95431dddc23848bbdd676ae1e6ea03.jpg)

底板具有 2个 PL 侧（可用）LED。

![](images/e924403c7c99fbcaa8f0911559a1a2cdf2fcdb1acc934fc7f55a88450cf86513.jpg)

![](images/499eb223c5a64843a02545c67ecc69e9c4ec7242c2cfc98d3757329a4db14986.jpg)

## 25:JTAG

##

底板集成 1 路 JTAG 接口，以供下载和调试。

![](images/a8a5fcefeaf4f384ccb811e1ee9dd2c9abd983e1a579f40c8ec3762b06e03b61.jpg)

## 26:底板电源管理

MLK-F25 底板具有一个 12V 电源供电接口。此接口电源供电，可以用于实际开发和测试，请使用配套电源或稳压电源对开发板进行供电，板卡配套电源为 DC-12V/5A。为防止底板电源先启动， 从核心板引出 Vcore\_3V3 来使能底板上的 5V、3.3V、1.8V 电源。

![](images/9360fee25af8d391b9410737ff98484ea7c17a273cf32ce9784d73113c221e79.jpg)

![](images/93296e3d3b693c54bbf4b65908128f9d281c65c799d4467f8247b188c7885495.jpg)  
米联客 开发板 Zynq UltraScale+ MPSoC 系列

![](images/9f04073057a4f62b9a6ff70d9de6fc265bc8013661789bc6d66f1e996b40cc0e.jpg)

![](images/fae123318495c314797d60670fa6e8e39c8e8d20e1f0787d7afa143646f78c77.jpg)

![](images/c20687ad42a6d6752c5acde6974b2342845032456fd1e4c0c2e98a4316753efc.jpg)  
注意：客户自己设计功能底板时，确保功能底板的电源晚于核心板的电源启动，否则可能导致功能异常。

## 27:风扇及散热片

![](images/bbfedb0ee50e0f530ea4e20bde3825c83bb425f935319b638d84d772d40d130b.jpg)

FPGA 正常工作时会产生大量的热量，开发板主芯片增加了一套散热风扇（散热片+风扇），防止芯片过热。风扇由底板电源供电。开发板出厂前，已安装风扇。

## 6 核心模块 FPGA BANK 分布

XCZU9EG/15EG-1/2FFVB1156I BANK 分布。
<table><tr><td rowspan=1 colspan=1>GTH Quad 130X0Y12-X0Y15F[L]</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>HD l/O Bank 50Q</td><td rowspan=1 colspan=1>GTH Quad 230X1Y12-X1Y15C [R]</td></tr><tr><td rowspan=1 colspan=1>GTH Quad 129X0Y8-X0Y11E[L]</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>HD l/O Bank 49P</td><td rowspan=1 colspan=1>GTH Quad 229X1Y8-X1Y11B[R]</td></tr><tr><td rowspan=1 colspan=1>GTH Quad 128X0Y4-X0Y7D [L](RCAL)</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>HD l/O Bank 48o</td><td rowspan=1 colspan=1>GTH Quad 228X1Y4-X1Y7A [R] (RCAL)</td></tr><tr><td rowspan=1 colspan=1>GTH Quad 127X0Y0-X0Y3</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>HD l/O Bank 47N</td><td rowspan=1 colspan=1>HP l/O Bank 67E</td></tr><tr><td rowspan=1 colspan=1>PS GTR 505</td><td rowspan=1 colspan=1>PS MIO 502</td><td rowspan=1 colspan=1>SYSMONConfiguration</td><td rowspan=1 colspan=1>HP I/O Bank 66D</td></tr><tr><td rowspan=1 colspan=1>PS DDR 504</td><td rowspan=1 colspan=1>PS MIO 501</td><td rowspan=1 colspan=1>Configuration</td><td rowspan=1 colspan=1>HP l/O Bank 65C</td></tr><tr><td rowspan=1 colspan=1>PS CONFIG 503</td><td rowspan=1 colspan=1>PS MIO 500</td><td rowspan=1 colspan=1>HD l/O Bank 44A</td><td rowspan=1 colspan=1>HP I/O Bank 64B</td></tr></table>

1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34

![](images/2337b0af121309aba8031a6cb618dbe21e9f206bb9adc11b4133ac4b02ebaad6.jpg)  
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34

## 7 尺寸图

![](images/8fd2f684c9e02cb73cfb17b10199e0b2d7b4ecb96b1c1ecfbdef0d0849e81328.jpg)

![](images/cd3f8875e890ec0eb20b08a54d03b26e00a8c5aad140343eb24057e63fbb18ea.jpg)  
米联客 开发板 Zynq UltraScale+ MPSoC 系列

## 8 命名规则

米联客硬件全新启用新的命名规则，对于老的型号，两个名字会同时使用

## 1：核心模块命名规则

![](images/40ad1e139c23dfae2f279cdf49dcb5cd7ad217396e4d5294ddccb09fc4905ed2.jpg)

## 2：开发平台命名规则

S-代表单板

F-代表核心板+底板方式的 FEP 扩展接口的开发平台

H-代表核心板+底板方式的 FMC-HPC 扩展接口的开发平台

L-代表核心板+底板方式的 FMC-LPC 扩展接口的开发平台

![](images/091a09e9d965a53474bae9df0417d28bb47ccf39535d6136f4f590eb746f867f.jpg)

## 附录 1:常见问题

## 1 联系方式

技术交流群网址： https://www.uisrc.com/f-380.html 查看最新可以加入的 QQ 群

技术微信：18951232035

技术电话：18951232035

官方微信公众号（新微信公众号）：

![](images/39f9a87215aeeb457a1c4debb1c42d7083211202762848e36edbcca1034680be.jpg)

## 2售后

1、7 天无理由退货(人为原因除外)

2、质保期限：本司产品自快递签收之日起，提供一年质保服务(主芯片，比如 FPGA 或者 CPU 等除外)。

3、维修换货，需提供淘宝订单编号或合同编号，联系销售/技术支持安排退回事宜。售后维修请登录工单系统：https://www.uisrc.com/plugin.php?id=x7ree\_service

4、以下情形不属于质保范畴。

A:由于用户使用不当造成板子的损坏：比如电压过高造成的开发板短路，自行焊接造成的焊盘脱落、铜线起皮 等B:用户日常维护不当造成板子的损坏：比如放置不当导致线路板腐蚀、基板出现裂纹等

5、质保范畴外（上方第 4 条）及质保期限以外的产品，本司提供有偿维修服务。维修仅收取器件材料成本，往返运 费全部由客户承担。

6、寄回地址，登录网页获取最新的售后地址：https://www.uisrc.com/t-1982.html

## 3销售

天猫米联客旗舰店：https://milianke.tmall.com

京东米联客旗舰店：https://milianke.jd.com/

FPGA|SOC 生态店：https://milianke.taobao.com

销售电话：18921033576

常州溧阳总部：常州溧阳市中关村吴潭渡路雅创高科制造谷 10-1 幢楼

## 4在线视频

https://www.uisrc.com/video.html

## 5软件下载

https://www.uisrc.com/f-download.html

米联客 开发板 Zynq UltraScale+ MPSoC 系列
