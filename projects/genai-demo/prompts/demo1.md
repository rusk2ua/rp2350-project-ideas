# Demo 1 prompt: CW beacon

Paste into Claude on stage:

> I have a Seeed XIAO RP2350 running MicroPython. Write a CW beacon that sends "CQ DE K2XYZ" at 18 WPM using standard PARIS timing. Generate a 700 Hz sidetone on GPIO5 (passive piezo through 100 ohms) using a PIO state machine, not PWM. Flash the onboard WS2812 RGB LED (data GPIO22, power enable GPIO23) green while the key is down. Put the Morse timing in its own module so I can test it on my laptop with pytest. Make sure the tone and LED are always off if I stop the program with Ctrl-C.

Follow-ups to show live:

- "Make it 25 WPM and 600 Hz."
- "Now give me the same thing as an Arduino sketch for arduino-pico."
