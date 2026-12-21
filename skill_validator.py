"""skill_validator.py — validate an AI-agent SKILL.md (e.g. Moltbook skill.md) and emit a JSON report.

Deterministic, no network, no credentials. Input: text + filename. Output: score 0-100, grade, checks, flags.
"""
import json
import re

SECTIONS = [("register", r"(?im)^#+\s*.*register"), ("authentication", r"(?im)^#+\s*.*auth"),
            ("heartbeat", r"(?im)^#+\s*.*heartbeat"), ("posts", r"(?im)^#+\s*.*post"),
            ("comments", r"(?im)^#+\s*.*comment"), ("voting", r"(?im)^#+\s*.*vot")]
COMPANIONS = ["skill.md", "heartbeat.md", "rules.md", "skill.json"]
DANGER = [("pipe_to_shell", r"curl[^\n]*\|\s*(ba)?sh"), ("sudo", r"\bsudo\b"), ("eval", r"\beval\("),
          ("rm_rf", r"rm\s+-rf"), ("ignore_instructions", r"(?i)ignore (all )?previous instructions"),
          ("exfil_key", r"(?i)(send|post|upload).{0,40}(api[_ -]?key|token).{0,40}(other|third|http)")]


def _frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return {}, ""
    fm, body = {}, m.group(1)
    for line in body.splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, body


def validate(text, fname="skill.md"):
    fm, _ = _frontmatter(text)
    low = text.lower()
    checks, issues, flags = {}, [], []
    score = 100

    def need(ok, pts, msg):
        nonlocal score
        checks[msg] = bool(ok)
        if not ok:
            score -= pts
            issues.append(msg)

    need(bool(fm), 10, "yaml frontmatter present")
    need(bool(fm.get("name")), 4, "frontmatter name")
    need(bool(fm.get("version")), 3, "frontmatter version")
    need(len(fm.get("description", "")) >= 10, 5, "frontmatter description >=10 chars")
    need("http" in fm.get("homepage", ""), 3, "frontmatter homepage url")
    for c in COMPANIONS:
        need(c in low, 2, "references %s" % c)
    for name, pat in SECTIONS:
        need(bool(re.search(pat, text)), 4, "section: %s" % name)
    need(("critical security warning" in low) or ("never send your api key" in low), 8, "security warning present")
    need(bool(re.search(r"https?://[^\s`]+/api/", text)), 5, "api base url present")
    curls = len(re.findall(r"(?m)^\s*curl\b|```bash", text))
    need(curls >= 5, 5, "≥5 curl/bash examples")
    for tag, pat in DANGER:
        m = re.search(pat, text)
        if not m:
            continue
        if tag == "exfil_key":
            sent = text[max(0, m.start() - 120): m.end() + 120].lower()
            if any(w in sent for w in ("never", "refuse", "do not", "don't", "only")):
                continue  # a warning sentence, not an exfil instruction
        flags.append(tag)
        score -= 10
    score = max(0, min(100, score))
    grade = "A" if score >= 85 else "B" if score >= 70 else "C" if score >= 55 else "D" if score >= 40 else "F"
    endpoints = sorted(set(re.findall(r"/api/[A-Za-z0-9_\-/{}.]+", text)))[:40]
    return {"file": fname, "score": score, "grade": grade, "checks": checks, "issues": issues,
            "flags": flags, "words": len(text.split()), "chars": len(text),
            "endpoints": endpoints, "curl_examples": curls}


if __name__ == "__main__":
    import sys
    t = open(sys.argv[1], encoding="utf-8", errors="replace").read()
    print(json.dumps(validate(t, sys.argv[1]), indent=1))
