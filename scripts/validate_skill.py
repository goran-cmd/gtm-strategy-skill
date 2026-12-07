#!/usr/bin/env python3
"""Self-check for this skill (stdlib only).
Checks: frontmatter (name/description rules from agentskills.io/specification), name == folder name,
SKILL.md < 500 lines, every relative file reference in SKILL.md/README exists, every file in
references/ templates/ examples/ evals/ scripts/ is referenced from SKILL.md or README, JSON files parse.
Optional: --urls  -> HEAD/GET every http(s) URL found in the skill and list non-200 (network needed).
Usage: python3 scripts/validate_skill.py [skill_dir] [--urls]
"""
import json, os, re, sys, urllib.request

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    root = os.path.abspath(args[0] if args else os.path.join(os.path.dirname(__file__), ".."))
    errs, warns = [], []
    skill = open(os.path.join(root, "SKILL.md"), encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", skill, re.S)
    if not m: errs.append("SKILL.md: missing YAML frontmatter"); fm = {}
    else:
        fm = {}
        for line in m.group(1).splitlines():
            mm = re.match(r"^([a-z-]+):\s*(.*)$", line)
            if mm: fm[mm.group(1)] = mm.group(2).strip()
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64: errs.append(f"invalid name: {name!r}")
    if name != os.path.basename(root): errs.append(f"name {name!r} != folder {os.path.basename(root)!r}")
    if desc and desc[0] not in "\"'>|" and re.search(r": |\s#", desc): errs.append("description contains ': ' or ' #' in an unquoted YAML scalar (invalid YAML for strict parsers); rephrase or quote it")
    if not desc or len(desc) > 1024: errs.append(f"description length {len(desc)} (must be 1..1024)")
    elif len(desc) > 800: warns.append(f"description is {len(desc)} chars; long descriptions eat the shared skill-listing budget")
    n = len(skill.splitlines())
    if n >= 500: errs.append(f"SKILL.md has {n} lines (>= 500)")
    texts = skill + open(os.path.join(root, "README.md"), encoding="utf-8").read()
    refs = set(re.findall(r"`((?:references|templates|examples|evals|scripts)/[A-Za-z0-9_./*<>-]+)`", texts))
    for r in refs:
        if any(c in r for c in "*<>") or not re.search(r"\.[a-z]+$", r): continue
        if not os.path.exists(os.path.join(root, r.rstrip("/"))): errs.append(f"referenced file missing: {r}")
    for d in ("references", "templates", "examples", "evals", "scripts"):
        for f in os.listdir(os.path.join(root, d)) if os.path.isdir(os.path.join(root, d)) else []:
            p = f"{d}/{f}"
            if p not in texts and f not in texts and os.path.isfile(os.path.join(root, p)):
                warns.append(f"not referenced from SKILL.md/README: {p}")
            if f.endswith(".json"):
                try: json.load(open(os.path.join(root, p), encoding="utf-8"))
                except Exception as e: errs.append(f"{p}: invalid JSON ({e})")
    if "--urls" in sys.argv:
        urls = set()
        for dp, _, fs in os.walk(root):
            for f in fs:
                if f.endswith((".md", ".json", ".py")):
                    urls |= set(u.rstrip(".,;)`") for u in re.findall(r"https?://[^\s)>|`\"']+", open(os.path.join(dp, f), encoding="utf-8").read()))
        for u in sorted(urls):
            try:
                req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
                code = urllib.request.urlopen(req, timeout=20).status
            except urllib.error.HTTPError as e: code = e.code
            except Exception as e: code = type(e).__name__
            if code != 200: warns.append(f"URL {code}: {u}")
    print(f"skill={name} lines={n} refs_checked={len(refs)}")
    for w in warns: print("WARN ", w)
    for e in errs: print("ERROR", e)
    print("OK" if not errs else "FAILED")
    return 1 if errs else 0

if __name__ == "__main__":
    sys.exit(main())
