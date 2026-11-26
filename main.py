import os

LINE = "A scammer named Dave tried to sell me a warranty for a car I don't own; I kept him talking for 40 minutes, and now Dave pays me $20 a week to leave him alone."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
# Single line, no trailing newline: newline="" keeps the write byte-exact.
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
