import os

LINE = "Dad's scallion-oil noodles taste like home: pour 3 spoonfuls of smoking-hot oil over raw scallions on steaming noodles — 10 seconds of sizzle, and my brother was already holding out his bowl."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
