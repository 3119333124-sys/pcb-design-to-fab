# PCB 设计到打板

**简体中文** · [English](README.en.md) · [日本語](README.ja.md)

面向 Codex 的中文硬件设计技能。根据项目功能组合 13 类专项检查，从需求和器件选型开始，覆盖原理图、布局布线、制造复核和首件验证。

## 使用

将仓库目录命名为 `pcb-design-to-fab`，放在 Codex 的技能目录中，例如 `~/.codex/skills/pcb-design-to-fab/`。重新加载技能后可以这样使用。

> 使用 $pcb-design-to-fab 检查这块无线传感器板。重点核对射频、模拟采样和待机功耗，保留检查记录，只交付一份评审结论。

## 辅助工具

在仓库根目录使用 Python 3.9 或更高版本。脚本仅依赖标准库。

~~~sh
python scripts/checks.py digital analog rf battery
python scripts/baseline.py init "./project" "./original"
python scripts/baseline.py check "./project"
~~~

将 `./project` 和 `./original` 替换为已存在的项目目录和独立的原始输入目录。原始输入应保持只读。初始化会在项目的 `REPORT` 下记录哈希并生成执行记录，遇到已有记录会停止。检查会报告输入变化。

详见 [八阶段流程](references/PCB_WORKFLOW.md) 和 [专项检查表](references/checks.md)。实际编辑与 ERC、DRC 需要相应 EDA 软件。检查提纲和输入哈希不能证明电路通过验收。技能默认精简交付，外部上传、下单和付款按用户授权执行。
