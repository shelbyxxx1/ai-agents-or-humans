import os
from pathlib import Path


ENTRY = (
    "Humans earn more by 2027: every copied AI agent is another bidder driving fees down; "
    "an electrician still takes years to train—intelligence gets cheaper, scarcity sends the invoice."
)


def main() -> None:
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        f"{ENTRY}\n", encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    main()
