"""Demo 3: planted-bug copy of morse.py.

Copy this over micropython/morse.py before the talk (see the README run sheet).
The bug: the gap between characters is 1 unit instead of 3, so letters run
together ("PARIS" sounds like one long character). The test suite catches it.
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
CHAR_GAP = 1
WORD_GAP = 7


def unit_ms(wpm):
    """Length of one Morse unit in milliseconds."""
    return 1200 // wpm


def to_elements(text):
    """Return a list of (key_down, units) pairs for text."""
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
