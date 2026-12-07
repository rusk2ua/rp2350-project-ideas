// Demo 1 (Arduino): CW beacon on the XIAO RP2350.
// Board package: arduino-pico (Earle Philhower) 4.2.0 or later, board "Seeed XIAO RP2350".
// Library: Adafruit NeoPixel.
// In arduino-pico, tone() runs on a PIO state machine, so the sidetone timing is done in hardware.
//
// Wiring: D3/GPIO5 -> 100 ohm -> passive piezo -> GND; optional key output D6/GPIO0 -> 2N7000 gate.

#include <Adafruit_NeoPixel.h>

const char *MESSAGE = "CQ DE K2XYZ K2XYZ";   // change to your own call for the live demo
const int WPM = 18;
const int TONE_HZ = 700;

const int BUZZER_PIN = 5;      // D3
const int KEY_PIN = 0;         // D6
const int RGB_PIN = 22;
const int RGB_POWER_PIN = 23;

Adafruit_NeoPixel led(1, RGB_PIN, NEO_GRB + NEO_KHZ800);

struct MorseEntry { char ch; const char *code; };
const MorseEntry CODE[] = {
  {'A', ".-"}, {'B', "-..."}, {'C', "-.-."}, {'D', "-.."}, {'E', "."}, {'F', "..-."},
  {'G', "--."}, {'H', "...."}, {'I', ".."}, {'J', ".---"}, {'K', "-.-"}, {'L', ".-.."},
  {'M', "--"}, {'N', "-."}, {'O', "---"}, {'P', ".--."}, {'Q', "--.-"}, {'R', ".-."},
  {'S', "..."}, {'T', "-"}, {'U', "..-"}, {'V', "...-"}, {'W', ".--"}, {'X', "-..-"},
  {'Y', "-.--"}, {'Z', "--.."},
  {'0', "-----"}, {'1', ".----"}, {'2', "..---"}, {'3', "...--"}, {'4', "....-"},
  {'5', "....."}, {'6', "-...."}, {'7', "--..."}, {'8', "---.."}, {'9', "----."},
  {'/', "-..-."}, {'?', "..--.."}, {'.', ".-.-.-"}, {',', "--..--"}, {'=', "-...-"},
};

const char *lookup(char c) {
  c = toupper(c);
  for (const MorseEntry &e : CODE) {
    if (e.ch == c) return e.code;
  }
  return nullptr;
}

void keyDown() {
  digitalWrite(KEY_PIN, HIGH);
  led.setPixelColor(0, led.Color(0, 40, 0));
  led.show();
  tone(BUZZER_PIN, TONE_HZ);
}

void keyUp() {
  noTone(BUZZER_PIN);
  digitalWrite(BUZZER_PIN, LOW);
  led.setPixelColor(0, 0);
  led.show();
  digitalWrite(KEY_PIN, LOW);
}

void sendText(const char *text, int wpm) {
  const unsigned long unit = 1200UL / wpm;
  bool needCharGap = false;
  for (const char *p = text; *p; ++p) {
    if (*p == ' ') {
      keyUp();
      delay(7 * unit);
      needCharGap = false;
      continue;
    }
    const char *code = lookup(*p);
    if (!code) continue;
    if (needCharGap) delay(3 * unit);
    for (const char *s = code; *s; ++s) {
      keyDown();
      delay((*s == '.' ? 1 : 3) * unit);
      keyUp();
      if (s[1]) delay(unit);
    }
    needCharGap = true;
  }
  keyUp();
}

void setup() {
  pinMode(RGB_POWER_PIN, OUTPUT);
  digitalWrite(RGB_POWER_PIN, HIGH);
  pinMode(KEY_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  led.begin();
  keyUp();
}

void loop() {
  sendText(MESSAGE, WPM);
  delay(3000);
}
