#!/usr/bin/env python3
# Checks the agent skill in skills/excellent-free-scan: its scan.py is byte for byte the repo's scan.py, and the
# SHA-256 its SKILL.md states is that file's hash. Rebuild with `python3 build_prompt.py` if this fails.
import hashlib, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "excellent-free-scan")
script = open(os.path.join(ROOT, "scan.py"), "rb").read()
copy = open(os.path.join(SKILL, "scan.py"), "rb").read()
doc = open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8").read()
digest = hashlib.sha256(script).hexdigest()
fails = []
if copy != script: fails.append("skills/excellent-free-scan/scan.py differs from scan.py")
if digest not in doc: fails.append("SKILL.md does not state scan.py's SHA-256")
if not re.match(r"---\nname: excellent-free-scan\ndescription: .{80,1024}\n---\n", doc): fails.append("SKILL.md front matter")
print("\n".join(fails) or "skill ok")
sys.exit(1 if fails else 0)
