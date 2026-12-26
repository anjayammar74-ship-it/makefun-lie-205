import os
LINE = "At 7:03, brushing my teeth with the bathroom light still off, I promise myself I'll answer the 3 texts from Mom before the kettle clicks off, like yesterday didn't end the same way."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
