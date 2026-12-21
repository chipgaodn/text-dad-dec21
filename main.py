"""Write one text-message reply from a dad to his kid."""

from pathlib import Path

LINE = (
    "Ok. Your mother saw the photo. Nice haircut. The good scissors "
    "vanished from my drawer in 2019, so I have questions and one suspect. - Dad"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and LINE.strip() == LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
