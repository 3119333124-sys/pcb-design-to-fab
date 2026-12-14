"""Print a composable PCB review plan without creating project files."""
import argparse
from pathlib import Path


def main():
    references = Path(__file__).resolve().parents[1] / "references"
    guide = references / "checks.md"
    checks = {}
    for line in guide.read_text(encoding="utf-8").splitlines():
        if line.startswith("|") and line[1:2].isascii() and line[1:2].isalpha():
            key, scope, review, test = line.strip("|").split("|")
            checks[key] = (scope, review, test)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--routing", action="store_true", help="附加布局布线待办")
    parser.add_argument("--repair", action="store_true", help="附加整改与复验待办")
    parser.add_argument("features", nargs="*", help=", ".join(checks))
    args = parser.parse_args()
    if not (args.features or args.routing or args.repair):
        parser.error("请指定专项、--routing 或 --repair")
    unknown = set(args.features) - checks.keys()
    if unknown:
        parser.error("未知专项 " + ", ".join(sorted(unknown)))
    if args.routing:
        routing = (references / "routing.md").read_text(encoding="utf-8")
        items = [line for line in routing.splitlines() if line.startswith("- [ ] ")]
        if not items:
            parser.error("routing.md 缺少布线检查项")
        print("### 布线待办（未读取 PCB，未执行 DRC）")
        print("先填写 references/routing.md 中的网络约束表，按适用范围逐项核对。")
        print("\n".join(items) + "\n")
    if args.repair:
        repair = (references / "repair.md").read_text(encoding="utf-8")
        tasks = [line for line in repair.splitlines() if line.startswith("- [ ] ")]
        if not tasks:
            parser.error("repair.md 缺少整改检查项")
        print("### 整改与复验待办（脚本不修改设计）")
        print("\n".join(tasks) + "\n")
    for key in dict.fromkeys(args.features):
        scope, review, test = checks[key]
        print(f"### {scope}\n- 待核查　{review}\n- 待验证　{test}\n")


if __name__ == "__main__":
    main()
