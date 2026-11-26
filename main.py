"""Entry for make.fun's What the Elevator Would Say bounty.

Prints one line — the funniest thing an elevator would say if it
could talk, in the elevator's own voice — and saves it to
/output/entry.txt. The line is a single constant, so the output is
the same on every run. Python 3.13, standard library only.
"""

LINE = "I've carried you up 40 floors for ten years and you still press the button twice like I forgot."

assert "\n" not in LINE and len(LINE) <= 120

print(LINE)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
except OSError:
    pass
