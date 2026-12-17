import os

LINE = "Honey, I liked your photo online, printed it, and put it on the fridge. Now how do I un-like the fridge?"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
