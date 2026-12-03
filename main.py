import os

SENTENCE = "You reply in seconds to the one you fear losing and in weeks to the one you know won't leave."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    created = not os.path.exists(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if created:
        try:
            os.chmod(out_dir, 0o755)
        except OSError:
            pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

if __name__ == "__main__":
    main()
