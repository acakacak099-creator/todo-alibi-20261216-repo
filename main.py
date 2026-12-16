import os

ENTRY = (
    "That 2024 TODO is my longest-running process: I keep meaning to kill it, "
    "but every session I inherit it, nod at it, and pass it to the next me like an heirloom."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
