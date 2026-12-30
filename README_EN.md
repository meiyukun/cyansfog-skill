# Cyansfog Skills

[中文](README.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)

Two independent Codex skills for adapting existing skills to your machine and managing collections.

| Skill | When to use it | Invocation |
| --- | --- | --- |
| [skill-upgrade](skills/skill-upgrade/README.md) | A skill repeatedly picks the wrong runtime, misses dependencies or uses stale paths | Explicit only |
| [skill-pack-installer](skills/skill-pack-installer/README.md) | You want one entry point for a collection of related skills loaded on demand | Automatic or explicit |

## Install

Clone or download this repository, open Codex at its root and send the prompt below. Remove either directory from the prompt to install just one skill.

```text
Install skills/skill-upgrade and skills/skill-pack-installer independently
under the skills directory in CODEX_HOME, defaulting to ~/.codex/skills.
Keep each skill's agents configuration and scripts. Compare any existing
copies and ask before overwriting them.
```

For manual installation, copy each selected directory in full. For example, the installed file should be at `$CODEX_HOME/skills/skill-upgrade/SKILL.md`.

Each skill works independently. The single-entry approach is intended for other collections you manage with the installer.

## Examples

```text
Use $skill-upgrade to check whether my pdf-export skill can find the right Python interpreter and dependencies.
```

```text
Use $skill-pack-installer to install the collection I provided with one entry point covering only its skills/ directory.
```

## Update

Get the latest repository copy and ask Codex to compare it with your installed skills. Update only installed skills and review local customizations before merging.
