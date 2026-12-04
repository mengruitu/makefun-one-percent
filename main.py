LINE = "I'm shutting down at one percent so your browser tabs can't testify."

# The entry must be exactly one line with no trailing newline.
if len(LINE.splitlines()) != 1:
    raise ValueError("LINE must contain exactly one line")

with open("/output/entry.txt", "w", encoding="utf-8", newline="") as output:
    output.write(LINE)
