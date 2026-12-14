"""Print a composable PCB review plan without creating project files."""
import argparse
from pathlib import Path


def main():
    guide = Path(__file__).resolve().parents[1] / "references" / "checks.md"
    checks = {}
    for line in guide.read_text(encoding="utf-8").splitlines():
        if line.startswith("|") and line[1:2].isascii() and line[1:2].isalpha():
            key, scope, review, test = line.strip("|").split("|")
            checks[key] = (scope, review, test)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("features", nargs="+", help=", ".join(checks))
    args = parser.parse_args()
    unknown = set(args.features) - checks.keys()
    if unknown:
        parser.error("未知专项 " + ", ".join(sorted(unknown)))
    for key in dict.fromkeys(args.features):
        scope, review, test = checks[key]
        print(f"### {scope}\n- 待核查　{review}\n- 待验证　{test}\n")


if __name__ == "__main__":
    main()
