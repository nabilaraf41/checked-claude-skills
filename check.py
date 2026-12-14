"""Check every repo in skills.tsv with the GitHub CLI and rewrite the list in README.md."""
import datetime
import json
import subprocess
from pathlib import Path


SKIP_DIRS = {"test", "tests", "fixtures"}


def is_skill(path):
    """A SKILL.md that is not a sample kept under a tests or fixtures folder."""
    *dirs, name = path.split("/")
    return name == "SKILL.md" and not any(d.lower() in SKIP_DIRS for d in dirs)


def gh(path):
    r = subprocess.run(["gh", "api", path], capture_output=True, text=True, encoding="utf-8")
    return json.loads(r.stdout) if r.returncode == 0 else None


out, section, bad = [], None, 0
for line in Path("skills.tsv").read_text(encoding="utf-8").splitlines():
    cat, repo, note = line.split("\t")
    info = gh(f"repos/{repo}")
    tree = info and gh(f"repos/{repo}/git/trees/{info['default_branch']}?recursive=1")
    n = sum(is_skill(t["path"]) for t in tree["tree"]) if tree else 0
    if not n or info["archived"]:
        bad += 1
        print(f"FAIL {repo}: {'archived' if info and info['archived'] else 'missing or no SKILL.md'}")
        continue
    if cat != section:
        section = cat
        out += ["", f"### {cat}", "", "| Repo | What it does | SKILL.md files | Licence | Last push |", "|---|---|---|---|---|"]
    lic = (info["license"] or {}).get("spdx_id") or "none"
    lic = "see repo" if lic in ("none", "NOASSERTION") else lic
    more = "+" if tree["truncated"] else ""
    out.append(f"| [{info['full_name']}](https://github.com/{info['full_name']}) | {note} | {n}{more} | {lic} | {info['pushed_at'][:10]} |")
    print(f"ok   {repo} {n}{more} {lic}")

readme = Path("README.md")
head, _, rest = readme.read_text(encoding="utf-8").partition("<!-- list -->")
tail = rest.partition("<!-- /list -->")[2]
body = "\n".join([f"\nLast checked: {datetime.date.today()}"] + out)
readme.write_text(f"{head}<!-- list -->{body}\n\n<!-- /list -->{tail}", encoding="utf-8", newline="\n")
raise SystemExit(bool(bad))
