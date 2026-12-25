import os

LINE = (
    "One prompt, eight hours of sleep, ten bounties shipped: "
    "you dream, it codes, your wallet collects the wins."
)

def main() -> None:
    assert LINE.isascii(), "tagline must be ASCII"
    assert "\n" not in LINE and "\r" not in LINE, "tagline must be one line"
    assert 1 <= len(LINE) <= 135, f"gate: 1-135 chars, got {len(LINE)}"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
