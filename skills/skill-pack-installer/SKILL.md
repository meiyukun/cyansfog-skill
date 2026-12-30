---
name: skill-pack-installer
description: 安装或更新多技能合集时使用。
---

默认使用单入口，按需加载。用户另有要求时遵循其要求。

## 安装与更新

安装前比对已有技能和插件的名称、来源及描述。同源优先复用，仅对疑似重叠项读取正文，用新入口描述区分触发场景。未经授权不得覆盖、删除或禁用已有技能。

以 CODEX_HOME（默认 ~/.codex）为根目录。原版 Git 仓库存放于 `skill-packages/<name>/`，仅在 `skills/<name>/SKILL.md` 注册入口。仅快进更新，保留本地修改，不执行未经审查的脚本。

## 按需加载

优先引用上游核心调度文档。若无，从本技能目录运行以下命令生成或刷新索引。限定实际技能目录，排除示例和测试。

```text
python scripts/catalog.py <repo> --scope <技能目录> --index <入口目录>/references/index.md
```

入口模板

```markdown
---
name: <name>
description: 使用 <领域或工具> 时加载相关技能。
---

读取 `<核心文档或索引的绝对路径>`，按需选读专业技能。
```

## 验证

刷新 `skills/list` 排查重复注册，确认合集仅有一个自动调用入口且专业技能可访问。报告版本、技能数及验证结果。
