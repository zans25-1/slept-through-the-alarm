import os

LINE = "Sorry — I heard the 6:30 alarm, got up, showered, and caught the train, all in the dream. Real me never left the pillow."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
