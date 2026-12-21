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