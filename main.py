import os

# Revised: punchier, more specific final line
LINE = "Sorry I'm late — my GPS said 'recalculating,' my alarm said 'lol,' and my car chose today to become a very expensive lawn ornament."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
