# MLK-CM05 核心模块硬件使用手册

原文 `MLK-CM04-CM05-9EG-15EG-1156核心模块硬件使用手册-20220621.pdf`

PDF 页码导航　[P1–14](#p1-14) · [P15–28](#p15-28) · [P29–41](#p29-41)

## P1-14

# MLK-CM04-CM05-9EG-15EG-1156 核心模块硬件使用手册此文档汇总9EG/15EG DDRMAX及IOMAX

# 注：目前仅15EG有-1速度等级芯片可选

电子版自学资料

常州一二三电子科技有限公司

常州米联客电子科技有限公司

版权所有

米联客 FPGA|SOC 生态 QQ 群 05(XILINX)(新群):554101168

米联客 FPGA|SOC 生态 QQ 群 04(XILINX)(已满):516869816

米联客 FPGA|SOC 生态 QQ 群 03(XILINX)(已满):543731097

米联客 FPGA|SOC 生态 QQ 群 02(XILINX)(已满):86730608

米联客 FPGA|SOC 生态 QQ 群 01(XILINX)(已满):34215299

如果 QQ 群全满无法加入，请登录网址: https://www.uisrc.com/f-380.html 查看最新可以加入的 QQ 群

# 微信扫码注册米联客技术论坛 www.uisrc.com免费享受更多资源

![](images/ab96733dfa488c7e7c1d5f891260e6d51d12082b9858bb7c1e1769b4ea2b6509.jpg)

扫码关注微信公众平台“米联客(MILIANKE)”掌握更多信息动态

![](images/197b57497c8e65450cd534a56581c8749d0b6049fc47e6b9887842e09998d240.jpg)

常州一二三/常州米联客电子科技有限公司 米联客（MILIANKE）www.uisrc.com www.milianke.com MLK-CM04/05系列开发平台硬件手册
<table><tr><td rowspan=1 colspan=1>文档版本</td><td rowspan=1 colspan=1>硬件版本时间</td><td rowspan=1 colspan=1>描述</td></tr><tr><td rowspan=1 colspan=1>Rev2022</td><td rowspan=1 colspan=1>2022-12-13</td><td rowspan=1 colspan=1>初版</td></tr><tr><td rowspan=1 colspan=1>Rev2023</td><td rowspan=1 colspan=1>2023-05-05</td><td rowspan=1 colspan=1>增加 15EG 芯片-1 速度等级</td></tr><tr><td rowspan=1 colspan=1>Rev2023</td><td rowspan=1 colspan=1>2023-08-23</td><td rowspan=1 colspan=1>更新附录内容</td></tr></table>

## 目录

目录.. …………………………………………………………………………………………………………………………………………………………………………………………………………………  
用户须知—使用必看..  
1 整体概述 ......  
2 硬件参数概述 ................................................................................................................................................................ 5  
3 核心模块 ......  
4 硬件详细描述..  
1: ZYNQ SOC.  
2: DDR 内存 ....  
4:EMMC..  
5:系统时钟 ....  
8:按键 ..... ... 24  
9:LED ...... .......................................................................................................................................... .... 24  
11:电源 .... ……………………………………………………………………………………………………………………………………………………………………………………………………………………………………………………………………………………… ... 26  
12:风扇及散热片... ....................................................................................................................................... ....26  
14:等长描述 ... .... 31  
5 核心模块 FPGA BANK 分布..... ..... 36  
6 尺寸图 ......  
7 命名规则 ....  
1：核心模块命名规则 ....39  
.....39  
附录 1:常见问题. ................................................................................................................................... .... 40  
1 联系方式 .... ...................................................................................................................................... ... 40  
2 售后服务 .... ... 40  
3采购链接.. ........................................................................................................................................................ ... 40  
4 在线视频 .....  
5 软件下载 ...... ... 40  
6安路开发板资料下载链接.. ....41

## 用户须知—使用必看

开发板使用人员：

您好！感谢您使用我公司产品，为避免在开发过程中遇到问题，请您在使用前阅读以下几点内容。

1、硬件手册对开发板参数说明来源于开发板原理图，如有疑问请查看原理图 或联系销售、技术支持。

2、请使用稳压电源供电，不要使用纹波较大的电源供电。

3、请不要对核心板上的元件进行改动，如有必要，请联系客服或技术支持。

4、未联系客服或技术支持，对开发板进行改动，造成开发板损坏，不在质保范围，需使用者自行承担。

常州一二三电子科技有限公司/常州米联电子科技有限公司

技术服务部

## 1 整体概述

MLK-CM04/05-9EG/15EG-1156 核心模块（包含 DDRMAX 及 IOMAX 两种版本）是米联客电子 Zynq UltraScale+系列开发平台的全新高端产品。其核心模块集成电源管理：0.85V 核心电源，最大输出 48A。用户基于核心模块设计功能底板（提供功能底板设计方案）。降低项目功能底板设计难度和生产成本，加速项目开发。其应用领域包含高速通信；机器视觉、伺服系统、视频采集、消费电子；项目研发前期验证；电子类相关专业开发人员学习。

## 2 硬件参数概述

<table><tr><td colspan="4" rowspan="1">MLK-CM04/05-15EG IOMAX/DDRMAX 硬件参数</td></tr><tr><td colspan="1" rowspan="1">芯片型号</td><td colspan="1" rowspan="1"></td><td colspan="1" rowspan="1">XCZU15EG-1/2FFVB1156IIOMAX</td><td colspan="1" rowspan="1">XCZU15EG-1/2FFVB1156I DDRMAX</td></tr><tr><td colspan="1" rowspan="14">FPGA主要参数</td><td colspan="1" rowspan="1">构架</td><td colspan="1" rowspan="1">Zynq UltraScale+</td><td colspan="1" rowspan="1">Zynq UltraScale+</td></tr><tr><td colspan="1" rowspan="1">APU</td><td colspan="1" rowspan="1">Quad-core ARM Cortex-A53 1333Mhz</td><td colspan="1" rowspan="1">Quad-core ARM Cortex-A53 1333Mhz</td></tr><tr><td colspan="1" rowspan="1">RPU</td><td colspan="1" rowspan="1">Dual-core ARM Cortex-R5 533Mhz</td><td colspan="1" rowspan="1">Dual-core ARM Cortex-R5 533Mhz</td></tr><tr><td colspan="1" rowspan="1">GPU</td><td colspan="1" rowspan="1">Mali-400MP2 600Mhz</td><td colspan="1" rowspan="1">Mali-400MP2 600Mhz</td></tr><tr><td colspan="1" rowspan="1">VCU</td><td colspan="1" rowspan="1">不支持</td><td colspan="1" rowspan="1">不支持</td></tr><tr><td colspan="1" rowspan="1">速度等级</td><td colspan="1" rowspan="1">-2</td><td colspan="1" rowspan="1">-2</td></tr><tr><td colspan="1" rowspan="1">逻辑单元(Logic Cells)</td><td colspan="1" rowspan="1">747K</td><td colspan="1" rowspan="1">747K</td></tr><tr><td colspan="1" rowspan="1">Block RAM</td><td colspan="1" rowspan="1">26.2Mb</td><td colspan="1" rowspan="1">26.2Mb</td></tr><tr><td colspan="1" rowspan="1">DSP(DSP slices)</td><td colspan="1" rowspan="1">3528</td><td colspan="1" rowspan="1">3528</td></tr><tr><td colspan="1" rowspan="1">CLB Flip-Flops</td><td colspan="1" rowspan="1">682K</td><td colspan="1" rowspan="1">682K</td></tr><tr><td colspan="1" rowspan="1">CLB LUTs</td><td colspan="1" rowspan="1">341K</td><td colspan="1" rowspan="1">341K</td></tr><tr><td colspan="1" rowspan="1">UltraRAM</td><td colspan="1" rowspan="1">31.5Mb</td><td colspan="1" rowspan="1">31.5Mb</td></tr><tr><td colspan="1" rowspan="1">GTH Transceiver</td><td colspan="1" rowspan="1">24对（6个BANK）</td><td colspan="1" rowspan="1">24对（6个BANK）</td></tr><tr><td colspan="1" rowspan="1">GTR Transceiver</td><td colspan="1" rowspan="1">4对</td><td colspan="1" rowspan="1">4对</td></tr><tr><td colspan="2" rowspan="1">PSDDR4</td><td colspan="1" rowspan="1">4GB DDR4（单片 1GB*4 片）数据带宽 2400MHz*64bit</td><td colspan="1" rowspan="1">4GB DDR4（单片 1GB*4 片）数据带宽 2400MHz*64bit</td></tr><tr><td colspan="2" rowspan="1">PLDDR4</td><td colspan="1" rowspan="1">2GB DDR4（单片 1GB*2 片）数据带宽 2400MHz*32bit</td><td colspan="1" rowspan="1">4GB DDR4（单片 1GB*4 片）数据带宽 2400MHz*64bit</td></tr><tr><td colspan="2" rowspan="1">FLASH</td><td colspan="1" rowspan="1">512Mbit QSPI FLASH速度 4bit*125Mbps</td><td colspan="1" rowspan="1">512Mbit QSPI FLASH速度 4bit*125Mbps</td></tr><tr><td colspan="2" rowspan="1">EMMC</td><td colspan="1" rowspan="1">8GB bit</td><td colspan="1" rowspan="1">8GB bit</td></tr><tr><td colspan="2" rowspan="1">时钟管理</td><td colspan="1" rowspan="1">PS:33.333333MHZ   PL：100MHZ</td><td colspan="1" rowspan="1">PS:33.333333MHZ  PL：100MHZ</td></tr><tr><td colspan="2" rowspan="1">按键</td><td colspan="1" rowspan="1">4个</td><td colspan="1" rowspan="1">4个</td></tr><tr><td colspan="2" rowspan="1">板载连接器</td><td colspan="1" rowspan="1">FX10A-140P/14-SVx2FX10A-168P-SV x2</td><td colspan="1" rowspan="1">FX10A-140P/14-SVx2FX10A-168P-SV x2</td></tr><tr><td colspan="2" rowspan="1">电源</td><td colspan="1" rowspan="1">DC-12V</td><td colspan="1" rowspan="1">DC-12V</td></tr><tr><td colspan="2" rowspan="1">Boot 模式</td><td colspan="1" rowspan="1">QSPI/SD/EMMC/JTAG</td><td colspan="1" rowspan="1">QSPI/SD/EMMC/JTAG</td></tr><tr><td colspan="2" rowspan="1">功耗</td><td colspan="1" rowspan="1">最大功耗：35W</td><td colspan="1" rowspan="1">最大功耗：35W</td></tr><tr><td colspan="2" rowspan="1">尺寸</td><td colspan="1" rowspan="1">80mm*90mm*11.5mm</td><td colspan="1" rowspan="1">80mm*90mm*11.5mm</td></tr><tr><td colspan="2" rowspan="1">重量</td><td colspan="1" rowspan="1">70.5g（不带散热片）</td><td colspan="1" rowspan="1">70.5g（不带散热片）</td></tr><tr><td colspan="4" rowspan="1">MLK-CM04/05-9EG IOMAX/DDRMAX 硬件参数</td></tr><tr><td colspan="1" rowspan="1">芯片型号</td><td colspan="1" rowspan="1"></td><td colspan="1" rowspan="1">XCZU9EG-2FFVB1156IIOMAX</td><td colspan="1" rowspan="1">XCZU9EG-2FFVB1156IDDRMAX</td></tr><tr><td colspan="1" rowspan="14">FPGA主要参数</td><td colspan="1" rowspan="1">构架</td><td colspan="1" rowspan="1">Zynq UltraScale+</td><td colspan="1" rowspan="1">Zynq UltraScale+</td></tr><tr><td colspan="1" rowspan="1">APU</td><td colspan="1" rowspan="1">Quad-core ARM Cortex-A53 1333Mhz</td><td colspan="1" rowspan="1">Quad-core ARM Cortex-A53 1333Mhz</td></tr><tr><td colspan="1" rowspan="1">RPU</td><td colspan="1" rowspan="1">Dual-core ARM Cortex-R5 533Mhz</td><td colspan="1" rowspan="1">Dual-core ARM Cortex-R5 533Mhz</td></tr><tr><td colspan="1" rowspan="1">GPU</td><td colspan="1" rowspan="1">Mali-400MP2 600Mhz</td><td colspan="1" rowspan="1">Mali-400MP2 600Mhz</td></tr><tr><td colspan="1" rowspan="1">VCU</td><td colspan="1" rowspan="1">不支持</td><td colspan="1" rowspan="1">不支持</td></tr><tr><td colspan="1" rowspan="1">速度等级</td><td colspan="1" rowspan="1">-2</td><td colspan="1" rowspan="1">-2</td></tr><tr><td colspan="1" rowspan="1">逻辑单元(Logic Cells)</td><td colspan="1" rowspan="1">600K</td><td colspan="1" rowspan="1">600K</td></tr><tr><td colspan="1" rowspan="1">Block RAM</td><td colspan="1" rowspan="1">32.1Mb</td><td colspan="1" rowspan="1">32.1Mb</td></tr><tr><td colspan="1" rowspan="1">DSP(DSP slices)</td><td colspan="1" rowspan="1">2520</td><td colspan="1" rowspan="1">2520</td></tr><tr><td colspan="1" rowspan="1">CLB Flip-Flops</td><td colspan="1" rowspan="1">548K</td><td colspan="1" rowspan="1">548K</td></tr><tr><td colspan="1" rowspan="1">CLB LUTs</td><td colspan="1" rowspan="1">274K</td><td colspan="1" rowspan="1">274K</td></tr><tr><td colspan="1" rowspan="1">UltraRAM</td><td colspan="1" rowspan="1">不支持</td><td colspan="1" rowspan="1">不支持</td></tr><tr><td colspan="1" rowspan="1">GTH Transceiver</td><td colspan="1" rowspan="1">24对（6个BANK）</td><td colspan="1" rowspan="1">24 对（6个BANK）</td></tr><tr><td colspan="1" rowspan="1">GTR Transceiver</td><td colspan="1" rowspan="1">4对</td><td colspan="1" rowspan="1">4对</td></tr><tr><td colspan="2" rowspan="1">PSDDR4</td><td colspan="1" rowspan="1">4GB DDR4（单片 1GB*4 片）数据带宽 2400MHz*64bit</td><td colspan="1" rowspan="1">4GB DDR4（单片 1GB*4 片）数据带宽 2400MHz*64bit</td></tr><tr><td colspan="2" rowspan="1">PLDDR4</td><td colspan="1" rowspan="1">2GB DDR4（单片 1GB*2 片）数据带宽 2400MHz*32bit</td><td colspan="1" rowspan="1">4GB DDR4（单片 1GB*4 片）数据带宽 2400MHz*64bit</td></tr><tr><td colspan="2" rowspan="1">FLASH</td><td colspan="1" rowspan="1">512Mbit QSPI FLASH速度 4bit*125Mbps</td><td colspan="1" rowspan="1">512Mbit QSPI FLASH速度 4bit*125Mbps</td></tr><tr><td colspan="2" rowspan="1">EMMC</td><td colspan="1" rowspan="1">8GB bit</td><td colspan="1" rowspan="1">8GB bit</td></tr><tr><td colspan="2" rowspan="1">时钟管理</td><td colspan="1" rowspan="1">PS:33.333333MHZ   PL：100MHZ</td><td colspan="1" rowspan="1">PS:33.333333MHZ   PL：100MHZ</td></tr><tr><td colspan="2" rowspan="1">按键</td><td colspan="1" rowspan="1">4个</td><td colspan="1" rowspan="1">4个</td></tr><tr><td colspan="2" rowspan="1">板载连接器</td><td colspan="1" rowspan="1">FX10A-140P/14-SVx2FX10A-168P-SV x2</td><td colspan="1" rowspan="1">FX10A-140P/14-SVx2FX10A-168P-SV x2</td></tr><tr><td colspan="2" rowspan="1">电源</td><td colspan="1" rowspan="1">DC-12V</td><td colspan="1" rowspan="1">DC-12V</td></tr><tr><td colspan="2" rowspan="1">Boot 模式</td><td colspan="1" rowspan="1">QSPI/SD/EMMC/JTAG</td><td colspan="1" rowspan="1">QSPI/SD/EMMC/JTAG</td></tr><tr><td colspan="2" rowspan="1">功耗</td><td colspan="1" rowspan="1">最大功耗：35W</td><td colspan="1" rowspan="1">最大功耗：35W</td></tr><tr><td colspan="2" rowspan="1">尺寸</td><td colspan="1" rowspan="1">80mm*90mm*11.5mm</td><td colspan="1" rowspan="1">80mm*90mm*11.5mm</td></tr><tr><td colspan="2" rowspan="1">重量</td><td colspan="1" rowspan="1">70.5g（不带散热片）</td><td colspan="1" rowspan="1">70.5g（不带散热片）</td></tr></table>

## 注：DDRMAX 和 IOMAX 的区别

DDRMAX 版本有 4 片 PL 侧 DDR（共占用 3 个 HP NANK），IOMAX 版本有 2 片 PL 侧 DDR（共占用 2 个HPNANK），IOMAX 多出的一路 PLBANK通过板级连接器接入到底板；

![](images/c40ab1476636690af6b8af29e5c66604242116f4da180e7a6ef8bb76c5acc7d8.jpg)  
米联客 开发板 Zynq UltraScale+ MPSoC 系列

## 3 核心模块

## 注意：示意图只标注芯片位置，并不代表实物，使用者请根据实际使用的核心模块进行开发

## 4 硬件详细描述

## 1: ZYNQ SOC

![](images/8cf3661c2ae4c7d0623a4399f76da1576c951f1d4f06d7a456bc736b6dcb11ba.jpg)

核心模块搭载一颗 Xilinx Ultrascale+FPGA 芯片，型号：XCZU9EG/15EG-1/2FFVB1156I。此芯片封装是FFVB1156，速度等级是-2，温度等级是工业级。

<table><tr><td rowspan=1 colspan=1>核心模块</td><td rowspan=1 colspan=3>MLK-CM04/05-9EG/15EG</td></tr><tr><td rowspan=15 colspan=1>FPGA 主要参数</td><td rowspan=1 colspan=1>型号</td><td rowspan=1 colspan=1>XCZU9EG-2FFVB1156I</td><td rowspan=1 colspan=1>XCZU15EG-1/2FFVB1156I</td></tr><tr><td rowspan=1 colspan=1>构架</td><td rowspan=1 colspan=1>Zynq UltraScale+</td><td rowspan=1 colspan=1>Zynq UltraScale+</td></tr><tr><td rowspan=1 colspan=1>温度等级</td><td rowspan=1 colspan=1>工业级</td><td rowspan=1 colspan=1>工业级</td></tr><tr><td rowspan=1 colspan=1>速度等级</td><td rowspan=1 colspan=1>-2</td><td rowspan=1 colspan=1>-2</td></tr><tr><td rowspan=1 colspan=1>APU</td><td rowspan=1 colspan=1>Quad-core ARM Cortex-A53 1333Mhz</td><td rowspan=1 colspan=1>Quad-core ARM Cortex-A53 1333Mhz</td></tr><tr><td rowspan=1 colspan=1>RPU</td><td rowspan=1 colspan=1>Dual-core ARM Cortex-R5 533Mhz</td><td rowspan=1 colspan=1>Dual-core ARM Cortex-R5 533Mhz</td></tr><tr><td rowspan=1 colspan=1>GPU</td><td rowspan=1 colspan=1>Mali-400MP2 600Mhz</td><td rowspan=1 colspan=1>Mali-400MP2 600Mhz</td></tr><tr><td rowspan=1 colspan=1>VCU</td><td rowspan=1 colspan=1>不支持</td><td rowspan=1 colspan=1>不支持</td></tr><tr><td rowspan=1 colspan=1>Logic Cells</td><td rowspan=1 colspan=1>600K</td><td rowspan=1 colspan=1>747K</td></tr><tr><td rowspan=1 colspan=1>Block RAM</td><td rowspan=1 colspan=1>32.1Mb</td><td rowspan=1 colspan=1>26.2Mb</td></tr><tr><td rowspan=1 colspan=1>DSP Slices</td><td rowspan=1 colspan=1>2520</td><td rowspan=1 colspan=1>3528</td></tr><tr><td rowspan=1 colspan=1>CLB Flip-Flops</td><td rowspan=1 colspan=1>548K</td><td rowspan=1 colspan=1>682K</td></tr><tr><td rowspan=1 colspan=1>CLB LUTs</td><td rowspan=1 colspan=1>274K</td><td rowspan=1 colspan=1>341K</td></tr><tr><td rowspan=1 colspan=1>GTH Transceiver</td><td rowspan=1 colspan=1>24对（6个BANK）</td><td rowspan=1 colspan=1>24对（6个BANK）</td></tr><tr><td rowspan=1 colspan=1>GTR Transceiver</td><td rowspan=1 colspan=1>4对</td><td rowspan=1 colspan=1>4对</td></tr></table>

引出 IO:

<table><tr><td rowspan=1 colspan=1>核心模块</td><td rowspan=1 colspan=1>MLK-CM04-9EG/15EG DDRMAX</td></tr><tr><td rowspan=1 colspan=1>引出 GTR</td><td rowspan=1 colspan=1>4对 GTR</td></tr><tr><td rowspan=1 colspan=1>引出 GTH</td><td rowspan=1 colspan=1>24对 GTH（6 个 BANK）</td></tr><tr><td rowspan=1 colspan=1>引出 MIO</td><td rowspan=1 colspan=1>61GPIO（仅支持1.8V）</td></tr><tr><td rowspan=1 colspan=1>引出 IO</td><td rowspan=1 colspan=1>HP：48GPIO 24 对差分对 BANK67(支持 ADJ)HD：72GPIO 36 对差分对 BANK47/48/50(仅支持 1V8)</td></tr><tr><td rowspan=1 colspan=1>核心模块</td><td rowspan=1 colspan=1>MLK-CM05-9EG/15EG IOMAX</td></tr><tr><td rowspan=1 colspan=1>引出 GTR</td><td rowspan=1 colspan=1>4对 GTR</td></tr><tr><td rowspan=1 colspan=1>引出 GTH</td><td rowspan=1 colspan=1>24对 GTH（6 个 BANK）</td></tr><tr><td rowspan=1 colspan=1>引出 MIO</td><td rowspan=1 colspan=1>61GPIO（仅支持1.8V）</td></tr><tr><td rowspan=1 colspan=1>引出 IO</td><td rowspan=1 colspan=1>HP：96GPIO 48 对差分对 BANK66/67(支持 ADJ)HD：72GPIO 36 对差分对 BANK47/48/50(仅支持 1V8)</td></tr></table>

米联客 开发板 Zynq UltraScale+ MPSoC 系列

## 2: DDR 内存

![](images/91633f51926868572115f0b0b5ab44a17911ac2c8a82b7747bb53f7f557f902c.jpg)

9EG/15EG DDRMAX 核心模块搭载了 8 片镁光（Micron）的工业级 DDR4 内存。单片内存大小为 1GB, 数据接口 16bit，内存数据主频高达 2400MHz；

9EG/15EG IOMAX 核心模块搭载了 6 片镁光（Micron）的工业级 DDR4 内存。单片内存大小为 1GB, 数据接口 16bit，内存数据主频高达 2400MHz；

<table><tr><td rowspan=1 colspan=1>芯片型号</td><td rowspan=1 colspan=1>XCZU9EG/15EG-1/2FFVB1156IDDRMAX</td><td rowspan=1 colspan=1>XCZU9EG/15EG-1/2FFVB1156IIOMAX</td></tr><tr><td rowspan=1 colspan=1>DDR型号</td><td rowspan=1 colspan=2>MT40A512M16LY-062E-IT-E</td></tr><tr><td rowspan=1 colspan=1>DDR 内存大小</td><td rowspan=1 colspan=2>1GB/片</td></tr><tr><td rowspan=1 colspan=1>PSDDR（片）</td><td rowspan=1 colspan=1>4片</td><td rowspan=1 colspan=1>4片</td></tr><tr><td rowspan=1 colspan=1>PLDDR（片）</td><td rowspan=1 colspan=1>4片</td><td rowspan=1 colspan=1>2片</td></tr></table>

核心模块根据市场供货，以及商业及工业级会选用以下几种型号进行量产：

MT40A256M16GE\_083E(商业级 DDR 用于商业级核心模块)

MT40A512M16LY-062E(商业级 DDR 用于商业级核心模块)

MT40A512M16LY-062E-IT-E(工业级 DDR 用于工业级核心模块)

![](images/9593174d1a5d3784f67c4afe4ef9536e16b06dc722f60f0d0b04f1fae6abcb2d.jpg)

PSDDR4 芯片接 FPGA 芯片的 BANK504，供电电压为 1.2V；

![](images/51c5548f91ac823cd311c93b2682741efd5899f0139e75ee2906264dfadb0077.jpg)

核心模块单独为 PSDDR 提供一路 VTT 电源，保证系统稳定工作；

注：PS DDR无需进行 PIN 脚约束，使用的时候只需要对 ZYNQ IP 的 DDR 配置部分正确设置相关参数。

![](images/a69a90ca97f20c8542c0afb993af3693ccb8c325b4a9f32b62de9370e0033eba.jpg)

PSDDR4 部分 IO 分配如上图所示：开发板采用高速布线，PSDDR4 的硬件设计需要严格考虑信号完整性，开发板的电路及 PCB 设计已经充分考虑了匹配电阻/终端电阻，走线阻抗控制，走线等长控制，以确保 PSDDR4 稳定工作。

PLDDR 部分  
![](images/29327710d85bd55ddb0e75b5e31d279345455e8fb250e936000c1f49e9ef346b.jpg)

核心模块单独为 PLDDR 提供一路 VTT 电源，保证系统稳定工作。

<table><tr><td rowspan="15">PL DDR4 DQ0 PL_DDR4_DQ1</td><td>G2 F7 H3</td><td>U7 MT40A512M16LY-062E-IT-E</td><td>2.5V_PLVPP</td><td rowspan="15">B9 D1 G7 J1 J9 L1 L9 T9 VCCO_1V2 R75 240R</td><td>VCCO_1V2</td></tr><tr><td>H7 H2 DQ3</td><td>DQ0 DQ1 DQ2</td><td>B1 VPP VPP R9 B3</td></tr><tr><td>PL DDR4 DQ2 PL_DDR4_DQ3</td><td></td><td>VDD VDD</td></tr><tr><td>PL_DDR4 DQ4 PL_DDR4_DQ5</td><td>H8 DQ4 J3 DQ5 DQ6</td><td>VDD VDD</td></tr><tr><td>PL DDR4 DQ6 PL_DDR4_DQ7</td><td>J7 DQ7</td><td>VDD</td></tr><tr><td></td><td>G3 DQSL</td><td>VDD</td></tr><tr><td>PL DDR4 DQS0 P</td><td>F3 DQSL</td><td>VDD</td></tr><tr><td>PL_DDR4_DQS0_N</td><td>E7 LDMLDBI</td><td>VDD</td></tr><tr><td></td><td></td><td>R1 VDD VDD</td></tr><tr><td>PL_DDR4_DM0</td><td></td><td></td></tr><tr><td></td><td></td><td>VDDQ A1</td></tr><tr><td></td><td></td><td>A9 VDDQ</td></tr><tr><td></td><td>A3</td><td>C1</td></tr><tr><td></td><td>B8 DQ8</td><td>VDDQ D9</td></tr><tr><td>PL DDR4 DQ8</td><td>DQ9</td><td>VDDQ F2</td></tr><tr><td>PL DDR4_DQ9</td><td>C3 DQ10</td><td>VDDQ F8</td></tr><tr><td>PL_DDR4_DQ10</td><td>C7 DQ11 C2</td><td>VDDQ G1</td></tr><tr><td>PL DDR4 DQ11</td><td>C8 DQ12</td><td>VDDQ G9</td></tr><tr><td>PL DDR4 DQ12</td><td>D3 DQ13 DQ14</td><td>VDDQ J2</td></tr><tr><td>PL_DDR4_DQ13 PL_DDR4_DQ14</td><td>D7 DQ15</td><td>VDDQ J8 VDDQ</td></tr><tr><td>PL_DDR4_DQ15</td><td>B7</td><td></td></tr><tr><td>PL DDR4 DQS1 P</td><td>W A7</td><td>B2</td></tr><tr><td>PL_DDR4_DQS1_N</td><td>E2</td><td>VSS E1</td></tr><tr><td>PL_DDR4_DM1</td><td></td><td>VSS E9 VSS</td></tr><tr><td></td><td></td><td>VSS G8 K1</td></tr><tr><td></td><td>PL_DDR4_A0 P3</td><td>VSS</td></tr><tr><td></td><td></td><td>K9</td></tr><tr><td>PL_DDR4_A0</td><td>A0 PL DDR4 A1 P7</td><td>VSS M9</td></tr><tr><td>PL_DDR4_A1</td><td>PL DDR4 A2 R3 A1</td><td>VSS N1</td></tr><tr><td></td><td>A2 PL DDR4 A3 N7</td><td>VSS T1</td></tr><tr><td>PL_DDR4_A2</td><td>PL_DDR4_A4 A3</td><td>VSS</td></tr><tr><td>PL_DDR4_A3</td><td>N3 A4</td><td></td></tr><tr><td>PL_DDR4_A4</td><td>PL_DDR4 A5 P8</td><td>A2 VSSQ</td></tr><tr><td>PL_DDR4_A5</td><td>PL_DDR4_A6 P2 A5</td><td>VSSQ A8</td></tr><tr><td>PL_DDR4_A6</td><td>A6 PL DDR4_A7 R8 A7</td><td>VSSQ C9</td></tr><tr><td>PL DDR4 A7</td><td>PL DDR4 A8 R2</td><td>D2 VSSQ</td></tr><tr><td>PL_DDR4 A8</td><td>PL_DDR4_A9 R7 A8</td><td>D8 VSSQ</td></tr><tr><td>PL_DDR4_A9</td><td>PL DDR4 A10 M3 A9</td><td>VSSQ E3</td></tr><tr><td>PL_DDR4_A10</td><td>PL DDR4 A11 T2 A10/AP</td><td>E8 VSSQ</td></tr><tr><td>PL_DDR4_A11</td><td>PL DDR4_A12 M7 A11</td><td>VSSQ F1</td></tr><tr><td>PL_DDR4_A12</td><td>A12/BC PL DDR4 A13 T8</td><td>VSSQ H1</td></tr><tr><td>PL_DDR4_A13</td><td>A13 PL DDR4 WE N L2</td><td>VSSQ H9</td></tr><tr><td>PL_DDR4_WE_N</td><td>WE/A14 PL_DDR4_CAS N M8 CAS/A15</td><td></td></tr><tr><td>PL_DDR4_CAS_N PL_DDR4_RAS_N PL_DDR4_A17</td><td>PL_DDR4_RAS_N L8 PL_DDR4 A17 T7 RAS/A16 NC/A17</td><td></td></tr><tr><td></td><td>PL_DDR4 BA0</td><td></td></tr><tr><td>PL_DDR4_BA0 PL_DDR4_BA1</td><td>N2 PL_DDR4_BA1 N8 BA0</td><td></td></tr><tr><td></td><td>PL_DDR4_BG0 M2</td><td>M1 VREFCA</td></tr><tr><td>PL_DDR4_BG0</td><td>PL_DDR4_CS0_N</td><td></td></tr><tr><td>PL_DDR4 CS0_N</td><td>L7</td><td></td></tr><tr><td>PL_DDR4 CLK0 P</td><td>PL_DDR4_CLK0_P K7 PL_DDR4_CLKO_N</td><td></td></tr><tr><td>PL_DDR4_CLK0_N</td><td>CK K8</td><td></td></tr><tr><td>PL_DDR4_CKE0</td><td>PL_DDR4_CKE0 K2 CKE</td><td>ZQ F9</td></tr><tr><td></td><td>PL_DDR4_ODT0 K3 ODT</td><td></td></tr><tr><td>PL_DDR4_ODT0</td><td></td><td></td></tr><tr><td>PL DDR4 PARITY</td><td>PL_DDR4_PARITY T3 PAR</td><td></td></tr><tr><td></td><td>L3 PL_DDR4_ACT_B</td><td></td></tr><tr><td>PL_DDR4_ACT_B</td><td>ACT</td><td></td></tr><tr><td>PL_DDR4_RSSET_B</td><td>PL_DDR4_RSSET_B P1 RESET</td><td></td></tr><tr><td></td><td>PL_DDR4_TEN N9</td><td></td></tr><tr><td>PL_DDR4_TEN PL_DDR4_ALERT_B</td><td>TEN PL_DDR4_ALERT_B P9</td><td></td></tr></table>

PL DDRMAX （IO 分配）  
![](images/6592c6d0739093ab194925af10d3bf3489f3f43f2a76a1015c971b1c3aeea5ee.jpg)

PL DDRMAX （IO 分配）  
![](images/4a7e58cd9eaa765531578c52ea2d9320198a59ba9db04235bf61564775170b9e.jpg)

PL DDRMAX （IO 分配）  
![](images/8ff610db6633ccc9cceddfa0aff5ca86652a9f3b12a5c3e42d5bceca687f12fb.jpg)

PL IOMAX （IO 分配）  
![](images/dbf457a974f3f59637e8ca61e036e59b436ea19627e9ee0ab9c652c8680a3fd2.jpg)

## PL IOMAX （IO 分配）

![](images/4b5f9d631052343434a29b66fb71e0c86dac3f19983441f2988ae97c1a5e855c.jpg)

PLDDR4 部分 IO 分配如上图所示：开发板采用高速布线，PLDDR4 的硬件设计需要严格考虑信号完整性，开发板的电路及 PCB 设计已经充分考虑了匹配电阻/终端电阻，走线阻抗控制，走线等长控制，以确保 PLDDR4稳定工作。

注：PL 部分 DDR需要使用到 MIG 配置，PIN 脚约束需要在 MIG 中定义。通过阅读原理图，可以快速正确定位 FPGA 的 PIN 脚号；

## 3:PROM SPI FALSH

##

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

![](images/57e6e7bc4f281ecc5c59fb5492b8d4ee914286e9b6585057b37297b05554f3e7.jpg)

![](images/ad4de48148ec3b365e254eb2f35c8e4a6f85306f549527eaed9ef633fe3d0c64.jpg)

如上图所示：核心模块具有 1片 FLASH，电平电压为 1.8V接 PS 侧 BANK500;

## P15-28

## 4:EMMC

此核心模块焊接了8GB 大容量的EMMC，EMMC 连接到了ZU的PS 端接口，接口采用SD模式。EMMC具备体积小，容量大，使用方便，速度快等优点，数据时钟可以达到50MHZ。由于直接焊接在核心板上，因此可以使用在震动或者环境相对恶劣的场合。

注：由于芯片价格波动较大，具体型号见实物；

EMMC 根据应用场合供货情况会选择不同的兼容型号目前已经量产过的 EMMC 型号如下：

KLM8G1GESD

MTFC8GAKAJCN-4M IT

目前使用型号：KLM8G1GESD

以下为IO 部分原理图：PS 部分的 EMMC IO 在 ZYNQ IP 中配置，通过阅读原理图，可以快速正确定位 EMMC所在的 MIO 的位置

![](images/9fb25a8c6d0fdf0104ec0a372710b06022eb76c079d73b4c6411b457842824e0.jpg)  
如上图所示：核心模块具有 1 片 EMMC 芯片，IO 电平电压为 1.8V 接 PS 侧 BANK501;

## 5:系统时钟

核心模块上具备一颗 33.333333MHZ 的时钟，输入到 PS 端；一颗 100MHZ 差分时钟，输入到 PL 端；

核心模块 PS 系统时钟：PS 侧 33.333333MHz 单端时钟

![](images/b9d18127473da038771a9e69d9449c00cc36455da6b904027e75864c9d96e899.jpg)

核心模块 PL 差分时钟：PL 侧 100MHz 差分时钟

![](images/df37a934f57fb2dcb27f2e88db53d06834e219ac11256007f1e7ecee75affa28.jpg)

## 6:上电复位

芯片支持上电复位，复位整个芯片。其中 PS\_POR\_B 管脚为上电复位管脚。此复位信号接到上电复位芯片TPS3106K33DNVR。MR 管脚接按钮，按下按钮接地则芯片复位；注意：核心板未集成 MR 管脚对应的按钮，MR接入板级连接器至底板；

![](images/9c4dad1301455cc225b2b3d0306e31f76bb8e95467ea469afa452182cdc73a7c.jpg)

![](images/5c52f0c7b2b25707d3c33f490593138411a4711cb241c18ffd7a9ef5e75befcd.jpg)  
PS\_POR\_B 上电复位管脚接 PS 侧 BANK503；电平电压为 1.8V；

## 7:电源管理

核心模块集成电源管理，核心板输入电压12V。

1、核心模块提供0.85V核心电源，最大输出 48A。

2、核心模块提供 0.85V、2.8V、1.8V、1.1V、1.2V、3.3V、0.9V 等电源。

3、核心模块电源由底板供电。

核心模块上电时序如下：

![](images/e393e5a54f02c0b9034a7e33d6475368aa29e84eb4574b82779293c30ae9cf4a.jpg)

![](images/abcb0084aa90cba6936956e481245c6223cbba4b5e041e671b11b560ad64b436.jpg)

![](images/4522a5bb515bfd5cc2b7582814d1972a2863dacf00c1dc8cbcde830170b10322.jpg)

![](images/61d894cc9122ff0bec235bb5ef69ad72ad084095e93c8df31a0732a7c011b2c6.jpg)

![](images/23ab9f4bd8a9d1e2b1f20f708ae8eb4460b182f4936f57ef3bd3c3f29f89ee96.jpg)

![](images/f7281cd8a252a82e37715b5d40094e715344f0425702c2f6c3433391b7885f8d.jpg)

![](images/4d18ac7968bca53a78f63102483d7315aeabb3b6da31534abd57d19fdad9f9b6.jpg)

![](images/f81af9d8680b7cda8be55360ce72979485e3d5652066a94e70c11bc9f3f23585.jpg)

![](images/6880da6cedd3791608467e1269ed7465e1c8703d466be17896cfc59e8967ce92.jpg)

![](images/cd6d563eee0f10770cdf720c02901c5abd91658a834b1c564da2d89be759e1d5.jpg)

![](images/c3b6e2b6ee6126e1a87fe31c6c7d9214efdd4b60dc7fba06e1bfd6233cc86069.jpg)

![](images/515204f18d9886a2c1da40ab4657697b3bf452005e1d97147efba76cbc58ce06.jpg)

![](images/b85da88f94e7a16c31336bd93e0f76926a07775c3e8d4d75c503ede34c755b28.jpg)

![](images/092c571baf31b85eb34db46b9c92492491f768f373fc095a415b0ca6a315d1df.jpg)

![](images/81cbb236a3bf0c109bb732b4d6672d184d501c7f69ddfd7d0bac48dd1003d019.jpg)

![](images/31007ccaa303bbfd77929e30c0addd0bf8a1724fb0b518370eb355558a765acd.jpg)

![](images/726320675eb51267e393354b6c585b116d0fb99a86207b1508a8102822dcc101.jpg)

![](images/cbe3866b48cd5508fc1ca7efad6e1b34226773d6f3009522c8ee7b9fa7d25ccc.jpg)

![](images/35477bc2d8b9f4b3771c8ce1b76fc02777da694aa46a563adf7d67a4195ee214.jpg)  
注意：当客户自己设计功能底板时，确保功能底板的电源晚于核心板的电源启动，否则可能导致功能异常。米联客 开发板 Zynq UltraScale+ MPSoC 系列 23

## 8:按键

![](images/5d13fbe37babf2400c34d03b7e9c588158d834b38c57e65bd234c6aaf7d6c193.jpg)

核心模块（DDRMAX）具备 4 个（可用）按键输入，默认上拉，当按键按下时，接GND。

![](images/7d566e7dd878822ba5efcdf418148664c55b01012f3c0efb34955d54a93da028.jpg)

核心模块（IOMAX）具备2 个（可用）按键输入，默认上拉，当按键按下时，接GND。

![](images/f8dfe7d5e63780bfd82bbaebf5d82510b27ebe017b7fe9c3554592c2a153578d.jpg)

核心模块按键由BANK44控制。

## 9:LED

![](images/eebe4ed4e41fbfd8ec78a0ce8808036917f4e64fb13dc3112ad9c5958e4306f6.jpg)

核心模块具有 4个（可用）LED。

![](images/2d923448dfefcf1e8c349f3b8f7540754c42623eddb37e07dc4ad52e4b27df52.jpg)

AM13 LED2 R1611K LED3 RED H1

AN13 LED3 R1601K LED2 RED H1.

![](images/6ff28acdac0d5e5a6ca345b1913c97b3e240fdc2d0b483f9d9198c6f80900e28.jpg)  
核心模块 LED 由 BANK44 控制。

## 10:模式开关

![](images/9fc068bdc8f54a4e49c9febdff32fde48847a5f8d875a2dd2a4fd3b8d2b51eb4.jpg)

核心模块支持五种启动模式。可以通过模式开关来配置ZU 的启动模式，该模式开关位于核心板上。当 MDOE 为 0000 时，开发板支持 JTAG 调试模式。 当 MDOE 为 0101 时，开发板支持 SD1（EMMC） 启动模式。 当 MDOE 为 0011 时， 支持 SD0(SD 卡)启动模式。当 MDOE 为 0111，支持 USB3.0 启动模式。当 MDOE 为 0010，启动模式是 QSPI 模式。

![](images/1cb47684a3c7740231160a769c966126d3513826a0d3496c8f08a0530f52440a.jpg)

<table><tr><td rowspan=1 colspan=1>启动模式</td><td rowspan=1 colspan=1>开关状态</td></tr><tr><td rowspan=1 colspan=1>JTAG 调试模式</td><td rowspan=1 colspan=1>开关1-ON开关2-ON开关3-ON开关 4-ON</td></tr><tr><td rowspan=1 colspan=1>SD1 启动(EMMC)</td><td rowspan=1 colspan=1>开关1-ON 开关 2-OFF 开关 3-ON 开关 4-OFF</td></tr><tr><td rowspan=1 colspan=1>SD0 启动（SD卡）</td><td rowspan=1 colspan=1>开关 1-ON 开关 2-ON 开关 3-OFF 开关 4-OFF</td></tr><tr><td rowspan=1 colspan=1>USB3.0 启动</td><td rowspan=1 colspan=1>开关 1- ON 开关 2- OFF 开关 3- OFF 开关 4-OFF</td></tr><tr><td rowspan=1 colspan=1>QSPI FLASH 启动</td><td rowspan=1 colspan=1>开关1-ON开关2-ON开关 3-OFF 开关 4-ON</td></tr></table>

## 11:电源

核心模块为 12V 供电；核心模块由底板通过板级连接器供电核心板；

## 12:风扇及散热片

![](images/0bf9f24978cb9e6e4b5ed013ec26e52d2a73b95f14f17f5f3d0b1b88c15ffe95.jpg)

FPGA 正常工作时会产生大量的热量，开发板主芯片增加了一套散热风扇（散热片+风扇），防止芯片过热。风扇由底板电源供电。开发板出厂前，已安装风扇。

## 13:连接器定义

<table><tr><td colspan="2"></td><td colspan="2">FX10A-140P/14-SV</td><td colspan="2">A3</td></tr><tr><td>GTH_230_TXN3 GTH_230_TXP3</td><td>A7 A8</td><td></td><td>A1</td><td>A4</td><td>從 GTH_230_RXN3 GTH_230_RXP3</td></tr><tr><td>GTH_230_TXN2</td><td></td><td>A2</td><td></td><td></td><td></td></tr><tr><td></td><td>B5</td><td>A34</td><td>8 </td><td>B1</td><td>GTH_230_RXN2</td></tr><tr><td>GTH_230_TXP2</td><td>B6</td><td>A5</td><td>B5</td><td>B2</td><td>GTH_230_RXP2</td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td>A6</td><td>B6</td><td></td><td></td></tr><tr><td></td><td></td><td>A7</td><td></td><td></td><td></td></tr><tr><td>GTH 230 TXN1</td><td>D5</td><td>A8</td><td>B7</td><td>C3</td><td>GTH 230 RXN1</td></tr><tr><td>GTH_230_TXP1</td><td>D6</td><td>A9</td><td>B8</td><td>C4</td><td>答答答 GTH_230_RXP1</td></tr><tr><td>GTH_230_TXN0</td><td></td><td>A10</td><td>B9 B10</td><td></td><td></td></tr><tr><td>GTH_230_TXP0</td><td>E3 E4</td><td>A11</td><td>B11</td><td>D1</td><td>GTH_230_RXN0</td></tr><tr><td></td><td></td><td>A12</td><td>B12</td><td>D2</td><td>GTH_230_RXP0</td></tr><tr><td>GTH_229_TXN3 GTH_229_TXP3</td><td>F5</td><td>A13</td><td>B13</td><td></td><td></td></tr><tr><td></td><td>F6</td><td>A14</td><td>B14</td><td>F1 F2</td><td>GTH_229_RXN3</td></tr><tr><td></td><td></td><td>A15</td><td>B15</td><td></td><td>GTH_229_RXP3</td></tr><tr><td></td><td></td><td>A16</td><td>B16</td><td></td><td></td></tr><tr><td></td><td></td><td>A17</td><td>B17</td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>GTH_229_TXN2</td><td></td><td>A18</td><td>B18</td><td>H1</td><td></td></tr><tr><td>GTH_229_TXP2</td><td>G34</td><td>A19</td><td>B19</td><td>H2</td><td>GTH_229_RXN2 GTH_229_RXP2</td></tr><tr><td>GTH 229 TXN1</td><td></td><td>A20 A21</td><td>B20 B21</td><td></td><td></td></tr><tr><td>GTH_229_TXP1</td><td>H5</td><td>A22</td><td>B22</td><td>J3</td><td>GTH_229_RXN1</td></tr><tr><td>GTH_229_TXN0</td><td></td><td>A23</td><td>B23</td><td>J4</td><td>GTH_229_RXP1</td></tr><tr><td>GTH_229_TXP0</td><td>K5</td><td>A24</td><td>B24</td><td>K1</td><td>答答 GTH_229_RXN0</td></tr><tr><td></td><td></td><td>A25</td><td>B25</td><td>K2</td><td>GTH 229 RXP0</td></tr><tr><td></td><td></td><td>A26 A27</td><td>B26 B27</td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td>A28</td><td>B28</td><td></td><td></td></tr><tr><td>GTH_228_TXN3</td><td>M5</td><td>A29</td><td>B29</td><td>L3</td><td></td></tr><tr><td>GTH 228 TXP3</td><td>M6</td><td>A30</td><td>B30</td><td>L4</td><td>GTH_228_RXN3</td></tr><tr><td>GTH_228_TXN2</td><td></td><td>A31 A32</td><td>B31 B32</td><td></td><td>GTH_228_RXP3</td></tr><tr><td>GTH_228_TXP2</td><td>N4</td><td>A33</td><td>B33</td><td>M1 M2</td><td>GTH_228_RXN2</td></tr><tr><td>GTH_228_TXN1</td><td></td><td>A34</td><td>B34</td><td></td><td>GTH_228_RXP2</td></tr><tr><td>GTH_228_TXP1</td><td>P5</td><td>A35</td><td>B35</td><td>P1</td><td>GTH_228_RXN1</td></tr><tr><td></td><td>P6</td><td>A36</td><td>B36</td><td>P2</td><td>答答 GTH_228_RXP1</td></tr><tr><td></td><td></td><td>A37 A38</td><td>B37 B38</td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td>A39</td><td>B39</td><td></td><td></td></tr><tr><td>GTH_228_TXN0</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>GTH_228_TXP0</td><td>W R3 R4</td><td>A40 A41</td><td>B40 B41</td><td>T1</td><td>GTH_228_RXN0</td></tr><tr><td></td><td></td><td>A42</td><td>B42</td><td>T2</td><td>從 GTH_228_RXP0</td></tr><tr><td>BK67_L10N BK67_L10P</td><td></td><td>A43</td><td>B43</td><td></td><td></td></tr><tr><td>BK67_L23N</td><td>T6 w</td><td>A44</td><td>B44</td><td>K12</td><td></td></tr><tr><td>BK67_L23P</td><td>T7</td><td>A45</td><td>B45</td><td>L12</td><td>BK67_L18N BK67_L18P</td></tr><tr><td></td><td>K13 L13</td><td>A46</td><td>B46</td><td>L10</td><td>BK67_L15N</td></tr><tr><td></td><td></td><td>A47 A48</td><td>B47 B48</td><td>M10</td><td>BK67_L15P</td></tr><tr><td></td><td></td><td>A49</td><td>B49</td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td>A50</td><td>B50</td><td></td><td></td></tr><tr><td>BK67_L24N BK67_L24P</td><td>K15 L15</td><td></td><td>B51</td><td>N11</td><td>BK67_L13N</td></tr><tr><td>BK67_L22N</td><td>M13</td><td>A51 A52</td><td>B52</td><td>P11</td><td>MM BK67_L13P</td></tr><tr><td>BK67_L22P</td><td>W N13</td><td>A53</td><td>B53</td><td>R9 R10</td><td>BK67_L11N</td></tr><tr><td></td><td></td><td>A54</td><td>B54</td><td></td><td>BK67_L11P</td></tr><tr><td>BK67_L20N</td><td>W M14</td><td>A55</td><td>B55</td><td>L11</td><td></td></tr><tr><td>BK67_L20P BK67_L19N</td><td>M15</td><td>A56</td><td>B56 B57</td><td>M11</td><td>BK67_L17N BK67_L17P</td></tr><tr><td>BK67_L19P</td><td>K16</td><td>A57</td><td>B58</td><td>W11</td><td>BK67_L1N</td></tr><tr><td></td><td>L16</td><td>A58</td><td>B59</td><td>W12</td><td>M BK67_L1P</td></tr><tr><td></td><td></td><td>A59 A60</td><td>B60</td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td>A61</td><td>B61</td><td></td><td></td></tr><tr><td>BK67_L3N BK67_L3P BK67_L7N</td><td>T10 U10</td><td>A62 A63</td><td>B62 B63</td><td>N8 N9</td><td>從 BK67_L16N BK67_L16P</td></table>

<table><tr><td rowspan=1 colspan=4>502</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=6></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>50</td><td rowspan=89 colspan=2>2PS_MIO68PS_MIO65PS_MIO70PS MIO64PS_MIO67PS_MIO72PS MIO75PS_MIO63PS_MIO61PS_SRST_BPS_MIO35PS MIO29PS_MIO34PS_MIO27BK47_L11PBK47_L10NBK48_L10PBK48_L1NBK48_L1PBK50_L4PBK50_L3NBK50_L6PBK50_L2N</td></tr><tr><td rowspan=1 colspan=3>PS_MIO71</td><td rowspan=1 colspan=2>C27</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>AT</td><td></td><td></td><td></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>B26</td></tr><tr><td rowspan=2 colspan=1></td><td rowspan=2 colspan=4>PS_MIO69</td><td rowspan=1 colspan=6>B27</td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>D2</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2></td><td></td><td rowspan=1 colspan=3></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2></td></tr><tr><td rowspan=2 colspan=1></td><td rowspan=1 colspan=2>PS_MIO62</td><td rowspan=1 colspan=2>G24</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3>A4</td><td rowspan=1 colspan=3>B4</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>C26</td></tr><tr><td rowspan=1 colspan=2>PS MIO66</td><td rowspan=1 colspan=2>A27</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A5</td><td></td><td></td><td rowspan=1 colspan=2>B5</td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td rowspan=4 colspan=4></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A25</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>PS_MIO76</td><td rowspan=1 colspan=2>H25</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3>A7</td><td rowspan=1 colspan=3></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>B25</td><td rowspan=1 colspan=2>PS MIO67</td></tr><tr><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2>PS_MIO74</td><td rowspan=2 colspan=2>G25</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A8</td><td rowspan=1 colspan=3></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A23</td><td rowspan=2 colspan=2>PS_MIO57</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>A9</td><td rowspan=1 colspan=5></td><td></td><td></td><td></td></tr><tr><td rowspan=3 colspan=1></td><td rowspan=1 colspan=2>PS_MIO77</td><td rowspan=1 colspan=2>F25</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3>A10</td><td rowspan=1 colspan=3>B10</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>E25</td><td rowspan=1 colspan=2>PS MIOZ2</td></tr><tr><td rowspan=1 colspan=2>PS_MIO73</td><td rowspan=1 colspan=2>H24</td><td rowspan=1 colspan=1></td><td rowspan=2 colspan=4>A11</td><td rowspan=1 colspan=3>B11</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>D25</td><td rowspan=1 colspan=2>PS MIO75</td></tr><tr><td rowspan=1 colspan=2>PS_MIO55</td><td rowspan=1 colspan=2>B23</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A13</td><td rowspan=1 colspan=3>B12</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>D24</td><td rowspan=1 colspan=2>PS MIO63</td></tr><tr><td rowspan=3 colspan=1></td><td rowspan=3 colspan=2>PS_MIO53</td><td rowspan=3 colspan=2>E23</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A13</td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=2>B13</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>C24</td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=2 colspan=3>B14</td><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2></td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=1 colspan=2>PS_MIO61</td></tr><tr><td rowspan=3 colspan=1></td><td rowspan=1 colspan=2>PS_MIO54</td><td rowspan=1 colspan=2>F23</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=4>A14A15</td><td rowspan=1 colspan=2>B15</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>B24</td><td rowspan=3 colspan=2></td></tr><tr><td rowspan=2 colspan=2>PS_MIO52PS_MIO58</td><td rowspan=1 colspan=2>F22</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A15</td><td rowspan=2 colspan=5>A16  B16B17</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>E24</td></tr><tr><td rowspan=1 colspan=2>G23</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A19</td><td rowspan=1 colspan=1>_</td><td rowspan=1 colspan=2>C23</td></tr><tr><td rowspan=3 colspan=1></td><td rowspan=3 colspan=2>MR 501</td><td></td><td></td><td></td><td rowspan=1 colspan=3></td><td rowspan=1 colspan=4>B18</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>U23</td></tr><tr><td rowspan=2 colspan=2></td><td rowspan=2 colspan=1></td><td rowspan=2 colspan=4>A19</td><td rowspan=2 colspan=3>B19</td><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2></td></tr><tr><td rowspan=1 colspan=2>1PS_SRST_</td></tr><tr><td rowspan=3 colspan=1></td><td rowspan=1 colspan=2>PS_MIO26</td><td rowspan=1 colspan=2>P21</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3>A20</td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1>B20</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>P24</td><td rowspan=2 colspan=2>PS_MIO45</td></tr><tr><td rowspan=1 colspan=2>PS_MIO37</td><td rowspan=1 colspan=2>N22</td><td rowspan=1 colspan=1></td><td rowspan=2 colspan=6>A21   B21A22   B22</td><td rowspan=1 colspan=1>A20</td><td rowspan=1 colspan=1>D20</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3>N24</td></tr><tr><td rowspan=1 colspan=2>PS_MIO43</td><td rowspan=1 colspan=2>K24</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>P22</td><td rowspan=1 colspan=2>PSMIO35</td></tr><tr><td rowspan=5 colspan=1></td><td rowspan=5 colspan=2>PS MIO38</td><td></td><td></td><td></td><td></td><td></td><td rowspan=1 colspan=4>B23</td><td rowspan=1 colspan=1></td><td></td><td></td></tr><tr><td rowspan=4 colspan=2></td><td rowspan=4 colspan=1></td><td rowspan=4 colspan=2>A24</td><td rowspan=4 colspan=4>B24</td><td rowspan=4 colspan=1></td><td></td><td></td></tr><tr><td rowspan=3 colspan=2>H22</td></tr><tr><td rowspan=2 colspan=2></td></tr><tr><td rowspan=1 colspan=2>PS_MIO32</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>PS_MIO28</td><td rowspan=1 colspan=2>N21</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A25</td><td rowspan=1 colspan=4>B25</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>J22</td><td rowspan=1 colspan=2>PS MIO31</td></tr><tr><td rowspan=2 colspan=1></td><td rowspan=1 colspan=2>PS_MIO36</td><td rowspan=1 colspan=2>K23</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A26</td><td rowspan=2 colspan=4>B26B27</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>K22</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=2>PS_MIO33</td><td rowspan=1 colspan=2>H23</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A27</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>L22M21</td><td rowspan=1 colspan=2>PS MIO34</td></tr><tr><td rowspan=3 colspan=1></td><td rowspan=3 colspan=2>PS_MIO30</td><td rowspan=3 colspan=2>L21</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2>A29</td><td rowspan=2 colspan=4>B28</td><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2></td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>PS_MIO27</td></tr><tr><td rowspan=4 colspan=1></td><td rowspan=1 colspan=2>BK47_L4N</td><td rowspan=1 colspan=2>J20</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A30</td><td rowspan=1 colspan=4>B30</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A22</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>BK47 L11N</td></tr><tr><td rowspan=3 colspan=2>BK47_L4PBK47_L2N</td><td rowspan=1 colspan=2>J19</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A31</td><td rowspan=1 colspan=4>B31</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A21</td></tr><tr><td rowspan=2 colspan=2>K19</td><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2>A32</td><td rowspan=2 colspan=4>B32</td><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2>B21</td></tr><tr><td rowspan=1 colspan=2>BK47_L11F</td></tr><tr><td rowspan=3 colspan=1></td><td rowspan=3 colspan=2>BK47_L2P</td><td rowspan=3 colspan=2>L19</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2>A34</td><td rowspan=2 colspan=4>B33</td><td rowspan=2 colspan=1></td><td></td><td></td></tr><tr><td rowspan=1 colspan=2>C21</td><td rowspan=1 colspan=2>BK47_L10F</td></tr><tr><td rowspan=6 colspan=1></td><td rowspan=1 colspan=2>BK47_L3N</td><td rowspan=1 colspan=2>H21</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A35</td><td rowspan=1 colspan=4>B35</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A20</td><td rowspan=3 colspan=2>BK47 1212</td></tr><tr><td rowspan=2 colspan=2>BK47_L3PBK47_L6N</td><td rowspan=1 colspan=2>J21</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A36</td><td rowspan=1 colspan=4>B36</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>B20</td></tr><tr><td rowspan=1 colspan=2>F20</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A37</td><td rowspan=2 colspan=4>B37B38</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>C22</td></tr><tr><td rowspan=3 colspan=2>BK47 L6P</td><td rowspan=3 colspan=2>G20</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A38</td><td rowspan=1 colspan=1></td><td rowspan=3 colspan=2>D21</td></tr><tr><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2>A39</td><td rowspan=2 colspan=4>B39</td><td rowspan=2 colspan=1></td></tr><tr><td rowspan=1 colspan=2>BK47_L9P</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>BK47_L5N</td><td rowspan=1 colspan=2>F21</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A40</td><td rowspan=1 colspan=4>B40</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>D20</td><td rowspan=5 colspan=2></td></tr><tr><td rowspan=4 colspan=1></td><td rowspan=2 colspan=2>BK47_L5PBK47_L1N</td><td rowspan=1 colspan=2>G21</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A41</td><td rowspan=1 colspan=4>B41</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>E20</td></tr><tr><td rowspan=1 colspan=2>K20</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A42</td><td rowspan=1 colspan=4>B42</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>D22</td></tr><tr><td rowspan=2 colspan=2>BK47_L1P</td><td rowspan=2 colspan=2>L20</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A43</td><td rowspan=1 colspan=4>B43</td><td rowspan=1 colspan=1></td><td rowspan=2 colspan=2>E22</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A44</td><td rowspan=1 colspan=4>B44</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=6 colspan=1></td><td rowspan=1 colspan=2>BK48_L12N</td><td rowspan=1 colspan=2>A18</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A45</td><td rowspan=1 colspan=4>B45</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>D19</td><td rowspan=3 colspan=2>BK48 77</td></tr><tr><td rowspan=2 colspan=2>BK48_L12PBK48_L9N</td><td></td><td></td><td></td><td rowspan=1 colspan=2>A46</td><td rowspan=1 colspan=4>B46</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>E19</td></tr><tr><td rowspan=1 colspan=2>C17</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A47</td><td rowspan=2 colspan=4>B47B48</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>C19</td></tr><tr><td rowspan=3 colspan=2>BK48_L9P</td><td rowspan=3 colspan=2>D17</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A48</td><td rowspan=1 colspan=1></td><td rowspan=3 colspan=2>C18</td></tr><tr><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2>A48</td><td rowspan=2 colspan=4>B48</td><td rowspan=2 colspan=1></td></tr><tr><td rowspan=1 colspan=2>BK48_L11F</td></tr><tr><td rowspan=9 colspan=1></td><td rowspan=1 colspan=2>BK48_L8N</td><td rowspan=1 colspan=2>E18</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A49A50</td><td rowspan=1 colspan=4>B50</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>B19</td><td rowspan=1 colspan=2>BK48 L10N</td></tr><tr><td rowspan=1 colspan=2>BK48 L8P</td><td rowspan=1 colspan=2>E17</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A51</td><td rowspan=1 colspan=4>B51</td><td rowspan=1 colspan=1></td><td></td><td></td></tr><tr><td rowspan=3 colspan=2>BK48_L6N</td><td rowspan=3 colspan=2>F18</td><td rowspan=3 colspan=1></td><td rowspan=3 colspan=2>A52</td><td></td><td></td><td></td><td></td><td rowspan=3 colspan=1></td><td rowspan=3 colspan=2>G19</td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=2 colspan=2>BK48_L10F</td></tr><tr><td rowspan=2 colspan=4>B52B53</td></tr><tr><td rowspan=4 colspan=2>BK48 L6P</td><td rowspan=4 colspan=2>F17</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A53</td><td rowspan=1 colspan=1></td><td rowspan=4 colspan=2>G18</td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td rowspan=3 colspan=1></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td rowspan=2 colspan=2>BK48_L5P</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A54</td><td rowspan=1 colspan=4>B54</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=6 colspan=1></td><td rowspan=1 colspan=2>BK48_L2N</td><td rowspan=1 colspan=2>H17</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A55</td><td rowspan=1 colspan=4>B55</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>H19</td><td rowspan=1 colspan=2>BK48 L1N</td></tr><tr><td rowspan=1 colspan=2>BK48_L2P</td><td rowspan=1 colspan=2>J17</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A56</td><td rowspan=1 colspan=4>B56</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>H18</td><td rowspan=1 colspan=1>BK48L1P</td></tr><tr><td rowspan=1 colspan=2>BK48_L4N</td><td rowspan=1 colspan=2>K17</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A57</td><td rowspan=2 colspan=4>B57B58</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>K18</td><td rowspan=1 colspan=2>BK48 L3N</td></tr><tr><td rowspan=3 colspan=2>BK48_L4P</td><td rowspan=3 colspan=2>L17</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A58</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>L18</td></tr><tr><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2>A59</td><td rowspan=2 colspan=4>B59</td><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2></td></tr><tr><td rowspan=1 colspan=2>BK48_L3P</td></tr><tr><td rowspan=2 colspan=1></td><td rowspan=1 colspan=2>BK50_L11N</td><td rowspan=1 colspan=2>G16</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A59</td><td rowspan=2 colspan=4>B60</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>D10</td><td rowspan=1 colspan=2>BK50 L4N</td></tr><tr><td rowspan=1 colspan=2>BK50 L11P</td><td rowspan=1 colspan=2>H16</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A61</td><td rowspan=1 colspan=3>DGU</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>D11</td><td rowspan=1 colspan=2>BK50L4P</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>BK50_L9N</td><td rowspan=1 colspan=2>G14</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A62</td><td rowspan=2 colspan=4>B62B63</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3>E10</td></tr><tr><td rowspan=4 colspan=1></td><td rowspan=4 colspan=2>BK50_L9P</td><td rowspan=4 colspan=2>G15</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A63</td><td rowspan=1 colspan=1></td><td rowspan=4 colspan=2>F10</td></tr><tr><td></td><td rowspan=3 colspan=2></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td rowspan=2 colspan=2>BK50_L3P</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=4></td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=2 colspan=1></td><td rowspan=1 colspan=1>BK50_L10N</td><td></td><td rowspan=1 colspan=2>H14</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A64</td><td rowspan=1 colspan=4>B64B65</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>F11</td><td rowspan=1 colspan=2>BK50 L6N</td></tr><tr><td rowspan=1 colspan=1>BK50 L10P</td><td></td><td rowspan=1 colspan=2>J14</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A66</td><td></td><td rowspan=1 colspan=3>B05</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=2>BK50L6P</td></tr><tr><td rowspan=4 colspan=1></td><td rowspan=1 colspan=1>BK50_L8N</td><td></td><td rowspan=1 colspan=2>G13</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A00</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3>B67</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>G10</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>BK50L2N</td></tr><tr><td rowspan=3 colspan=1>BK50_L8P</td><td></td><td rowspan=3 colspan=2>H13</td><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2>A68</td><td></td><td rowspan=2 colspan=3>B68</td><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2>H10</td></tr><tr><td></td><td></td><td rowspan=2 colspan=2></td><td rowspan=2 colspan=2>BK50_L2P</td></tr><tr><td></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A69</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=2 colspan=1></td><td rowspan=1 colspan=2>BK50_L7N</td><td rowspan=1 colspan=2>H12</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A70</td><td></td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=2>B70</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2></td><td rowspan=6 colspan=2>BK50_L1NJ11          BK50_L1PG11          BK50_L5NH11          BK50_L5P</td></tr><tr><td rowspan=1 colspan=2>BK50 L7P</td><td rowspan=1 colspan=2>J12</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A71</td><td></td><td rowspan=1 colspan=3>B71</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2></td></tr><tr><td rowspan=4 colspan=1></td><td rowspan=2 colspan=1>BK50_L12N</td><td rowspan=2 colspan=3>J15</td><td rowspan=2 colspan=1></td><td rowspan=2 colspan=2>A72</td><td rowspan=2 colspan=1>72</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=3>B72</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>G11</td></tr><tr><td rowspan=2 colspan=2>BK50_L12P</td><td rowspan=2 colspan=2>J16</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2>A73</td><td></td><td rowspan=1 colspan=3>B73</td><td rowspan=1 colspan=1></td><td></td><td></td></tr><tr><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2></td><td></td><td rowspan=1 colspan=3>B74</td><td rowspan=1 colspan=1></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH</td><td rowspan=13 colspan=16>GTH_230_CLKN0                  A75                                 GTH_230_CLKNGTH_230_CLKP0C8A76B76GTH_230 CLKPGTH_229_CLKN1E7A77B77GTH_228_CLKP0GTH_229_CLKP1E8A78B78GTH_228_CLKNG8A79B79GTH_229_CLKP0GTH_228_CLKPG7J7GTH_229_CLKN0A81B81GTH_228_CLKNR24A82B82PS_JTAG_TMST25PS JTAG_TDOPS_JTAG_TDIU25A84B84PS_JTAG_TCKC2    C1FX10A-168P-SV</td></tr><tr><td></td><td rowspan=1 colspan=1>L.230.CLKP</td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>GTH</td><td rowspan=1 colspan=1></td></tr><tr><td></td><td rowspan=1 colspan=2>229 CLKN1</td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=4>A78</td><td rowspan=1 colspan=3>D76</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>GTH</td></tr><tr><td></td><td rowspan=1 colspan=2>_229_CLKP1</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3></td><td rowspan=1 colspan=1>GTH</td><td rowspan=1 colspan=3></td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1>CLK</td></tr><tr><td rowspan=1 colspan=1>GTH</td><td rowspan=1 colspan=2>229 CLKP0</td><td rowspan=1 colspan=2>G8</td><td rowspan=1 colspan=1></td><td rowspan=2 colspan=6>A80B80</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3>J8></td><td rowspan=1 colspan=1>GTH 228</td></tr><tr><td></td><td rowspan=2 colspan=2>229_CLKN0</td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1></td><td rowspan=2 colspan=2></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3></td></tr><tr><td></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=6></td><td rowspan=1 colspan=1></td><td rowspan=3 colspan=3></td></tr><tr><td></td><td rowspan=4 colspan=3></td></tr><tr><td></td><td rowspan=1 colspan=2></td></tr><tr><td></td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1></td><td rowspan=2 colspan=6>A83 B83</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td></tr><tr><td></td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1></td></tr><tr><td></td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=4></td><td rowspan=1 colspan=5></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3></td></tr><tr><td></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=6></td><td rowspan=1 colspan=2></td></tr></table>

## P29-41

<table><tr><td rowspan="2">AA22 PSBATT &lt;</td><td rowspan="2"></td><td rowspan="2">J3</td><td colspan="2">FX10A-140P/14-SV</td><td rowspan="2">R22 》 PS_MODE1</td></tr><tr><td>A1</td><td>B1</td></tr><tr><td>GTR_505_CLKP1</td><td>W27</td><td></td><td>A2</td><td>B2</td><td>AA27</td></tr><tr><td>GTR_505_CLKN1</td><td>W W28</td><td></td><td>B3 A3</td><td></td><td>M GTR_505_CLKP0 AA28</td></tr><tr><td></td><td></td><td>A4 A5</td><td>B4 B5</td><td></td><td>GTR_505_CLKN0</td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td>A6</td><td>B6</td><td></td><td></td></tr><tr><td></td><td></td><td>A7</td><td>B7</td><td></td><td></td></tr><tr><td>GTR_505_TXP0</td><td>AB29 AB30</td><td>A8</td><td>B8</td><td></td><td>AB33 GTR_505 RXP0</td></tr><tr><td>GTR 505_TXN0</td><td></td><td>A9</td><td>B9</td><td>AB34</td><td>從 GTR_505_RXN0</td></tr><tr><td>GTR_505_TXP1</td><td>Y29</td><td>A10</td><td>B10</td><td>AA31</td><td></td></tr><tr><td>GTR_505_TXN1</td><td>Y30</td><td>A11</td><td>B11</td><td>AA32</td><td>從 GTR_505_RXP1 GTR_505_RXN1</td></tr><tr><td>GTR 505 TXP2</td><td></td><td></td><td>B13 A12</td><td></td><td></td></tr><tr><td>GTR_505_TXN2</td><td>W31 W32</td><td></td><td>A13 A14 B14</td><td>Y33</td><td>M GTR_505_RXP2</td></tr><tr><td></td><td></td><td></td><td>A15 B15</td><td>Y34</td><td>GTR_505_RXN2</td></tr><tr><td></td><td></td><td>A16</td><td>B16</td><td></td><td></td></tr><tr><td></td><td></td><td>A17</td><td>B17</td><td></td><td></td></tr><tr><td>GTR 505 TXP3</td><td>V29</td><td>A18</td><td>B18</td><td>V33</td><td></td></tr><tr><td>GTR_505_TXN3</td><td>V30</td><td>A19</td><td>B19</td><td>V34</td><td>GTR_505_RXP3</td></tr><tr><td>GTR_505_CLKP3</td><td></td><td>A21</td><td>A20 B20</td><td></td><td>GTR_505_RXN3</td></tr><tr><td>GTR_505_CLKN3</td><td>U31 U32</td><td></td><td>B21 A22 B22</td><td>U27</td><td>GTR_505_CLKP2</td></tr><tr><td>GTH 128 TXP0</td><td></td><td></td><td>A23 B23</td><td>U28</td><td>從 GTR_505_CLKN2</td></tr><tr><td>GTH_128_TXN0</td><td>T29</td><td></td><td>A24 B24</td><td>T33</td><td></td></tr><tr><td></td><td>T30</td><td></td><td>A25 B25 A26 B26</td><td>T34</td><td>M GTH_128_RXP0 GTH_128_RXN0</td></tr><tr><td></td><td></td><td></td><td>A27 B27</td><td></td><td></td></tr><tr><td></td><td></td><td>A28</td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td>B28</td><td></td><td></td></tr><tr><td>GTH_128_TXP1</td><td>R31</td><td>A29 A30</td><td>B29</td><td>P33</td><td>GTH_128_RXP1</td></tr><tr><td>GTH_128_TXN1</td><td>R32</td><td>A31</td><td>B30 B31</td><td>P34</td><td>GTH_128_RXN1</td></tr><tr><td>GTH_128_TXP2</td><td>P29</td><td>A32</td><td>B32</td><td>N31</td><td></td></tr><tr><td>GTH_128_TXN2</td><td>P30</td><td>A34</td><td>A33 B33</td><td>N32</td><td>從 GTH_128_RXP2 GTH_128_RXN2</td></tr><tr><td>GTH_128_TXP3</td><td>M29</td><td></td><td>B34 A35 B35</td><td></td><td></td></tr><tr><td>W</td><td>M30</td><td></td><td>A36 B36</td><td>M33 M34</td><td>M GTH 128 RXP3</td></tr><tr><td>GTH_128_TXN3</td><td></td><td></td><td>A37 B37</td><td></td><td>GTH_128_RXN3</td></tr><tr><td></td><td></td><td></td><td>A38 B38</td><td></td><td></td></tr><tr><td></td><td></td><td></td><td>A39 B39</td><td></td><td></td></tr><tr><td>GTH_128_CLKP1</td><td>N27</td><td>A40</td><td>B40</td><td></td><td></td></tr><tr><td>GTH_128_CLKN1</td><td>N28</td><td>A41</td><td>B41</td><td>R27 R28</td><td>從 GTH_128_CLKP0 GTH_128_CLKN0</td></tr><tr><td>GTH 129 TXP0</td><td>K29</td><td>A42 A43</td><td>B42 B43</td><td>L31</td><td></td></tr><tr><td>W GTH_129_TXN0</td><td>K30</td><td>A44 A45</td><td>B44</td><td>L32</td><td>GTH_129_RXP0 GTH_129_RXN0</td></tr><tr><td>GTH_129_TXP1</td><td>J31</td><td></td><td>B45 A46 B46</td><td></td><td></td></tr><tr><td>GTH 129 TXN1</td><td>J32</td><td></td><td>A47 B47</td><td>K33 K34</td><td>從從 GTH_129_RXP1</td></tr><tr><td></td><td></td><td></td><td>A48 B48</td><td></td><td>GTH_129_RXN1</td></tr><tr><td></td><td></td><td>A49</td><td>B49</td><td></td><td></td></tr><tr><td></td><td></td><td>A50</td><td>B50</td><td></td><td></td></tr><tr><td>GTH_129_TXP2</td><td>H29</td><td>A51</td><td>B51</td><td>H33</td><td></td></tr><tr><td>GTH_129_TXN2</td><td>H30</td><td>A52 A53</td><td>B52 B53</td><td>H34</td><td>M GTH_129_RXP2 GTH_129_RXN2</td></tr><tr><td>GTH 129 TXP3</td><td>G31 W G32</td><td>A54 A55</td><td>B54 B55</td><td>F33</td><td>GTH_129_RXP3</td></tr><tr><td>GTH_129_TXN3</td><td></td><td>A56 A57</td><td>B56</td><td>F34</td><td>從 GTH_129_RXN3</td></tr><tr><td>GTH_129_CLKP1 GTH_129_CLKN1</td><td>J27 J28</td><td>A58</td><td>B57 B58</td><td>L27</td><td>M GTH_129_CLKP0</td></tr><tr><td>W</td><td></td><td>A59 A60</td><td>B59</td><td>L28</td><td>GTH_129 CLKN0</td></tr><tr><td></td><td></td><td></td><td>B60</td><td></td><td></td></tr><tr><td></td><td></td><td>A61</td><td>B61</td><td></td><td></td></tr><tr><td></td><td></td><td>A62</td><td>B62</td><td></td><td></td></tr><tr><td>GTH 130 TXP0 GTH_130_TXN0</td><td>F29 F30</td><td>A63</td><td>B63</td><td>E31 E32</td><td>GTH_130_RXP0 GTH_130_RXN0</td></tr><tr><td>GTH 130 TXP1</td><td>D29</td><td>A64 A65</td><td>B64 B65</td><td>D33</td><td></td></tr><tr><td>GTH_130_TXN1</td><td>D30</td><td>A66 A67</td><td>B66 B67</td><td>D34</td><td>從 GTH_130_RXP1 GTH_130_RXN1</td></tr><tr><td>GTH_130_TXP2</td><td>B29</td><td>A68</td><td>B68</td><td>C31</td><td>GTH_130_RXP2</td></tr><tr><td>GTH_130_TXN2</td><td>B30</td><td>A69</td><td>B69 B70</td><td>M C32</td><td>GTH_130_RXN2</td></tr><tr><td></td><td></td><td>A70 A71</td><td>B71</td><td></td><td></td></tr><tr><td></td><td></td><td>A72</td><td>B72</td><td>B33</td><td></td></tr><tr><td>GTH_130_TXP3 GTH_130_TXN3</td><td>A31 A32</td></table>

米联客 开发板 Zynq UltraScale+ MPSoC 系列

## 注：J4 连接器中的 BANK66 仅 IOMAX 版本有引出；

![](images/3b9580e9030c8dc851cdc57c67af99cebd0b449b58a91461b9236f7b07d3b631.jpg)

## 14:等长描述

## DDRMAX版本

## PL 部分

BK47 HD 差分对形式扇出；共 24GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1383mil

BK48 HD 差分对形式扇出；共 24GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1796mil

BK50 HD 差分对形式扇出；共 24GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1796mil

BK67 HP 差分对形式扇出；共 48GPIO 做 pin pair 全部等长；误差正负 5mil；Len=2632mil

## GTH部分

GTH128\_RX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=955mil

GTH128\_RX1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=964mil

GTH128\_RX2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1011mil

GTH128\_RX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=923mil

GTH128\_TX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=911mil

GTH128\_TX1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=796mil

GTH128\_TX2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=862mil

GTH128\_TX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=872mil

GTH128\_CLK0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1145mil

GTH128\_CLK1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=894mil

GTH129\_RX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=953mil

GTH129\_RX1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=864mil

GTH129\_RX2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=879mil

GTH129\_RX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1159mil

GTH129\_TX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=825mil

GTH129\_TX1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=748mil

GTH129\_TX2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=805mil

GTH129\_TX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=715mil

GTH129\_CLK0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1331mil

GTH129\_CLK1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1670mil

GTH130\_RX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=954mil

GTH130\_RX1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=879mil

GTH130\_RX2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=964mil

GTH130\_RX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=982mil

GTH130\_TX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=844mil

<table><tr><td rowspan=1 colspan=11>常州一二三/常州米联客电子科技有限公司米联客（MILIANKE） www.uisrc.com www.milianke.comMLK-CM04/05系</td></tr><tr><td rowspan=1 colspan=2>GTH130 TX2</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=2 colspan=1>GTH130_TX3GTH130 CLK0</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>差分对形式扇出；</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH130 CLK1</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=2>GTH228_RX0</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=2>GTH228 RX1     差分对形式扇出；共</td><td rowspan=1 colspan=2>2GPIO做pin pair全部等长；误差正负 5mil；Len=1637mil</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH228 RX2</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH228 RX3</td><td rowspan=1 colspan=1>差分对形式扇出；共</td><td rowspan=1 colspan=3>2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1640mil</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH228_TX0</td><td rowspan=1 colspan=1>差分对形式扇出；共</td><td rowspan=1 colspan=2>2GPIO做 pin pair全部等长；误差正负 5mil；Len=1446mil</td><td rowspan=1 colspan=1>做</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH228_TX1</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共 2GPIO</td><td rowspan=1 colspan=1>做</td><td rowspan=1 colspan=1>pin</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH228 TX2</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共2GPIO</td><td rowspan=1 colspan=1>做</td><td rowspan=1 colspan=1>pin</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH228_TX3</td><td rowspan=1 colspan=1>差分对形式扇出；共</td><td rowspan=1 colspan=2>2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1503mil</td><td rowspan=1 colspan=1>做</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH228_CLK0</td><td rowspan=1 colspan=1>差分对形式扇出；共</td><td rowspan=1 colspan=2>2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1550mil</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH228 CLK1</td><td rowspan=1 colspan=1>差分对形式扇出；共</td><td rowspan=1 colspan=2>2GPIO做 pin pair全部等长；误差正负 5mil；Len=1590mil</td><td rowspan=1 colspan=1>做</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH229 RX0</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共2GPIO</td><td rowspan=1 colspan=1>做</td><td rowspan=1 colspan=1>pin</td><td rowspan=1 colspan=1>pair</td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH229_RX1</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共2GPIO</td><td rowspan=1 colspan=1>做</td><td rowspan=1 colspan=1>pin</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH229 RX2</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共2GPIO</td><td rowspan=1 colspan=1>做</td><td rowspan=1 colspan=1>pin</td><td rowspan=1 colspan=1>pai</td><td rowspan=1 colspan=2>全部等长；</td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH229_RX3</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共 2GPIO</td><td rowspan=1 colspan=1>做</td><td rowspan=1 colspan=1>pin</td><td rowspan=1 colspan=1>pai</td><td rowspan=1 colspan=2>全部等长；</td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>GTH229 TX0</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共 2GPIO</td><td rowspan=18 colspan=7>差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1518mil差分对形式扇出；共 2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1510mil差分对形式扇出；共2GPIO做 pin pair 全部等长；误差正负5mil；Len=1442mil差分对形式扇出；共 2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1543mil差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1402mil差分对形式扇出；共 2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1138mil差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1589mil差分对形式扇出；共2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1690mil差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1619mil差分对形式扇出；共2GPIO做pin pair全部等长；误差正负 5mil；Len=1746mil差分对形式扇出；共2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1476mil差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1559mil差分对形式扇出；共2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1597mil差分对形式扇出；共2GPIO做pinpair全部等长；误差正负 5mil；Len=1646mil差分对形式扇出；共 2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1188mil2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1492mil</td></tr><tr><td rowspan=1 colspan=1>GTH229_TX1</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共 2GPIO</td><td rowspan=1 colspan=1>做</td><td rowspan=1 colspan=1>pin</td><td rowspan=1 colspan=1>pair</td><td rowspan=1 colspan=2>全部等长；</td></tr><tr><td rowspan=1 colspan=1>GTH229_TX2</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共 2GPIO</td><td rowspan=1 colspan=1>做</td><td rowspan=5 colspan=4></td><td rowspan=1 colspan=1>pin</td><td rowspan=1 colspan=1>pair</td></tr><tr><td rowspan=1 colspan=1>GTH229 TX3</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共 2GPIO</td><td rowspan=1 colspan=1>做</td><td rowspan=1 colspan=1>pin</td></tr><tr><td rowspan=1 colspan=1>GTH229 CLK0</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共 2GPIO</td><td rowspan=1 colspan=1>做</td></tr><tr><td rowspan=2 colspan=1>GTH229_CLK1</td><td rowspan=2 colspan=1>差分对形式扇出；</td><td rowspan=2 colspan=2>共 2GPIO</td><td rowspan=2 colspan=1>做</td><td rowspan=2 colspan=2>oin pair</td></tr><tr><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>GTH230 RX0</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共2GPIO</td><td rowspan=1 colspan=1>做</td><td rowspan=1 colspan=1>pin</td></tr><tr><td rowspan=1 colspan=1>GTH230 RX1</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共2GPIO</td><td rowspan=1 colspan=1>做</td><td rowspan=1 colspan=1>pin</td></tr><tr><td rowspan=1 colspan=1>GTH230_RX2</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共 2GPIO</td><td rowspan=1 colspan=1>做</td></tr><tr><td rowspan=1 colspan=1>GTH230_RX3</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=3>共 2GPIO 做</td></tr><tr><td rowspan=1 colspan=1>GTH230_TX0</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=3>共2GPIO 做</td></tr><tr><td rowspan=1 colspan=1>GTH230 TX1</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共2GPIO</td><td rowspan=1 colspan=1>做</td><td rowspan=1 colspan=1>pin</td></tr><tr><td rowspan=1 colspan=1>GTH230_TX2</td><td rowspan=1 colspan=1>差分对形式扇出；</td><td rowspan=1 colspan=2>共 2GPIO</td><td rowspan=1 colspan=1>做</td></tr><tr><td rowspan=1 colspan=2>GTH230_TX3</td><td rowspan=1 colspan=2>共2GPIO</td><td rowspan=1 colspan=1>做</td></tr><tr><td rowspan=1 colspan=2>GTH230 CLK0</td><td rowspan=1 colspan=2>共 2GPIO</td></tr><tr><td rowspan=1 colspan=2>GTH230_CLK1 差分对形式扇出；共</td><td></td><td></td></tr></table>

## PS 部分

MIO500 1V8 单端形式扇出；共 19GPIO 做 pin pair 全部等长；误差正负 5mil；Len=2849mil

MIO501 1V8 单端形式扇出；共 16GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1428mil

MIO502 1V8 单端形式扇出；共 26GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1017mil

## GTR 部分

GTR505\_RX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1551mil

GTR505\_RX1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1106mil

GTR505\_RX2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1000mil

GTR505\_RX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1023mil

GTR505\_TX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1102mil

GTR505\_TX1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1099mil

GTR505\_TX2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=941mil

GTR505\_TX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=957mil

GTR505\_CLK0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1521mil

GTR505\_CLK1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1312mil

GTR505\_CLK2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1311mil

GTR505\_CLK3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1058mil

## IOMAX版本

## PL 部分

BK47 HD 差分对形式扇出；共 24GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1380.6mil

BK48 HD 差分对形式扇出；共 24GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1808.1mil

BK50 HD 差分对形式扇出；共 24GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1808.1mil

BK66 HP 差分对形式扇出；共 48GPIO 做 pin pair 全部等长；误差正负 5mil；Len=4032.3mil

BK67 HP 差分对形式扇出；共 48GPIO 做 pin pair 全部等长；误差正负 5mil；Len=2634.7mil

## GTH部分

GTH128\_RX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=952mil

GTH128\_RX1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=961mil

GTH128\_RX2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1008.3mil

GTH128\_RX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=921.3mil

GTH128\_TX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=909mil

GTH128\_TX1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=791mil

GTH128\_TX2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=859.6mil

GTH128\_TX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=873.8mil

<table><tr><td></td><td></td><td>常州一二三/常州米联客电子科技有限公司米联客（MILIANKE） www.uisrc.com www.milianke.comMLK-CM04/05系列开</td><td></td></tr><tr><td></td><td></td><td>GTH128_CLK0 差分对形式扇出；共2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1226mil</td><td></td></tr><tr><td>GTH128 CLK1</td><td></td><td>差分对形式扇出；共2GPIO做 pin pair全部等长；误差正负 5mil；Len=898.4mil</td><td></td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>GTH129_RX0</td><td></td><td>差分对形式扇出；共2GPIO做 pin pair 全部等长；误差正负 5mil；Len=945.2mil</td><td></td></tr><tr><td>GTH129_RX1</td><td></td><td>差分对形式扇出；共2GPIO做 pin pair 全部等长；误差正负 5mil；Len=862.5mil</td><td></td></tr><tr><td>GTH129_RX2</td><td></td><td>差分对形式扇出；共2GPIO做 pin pair 全部等长；误差正负 5mil；Len=879.5mil</td><td></td></tr><tr><td>GTH129_RX3</td><td></td><td>差分对形式扇出；共2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1152.9mil</td><td></td></tr><tr><td>GTH129_TX0</td><td></td><td>差分对形式扇出；共2GPIO做 pin pair 全部等长；误差正负 5mil；Len=822.5mil 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=745.7mil</td><td></td></tr><tr><td>GTH129_TX1 GTH129_TX2</td><td></td><td>差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=802.5mil</td><td></td></tr><tr><td></td><td></td><td>差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=709.2mil</td><td></td></tr><tr><td>GTH129_TX3</td><td></td><td></td><td></td></tr><tr><td>GTH129_CLK0</td><td></td><td>差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1300.4mil</td><td></td></tr><tr><td>GTH129_CLK1</td><td></td><td>差分对形式扇出；共 2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1255.9mil</td><td></td></tr><tr><td>GTH130_RX0</td><td></td><td>差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=951.8mil</td><td></td></tr><tr><td>GTH130_RX1</td><td></td><td>差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=876.7mil</td><td></td></tr><tr><td>GTH130_RX2</td><td></td><td>差分对形式扇出；共 2GPIO做 pin pair 全部等长；误差正负 5mil；Len=964mil</td><td></td></tr><tr><td>GTH130_RX3</td><td></td><td>差分对形式扇出；共 2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1003.9mil</td><td></td></tr><tr><td>GTH130_TX0</td><td></td><td>差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=841.1mil</td><td></td></tr><tr><td>GTH130_TX1</td><td></td><td>差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=830.3mil</td><td></td></tr><tr><td>GTH130_TX2</td><td></td><td>差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=817.5mil</td><td></td></tr><tr><td>GTH130_TX3</td><td></td><td>差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=805.9mil</td><td></td></tr><tr><td>GTH130 CLK0</td><td></td><td>差分对形式扇出；共2GPIO 做 pin pair全部等长；误差正负 5mil；Len=1499.5mil</td><td></td></tr><tr><td>GTH130_CLK1</td><td></td><td>差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1273.2mil</td><td></td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>GTH228_RX0</td><td></td><td>差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1625.9mil</td><td></td></tr><tr><td>GTH228 RX1</td><td></td><td>差分对形式扇出；共 2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1655.2mil</td><td></td></tr><tr><td>GTH228 RX2</td><td></td><td>差分对形式扇出；共 2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1608.4mil</td><td></td></tr><tr><td>GTH228 RX3</td><td></td><td>差分对形式扇出；共2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1670.9mil</td><td></td></tr><tr><td>GTH228 TX0</td><td></td><td>差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1452.7mil</td><td></td></tr><tr><td>GTH228 TX1</td><td></td><td>差分对形式扇出；共 2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1531.7mil</td><td></td></tr><tr><td>GTH228 TX2</td><td></td><td>差分对形式扇出；共 2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1446.7mil</td><td></td></tr><tr><td>GTH228 TX3</td><td></td><td>差分对形式扇出；共2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1542.2mil</td><td></td></tr><tr><td>GTH228 CLK0</td><td></td><td>差分对形式扇出；共2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1541mil</td><td></td></tr><tr><td>GTH228 CLK1</td><td></td><td>差分对形式扇出；共 2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1579.3mil</td><td></td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>GTH229 RX0</td><td></td><td>差分对形式扇出；共2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1572.7mil</td><td></td></tr><tr><td>GTH229_RX1</td><td></td><td>差分对形式扇出；共2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1659mil</td><td></td></tr><tr><td>GTH229_RX2</td><td></td><td>差分对形式扇出；共2GPIO做 pin pair 全部等长；误差正负 5mil；Len=1580.7mil</td><td></td></tr></table>

常州一二三/常州米联客电子科技有限公司 米联客（MILIANKE）www.uisrc.com www.milianke.com MLK-CM04/05系列开发平台硬件手册

GTH229\_RX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1601.5mil

GTH229\_TX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1518.7mil

GTH229\_TX1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1512.3mil

GTH229\_TX2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1440.7mil

GTH229\_TX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1547.2mil

GTH229\_CLK0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1253.8mil

GTH229\_CLK1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1135.4mil

GTH230\_RX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1592.5mil

GTH230\_RX1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1677mil

GTH230\_RX2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1625.9mil

GTH230\_RX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1715mil

GTH230\_TX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1475.3mil

GTH230\_TX1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1562.9mil

GTH230\_TX2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1602mil

GTH230\_TX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1652mil

GTH230\_CLK0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1185.6mil

GTH230\_CLK1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1490mil

## PS 部分

MIO500 1V8 单端形式扇出；共 19GPIO 做 pin pair 全部等长；误差正负 5mil；Len=2846.7mil

MIO501 1V8 单端形式扇出；共 16GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1425.6mil

MIO502 1V8 单端形式扇出；共 26GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1014.8mil

## GTR 部分

GTR505\_RX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1544.3mil

GTR505\_RX1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1094.6mil

GTR505\_RX2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1002.4mil

GTR505\_RX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1024.3mil

GTR505\_TX0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1097mil

GTR505\_TX1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1101.4mil

GTR505\_TX2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=940mil

GTR505\_TX3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=957.2mil

GTR505\_CLK0 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1525.2mil

GTR505\_CLK1 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1319.1mil

GTR505\_CLK2 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=1259mil

GTR505\_CLK3 差分对形式扇出；共 2GPIO 做 pin pair 全部等长；误差正负 5mil；Len=957.7mil

## 5 核心模块 FPGA BANK 分布

XCZU9EG/15EG-1/2FFVB1156I BANK 分布。
<table><tr><td rowspan=1 colspan=1>GTH Quad 130X0Y12-X0Y15F[L]</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>HD l/O Bank 50Q</td><td rowspan=1 colspan=1>GTH Quad 230X1Y12-X1Y15C [R]</td></tr><tr><td rowspan=1 colspan=1>GTH Quad 129X0Y8-X0Y11E[L]</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>HD l/O Bank 49P</td><td rowspan=1 colspan=1>GTH Quad 229X1Y8-X1Y11B[R]</td></tr><tr><td rowspan=1 colspan=1>GTH Quad 128X0Y4-X0Y7D [L](RCAL)</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>HD I/O Bank 48o</td><td rowspan=1 colspan=1>GTH Quad 228X1Y4-X1Y7A [R] (RCAL)</td></tr><tr><td rowspan=1 colspan=1>GTH Quad 127X0Y0-X0Y3</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>HD l/O Bank 47N</td><td rowspan=1 colspan=1>HP l/O Bank 67E</td></tr><tr><td rowspan=1 colspan=1>PS GTR 505</td><td rowspan=1 colspan=1>PS MIO 502</td><td rowspan=1 colspan=1>SYSMONConfiguration</td><td rowspan=1 colspan=1>HP I/O Bank 66D</td></tr><tr><td rowspan=1 colspan=1>PS DDR 504</td><td rowspan=1 colspan=1>PS MIO 501</td><td rowspan=1 colspan=1>Configuration</td><td rowspan=1 colspan=1>HP l/O Bank 65C</td></tr><tr><td rowspan=1 colspan=1>PS CONFIG 503</td><td rowspan=1 colspan=1>PS MIO 500</td><td rowspan=1 colspan=1>HD l/O Bank 44A</td><td rowspan=1 colspan=1>HP I/O Bank 64B</td></tr></table>

1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34

![](images/db3a6d16e7c61b2f6b361b7fb6d68b26c9a74bcede8e5a3dfeb956fad7338d38.jpg)  
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34

## 6 尺寸图

DDRMAX版本  
![](images/415f31b722a44f95e67e31a275828c88b0121b3cc46c89a2416c4a1f5581350a.jpg)

IOMAX版本  
![](images/a95c5d8be9c6da801c79cc2c59863ec8fbb09a0718ac44595c7128092221b5ca.jpg)

## 7 命名规则

米联客硬件全新启用新的命名规则，对于老的型号，两个名字会同时使用

## 1：核心模块命名规则

![](images/b6e0ffc2e4a4f2b029bfa98f5cd8fa8a220f35936e8015a74cf6334f12e42c20.jpg)

## 2：开发平台命名规则

S-代表单板

F-代表核心板+底板方式的 FEP 扩展接口的开发平台

H-代表核心板+底板方式的 FMC-HPC 扩展接口的开发平台

L-代表核心板+底板方式的 FMC-LPC 扩展接口的开发平台

![](images/e6a97acaa7c622a1e03d2acbe6d3f835fbb514de29ba02a6493a045bbfd1f641.jpg)

## 附录 1:常见问题

## 1联系方式

技术交流群网址： https://www.uisrc.com/f-380.html 查看最新可以加入的 QQ 群

技术微信：18951232035

技术电话：18951232035

官方微信公众号（新微信公众号）：

![](images/66262210a4c51285cee9ee84692a5a1ba263c896fd6cb44115b75fa0f2729e4a.jpg)

## 2售后服务

1、7 天无理由退货(人为原因除外)

2、质保期限：本司产品自快递签收之日起，提供一年质保服务(主芯片，比如 FPGA 或者 CPU 等除外)。

3、维修换货，需提供淘宝订单编号或合同编号，联系销售/技术支持安排退回事宜。

售后维修请登录工单系统：https://www.uisrc.com/plugin.php?id=x7ree\_service

4、以下情形不属于质保范畴。

A:由于用户使用不当造成板子的损坏：比如电压过高造成的开发板短路，自行焊接造成的焊盘脱落、铜线起皮 等B:用户日常维护不当造成板子的损坏：比如放置不当导致线路板腐蚀、基板出现裂纹等

5、质保范畴外（上方第 4 条）及质保期限以外的产品，本司提供有偿维修服务。维修仅收取器件材料成本，往返运 费全部由客户承担。

6、寄回地址，登录网页获取最新的售后地址：https://www.uisrc.com/t-1982.html

## 3采购链接

天猫米联客旗舰店：https://milianke.tmall.com

京东米联客旗舰店：https://milianke.jd.com/

FPGA|SOC 生态店：https://milianke.taobao.com

销售电话：18921033576

常州溧阳总部：常州溧阳市中关村吴潭渡路雅创高科制造谷 10-1 幢楼

## 4在线视频

https://www.uisrc.com/video.html

## 5软件下载

https://www.uisrc.com/f-download.html

## 6安路开发板资料下载链接

https://www.uisrc.com/t-3555.html
