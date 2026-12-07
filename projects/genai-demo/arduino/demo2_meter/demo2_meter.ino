// Demo 2 (Arduino): PA power-sense meter on an SSD1306 OLED.
// Board package: arduino-pico 4.2.0 or later, board "Seeed XIAO RP2350".
// Libraries: Adafruit SSD1306, Adafruit GFX.
//
// Wiring: pot wiper -> D0/A0/GPIO26 (pot ends to 3V3 and GND);
//         OLED SDA -> D4/GPIO6, SCL -> D5/GPIO7 (these are the I2C1 pins, so use Wire1).

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const float SENSE_FULL_SCALE_V = 5.0;   // the real sensor's full-scale output
const unsigned long PEAK_HOLD_MS = 1500;
const int SENSE_PIN = 26;

Adafruit_SSD1306 oled(128, 64, &Wire1, -1);

float peak = 0;
unsigned long peakTime = 0;

float readSenseVolts() {
  long total = 0;
  for (int i = 0; i < 16; i++) total += analogRead(SENSE_PIN);
  float fraction = (total / 16.0) / 4095.0;
  return fraction * SENSE_FULL_SCALE_V;   // pot covers 0-3.3 V, shown as if scaled from 0-5 V
}

void setup() {
  analogReadResolution(12);
  Wire1.setSDA(6);
  Wire1.setSCL(7);
  Wire1.begin();
  oled.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  oled.setTextColor(SSD1306_WHITE);
}

void loop() {
  float volts = readSenseVolts();
  unsigned long now = millis();
  if (volts >= peak || now - peakTime > PEAK_HOLD_MS) {
    peak = volts;
    peakTime = now;
  }

  oled.clearDisplay();
  oled.setCursor(0, 0);
  oled.print("PA SENSE  ");
  oled.print(volts, 2);
  oled.print(" V");

  int width = (int)(min(volts / SENSE_FULL_SCALE_V, 1.0f) * 126);
  int peakX = (int)(min(peak / SENSE_FULL_SCALE_V, 1.0f) * 126);
  oled.drawRect(0, 16, 128, 14, SSD1306_WHITE);
  oled.fillRect(1, 17, width, 12, SSD1306_WHITE);
  oled.drawFastVLine(peakX, 14, 18, SSD1306_WHITE);

  oled.setCursor(0, 36);
  oled.print("peak ");
  oled.print(peak, 2);
  oled.print(" V");
  oled.setCursor(0, 52);
  oled.print("chip ");
  oled.print(analogReadTemp(), 1);
  oled.print(" C");
  oled.display();
  delay(50);
}
