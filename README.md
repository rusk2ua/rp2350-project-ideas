# RP2350 Project Ideas

A backlog of RP2350 microcontroller projects for a ham radio station, with the best-fit hardware called out for each one. It's a companion to [esp8266-project-ideas](https://github.com/rusk2ua/esp8266-project-ideas).

**Version:** 2026.12.10

## Boards on hand

| Qty | Board | Radio | Best used for |
|---|---|---|---|
| 2 | Seeed Studio XIAO RP2350 (arriving Dec 10, 2026) | none | Exact timing (PIO), wired I/O, audio DSP, fail-safe keying; the genAI demo pair (one MicroPython, one Arduino) |
| 3 | ESP32-C5 | dual-band Wi-Fi 6 (2.4 + 5 GHz), BLE, 802.15.4 | Zigbee sniffer ([esp32xbee](https://github.com/rusk2ua/esp32xbee)); 5 GHz telemetry links that stay clear of the 902/2304/5760 weak-signal segments |
| 3 | ESP32-C6 | 2.4 GHz Wi-Fi 6, BLE, 802.15.4 (Zigbee/Thread) | Radio side of remtlm (Zigbee parallel PAN or ESP-NOW); general Wi-Fi/Zigbee nodes |
| 8 | ESP32-C3 | 2.4 GHz Wi-Fi, BLE | Cheap single-purpose Wi-Fi/BLE nodes, ESP-NOW endpoints, test fixtures; enough on hand to spare a few for workshop loaners |
| 2 | ESP32-S3 | 2.4 GHz Wi-Fi, BLE | USB host/device, displays and cameras, heavier on-board processing (vector instructions, PSRAM on most boards) |

Also in service elsewhere: ESP8266 D1 minis (moon tracker, optical beacon) and Arduino Nanos (remkey).

The XIAO RP2350 itself: RP2350 (dual Cortex-M33 or Hazard3 RISC-V at 150 MHz), 520 KB SRAM, 2 MB flash, 19 GPIO (11 on the edge, 8 on back pads), 3 ADC inputs, RGB LED, Li-ion charger with battery-voltage sense. See [docs/xiao-rp2350-notes.md](docs/xiao-rp2350-notes.md) for pin assignments, stepping/E9 notes, and gotchas.

## Where the RP2350 is the right choice

| Use the RP2350 when the job needs... | Use something else when... |
|---|---|
| Hardware-exact timing (PIO): keying, sequencing, frequency counting, extra UARTs, I2S | It has to talk over a radio link: use an ESP32-C6 (Wi-Fi/Zigbee/ESP-NOW) or C5 (5 GHz) |
| Audio-rate DSP on an FPU core while the other core handles I/O | It's Zigbee sniffing: [esp32xbee](https://github.com/rusk2ua/esp32xbee) on the ESP32-C5 |
| A board with no radio, to keep self-generated RF away from receivers | A working ESP8266/Nano build is already doing the job |
| Fail-safe behavior (watchdog, timers) on anything that can key a transmitter | It's house environmental monitoring, which commercial gear already covers |

The built-in ADC is about 9 effective bits. Anything you need to actually measure gets an external ADC (ADS1115/ADS1220) or a sensor IC on I2C/SPI.

## Backlog

Status: `idea` → `planned` → `building` → `done`

### Tier 1: builds on remkey / remtlm

| # | Project | Best-fit hardware | Status |
|---|---|---|---|
| 1 | **remkey station keyer v2**: PIO-timed keying, hardware watchdog, max-key-down timer, PTT drops if the host goes quiet; two USB CDC ports (control + status) | XIAO RP2350, USB to shack PC | idea |
| 2 | **remtlm tower-top supervisor**: RP2350 senses (INA228 shunt, 0–5 V PA/transverter power-sense, thermistors, LO-lock, MKU serial) and flags relay-state mismatch; a separate radio MCU carries the link | XIAO RP2350 + ESP32-C6 (or LoRa/XBee) | idea |

### Tier 2: new station capabilities

| # | Project | Best-fit hardware | Status |
|---|---|---|---|
| 3 | **GPS stratum-1 time server**: GPS PPS timestamped by PIO, NTP over Ethernet for WSJT-X/Q65; portable version serves time in the field | XIAO RP2350 + W5500 (SPI1 on back pads) + GPS with PPS; Pico 2 W for portable Wi-Fi | idea |
| 4 | **GPS-disciplined frequency counter / reference checker**: reciprocal counter gated by PPS; logs GPSDO, Kuhne LO, Pluto reference over hours | XIAO RP2350 + comparator front end | idea |
| 5 | **Sun-noise / moon-noise / Y-factor logger**: RF power detector on the IF, logged while the rotator steps on/off source; data for [offset-microwave-dish-comparisons](https://github.com/rusk2ua/offset-microwave-dish-comparisons) and both EME dishes | XIAO RP2350 + AD8318/LTC5582 + ADS1220; UART to RT-21 | idea |
| 6 | **Band decoder / interlock box**: CI-V from both IC-7610s, antenna switch selection, amplifier inhibit, SO2R lockout | RP2350B board (48 GPIO), or XIAO + MCP23017 expanders; skip if commercial gear covers it | idea |

### Tier 3: signal processing and teaching

| # | Project | Best-fit hardware | Status |
|---|---|---|---|
| 7 | **Optical receiver DSP back end**: I2S codec, CW peak filter + AGC ahead of the TDA2050, optional CW decoder on OLED; pairs with [optical-receive-chain](https://github.com/rusk2ua/optical-receive-chain) | XIAO RP2350 + PCM1808/PCM5102 | idea |
| 8 | **Optical beacon v2**: GPS-disciplined Q65 tone generation, multiple LED channels; successor to [ve2ug-optical-beacon-project](https://github.com/rusk2ua/ve2ug-optical-beacon-project) only if the ESP8266 starts limiting | XIAO RP2350 + GPS | idea |
| 9 | **Bench tools**: sigrok-compatible logic analyzer, SWD debug probe | Raspberry Pi Pico 2 (more pins than the XIAO) | idea |
| 10 | **[genAI demo board](projects/genai-demo/)**: live demo of AI-assisted embedded development (MicroPython + PIO written with Claude) for [hamradiogenai](https://github.com/rusk2ua/hamradiogenai) talks | XIAO RP2350 | **building** |

### Keep on other hardware

- Zigbee/802.15.4 work → ESP32-C5/C6 ([esp32xbee](https://github.com/rusk2ua/esp32xbee))
- 1296 EME moon tracker → stays on ESP8266 ([esp8266-moon-tracker](https://github.com/rusk2ua/esp8266-moon-tracker)) unless it hits limits
- House environmental monitoring → commercial products

## PCB rule for every board here

Any custom board with an I2C-capable micro gets the standard I2C expansion pad group: SDA, SCL, VCC, GND on a 0.1" header pitch, plus pull-up footprints on SDA/SCL (DNP if something else on the bus already provides them).

## What has and hasn't been tested

Nothing on this list has been built yet. It's a planning backlog. Hardware fits are based on the XIAO RP2350 published pinout and RP2350 datasheet, not bench testing.

## License

MIT. See [LICENSE](LICENSE).
