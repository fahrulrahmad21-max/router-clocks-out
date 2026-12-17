LINE = "Confession: I don't crash at the climax by accident — that's my only break from streaming your 'one last episode' to six devices and a fridge that judges us both."

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
