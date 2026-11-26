# Funniest Cat Voicemail Greeting — entry for make.fun
# Character limit for the greeting: 120 characters.
# The greeting is assembled from named parts so the voice stays in order:
# the hello, the instruction, and the warning about the vacuum.

import os

OPENING = "You've reached Mochi. I'm in my box, busy. "
MIDDLE = "Leave the food by the door, hang up — "
CLOSING = "and if that's the vacuum, we're done."
LINE = OPENING + MIDDLE + CLOSING

if len(LINE) > 120:
    raise ValueError("greeting exceeds 120 characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(LINE)
