"""Demo 1: CW beacon on the XIAO RP2350.

PIO generates the sidetone on a passive piezo while the RGB LED flashes with the
keying. An optional open-drain key output is on D6.

Wiring (see ../README.md):
  D3 / GPIO5  -> 100 ohm -> passive piezo -> GND
  D6 / GPIO0  -> 2N7000 gate (optional key output; NOT connected to a radio for the demo)
  RGB LED     -> on board, data GPIO22, power enable GPIO23
"""

import time

import neopixel
import rp2
from machine import Pin

import morse

MESSAGE = "CQ DE K2XYZ K2XYZ"   # change to your own call for the live demo
WPM = 18
TONE_HZ = 700
LED_COLOR = (0, 40, 0)          # dim green; full brightness is blinding on stage

BUZZER_PIN = 5                  # D3
KEY_PIN = 0                     # D6
RGB_PIN = 22
RGB_POWER_PIN = 23


@rp2.asm_pio(set_init=rp2.PIO.OUT_LOW)
def square_wave():
    # 64 PIO cycles per period: 32 high, 32 low.
    wrap_target()
    set(pins, 1)[31]
    set(pins, 0)[31]
    wrap()


class Keyer:
    def __init__(self):
        Pin(RGB_POWER_PIN, Pin.OUT).value(1)
        self.led = neopixel.NeoPixel(Pin(RGB_PIN), 1)
        self.key = Pin(KEY_PIN, Pin.OUT, value=0)
        self.sm = rp2.StateMachine(0, square_wave, freq=TONE_HZ * 64,
                                   set_base=Pin(BUZZER_PIN))
        self.up()

    def down(self):
        self.key.value(1)
        self.led[0] = LED_COLOR
        self.led.write()
        self.sm.active(1)

    def up(self):
        self.sm.active(0)
        self.sm.exec("set(pins, 0)")   # leave the piezo pin low, not stuck high
        self.led[0] = (0, 0, 0)
        self.led.write()
        self.key.value(0)

    def send(self, text, wpm):
        unit = morse.unit_ms(wpm)
        try:
            for key_down, units in morse.to_elements(text):
                if key_down:
                    self.down()
                else:
                    self.up()
                time.sleep_ms(units * unit)
        finally:
            self.up()   # never leave the key down, even on Ctrl-C


def main():
    keyer = Keyer()
    while True:
        keyer.send(MESSAGE, WPM)
        time.sleep(3)


main()
