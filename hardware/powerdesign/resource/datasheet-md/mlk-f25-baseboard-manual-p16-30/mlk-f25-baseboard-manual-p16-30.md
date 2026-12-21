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