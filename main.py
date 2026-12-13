"""One Line to Your Boss You'd Never Send — make.fun entry.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
at most 200 chars, naming an exact specific moment.
"""
import os

MAX_CHARS = 200

LINE = (
    "Since you pinged me at 2 a.m. for final_v7_REAL, then pitched "
    "my idea as yours in the all-hands, my 'per my last email' "
    "meant exactly what you think it meant."
)


def validate(text):
    """One line, non-empty, inside the character cap."""
    assert text == text.strip(), "entry must not have padding"
    assert "\n" not in text and "\t" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be at most 200 chars"
    assert "final_v7_REAL" in text, "entry must name the exact moment"
    return text


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(LINE))


if __name__ == "__main__":
    main()
