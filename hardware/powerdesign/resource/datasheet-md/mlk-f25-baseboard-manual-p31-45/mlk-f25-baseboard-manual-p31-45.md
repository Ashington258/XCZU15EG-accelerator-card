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