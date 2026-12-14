"""Print the built-in PCB design prompt without opening an EDA tool."""
from pathlib import Path


def main():
    source = Path(__file__).resolve().parents[1] / "references" / "design.md"
    document = source.read_text(encoding="utf-8")
    _, start, body = document.partition("~~~text\n")
    prompt, end, _ = body.partition("\n~~~")
    if not start or not end or not prompt.startswith("$pcb-design-to-fab "):
        raise SystemExit("画板提示词模板缺失或不完整")
    print(prompt)


if __name__ == "__main__":
    main()
