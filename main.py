"""Write one funny excuse for forgetting an important meeting."""

import os

LINE = (
    "Sorry, I highlighted the pre-read, memorized the agenda, "
    "then forgot to attend."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write((LINE + "\n").encode("utf-8"))
    # The judge must be able to read the file regardless of umask.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
