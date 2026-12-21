# PCB Guidelines for the PS Interface in the Zynq UltraScale+ MPSoC

This chapter lists layout guidelines specific to the PS MIO and PS-GTR interfaces in the Zynq UltraScale+ MPSoC.

## Boot Mode

• Connect the boot mode pins to a 4.7 kΩ or lower pull-up resister to VCCO\_PSIO[3] or pull-down to ground depending on the desired setting.

• If multiple switchable boot modes are desired, connect one pull-up/down resistor to the mode pin and place a jumper on the other side of the resistor to select between pull-up or pull-down.

• An easily switchable boot mode configuration is recommended for debug ease-of-use.

## CAN

• PCB and package skew between the TX/RX and clock should be within ±100 ps.

• A level shifter must be implemented if using a CAN PHY that operates at a voltage higher than V<sub>CCO\_PSIO</sub>, e.g., 5.0V.

## DisplayPort

DisplayPort is a PS-GTR transceiver interface, and rules for PS-GTR transceiver connections can be found in PS-GTR Transceiver Interfaces, page 182. In addition, the DP\_OE, DP\_AUX\_IN, and DP\_AUX\_OUT signals need to be connected to a bidirectional LVDS buffer like the Fairchild FIN1019MTC. For additional details on connectivity, refer to the VESA DisplayPort Standard Version 1, Section 3.4, AUX Channel [Ref 20].

## eMMC

Pull-up resistors are required on data[0-7] per JEDEC specification JESD84-B451 [Ref 21].

• A 30Ω series resistor should be placed on the CLK, CMD, and DATA lines, as close to the MIO pins as possible.

## Standard and High-Speed SDR Interfaces

PCB and package skew between data/cmd and clock should be within ±100 ps.

## HS200 (200 MHz) and High-Speed DDR Interfaces

PCB and package skew between data/cmd and clock should be within ±50 ps.

## Ethernet MAC RGMII

Delay skew for TXD/RXD[3:0] and CTL to clock delay should be within ±50 ps including package time.

## Ethernet MAC SGMII

Ethernet SGMII is a PS-GTR transceiver interface, and rules for PS-GTR transceiver connections can be found in PS-GTR Transceiver Interfaces, page 182.

## I2C

• Place 4.7 kΩ pull-up resistors at the far end of the SCL and SDA lines, furthest from the Zynq UltraScale+ MPSoC.

• A level-shifter/repeater might be required depending on the particular multiplexers used.

## JTAG

Place 4.7 kΩ pull-up resistors on the TMS, TCK, and TDI lines.

## NAND Memory Controller

## SDR Mode

• PCB and package skew between ALE/CE/CLE/IO[7:0] and WE/RE should be within ±100 ps.

• Place 4.7 kΩ pull-up resistors on CE and RB near the NAND device.

## DDR Mode (100 MHz)

• PCB and package skew between ALE/CE/CLE and CLK should be within ±50 ps.

• To operate in mode 0 to mode 4, PCB and package skew between CLK and DQS should be within ±50 ps.

## &XILINX

• To operate in mode 5 at 100 MHz, PCB and package skew between CLK and DQS should be a minimum of 400 ps + 50 ps. CLK should be skewed with respect to DQS by 400 ps.

• PCB and package skew between DQ and DQS should be within ±25 ps.

• Place 4.7 kΩ pull-up resistors on CE and RB near the NAND device.

## PCIe

PCIe is a PS-GTR transceiver interface, and rules for PS-GTR transceiver connections can be found in PS-GTR Transceiver Interfaces, page 182.

## PS\_INIT\_B, PS\_PROG\_B, and PS\_DONE

• Connect PS\_INIT\_B to a 4.7 kΩ pull-up resistor to VCCO\_PSIO[3].

PS\_INIT\_B is open drain and should not be driven during logic built-in self test (LBIST).

• Connect PS\_PROG\_B to a 4.7 kΩ pull-up resistor to VCCO\_PSIO[3].

<sub>°</sub> PS\_PROG\_B is open drain and should not be driven during LBIST.

• Connect PS\_DONE to a 4.7 kΩ pull-up resistor to VCCO\_PSIO[3].

![](images/6d4361d7339a300b7fe62f3e73a7c385c4af4cc760ce94893f37e374c91125bd.jpg)

IMPORTANT: PS\_PROG\_B is recommended to be independent of PS\_POR\_B. See Zynq UltraScale+ MPSoC Technical Reference Manual (UG1085) [Ref 23] for details regarding PS\_PROG\_B and PS\_POR\_B.

## PS Reference Clock

PS\_REF\_CLK is a single-ended LVCMOS signal.

## PS Reset (External System Reset and POR Reset)

Connect PS\_SRST\_B to a 4.7 kΩ pull-up resistor to VCCO\_PSIO[0] near the Zynq UltraScale+ MPSoC.

Connect PS\_POR\_B to a 4.7 kΩ pull-up resistor to VCCO\_PSIO[0] near the Zynq UltraScale+ MPSoC.

Refer to the “Power Supply Sequencing” section in Zynq UltraScale+ MPSoC Data Sheet: DC and AC Switching Characteristics (DS925) [Ref 22] for rules regarding PS\_POR\_B during the power-on sequence.

## QSPI

• The clock, data, and SS lines are recommended to have matched lengths to facilitate meeting setup and hold times.

• PCB and package delay skew for I/O[3:0] and SS lines relative to CLK should be within ±50 ps.

• Keeping the clock and data lines equal provides greater immunity to undesirable setup and hold time effects.

• It is highly recommended to perform a signal integrity analysis on the clock line at the near (close to the Zynq UltraScale+ MPSoC) and far ends.

• For optimum performance, limit trace delays to less than 175 ps.

• Place 4.7 kΩ pull-up resistors on the HOLD, WP, and CS lines.

• Keep MIO[6] unconnected for higher FQSPICLK1 or FQSPICLK2 operating frequencies (>40 MHz). This allows the loopback feature to work properly.

## Real-Time Clock

• See the PS RTC Crystal Requirements table in Zynq UltraScale+ MPSoC Data Sheet: DC and AC Switching Characteristics (DS925) for full specifications.

• If the real-time clock is not being used, connect PADI to ground and leave PADO floating.

## SATA

SATA is a PS-GTR transceiver interface, and rules for PS-GTR transceiver connections can be found in PS-GTR Transceiver Interfaces, page 182.

## SD/SDIO

• A 30Ω series resistor should be placed on the CLK, CMD, and DATA lines, as close to the MIO pins as possible.

• A level shifter might be required depending on the particular voltages used on the Zynq UltraScale+ MPSoC and SD chip.

• Asynchronous signals CDn and WPn have no timing relationship to CLK.

• The CDn and WPn lines should both be pulled up with their own 4.7 kΩ resistors to the MIO I/O voltage. When using Micro-SD, WPn and CDn can be no connects.

• A 10 kΩ pull-up resistor should be added to DAT3 on the SD card side of the level shifter.

## SPI

• PCB and package skew between the master-output, slave-input (MOSI)/master-input, slave-output (MISO) and clock should be within ±100 ps.

• Place a 4.7 kΩ pull-up resistor on the SS pin near the serial peripheral interface (SPI) device.

## Trace Port Interface Unit

When operating the trace port interface unit (TPIU) in MIO mode, the trace clock output should be delayed by approximately one half clock period. This can be done on the PCB, or by the debugging device (ARM\_DSTREAM, Lauterbach, or Agilent).

## Triple Time Counter

• PCB and package skews between WAVE\_OUT and CLK should be within ±100 ps.

## UART

• Keep MIO trace delays below 1.30 ns.

## USB 2.0

## ULPI Interface (60 MHz)

• PCB and package delays should be kept to 1.30 ns or below.

• PCB and package delay skews for DATA[7:0]/DIR/NXT/STP and CLK should be within ±100 ps.

• For optimum signal integrity, add a 30Ω series resistor to the DATA and STP lines near the Zynq UltraScale+ MPSoC.

## USB 3.0

USB 3.0 is a PS-GTR transceiver interface, and rules for PS-GTR transceiver connections can be found in PS-GTR Transceiver Interfaces, page 182.

## Watchdog Timer

PCB and package skews between WAVE\_OUT and CLK should be within ±100 ps.

## PS-GTR Transceiver Interfaces

PS-GTR transceivers are analog circuits that require special attention when being designed for and implemented on a printed circuit board. Besides an understanding of the functionality of the device pins, a design that performs optimally requires attention to issues such as device interfacing, transmission line impedance and routing, power supply design filtering and distribution, component select, and PCB layout and stackup design.

## &XILINX

These PS interfaces utilize PS-GTR transceivers:

• DisplayPort

• Ethernet SGMII

• PCIe

SATA

• USB3.0

## Pin Description and Design Guidelines

Table 4-1 and Figure 4-1 detail the PCB guidelines for PS-GTR transceiver interfaces.

Table 4-1: PS-GTR Transceiver Quad Pin Descriptions
<table><tr><td rowspan=1 colspan=1>Pins</td><td rowspan=1 colspan=1>Direction</td><td rowspan=1 colspan=1>Descriptions</td></tr><tr><td rowspan=1 colspan=1>PS_MGTREFCLK[3:0]PPS_MGTREFCLK[3:0]N</td><td rowspan=1 colspan=1>In (Pad)</td><td rowspan=1 colspan=1>Differential clock input pin pair for the reference clock of thePS-GTR transceiver.</td></tr><tr><td rowspan=1 colspan=1>PS_MGTRRXP[3:0]PS_MGTRRXN[3:0]</td><td rowspan=1 colspan=1>In (Pad)</td><td rowspan=1 colspan=1>RXP and RXN are the differential input pairs for each of thePS-GTR receivers.</td></tr><tr><td rowspan=1 colspan=1>PS_MGTRTXP[3:0]PS_MGTRTXN[3:0]</td><td rowspan=1 colspan=1>Out (Pad)</td><td rowspan=1 colspan=1>TXP and TXN are the differential output pairs for each of thePS-GTR transmitters.</td></tr><tr><td rowspan=1 colspan=1>PS_MGTRREF</td><td rowspan=1 colspan=1>In (Pad)</td><td rowspan=1 colspan=1>Calibration input pin for the termination resistor calibrationcircuit.</td></tr><tr><td rowspan=1 colspan=1>PS_MGTRAVCC</td><td rowspan=1 colspan=1>In (Pad)</td><td rowspan=1 colspan=1>MGTRAVCC is the receiver, transmitter, and clock core powersupply. The nominal voltage 0.85 VDC.</td></tr><tr><td rowspan=1 colspan=1>PS_MGTRAVTT</td><td rowspan=1 colspan=1>In (Pad)</td><td rowspan=1 colspan=1>MGTRAVTT is the I/O supply for the transmitter and receiver.The nominal voltage is 1.8 VDC.</td></tr></table>

![](images/d83c50325b778dfc2e9fbe9aa1ca04cf667b1528c6ec136df695c740d2adc389.jpg)  
Figure 4-1: PS-GTR External Power Supply and Calibration Resistor Connections

Note relevant to Figure 4-1:

The voltage values are nominal. See the Zynq UltraScale+ MPSoC Data Sheet: DC and AC Switching Characteristics (DS925) [Ref 22] for values and tolerances.

## Reference Clock

## Overview

This section focuses on the selection of the reference clock source or oscillator. An oscillator is characterized by:

• Frequency range

• Output voltage swing

• Jitter (deterministic, random, peak-to-peak)

• Rise and fall times

• Supply voltage and current

• Noise specification

• Duty cycle and duty-cycle tolerance

• Frequency stability

These characteristics are selection criteria when choosing an oscillator for PS-GTR transceiver design. Figure 4-2 illustrates the convention for the single-ended clock input voltage swing, peak-to-peak, as used in the PS-GTR transceiver portion of the Zynq UltraScale+ MPSoC Data Sheet: DC and AC Switching Characteristics (DS925) [Ref 22]. This figure is provided to show the contrast to the differential clock input voltage swing calculation shown in Figure 4-3.

![](images/d3f897534fc886b1b6e86b9ec04334b8348968110aa77b6e4cd9fbe856bb40e0.jpg)  
Figure 4-2: Single-Ended Clock Input Voltage Swing, Peak-to-Peak

![](images/e41c4a3e44309e2ecd69eb63a8cd5d9ec0edef9e1a446e17a51e5dc0fd967933.jpg)  
Figure 4-3: Differential Clock Input Voltage Swing, Peak-to-Peak

Figure 4-4 shows the rise and fall time convention of the reference clock.

![](images/ca231cb06c67d158d2d748ed0fb65ef1564ec2706c437eeb8786f2796e7167a8.jpg)  
Figure 4-4: Rise and Fall Times

Figure 4-5 illustrates the internal details of the MGTREFCLK input buffer. The dedicated differential reference clock input pin pair MGTREFCLKP/MGTREFCLKN is internally terminated with a 100Ω differential impedance. The common mode voltage of this differential reference clock input pair is ground or nominal 0.0V. See the Zynq UltraScale+ MPSoC Data Sheet: DC and AC Switching Characteristics (DS925) for exact specifications.

![](images/6bd73e5834c7aa51246248aa1c2f4cb34e043a5e57d9091ebc4be7ceabd91ffd.jpg)  
Figure 4-5: MGTREFCLK Input Buffer Details

## Reference Clock Interface

LVDS

Figure 4-6 shows how an LVDS, current mode logic (CML), or high-speed current steering logic (HCSL) oscillator is connected to a reference clock input of the PS-GTR transceiver.

![](images/33d46a685250f00c2ea54dcb55b43d9afe0167bacbb9a583d693fd6304667c2e.jpg)  
Figure 4-6: Interfacing an LVDS, CML, or HCSL Oscillator to the Zynq UltraScale+ MPSoC PS-GTR Transceiver Reference Clock Input

## LVPECL

Figure 4-7 shows how a low-voltage positive emitter-coupled logic (LVPECL) oscillator is connected to a reference clock input of the PS-GTR transceiver.

![](images/b1cecd7310531bebb0b36455e9a01bded4908654b9b8f8b1178025888afcd996.jpg)  
Figure 4-7: Interfacing an LVPECL Oscillator to the Zynq UltraScale+ MPSoC PS-GTR Transceiver Reference Clock Input

## AC Coupled Reference Clock

AC coupling of the oscillator reference clock output to the PS-GTR transceiver reference clock input serves multiple purposes:

• Blocking a DC current between the oscillator and the PS-GTR transceiver reference clock dedicated reference clock input pins (which also reduces power consumption of both parts)

• Common-mode voltage independence

• The AC coupling capacitor forms a high-pass filter with the on-chip termination that attenuates a wander of the reference clock

To minimize noise and power consumption, external AC coupling capacitors between the sourcing oscillator and the PS-GTR transceiver dedicated reference clock input pins are required.

## Unused Reference Clocks

If the reference clock input is not used, the reference clock input pins can be left unconnected.

## Reference Clock Power

The PS-GTR transceiver reference clock input circuit is powered by PS\_MGTRAVCC. Excessive noise on this supply has a negative impact on the performance of any PS-GTR transceivers that use the reference clock from this circuit.

## Power Supply Noise

The PS-GTR transceiver power supplies PS\_MGTRAVCC and PS\_MGTRAVTT must not have noise greater than 10 ${ \mathsf { m V } } _ { \mathsf { P P } }$ from 10 kHz to 80 MHz. Any noise on these power supplies that exceeds this requirement might affect the performance of the transceiver. If the noise on the power supply is less than or equal to this requirement, the performance of the transceiver is not negatively impacted.

## PCB Design Checklist

Table 4-2 is a checklist of items that can be used to design and review any Zynq UltraScale+ MPSoC PS-GTR transceiver schematic and layout.

Table 4-2: PCB Design Checklist for PS-GTR
<table><tr><td>Pins PS_MGTREFCLKOP</td><td>Recommendations Use AC coupling capacitors for connection to oscillator.</td></tr><tr><td>PS MGTREFCLKON PS_MGTREFCLK1P PS_MGTREFCLK1N PS_MGTREFCLK2P PS_MGTREFCLK2N PS_MGTREFCLK3P PS_MGTREFCLK3N PS_MGTRRXPO/</td><td>• For AC coupling capacitors, see Reference Clock Interface, page 186. The recommended value for LVDS is 10 nF. • Reference clock traces should be provided enough clearance to eliminate crosstalk from adjacent signals. • Reference clock oscillator output must comply with the minimum/maximum input amplitude requirements for these input pins. See the PS-GTR Transceiver Clock DC Input Level Specifications table in Zynq UltraScale+ MPSoC Data Sheet: DC and AC Switching Characteristics (DS925) [Ref 22]. • If the reference clock input is not used, leave the associated pin pair unconnected or tie to ground. • Traces should be routed to 50Ω single-ended/100Ω differential.</td></tr><tr><td>PS_MGTRRXN0 PS_MGTRRXP1/ PS_MGTRRXN1 PS_MGTRRXP2/ PS_MGTRRXN2 PS_MGTRRXP3/ PS_MGTRRXN3</td><td>• Use AC coupling capacitors for connection to the transmitter. The recommended value for AC coupling capacitors is 100 nF. • Receiver data traces should be provided enough clearance to eliminate crosstalk from adjacent signals. • If a receiver is not used, leave the associated pin pair unconnected or tie to ground. • Trace match P/N to 10% (or less) of the UI. • Traces should be routed to 50Ω single-ended/100Ω differential.</td></tr><tr><td>PS_MGTRTXP0/ PS_MGTRTXN0 PS_MGTRTXP1/ PS_MGTRTXN1 PS_MGTRTXP2/ PS_MGTRTXN2 PS_MGTRTXP3/ PS_MGTRTXN3</td><td>• The transmitter should be AC coupled to the receiver. The recommended value for the AC coupling capacitors is 100 nF. • Transmitter data traces should be provided enough clearance to eliminate crosstalk from adjacent signals. • If a transmitter is not used, leave the associated pin pair unconnected or tie to ground. • Trace match P/N to 10% (or less) of the UI. • Traces should be routed to 50Ω single-ended/100Ω differential.</td></tr><tr><td>Pins</td><td>Recommendations</td></tr><tr><td>PS_MGTRAVCC</td><td>The nominal voltage is 0.85 VDC. • See the Zynq UltraScale+ MPSoC Data Sheet: DC and AC Switching Characteristics (DS925) [Ref 22] for power supply voltage tolerances. • Not sharing this supply with other non-transceiver loads reduces the chance of exceeding the noise requirement for the power supply. • The following filter is recommended: 。 One of 4.7 μF 10% ceramic • For optimal performance, power supply noise must be less than 10 mVpp. If the noise on the power supply is less than or equal to this requirement, the performance of the transceiver will not be negatively impacted. • If all of the PS-GTR transceivers in the Quad are not used, the associated power pins can be left unconnected or tied to ground. • For power consumption, refer to the Xilinx Power Estimator (XPE).</td></tr><tr><td>PS_MGTRAVTT</td><td>The nominal voltage is 1.8 VDC. See Zynq UltraScale+ MPSoC Data Sheet: DC and AC Switching Characteristics (DS925) [Ref 22] for power supply voltage tolerances. Not sharing this supply with other non-transceiver loads reduces the chance of exceeding the noise requirement for the power supply. • The following filter is recommended: 。One of 4.7 μF 10% ceramic • If all of the PS-GTR transceivers in the Quad are not used, the associated power pins can be left unconnected or tied to ground. • For power consumption, refer to the Zyng UltraScale+ MPSoC XPower Estimator at Xilinx Power Estimator (XPE).</td></tr></table>