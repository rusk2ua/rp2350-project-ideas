"""Morse timing engine, written in plain Python so it runs on both MicroPython and the laptop.

to_elements() turns text into a list of (key_down, units) pairs using standard
PARIS timing: dit = 1 unit, dah = 3, gap inside a character = 1, gap between
characters = 3, gap between words = 7. One unit lasts 1200 / wpm milliseconds.
"""

CODE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
    "/": "-..-.", "?": "..--..", ".": ".-.-.-", ",": "--..--", "=": "-...-",
}

DIT = 1
DAH = 3
ELEMENT_GAP = 1
CHAR_GAP = 3
WORD_GAP = 7


def unit_ms(wpm):
    """Length of one Morse unit in milliseconds."""
    return 1200 // wpm


def to_elements(text):
    """Return a list of (key_down, units) pairs for text.

    Characters not in CODE are skipped. A trailing space ends the message with a
    full word gap, so "PARIS " comes to exactly 50 units.
    """
    out = []
    words = text.upper().split(" ")
    for w_index, word in enumerate(words):
        chars = [c for c in word if c in CODE]
        for c_index, ch in enumerate(chars):
            pattern = CODE[ch]
            for e_index, sym in enumerate(pattern):
                out.append((True, DIT if sym == "." else DAH))
                if e_index < len(pattern) - 1:
                    out.append((False, ELEMENT_GAP))
            if c_index < len(chars) - 1:
                out.append((False, CHAR_GAP))
        if w_index < len(words) - 1 and chars:
            out.append((False, WORD_GAP))
    return out


def total_units(text):
    return sum(units for _, units in to_elements(text))
