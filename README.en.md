# PCB Design to Fab

[简体中文](README.md) · **English** · [日本語](README.ja.md)

Review a board with Codex from **schematic intent** to **the files your fabricator receives**. Each finding that could hold up a build should identify the affected part or net, show the evidence, explain the impact, and say how to verify a fix.

[Eight-stage workflow](references/PCB_WORKFLOW.md) · [13 review areas](references/checks.md) · [Routing constraints](references/routing.md) · [EasyEDA Pro CLI](references/lceda.md) · [Deliverables](references/release.md)

## Design a board from a prompt

Copy this paragraph into Codex and replace the bracketed text. Omit irrelevant details, mark unknowns as “TBD” and write “please choose” for decisions you want to delegate.

~~~text
$pcb-design-to-fab Use [EDA tool] to design [board name] for [application]. It must [functions, inputs and outputs]. Supply [voltage range], support [continuous current, peak current and duration per load] and provide [interfaces, counts, logic levels and protocols]. Use [required parts or please choose]. Meet [outline, mounting holes and connector positions] and [layers, copper weight, assembly method and budget]. Refer to [attachments or paths], preserve [fixed requirements] and follow the existing rules. Create a separate editable project, select parts, draw the schematic, place and route the PCB, add copper pours and silkscreen, run ERC and DRC and compare the netlists pin by pin. Fix issues and recheck. Deliver the editable project, full BOM and a short report. Mark unverified work for review only. Do not order or pay.
~~~

## DRC passed. Can we order prototypes?

Consider a controller with three loads behind one power connector. The layout has no unrouted nets or clearance violations. How much current flows through the shared contact when all three loads run together?

| Example review | Finding |
| --- | --- |
| Location | J3 pin 2, upstream of all three branches |
| Calculation | Each load draws 1.2 A continuously. Together they draw 3.6 A |
| Risk | Assuming a 3 A contact rating under the operating conditions, the load exceeds the rating by 20%. Wider downstream copper cannot reduce the current through that contact |
| Decision | **Hold the order.** Select a compatible connector, terminals, and harness, or split the feed before the connector |
| Verification | Check derating curves, peak loads, and protection coordination before fabrication. Measure contact voltage drop and temperature rise under controlled load on the first article |

This is a worked example. For a real board, record part numbers, datasheet pages, and test conditions. Keep calculations separate from measurements. See [power and protection](references/power.md).

## Run your first review

Run this in PowerShell or Bash to install the skill in your user directory. If the directory already exists, check for local changes before updating it.

Prefer horizontal and vertical runs with short 45° chamfers. Review added length and document exceptions for critical nets.

~~~sh
git clone https://github.com/3119333124-sys/pcb-design-to-fab.git "$HOME/.codex/skills/pcb-design-to-fab"
~~~

Reload Codex skills and start a session in your **hardware project**. Adapt this prompt to your revision, paths, and operating conditions.

> Use $pcb-design-to-fab for a read-only review of Rev B. The schematic and PCB are in hardware/ and the fabricator’s stackup is in fab/. The board has USB-C power, Bluetooth, and a low-level analog input. Confirm that the files belong to the same revision. Review power negotiation, antenna clearance, and the ADC return path during radio transmission. Rank findings by risk and include reference designators, evidence, and retest steps. List missing evidence separately. Answer in English. Do not edit the design or place an order.

Bring the native design files and libraries, fabrication limits, pinouts, worst-case loads, and assembly method. With only PDFs or Gerbers, ask for a partial review that identifies what still requires source files or bench measurements.

## Choose the deliverable

| Task | Scope to specify | Expected output |
| --- | --- | --- |
| Board revision | Preserve the outline, mounting holes, and firmware pin assignments | Editable copy, change summary, and repeat checks for affected circuits |
| EDA migration | Compare pins, layer mapping, footprints, rules, and intentional no-connects | Target project and discrepancy report |
| Prototype review | Check the saved revision, ERC, DRC, netlists, copper, drills, and solder mask | Build recommendation, blockers, and acceptance criteria |
| Manufacturing | Specify bare boards, hand assembly, or contract assembly. Identify do-not-populate parts | Approved fabrication files plus BOM and placement data where required |

Keep evidence in the project's `REPORT/` directory. Unapproved revisions stay in review. Uploads, orders, and payments each require appropriate authorization.

## Combine checks by circuit

Select the areas that match the actual signal and power paths, then review how the circuits interact.

| Design | Checklist keys | Question to investigate |
| --- | --- | --- |
| Wireless sensor | `digital` `analog` `rf` `battery` | Can a transmit burst corrupt a reading or disrupt startup on a low battery? |
| USB audio interface | `usb-power` `audio` `converter` | Can hot-plugging or a supply transition cause backfeeding or an audible pop? |
| Industrial drive | `fieldbus` `isolation` `drive` | Where do bus surge currents and regenerative motor currents return? |
| High-speed rigid-flex board | `highspeed` `mechanical` `special-fab` | Do the connector and bend region preserve the reference plane and mechanical clearance? |

<details>
<summary><strong>Optional tools · Print a checklist and track input changes</strong></summary>

Run these commands from the skill repository root with Python 3.9+ and the standard library. Replace the paths with two existing directories. Use `project` for review records and `original` for the source snapshot to monitor.

~~~sh
python scripts/checks.py digital analog rf battery
python scripts/checks.py --routing --repair highspeed converter
python scripts/baseline.py init "./project" "./original"
python scripts/baseline.py check "./project"
~~~

[Repair and recheck](references/repair.md) covers authorized fixes. `--repair` prints a checklist. The agent edits a separate copy in the EDA tool.

- [checks.py](scripts/checks.py) prints design checks and first-article tests. It does not inspect a PCB file. Use `--routing` alone or with review areas to print the routing checklist in Chinese. Run DRC in the EDA tool.
- [baseline.py](scripts/baseline.py) with `init` creates `REPORT/pcb-inputs.json` and `REPORT/执行记录.md`. It stops if either file exists. Review the manifest before sharing it, as it contains absolute local paths.
- `check` compares the inputs against the original SHA-256 hashes. Exit code 0 means they match. For any other result, inspect the changes or error before relying on earlier checks.

</details>

The [skill instructions](SKILL.md), guides, and script output are in Chinese. You can request an English report. The workflow applies to EasyEDA Pro, Altium Designer, and KiCad projects. The included CLI guide covers EasyEDA Pro. Editing and native ERC or DRC depend on locally available tools, versions, and permissions.
