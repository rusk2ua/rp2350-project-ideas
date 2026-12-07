"""Demo 2: PA power-sense meter on an SSD1306 OLED.

A pot on A0 stands in for a 0-5 V PA power-sense output (as in remtlm) behind a
divider. The OLED shows the scaled voltage, a bar graph with peak hold, and the
RP2350's internal temperature.

Needs the ssd1306 driver once:  mpremote mip install ssd1306
  (or in Thonny: Tools > Manage packages > ssd1306)

Wiring (see ../README.md):
  D0 / A0 / GPIO26 -> pot wiper (pot ends to 3V3 and GND)
  D4 / GPIO6 SDA, D5 / GPIO7 SCL -> OLED SDA/SCL (I2C1), OLED VCC to 3V3
"""

import time

import ssd1306
from machine import ADC, I2C, Pin

SENSE_FULL_SCALE_V = 5.0       # the real sensor's full-scale output
ADC_REF_V = 3.3
PEAK_HOLD_MS = 1500

i2c = I2C(1, sda=Pin(6), scl=Pin(7), freq=400_000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)
sense = ADC(Pin(26))
temp_sensor = ADC(4)           # internal temperature sensor on the RP2350A


def read_sense_volts(samples=16):
    total = 0
    for _ in range(samples):
        total += sense.read_u16()
    fraction = total / samples / 65535
    # The pot covers 0-3.3 V; scale it as if a divider were reducing 0-5 V.
    return fraction * SENSE_FULL_SCALE_V


def read_chip_temp_c():
    volts = temp_sensor.read_u16() * ADC_REF_V / 65535
    return 27 - (volts - 0.706) / 0.001721


def draw(volts, peak, temp_c):
    oled.fill(0)
    oled.text("PA SENSE", 0, 0)
    oled.text("{:4.2f} V".format(volts), 72, 0)
    width = int(min(volts / SENSE_FULL_SCALE_V, 1.0) * 126)
    peak_x = int(min(peak / SENSE_FULL_SCALE_V, 1.0) * 126)
    oled.rect(0, 16, 128, 14, 1)
    oled.fill_rect(1, 17, width, 12, 1)
    oled.vline(peak_x, 14, 18, 1)
    oled.text("peak {:4.2f} V".format(peak), 0, 36)
    oled.text("chip {:4.1f} C".format(temp_c), 0, 52)
    oled.show()


def main():
    peak = 0.0
    peak_time = time.ticks_ms()
    while True:
        volts = read_sense_volts()
        now = time.ticks_ms()
        if volts >= peak or time.ticks_diff(now, peak_time) > PEAK_HOLD_MS:
            peak = volts
            peak_time = now
        draw(volts, peak, read_chip_temp_c())
        time.sleep_ms(50)


main()
