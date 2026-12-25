#!/usr/bin/env python3
"""Compare an original skill with its upgraded candidate.

  compare.py ORIGINAL CANDIDATE [--contract contract.json] [--out changes.md]

Accounts for every file, checks protected lines and files, and lists new URLs and commands.
Exit: 0 contract holds, 1 something protected is missing, 2 error.
"""
import argparse, json, os, re, sys
from paths import files as public_files
from protect import SECRET
import hashlib

CMD = re.compile(r"\b(curl|wget|Invoke-WebRequest|rm -\w*r\w*|Remove-Item|pip install|npm (i|install)|git push|sudo|schtasks|crontab)\b[^\n`]*", re.I)
URL = re.compile(r"https?://[^\s)\"'`>\]]+")

def load(root):
    files, texts = {}, {}
    for p in public_files(root):
        rel = p.relative_to(root).as_posix()
        data = p.read_bytes()
        files[rel] = hashlib.sha256(data).hexdigest()
        if bytes([0]) not in data[:4096]:
            texts[rel] = data.decode('utf-8', errors='replace')
    return files, texts

def norm(s):
    return " ".join(s.split())

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("original"); ap.add_argument("candidate"); ap.add_argument("--contract"); ap.add_argument("--out")
    a = ap.parse_args()
    if not (os.path.isdir(a.original) and os.path.isdir(a.candidate)):
        print("both arguments must be folders", file=sys.stderr); sys.exit(2)
    old, oldt = load(a.original)
    new, newt = load(a.candidate)
    rows, problems = [], []
    for p in sorted(old):
        if p in new:
            rows.append((p, "unchanged" if old[p] == new[p] else "changed"))
        else:
            moved = [q for q in new if new[q] == old[p] and q not in old]
            rows.append((p, f"moved to {moved[0]}" if moved else "removed"))
    rows += [(p, "added") for p in sorted(set(new) - set(old))]
    if a.contract:
        with open(a.contract, encoding="utf-8-sig") as fh:
            c = json.load(fh)
        wanted = [(i["text"], i.get("reason", "")) for i in c.get("must_contain", [])]
        wanted += [(i["new"], "replacement: " + i.get("reason", "")) for i in c.get("replaced", [])]
        if c.get("items") is not None:
            wanted += [(i["text"], i.get("id", "")) for i in c["items"] if i.get("must", True)]
        if not wanted and not c.get("must_keep_files"):
            problems.append("contract contains no requirements")
        checks = []
        for text, why in wanted:
            if SECRET.search(text):
                problems.append("review redacted contract item privately")
                continue
            where = [p for p, t in newt.items() if norm(text) in norm(t)]
            checks.append(f"- {'kept in ' + ', '.join(where) if where else 'MISSING'}: \"{text}\" ({why})")
            if not where:
                problems.append(f"protected text missing: {text}")
        for f in c.get("must_keep_files", []):
            if f not in new:
                problems.append(f"protected file missing: {f}")
    else:
        checks = ["- no contract given: protected items were NOT checked"]
    extra = []
    for label, rx in (("URL", URL), ("command", CMD)):
        before = {m.group(0) for t in oldt.values() for m in rx.finditer(t)}
        after = {m.group(0) for t in newt.values() for m in rx.finditer(t)}
        extra += [f"- new {label} (review locally, value withheld)" for x in sorted(after - before)]
    extra += [f"- added file that can change behaviour: {p}" for p in sorted(set(new) - set(old))
              if "hooks" in p.lower() or p.endswith(("mcp.json", "settings.json"))]
    count = lambda s: sum(1 for _, x in rows if x.startswith(s))
    out = (f"# Comparison\n\nOriginal files: {len(old)} (unchanged {count('unchanged')}, changed {count('changed')}, "
           f"moved {count('moved')}, removed {count('removed')}). Added: {count('added')}.\n\n| File | Status |\n|---|---|\n"
           + "".join(f"| {p} | {s} |\n" for p, s in rows)
           + "\n## Protected contract\n" + "\n".join(checks)
           + "\n\n## New capabilities to justify\n" + ("\n".join(extra) or "- none detected")
           + "\n\n## Problems\n" + ("\n".join("- " + p for p in problems) or "- none detected") + "\n")
    if a.out:
        with open(a.out, "x", encoding="utf-8") as fh:
            fh.write(out)
        print(f"{len(problems)} problems -> {a.out}")
    else:
        sys.stdout.buffer.write(out.encode("utf-8"))
    sys.exit(1 if problems else 0)

if __name__ == "__main__":
    main()
