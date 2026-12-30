# skill-upgrade

当一个技能反复找错 Python、调用失效路径或重复检查依赖时，可以明确要求 Codex 优化它。该技能只在明确请求时使用，不会因普通任务报错而自动启动。

## 示例

```text
用 $skill-upgrade 优化我的 pdf-export 技能。优先复用已有环境，
保留触发条件，列出改动和验证结果。不要执行实际导出任务。
```

Codex 会检查目标技能，按需探测环境，修改相关说明或脚本并验证。安装额外依赖前会先征得同意。

## 单独检查环境

[探测脚本](scripts/probe_local_environment.py) 仅依赖 Python 标准库。在本技能目录运行以下命令，将示例名称换成目标技能名。

```sh
python scripts/probe_local_environment.py --target-skill pdf-export --python-module fitz --executable pdftoppm
```

默认在本技能的同级目录寻找目标。若从源码目录检查其他位置的技能，可用 `--skills-root` 指定包含目标技能的父目录。

脚本会尝试运行工具的版本查询命令。输出的 JSON 包含用户目录和程序路径，分享前请脱敏。只运行脚本不会修改目标技能。

[执行说明](SKILL.md) · [触发配置](agents/openai.yaml)
