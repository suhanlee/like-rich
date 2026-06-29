# Like Rich Skill

`like-rich` is a Codex and Claude skill for investment research. It screens, compares, values, and reports on investment candidates using style-inspired mental models from Warren Buffett, Charlie Munger, Bill Ackman, George Soros, Jim Rogers, Benjamin Graham, Philip Fisher, John Paulson, Jesse Livermore, and Jim Simons.

This skill is for research support only. It does not provide personalized investment advice, trading signals, guarantees, or claims that any named investor would buy or sell a security.

## Languages

English is the default documentation and output language. Korean is supported through separate localized pages instead of side-by-side bilingual text on the same page:

- [Korean user guide](docs/README_KO.md)
- [Korean installation guide](docs/INSTALL_KO.md)
- [Korean mental-model guide](docs/GREAT_INVESTOR_MENTAL_MODELS_KO.md)

When a user asks in Korean or explicitly requests Korean output, the skill should answer in Korean while keeping source citations, calculations, and uncertainty standards intact.

## What It Does

- Builds ranked stock candidate lists with current price, fair or intrinsic value, buy-below price, upside/downside, score, thesis, and risk.
- Applies primary, secondary, and opposing investor mental-model lenses.
- Supports long-term compounder, deep value, special situation, macro/reflexive, trend/risk, and quant sanity-check analysis.
- Produces structured investment research reports with evidence, assumptions, risks, and falsification triggers.
- Supports English and Korean prompts.

## Skill Structure

```text
like-rich-skill/
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── great-investor-mental-models.md
│   ├── investor-mental-models.md
│   ├── evaluation-framework.md
│   ├── valuation-playbooks.md
│   ├── data-source-guide.md
│   ├── report-writing-guide.md
│   └── risk-red-flags.md
├── docs/
│   ├── README_KO.md
│   └── GREAT_INVESTOR_MENTAL_MODELS_KO.md
├── scripts/
│   ├── score_candidates.py
│   ├── build_report_from_cards.py
│   └── validate_sources.py
├── templates/
└── examples/
```

## Quick Start

1. Install `like-rich` for Claude Code or Codex. See [Install - 30 seconds](#install---30-seconds).
2. Restart your agent so it reloads local skills.
3. Ask for a sourced investment screen or report.
4. Check current prices, valuation assumptions, and risk notes before using the result.

## Install - 30 seconds

**Requirements:** [Git](https://git-scm.com/) and either Claude Code or Codex.

Full guide: [Install for Claude and Codex](docs/INSTALL.md)

### Claude Code

Open Claude Code and paste this. Claude does the rest.

> Install like-rich: run **`git clone --single-branch --depth 1 https://github.com/suhanlee/like-rich.git ~/.claude/skills/like-rich`** then restart Claude Code. After restart, use `$like-rich` to screen stocks, value candidates, compare investor mental models, or write investment research reports.

### Codex

Open Codex and paste this. Codex does the rest.

> Install like-rich: run **`git clone --single-branch --depth 1 https://github.com/suhanlee/like-rich.git ~/.codex/skills/like-rich`** then restart Codex. After restart, use `$like-rich` to screen stocks, value candidates, compare investor mental models, or write investment research reports.

### Update

If you already installed the skill, pull the latest version:

```bash
cd ~/.claude/skills/like-rich && git pull
```

```bash
cd ~/.codex/skills/like-rich && git pull
```

### Local Development Install

If you are editing the skill locally, use symlinks so changes are reflected immediately:

Codex:

```bash
ln -s /path/to/like-rich-skill ~/.codex/skills/like-rich
```

Claude:

```bash
ln -s /path/to/like-rich-skill ~/.claude/skills/like-rich
```

Restart Codex or Claude after installing or updating.

## Example Prompts

```text
$like-rich Find 20 undervalued Korean stocks that may compound over the long term.
```

```text
$like-rich Analyze Samsung Electronics using Buffett, Graham, Soros, and Simons lenses.
```

## Validation

Run the sample scoring and report checks:

```bash
./scripts/score_candidates.py examples/sample_company_cards.json --format markdown
./scripts/build_report_from_cards.py examples/sample_company_cards.json --title "Sample Like Rich Report"
./scripts/validate_sources.py examples/sample_company_cards.json
```

## Version

Current version: `0.1.0.2`

See [CHANGELOG.md](CHANGELOG.md).
