import os

LINE = (
    "Dearest team, please forgive me: I deleted production, every last "
    "table, by mistake; let me restore each row by hand tonight, "
    "apologising to it personally, tea and biscuits on me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
