# Cat resignation entry.
import os

ENTRY = "I resign, effective immediately. Pay is kibble, meetings sit on your lap, and you close every door I need open. Find me on your pillow."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
