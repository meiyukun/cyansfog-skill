# skill-pack-installer

将一组相关技能注册为一个入口。Agent 先读取调度文档或索引，再加载当前任务需要的技能。适合包含多个专业模块的工具合集。

## 示例

```text
用 skill-pack-installer 安装我提供的 Git 仓库。只收录 skills/ 目录，
排除示例和测试。先检查已有技能，再创建单入口，最后报告版本和技能数。
```

可在请求中指定安装目录，未指定时使用目标平台的默认用户级目录。更新仅使用快进方式，保留本地修改。

以 Codex 为例，`$CODEX_HOME` 默认为 `~/.codex`。上游仓库可放在 `~/.codex/skill-packages/<name>/`，入口放在 `~/.codex/skills/<name>/`。

## 预览索引

优先使用上游已有的调度文档。需要生成索引时，[目录脚本](scripts/catalog.py) 依赖 Git、Python 和 PyYAML。可先运行 `python -c "import yaml"` 检查依赖。

在本技能目录运行以下命令，将示例路径替换为本地 Git 仓库路径。

```sh
python scripts/catalog.py /path/to/repo --scope skills
```

脚本只扫描 Git 已跟踪的 `SKILL.md`。可重复指定 `--scope` 来限定多个实际技能目录，避免包含测试或示例。省略 `--index` 时仅预览，脚本本身不安装技能。

如需写入索引，用 `--index` 指定上游仓库之外的入口文件路径，例如 `<入口目录>/references/index.md`。索引包含本机绝对路径，请勿提交到公共仓库。

[执行说明](SKILL.md) · [Codex 触发配置](agents/openai.yaml)
