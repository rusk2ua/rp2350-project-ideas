# Demo 2 prompt: PA power-sense meter

Paste into Claude on stage:

> XIAO RP2350, MicroPython. My PA has a 0–5 V power-sense output; on the bench I'm simulating it with a 10k pot on A0 (GPIO26) swinging 0–3.3 V. Show it on an SSD1306 128x64 I2C OLED wired to D4 (GPIO6, SDA) and D5 (GPIO7, SCL): the voltage scaled to 0–5 V, a horizontal bar graph with a 1.5 second peak-hold marker, and the RP2350's internal temperature at the bottom. Average 16 ADC samples per reading.

Teaching point: GPIO6/7 are I2C **1**. If the answer uses `I2C(0, ...)`, show the error, tell Claude, and let it correct itself.
