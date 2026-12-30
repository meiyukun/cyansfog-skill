# Cyansfog Skills

[中文](README.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)

Two independent agent skills for adapting existing skills to your machine and managing collections.

| Skill | When to use it | Invocation |
| --- | --- | --- |
| [skill-upgrade](skills/skill-upgrade/README.md) | A skill repeatedly picks the wrong runtime, misses dependencies or uses stale paths | Explicit only |
| [skill-pack-installer](skills/skill-pack-installer/README.md) | You want one entry point for a collection of related skills loaded on demand | Automatic or explicit |

## Install

Send either prompt to an agent that supports installing skills from GitHub.

**Install all skills**

```text
Install each skill from https://github.com/meiyukun/cyansfog-skill separately. Ask before overwriting existing skills.
```

**Install one skill**

```text
Install only skill-upgrade from https://github.com/meiyukun/cyansfog-skill. Ask before overwriting an existing copy.
```

## Examples

```text
Use $skill-upgrade to check whether my pdf-export skill can find the right Python interpreter and dependencies.
```

```text
Use skill-pack-installer to install the collection in this project's skills directory. Create one entry point for the skills under the collection's skills/ folder.
```

## Update

Ask your agent to compare your installed skills with the latest versions on GitHub. Update only installed skills and review local customizations before merging.
