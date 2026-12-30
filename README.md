# Cyansfog Skills

[English](README_EN.md) · [更新日志](CHANGELOG.md) · [MIT 许可](LICENSE)

两个可以独立安装的 Agent 技能，分别用于优化已有技能和管理多技能合集。

| 技能 | 什么时候用 | 触发方式 |
| --- | --- | --- |
| [skill-upgrade](skills/skill-upgrade/README.md) | 某个技能经常找错解释器、缺依赖或引用过期路径 | 仅在明确要求时调用 |
| [skill-pack-installer](skills/skill-pack-installer/README.md) | 希望把一组相关技能装成一个入口，使用时再加载具体内容 | 可自动或手动调用 |

## 安装

将下面任一提示词发给支持从 GitHub 安装技能的 Agent 即可。

**安装全部技能**

```text
请从 https://github.com/meiyukun/cyansfog-skill 分别安装所有技能，覆盖已有技能前先征得我的同意。
```

**只安装一个技能**

```text
请从 https://github.com/meiyukun/cyansfog-skill 只安装 skill-upgrade，覆盖已有版本前先征得我的同意。
```

## 使用

```text
用 $skill-upgrade 优化我的 pdf-export 技能，检查它能否找到正确的 Python 和依赖。
```

```text
用 skill-pack-installer 将我提供的技能合集安装到当前项目的技能目录，只为合集内 skills/ 下的技能创建一个入口。
```

## 更新

让 Agent 比较 GitHub 仓库与本地版本，只更新已安装的技能。若有本地定制，先查看差异再决定如何合并。
