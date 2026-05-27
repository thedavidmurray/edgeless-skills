# Edgeless Skills

Canonical shared skill repository for Edgeless Labs agents using [Hermes Agent](https://hermes-agent.nousresearch.com/docs/).

Skills follow the [agentskills.io](https://agentskills.io) standard: YAML frontmatter + markdown body.

## Install

Symlink this repository into your Hermes profile so skills are available across sessions:

```bash
# Clone (or pull) the canonical repo
mkdir -p ~/claude-projects
cd ~/claude-projects
git clone https://github.com/edgeless-ai/edgeless-skills.git

# Symlink into your Hermes profile skills directory
# (replace <profile> with your agent profile, e.g., beau, david, default)
ln -s ~/claude-projects/edgeless-skills/skills/* ~/.hermes/profiles/<profile>/skills/

# Or symlink the entire repo for auto-updates
ln -s ~/claude-projects/edgeless-skills/skills ~/.hermes/profiles/<profile>/edgeless-skills
```

After symlinking, restart Hermes or run `hermes skills check` to pick up new skills.

## Repository Structure

```
edgeless-skills/
├── skills/
│   ├── david-ops/
│   │   ├── deep-technology-research/
│   │   ├── dispatch-handoff/
│   │   ├── system-health/
│   │   └── telegram-ops-alerting/
│   └── autonomous-ai-agents/
│       └── hermes-agent/
├── scripts/
│   └── validate.py          # CI + local validation
├── .github/workflows/
│   └── ci.yml               # GitHub Actions CI
└── README.md
```

- **Category subdirectories** keep skills organized by domain (`david-ops`, `autonomous-ai-agents`, `research`, `software-development`, etc.).
- **Each skill lives in its own directory** containing a single `SKILL.md` file.

## Contribution Guide

### Adding a New Skill

1. **Create a directory** under the appropriate category:
   ```bash
   mkdir -p skills/<category>/my-new-skill
   ```

2. **Write `SKILL.md`** with valid YAML frontmatter:
   ```markdown
   ---
   name: my-new-skill
   version: 1.0.0
   description: "What this skill does and when to use it"
   category: <category>
   ---

   # My New Skill

   ## Purpose
   ...
   ```

3. **Validate locally** before pushing:
   ```bash
   python scripts/validate.py
   ```

4. **Open a pull request** — CI will run the same validation.

### Updating an Existing Skill

- Bump the `version` field in frontmatter when making meaningful changes.
- Keep the `updated` field current if your frontmatter includes it.
- Do not rename the skill `name` field without discussion — it breaks agent references.

### Validation Rules

Every `SKILL.md` must satisfy the following. CI will reject anything that fails.

| Rule | Requirement |
|------|-------------|
| **Frontmatter delimiters** | Must open with `---` and close with `---` |
| **Valid YAML** | Frontmatter must parse with `yaml.safe_load` |
| **Required fields** | `name`, `version`, `description` — all strings, all non-empty |
| **Markdown body** | Must exist after the frontmatter closing delimiter |
| **File naming** | Must be named exactly `SKILL.md` |

### Naming Conventions

- **Skill directory**: kebab-case, descriptive (`deep-technology-research`)
- **Skill `name` field**: match the directory name exactly
- **Category directories**: kebab-case, broad domain (`david-ops`, `software-development`)

## Seeded Skills

| Skill | Category | Description |
|-------|----------|-------------|
| `deep-technology-research` | `david-ops` | Deep OSS repo research and strategic tech selection |
| `dispatch-handoff` | `david-ops` | Standardized work handoffs between Hermes and COO |
| `system-health` | `david-ops` | Infrastructure health checks and alerting |
| `telegram-ops-alerting` | `david-ops` | Telegram alert formatting and rate limiting |
| `hermes-agent` | `autonomous-ai-agents` | Complete Hermes Agent CLI and configuration guide |
| `soul-extraction` | `research` | Build a SOUL.md persona/voice profile from public social profiles |

## License

MIT — Edgeless Labs
