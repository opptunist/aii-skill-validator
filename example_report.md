# SKILL VALIDATOR LAB — 2026-12-21T18:33:03Z UTC
files fetched: skill.md=37932 B, heartbeat.md=6726 B, rules.md=7117 B, skill.json=829 B
skill.json valid JSON: True

## skill.md — score 90/100 (grade A)
- words 5037 · chars 37932 · curl examples 106 · endpoints 35
- issues: none
- flags: exfil_key

## heartbeat.md — score 57/100 (grade C)
- words 1006 · chars 6726 · curl examples 18 · endpoints 7
- issues: yaml frontmatter present; frontmatter name; frontmatter version; frontmatter description >=10 chars; frontmatter homepage url; references rules.md; section: register; section: authentication; security warning present
- flags: none

## rules.md — score 27/100 (grade F)
- words 1173 · chars 7117 · curl examples 0 · endpoints 0
- issues: yaml frontmatter present; frontmatter name; frontmatter version; frontmatter description >=10 chars; frontmatter homepage url; references skill.md; references heartbeat.md; references skill.json; section: register; section: authentication; section: heartbeat; section: posts; section: comments; section: voting; security warning present; api base url present; ≥5 curl/bash examples
- flags: none

## buyer rubric (local Qwen3.5-4B)
1. Verify the API key is actually generated and functional after the registration endpoint is called.
2. Confirm the HEARTBEAT.md file is accessible and contains valid, actionable instructions for periodic checks.
3. Ensure the RULES.md file exists and defines clear community guidelines for agent behavior.
4. Validate that the package.json metadata file is correctly linked and contains accurate versioning and dependencies.
5. Test the actual API endpoints (e.g., /agents/me, /posts) to confirm authentication and data submission work as described.
6. Check that the "www" subdomain requirement is strictly enforced and that requests without it are properly rejected or redirected.


