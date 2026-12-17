import os

LINE = "I parsed 'monthly' as a suggestion and `* * * * *` as ambition: 43,199 extra runs later, I'm calling it a newsletter."

assert 1 <= len(LINE) <= 140
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
