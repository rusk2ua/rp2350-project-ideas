# Demo 3 prompt: fix a bug

Run `py -m pytest tests`, then paste into Claude:

> My Morse timing tests are failing. Here's the pytest output and the module. Find the bug, explain it in one sentence, and give me the corrected line. Don't change the tests.
>
> (paste the pytest output)
>
> (paste micropython/morse.py)

Expected answer: `CHAR_GAP` is 1 but should be 3 units, so the letters run together. Change the line, re-run pytest, and show all 6 passing.

Teaching point: the test is what made the AI's answer checkable. Without it you'd be trusting the AI's answer blindly.
