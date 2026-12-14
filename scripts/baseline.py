"""Initialize an audit record or check a PCB project's immutable input files."""
import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path


def snapshot(inputs, report):
    hashes = {}
    for source in inputs:
        if not source.exists():
            raise FileNotFoundError(source)
        files = [source] if source.is_file() else sorted(source.rglob("*"))
        count = 0
        for path in files:
            if not path.is_file() or path.is_symlink() or report in path.resolve().parents:
                continue
            digest = hashlib.sha256()
            with path.open("rb") as stream:
                for block in iter(lambda: stream.read(1048576), b""):
                    digest.update(block)
            hashes[str(path)] = digest.hexdigest()
            count += 1
        if not count:
            raise ValueError(f"无可核验输入文件 {source}")
    return hashes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["init", "check"])
    parser.add_argument("project", type=Path)
    parser.add_argument("inputs", type=Path, nargs="*")
    args = parser.parse_args()
    project = args.project.resolve(strict=True)
    report = project / "REPORT"
    manifest = report / "pcb-inputs.json"
    record = report / "执行记录.md"
    if not project.is_dir() or report.is_symlink():
        parser.error("请选择实际项目目录和普通 REPORT 目录")
    if args.mode == "init":
        if not args.inputs or manifest.exists() or record.exists():
            parser.error("请指定输入，已有记录时请保留原记录并使用独立版本目录")
        inputs = [source.resolve(strict=True) for source in args.inputs]
        hashes = snapshot(inputs, report)
        workflow = Path(__file__).resolve().parents[1] / "references" / "PCB_WORKFLOW.md"
        body = workflow.read_text(encoding="utf-8-sig")
        template = body.partition("## 执行记录模板")[2].strip()
        if not template:
            parser.error("流程文件缺少执行记录模板")
        stamp = datetime.now().astimezone().isoformat(timespec="seconds")
        metadata = dict(created=stamp, inputs=list(map(str, inputs)), sha256=hashes)
        report.mkdir(exist_ok=True)
        with manifest.open("x", encoding="utf-8") as stream:
            json.dump(metadata, stream, ensure_ascii=False, indent=2)
        with record.open("x", encoding="utf-8") as stream:
            stream.write(f"# {project.name} 执行记录\n\n{stamp} · 输入见 pcb-inputs.json\n\n{template}\n")
        print(record)
        return 0
    if args.inputs:
        parser.error("check 只使用初始清单")
    metadata = json.loads(manifest.read_text(encoding="utf-8"))
    before = metadata["sha256"]
    if not before or not metadata["inputs"]:
        parser.error("输入清单为空")
    after = snapshot([Path(source) for source in metadata["inputs"]], report)
    changed = sorted(key for key in before.keys() | after.keys() if before.get(key) != after.get(key))
    for key in changed:
        action = "新增" if key not in before else "删除" if key not in after else "变化"
        print(action, key)
    print(f"输入文件 {len(after)} 个，差异 {len(changed)} 个")
    return int(bool(changed))


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError) as error:
        raise SystemExit(f"无法核验基线，需复核输入和清单。{error}")

