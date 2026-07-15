from pathlib import Path


EXPECTED = "stable-minimal-task completed\n"


def main() -> None:
    actual = Path("result.txt").read_text(encoding="utf-8")
    if actual != EXPECTED:
        raise SystemExit(f"unexpected result.txt: {actual!r}")


if __name__ == "__main__":
    main()
