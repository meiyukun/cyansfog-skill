---
name: skill-upgrade
description: Explicit-invocation-only skill for optimizing any existing skill against the current local environment. Use only when the user explicitly says to use $skill-upgrade, "Skill Upgrade", or asks to upgrade/optimize a named skill. Do not use implicitly for ordinary task execution, troubleshooting, dependency, or environment-error tasks.
---

# Skill Upgrade

## Purpose

Optimize one or more existing skills so their next real invocation succeeds quickly on this machine, with fewer retries caused by missing dependencies, wrong runtimes, stale paths, or inefficient local assumptions.

Do not perform the target task itself unless the user also asks for that. The deliverable is an improved target skill and a concise report of what changed.

## Hard Boundary

Use this skill only after explicit user invocation. Never self-trigger it because another skill failed, because the environment looks unusual, or because a task mentions a file type, tool, library, or dependency.

## Workflow

1. Identify the target skill name(s), optimization goal, and allowed edit scope.
   - If no target skill is named, ask for it.
   - If a target skill appears to be read-only, managed externally, or shared by other environments, do not edit it directly unless the user explicitly approves that scope. Prefer a user-level copy, overlay, or patchable local variant.

2. Inspect the target skill before editing.
   - Read the target `SKILL.md` fully.
   - Read only directly relevant referenced files.
   - Identify the skill's actual repeated failure points: environment discovery, dependency selection, command choice, path assumptions, validation gaps, or over-broad instructions.

3. Probe the local environment only as needed.
   - Run `scripts/probe_local_environment.py --target-skill <name>` from this skill directory when local runtime fit matters.
   - Add `--python-module <module>` and `--executable <command>` for the target skill's domain-specific dependencies.
   - Use any available runtime/dependency discovery tool provided by the host environment, but do not make the upgraded skill depend on a host-specific tool unless that tool is guaranteed to exist for future invocations.

4. Choose the fastest reliable local path.
   - Prefer dependencies already present on this machine over instructions that require fresh installs.
   - Prefer deterministic scripts for fragile repeated workflows.
   - Prefer known-good local runtimes over ambiguous commands such as `python` or `node` when multiple versions exist.
   - On Windows, capture concrete executable paths when they materially reduce future failures.
   - Keep fallback order explicit: primary path, secondary path, last-resort install or manual requirement.
   - If a missing dependency or environment would make the target skill materially faster, more reliable, or closer to its intended behavior, present the tradeoff and ask the user whether to install it before changing the environment.

5. Install optional dependencies only with explicit user confirmation.
   - Ask before installing runtimes, libraries, CLIs, fonts, system packages, browser engines, office suites, or other external dependencies.
   - State what will be installed, why it improves the target skill, where it will be installed when known, and the exact command or installer path when practical.
   - If the user declines, do not install it. Encode the dependency as an optional or last-resort path in the target skill instead.
   - If the user approves, install with the least invasive method that fits the environment and record the final working command, executable path, or import name.
   - After installation, rerun the relevant environment probe and the target skill's representative smoke test before treating the upgrade as complete.

6. Patch the target skill narrowly.
   - Preserve the target skill's original purpose and trigger semantics.
   - Add local-environment fast paths, fallback order, validation commands, and short troubleshooting notes.
   - Add or update scripts only when repeated code or dependency probing would otherwise waste tokens.
   - Avoid broad rewrites, unrelated style changes, and duplicated instructions.
   - Keep examples domain-appropriate; do not make one file type or one tool family the default pattern for unrelated skills.

7. Validate.
   - Run the available skill validator for every modified skill.
   - If scripts were added or changed, run a representative smoke test.
   - If the target skill has a realistic local fixture, test the optimized path once.
   - If a dependency was installed, run the target skill through the path that depends on the new dependency and confirm it succeeds.
   - If validation cannot be run in the current host, state that explicitly and include the exact command a future invocation should run.

8. Report the upgrade.
   - List modified files.
   - State the preferred local execution path now encoded in the skill.
   - State any dependency that was installed, still missing, declined by the user, or intentionally left as fallback.
   - Mention any behavior that remains untested.

## What To Optimize

Look for improvements that reduce future tool calls, dependency retries, and context waste:

- Local runtime selection: exact Python, Node, shell, CLI, package manager, or bundled runtime.
- Dependency availability: importable modules, executable paths, installed versions, and working smoke tests.
- Optional dependency decisions: clear install prompts, explicit user consent, post-install probes, and post-install target-skill smoke tests.
- File-format handling: fastest reliable library or command for the target format.
- Platform assumptions: Windows path quoting, PowerShell syntax, line endings, temp directories, and executable lookup.
- Validation: short commands that prove the target skill's primary path works.
- Progressive disclosure: move long optional details into references; keep `SKILL.md` focused on future execution decisions.
- Reusable scripts: encode fragile or repetitive logic once instead of forcing future invocations to rewrite it.

## Environment Probe

Run the bundled probe from this skill directory:

```powershell
python .\scripts\probe_local_environment.py --target-skill <skill-name>
```

For domain-specific checks:

```powershell
python .\scripts\probe_local_environment.py `
  --target-skill <skill-name> `
  --python-module <module-name> `
  --executable <command-name>
```

Use the JSON output as evidence, not as a replacement for reading the target skill. Patch the target skill with concrete local facts that are stable enough to help future invocations, such as import names, executable paths, runtime versions, and known working smoke-test commands.
