# PCB design to fabrication

[简体中文](README.md) · **English** · [日本語](README.ja.md)

This Codex skill combines 13 review areas according to the circuits on your board. It covers requirements, part selection, schematics, placement, routing, manufacturing checks, and first-article testing. The skill instructions, reference guides, and checklist output are in Chinese.

## Getting started

Place this repository in your Codex skills directory as `pcb-design-to-fab`, for example at `~/.codex/skills/pcb-design-to-fab/`. Reload skills and try this prompt.

> Use $pcb-design-to-fab to review this wireless sensor board. Check the antenna layout, analog sampling, and standby current. Keep the evidence in the project and give me a short report in English.

## Command-line tools

Run these commands from the repository root with Python 3.9 or later. Both scripts use only the standard library.

~~~sh
python scripts/checks.py digital analog rf battery
python scripts/baseline.py init "./project" "./original"
python scripts/baseline.py check "./project"
~~~

Replace `./project` and `./original` with an existing project directory and a separate, read-only input directory. The first command prints a review checklist. The second records SHA-256 hashes and creates a review log in the project's `REPORT` directory. It stops if a record already exists. The last command reports changes to the inputs.

See the [eight-stage workflow](references/PCB_WORKFLOW.md) and [review areas](references/checks.md). Editing boards and running ERC or DRC require compatible EDA software. A checklist and matching hashes alone cannot establish fabrication readiness. Deliverables are kept small by default. Uploads, orders, and payments require user authorization.
