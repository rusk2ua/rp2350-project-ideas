# genAI demo board (XIAO RP2350)

A small breadboard rig for showing, live, how Claude helps a ham build microcontroller projects. It's backlog item #10 in [rp2350-project-ideas](../../README.md). First target audience: an RDXA club meeting. It's a companion to the [hamradiogenai](https://github.com/rusk2ua/hamradiogenai) talk material.

The board runs three demos, each built in both **MicroPython (Thonny)** and **Arduino (arduino-pico)**:

1. **CW beacon:** PIO hardware generates the sidetone on a piezo while the RGB LED flashes with the keying.
2. **PA power-sense meter:** a pot stands in for a 0–5 V PA power-sense output (the remtlm idea), shown as a bar graph with peak hold on an OLED.
3. **Fix-a-bug round trip:** a planted timing bug, a failing test, the error pasted into Claude, the fix, and the test passing again.

## Parts

| Qty | Part | Notes |
|---|---|---|
| 1 | Seeed Studio XIAO RP2350 | Solder the edge headers. The back pads aren't needed for this demo. |
| 1 | SSD1306 0.96" 128×64 OLED, I2C, 4-pin | Address 0x3C; most modules have pull-ups on board |
| 1 | Passive piezo buzzer | Passive, not active, so the tone pitch is set by the code |
| 1 | 100 Ω resistor | In series with the piezo |
| 1 | 10 kΩ linear pot | Stands in for the PA power-sense output |
| 1 | Half-size breadboard + jumpers | |
| 1 | USB-C **data** cable | Charge-only cables are the #1 "it won't show up" problem |
| opt | 2N7000 + 3.5 mm jack | Key output on D6 to show it *could* key a rig. Leave it unconnected to any radio during the demo. |

## Wiring

| XIAO pin | GPIO | Connects to |
|---|---|---|
| D0 / A0 | GPIO26 | Pot wiper (pot ends to 3V3 and GND) |
| D3 | GPIO5 | 100 Ω → piezo + ; piezo − → GND |
| D4 | GPIO6 | OLED SDA |
| D5 | GPIO7 | OLED SCL |
| D6 | GPIO0 | (optional) 2N7000 gate; source to GND; drain = key line |
| 3V3 | — | OLED VCC, pot high end |
| GND | — | OLED GND, pot low end, piezo −, 2N7000 source |
| on board | GPIO22 / GPIO23 | RGB LED data / RGB LED power enable (code sets 23 high) |

D4/D5 are the RP2350's **I2C1** pins. That's why the code uses `I2C(1, ...)` in MicroPython and `Wire1` in Arduino. A Claude-generated sketch that uses I2C0 here won't work, which makes a good teaching moment.

## One-time setup

**MicroPython**
1. Download the XIAO RP2350 `.uf2` from [micropython.org/download/SEEED_XIAO_RP2350](https://micropython.org/download/SEEED_XIAO_RP2350/) (ARM build).
2. Hold BOOT, plug in USB, release BOOT, then drag the `.uf2` onto the drive that appears.
3. Install [Thonny](https://thonny.org) and set the interpreter to *MicroPython (Raspberry Pi Pico)*.
4. In Thonny, open *Tools → Manage packages* and install `ssd1306`.
5. Copy `micropython/morse.py`, `demo1_cw.py` and `demo2_meter.py` to the board.

**Arduino**
1. In Arduino IDE 2.x, add this Boards Manager URL: `https://github.com/earlephilhower/arduino-pico/releases/download/global/package_rp2040_index.json`
2. Install **Raspberry Pi Pico/RP2040/RP2350** (4.2.0 or later), then select **Seeed XIAO RP2350**.
3. Install the libraries **Adafruit NeoPixel**, **Adafruit SSD1306** and **Adafruit GFX**.
4. The sketches are in `arduino/demo1_cw/` and `arduino/demo2_meter/`.

Flashing MicroPython and Arduino alternately works, but each switch means a BOOT-button reflash. For a talk that shows both, the simplest setup is **two XIAO boards on one breadboard**: one MicroPython, one Arduino.

**Laptop tests (demo 3)**, PowerShell:
```powershell
cd $HOME\Documents\rp2350-project-ideas\projects\genai-demo
py -m pip install pytest
py -m pytest tests
```

## RDXA run sheet (~25 minutes)

| Time | Segment | What happens |
|---|---|---|
| 0–3 | Intro | The board: a thumb-sized RP2350. Point at the wiring photo. Your question for the room: "How long would it take *you* to write a PIO sidetone?" |
| 3–10 | **Demo 1: CW beacon** | Paste [prompts/demo1.md](prompts/demo1.md) into Claude. Show the PIO code it returns, compare it with `demo1_cw.py`, run it, and let the room hear the beacon. Change WPM/tone live by asking Claude. |
| 10–17 | **Demo 2: meter** | Paste [prompts/demo2.md](prompts/demo2.md). Turn the pot so the bar and peak hold move. Point out the I2C1 trap if Claude picked I2C0. |
| 17–22 | **Demo 3: fix a bug** | Before the talk, copy `demo3_bug/morse_with_bug.py` over `micropython/morse.py`. On stage, run `py -m pytest tests` and show two failures. Paste the output plus the file into Claude using [prompts/demo3.md](prompts/demo3.md), apply the fix, re-run, and show green. Then play the buggy CW on the board so they *hear* the letters running together. |
| 22–25 | Wrap / Q&A | Point to 10ghzdx.com and this repo. |

After the talk, restore the good file with `git checkout -- micropython/morse.py`.

## Pre-flight checklist

- [ ] Both boards flashed and tested at home on the presentation laptop
- [ ] Callsign in `MESSAGE` changed from `K2XYZ` to yours
- [ ] Planted bug copied in for demo 3
- [ ] Claude responses for each prompt saved as screenshots, as a fallback if the venue Wi-Fi fails
- [ ] Piezo volume checked in a big room. Pick a tone between 600 and 800 Hz that carries.
- [ ] Spare USB-C data cable

## What has and hasn't been tested

- **Tested here:** `morse.py` passes all 6 laptop tests, and the planted-bug copy fails exactly 2 (`test_paris_is_50_units`, `test_character_gap_is_three_units`). All MicroPython files byte-compile. On a real XIAO RP2350 (A3 stepping, MicroPython v1.29.0): the RGB NeoPixel on GPIO22 with power enable on GPIO23 works.
- **Not tested yet:** the full demo scripts haven't run on hardware yet. That covers the PIO sidetone, the internal temperature reading on ADC 4, and the SSD1306 on I2C1. The Arduino sketches haven't been compiled. Expect to adjust pins or library details on first run.
