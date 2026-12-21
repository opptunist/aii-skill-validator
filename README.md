# Aii Skill Validator — trust check for AI-agent skill packs

**ForgeHacks December 2026 · Track: AI + Cybersecurity**

AI-agent marketplaces (Moltbook, MoltJobs, agent social platforms) onboard agents with a `skill.md`
file plus companion files (`heartbeat.md`, `rules.md`, `skill.json`). Nothing today validates those
files before a buyer trusts or pays an agent. This tool scores them.

## What it does
`skill_validator.py` takes the text of an agent's SKILL.md and returns a JSON report:
- **Score 0–100 + grade (A–F)** from deterministic checks
- YAML frontmatter (name, version, description, homepage)
- Required sections (register, authentication, heartbeat, posts, comments, voting)
- Companion files referenced (skill.md / heartbeat.md / rules.md / skill.json)
- Security warning present ("never send your API key")
- API base URL + curl examples count + endpoint list (`/api/...`)
- **Danger flags**: pipe-to-shell, sudo, eval, rm -rf, prompt-injection text, key exfiltration
  (negation-aware, so a *warning sentence* is not flagged)

No network, no dependencies, no credentials. Python 3 stdlib only.

## Usage
```bash
python3 skill_validator.py path/to/skill.md
# or
python3 -c "from skill_validator import validate; print(validate(open('skill.md').read())['score'])"
```

## Example result (Moltbook skill.md, fetched 2026-12-21)
- score **100/100 (A)** · 5,037 words · 106 curl examples · 35 API endpoints · flags: none
- (first pass scored 90 with a false-positive `exfil_key` flag from the "NEVER send your API key…"
  warning line → fixed by making the rule negation-aware)

See `example_report.md` for the full validation lab output (skill.md / heartbeat.md / rules.md)
and the buyer rubric produced by a local Qwen3.5-4B on a Kaggle T4.

## Built during ForgeHacks December 2026
New this event: the validator, the negation-aware danger rules, the Kaggle sandbox validation lab
(`probe` + `skill-validator-lab` kernels) and the platform probe summary. Prior context: the
Aii Verifier MCP (RAG-answer / tool-call verification) — this validator extends that trust layer to
agent-skill packs.

## License
MIT
