# XIAO RP2350 hardware notes

Working notes for the Seeed Studio XIAO RP2350. Check against the [Seeed wiki](https://wiki.seeedstudio.com/xiao_rp2350_arduino/) and the [RP2350 datasheet](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf) before committing a design.

## Pin map (summary)

| XIAO pin | RP2350 GPIO | Main use |
|---|---|---|
| D0 / A0 | GPIO26 | ADC |
| D1 / A1 | GPIO27 | ADC |
| D2 / A2 | GPIO28 | ADC |
| D3 | GPIO5 | SPI0 CSn |
| D4 | GPIO6 | I2C1 SDA |
| D5 | GPIO7 | I2C1 SCL |
| D6–D10 | (see Seeed pinout) | UART0 TX/RX, SPI0 SCK/MISO/MOSI |
| D11–D18 | back pads, 2.54 mm grid | second UART, I2C, SPI1 (D15 MOSI GPIO11, D16 MISO GPIO12, D17 SCK GPIO10, D18 CSn GPIO9) |
| ADC_BAT | GPIO29 | Battery voltage ÷2. Set GPIO19 high to enable the divider. |

Back pads also carry SWD (CLK, DIO), RUN, BOOT, 3V3 and GND.

## Things to watch

- **Stepping / erratum E9:** early RP2350s are A2 stepping, where internal pull-downs (and high-impedance inputs generally) can latch near 2.1 V. The A4 stepping fixes this. Read the marking on the chip. Until it's confirmed as A4, use external pull resistors (≤ ~8.2 kΩ) and don't rely on internal pull-downs.
- **5 V inputs:** Seeed documents the XIAO's I/O as 3.3 V only. Treat every pin as 3.3 V max and level-shift anything from 5 V or 13.8 V gear.
- **Three ADC inputs only.** Use an external I2C/SPI ADC for more channels or better resolution.
- **2 MB flash.** Fine for MicroPython plus a handful of scripts; log data to the host or an SD card, not to flash.
- **RF hygiene:** no radio on the board, but the USB and switching activity still radiate. Use a metal box, ferrites on USB, and keep it away from the weak-signal receivers.
