# Cyansfog Skills

[English](README_EN.md) · [更新日志](CHANGELOG.md) · [MIT 许可](LICENSE)

两个可以独立安装的 Codex 技能，分别用于优化已有技能和管理多技能合集。

| 技能 | 什么时候用 | 触发方式 |
| --- | --- | --- |
| [skill-upgrade](skills/skill-upgrade/README.md) | 某个技能经常找错解释器、缺依赖或引用过期路径 | 仅在明确要求时调用 |
| [skill-pack-installer](skills/skill-pack-installer/README.md) | 希望把一组相关技能装成一个入口，使用时再加载具体内容 | 可自动或手动调用 |

## 安装

下载或克隆仓库后，在仓库根目录打开 Codex，发送以下提示词。只需要其中一个技能时，保留对应目录即可。

```text
请将 skills/skill-upgrade 和 skills/skill-pack-installer 分别安装到
CODEX_HOME 下的 skills 目录。若未设置 CODEX_HOME，使用 ~/.codex。
保留各自的 agents 配置和脚本。遇到同名技能先比较差异，未经确认不要覆盖。
```

也可以手动复制所需的完整子目录。以 skill-upgrade 为例，安装后的路径应为
`$CODEX_HOME/skills/skill-upgrade/SKILL.md`。

两个技能可以分别使用。只有在管理其他多技能合集时，才需要考虑单入口模式。

## 使用

```text
用 $skill-upgrade 优化我的 pdf-export 技能，检查它能否找到正确的 Python 和依赖。
```

```text
用 $skill-pack-installer 安装我提供的技能合集，只为 skills/ 下的技能创建一个入口。
```

## 更新

获取新版仓库后，让 Codex 比较仓库与已安装目录，只更新已安装的技能。若有本地定制，先查看差异再决定如何合并。
