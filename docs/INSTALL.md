# Install Like Rich

This guide is for Claude Code and Codex users who want to install the public `like-rich` skill from GitHub.

## Quick Start

1. Install the skill into your agent's local skills folder.
2. Restart the agent.
3. Invoke `$like-rich` in a prompt.

## Requirements

- Git.
- Claude Code or Codex.
- Network access to clone `https://github.com/suhanlee/like-rich`.

## Install - Claude Code

Open Claude Code and paste this. Claude does the rest.

> Install like-rich: run **`git clone --single-branch --depth 1 https://github.com/suhanlee/like-rich.git ~/.claude/skills/like-rich`** then restart Claude Code. After restart, use `$like-rich` to screen stocks, calculate fair value, compare investor mental models, and write sourced investment research reports.

Manual command:

```bash
git clone --single-branch --depth 1 https://github.com/suhanlee/like-rich.git ~/.claude/skills/like-rich
```

Verify:

```bash
cat ~/.claude/skills/like-rich/VERSION
test -f ~/.claude/skills/like-rich/SKILL.md
```

## Install - Codex

Open Codex and paste this. Codex does the rest.

> Install like-rich: run **`git clone --single-branch --depth 1 https://github.com/suhanlee/like-rich.git ~/.codex/skills/like-rich`** then restart Codex. After restart, use `$like-rich` to screen stocks, calculate fair value, compare investor mental models, and write sourced investment research reports.

Manual command:

```bash
git clone --single-branch --depth 1 https://github.com/suhanlee/like-rich.git ~/.codex/skills/like-rich
```

Verify:

```bash
cat ~/.codex/skills/like-rich/VERSION
test -f ~/.codex/skills/like-rich/SKILL.md
```

## Install for Both Claude Code and Codex

```bash
git clone --single-branch --depth 1 https://github.com/suhanlee/like-rich.git ~/.claude/skills/like-rich
git clone --single-branch --depth 1 https://github.com/suhanlee/like-rich.git ~/.codex/skills/like-rich
```

Restart both apps after installing.

## Update

Claude Code:

```bash
cd ~/.claude/skills/like-rich && git pull
```

Codex:

```bash
cd ~/.codex/skills/like-rich && git pull
```

Restart the app after updating so it reloads skill metadata.

## Local Development Install

If you cloned or edited the project somewhere else and want live local edits to apply immediately, use a symlink instead of cloning into the skills folder.

Claude Code:

```bash
ln -s /path/to/like-rich-skill ~/.claude/skills/like-rich
```

Codex:

```bash
ln -s /path/to/like-rich-skill ~/.codex/skills/like-rich
```

If a previous install exists, move it aside first:

```bash
mv ~/.claude/skills/like-rich ~/.claude/skills/like-rich.backup
mv ~/.codex/skills/like-rich ~/.codex/skills/like-rich.backup
```

Only move paths you intentionally installed as `like-rich`.

## First Prompts

```text
$like-rich Find 20 undervalued Korean stocks that may compound over the long term.
```

```text
$like-rich Analyze Samsung Electronics using Buffett, Graham, Soros, and Simons lenses.
```

## Troubleshooting

**Skill not showing up?** Restart Claude Code or Codex after installation.

**The skill path exists but does not update?** If you cloned into the skills folder, run `git pull` inside that folder. If you symlinked a local project, update the source project.

**Codex or Claude reports an invalid skill?** Run `cat ~/.codex/skills/like-rich/SKILL.md` or `cat ~/.claude/skills/like-rich/SKILL.md` and verify the file starts with YAML frontmatter containing `name: like-rich`.

**Need Korean docs?** See [Korean installation guide](INSTALL_KO.md) and [Korean user guide](README_KO.md).
