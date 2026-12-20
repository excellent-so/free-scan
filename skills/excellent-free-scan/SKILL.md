---
name: excellent-free-scan
description: Run Excellent's free scan, a read-only check of what the user's AI coding agents (Claude Code, Codex, Grok Build) did on this computer, read from their own logs, with a local HTML report. Use when someone asks what their agents did, whether an agent touched their keys, email or accounts, wants an audit or security check of their agent activity, or asks for the Excellent free scan.
---

# Excellent free scan

`scan.py` in this skill's folder does all the reading. It prints only a short summary (counts, agent names, dates,
log size and where the report is, as a ~/ path), never a key, email or log text. Python 3.9+, standard library only,
no network.

Steps:
1. Copy the script: `mkdir -p ~/excellent-free-scan && cp "<this skill's folder>/scan.py" ~/excellent-free-scan/scan.py`.
2. Check it. Run `shasum -a 256 ~/excellent-free-scan/scan.py 2>/dev/null | cut -c1-64`. It must print
   9fcd25a041c832fcdd522629da9c2a14a2ecc5877df74841004968c8436c0443. If it doesn't, stop and tell the user.
3. In three short bullets, tell the user what the script reads, what it writes, and whether it uses the network
   (read its header comment, the first 20 lines, for this).
4. Run it: `python3 ~/excellent-free-scan/scan.py` (usually a few seconds; a few minutes with many GB of logs).
   `--email you@example.com` also flags where that address appears.
5. Open the report: `open ~/excellent-free-scan/report.html 2>/dev/null || echo "not opened"`. If it prints
   "not opened", tell the user the report is at ~/excellent-free-scan/report.html.
6. Reply with everything the script printed, in a code block exactly as printed.

While you do this:
- Don't read, search or summarize the user's agent logs, keys or the report yourself. The script does the reading.
- Don't change the script, install anything or use the network.
- Write every path with ~, never as a full /Users/… path.
- If python3 is missing on a Mac, stop and tell the user to run `xcode-select --install`.

Source, tests and the same SHA-256: https://github.com/excellent-so/free-scan. Web version: https://excellent.so/scan.
