from pathlib import Path

LINE = "Sorry, my calendar reminded me so confidently that I assumed I had already been."

def main() -> None:
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
