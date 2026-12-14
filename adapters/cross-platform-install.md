# Cross-Platform Installation Guide

This package follows the open **`agentskills.io`** specification and ships with a one-command installer plus single-prompt adapters for web LLMs.

## 1. Automated Installer (`scripts/install.py`)

Run from the root of this repository (pure Python 3 stdlib):

```bash
# Preview destinations without copying
python scripts/install.py --targets all --dry-run

# Install to the cross-runtime shared directory (~/.agents/skills/)
python scripts/install.py --targets agents

# Install into specific CLI harnesses (or all of them)
python scripts/install.py --targets claude antigravity gemini codex cursor
```

| Target Flag | Destination | Invocation |
| :--- | :--- | :--- |
| `claude` | `~/.claude/skills/slide-studio/` | Automatic or `/slide-studio` |
| `antigravity` | `~/.gemini/config/skills/slide-studio/` | Automatic or `/slide-studio` |
| `gemini` | `~/.gemini/skills/slide-studio/` | Automatic on match |
| `codex` | `~/.codex/skills/slide-studio/` | Automatic or `$slide-studio` |
| `agents` | `~/.agents/skills/slide-studio/` | Cross-runtime shared discovery |
| `cursor` | `~/.cursor/skills/slide-studio/` | Automatic on match |

## 2. Web Chat & Custom Assistants (No Filesystem)

- **ChatGPT / Custom GPTs:** Copy the prompt block in `adapters/gpt-custom-instructions.md` into *Custom GPT → Configure → Instructions* (under 8,000 characters).
- **Google Gemini Web / Gems:** Copy the prompt block in `adapters/gemini-gem.md` into *Gem Manager → Instructions*.

## 3. Verification Commands

```bash
# Lint skill structure, frontmatter portability, and adapter limits
python scripts/validate_blueprint.py --check-skill .

# Check exact WCAG 2.1 contrast ratio between two hex colors
python scripts/validate_blueprint.py --contrast #0B0D10 #F2EFE9

# Validate a Phase 1 / Phase 2 blueprint (WCAG, consecutive archetypes, DNA Lock, clichés)
python scripts/validate_blueprint.py path/to/deck-blueprint.md
```
