#!/usr/bin/env python3
"""Keep real people's and real companies' values out of Kestrelmoor: its files, its commit messages, its authors.

Everything in this repository is invented (docs/adr/0007). This guard enforces that on every commit, in two kinds
of rule:

  - rules anyone can read: no e-mail address outside the reserved .example domains (and the noreply addresses that
    commits are signed with), no absolute home-directory path, no commit identity other than a noreply address;
  - private patterns, which are the very values to keep out and so are never committed: one regular expression a
    line, read from the file KESTRELMOOR_GUARD_FILE names, else ~/.config/kestrelmoor/guard.txt, else from the
    environment variable KESTRELMOOR_GUARD (how CI is given them, as a secret). Lines starting with # are comments.

    python3 tools/guard.py --staged          what a commit adds: added lines and file names (the pre-commit hook)
    python3 tools/guard.py --message FILE    a commit message (the commit-msg hook), and the commit identity
    python3 tools/guard.py --tree            every tracked file
    python3 tools/guard.py --history         every commit's message and identity
    --no-private-ok                          run the public rules alone when no private pattern is set (CI forks)

Exit status 1 on any finding; a finding names where it is and which rule, never the value it matched.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+\.)+[A-Za-z]{2,}")
ALLOWED_EMAIL = re.compile(
    r"@([A-Za-z0-9-]+\.)*(example|invalid|test)$|@example\.(com|org|net)$|^noreply@anthropic\.com$"
    r"|@users\.noreply\.github\.com$|^noreply@github\.com$", re.I)
HOME_PATH = re.compile(r"/Users/[A-Za-z0-9._-]+|/home/[A-Za-z0-9._-]+|[A-Za-z]:\\\\?Users\\\\?[A-Za-z0-9._-]+")
NOREPLY_IDENTITY = re.compile(r"@users\.noreply\.github\.com$|^noreply@(anthropic|github)\.com$", re.I)
SKIP_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".docx", ".xlsx", ".pptx", ".zip", ".parquet", ".ico"}


def git(*args, text=True):
    return subprocess.run(["git", *args], capture_output=True, text=text, check=True).stdout


def private_patterns(optional):
    lines = None
    path = os.environ.get("KESTRELMOOR_GUARD_FILE") or str(Path.home() / ".config" / "kestrelmoor" / "guard.txt")
    if Path(path).is_file():
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    elif os.environ.get("KESTRELMOOR_GUARD"):
        lines = os.environ["KESTRELMOOR_GUARD"].splitlines()
    if lines is None:
        if optional:
            print("guard: no private patterns set; the public rules alone were run", file=sys.stderr)
            return []
        sys.exit("guard: no private patterns. Put one regular expression a line (the names, handles, mail addresses "
                 "and company names that must never appear) in ~/.config/kestrelmoor/guard.txt, outside the "
                 "repository, or set KESTRELMOOR_GUARD_FILE.")
    return [re.compile(l.strip(), re.I) for l in lines if l.strip() and not l.lstrip().startswith("#")]


def findings(text, where, private):
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        for m in EMAIL.finditer(line):
            if not ALLOWED_EMAIL.search(m.group(0)):
                out.append(f"{where}:{n}: an e-mail address outside the reserved .example domains")
        if HOME_PATH.search(line):
            out.append(f"{where}:{n}: an absolute home-directory path")
        for i, p in enumerate(private, 1):
            if p.search(line):
                out.append(f"{where}:{n}: private pattern #{i}")
    return out


def identity(kind, ident):
    email = ident.rsplit("<", 1)[-1].split(">", 1)[0] if "<" in ident else ident
    return [] if NOREPLY_IDENTITY.search(email) else [f"{kind}: not a noreply address (set a repo-local user.email)"]


def staged(private):
    out = []
    for name in git("diff", "--cached", "--name-only", "--diff-filter=ACMR").splitlines():
        out += findings(name, "(file name)", private)
        if Path(name).suffix.lower() in SKIP_SUFFIXES:
            continue
        diff = git("diff", "--cached", "-U0", "--no-color", "--", name)
        added = "\n".join(l[1:] for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++"))
        out += findings(added, name + " (added)", private)
    return out


def tree(private):
    out = []
    for name in git("ls-files").splitlines():
        out += findings(name, "(file name)", private)
        if Path(name).suffix.lower() in SKIP_SUFFIXES or not Path(name).is_file():
            continue
        try:
            text = Path(name).read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        out += findings(text, name, private)
    return out


def history(private):
    out = []
    if subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"], capture_output=True).returncode != 0:
        return out
    for record in git("log", "--format=%H%x1f%an <%ae>%x1f%cn <%ce>%x1f%B%x1e").split("\x1e"):
        if not record.strip():
            continue
        sha, author, committer, body = record.strip("\n").split("\x1f", 3)
        out += [f"{sha[:8]} {f}" for f in identity("author", author) + identity("committer", committer)]
        names = "\n".join(x.rsplit("<", 1)[0] for x in (author, committer))  # the address is checked above
        out += findings(names, f"{sha[:8]} (identity name)", private)
        out += findings(body, f"{sha[:8]} (message)", private)
    return out


def main(argv):
    optional = "--no-private-ok" in argv
    argv = [a for a in argv if a != "--no-private-ok"]
    private = private_patterns(optional)
    if argv[:1] == ["--staged"]:
        out = staged(private)
    elif argv[:1] == ["--message"] and len(argv) == 2:
        out = findings(Path(argv[1]).read_text(encoding="utf-8"), "(commit message)", private)
        for kind, var in (("author", "GIT_AUTHOR_IDENT"), ("committer", "GIT_COMMITTER_IDENT")):
            ident = git("var", var)
            out += identity(kind, ident) + findings(ident.rsplit("<", 1)[0], f"({kind} name)", private)
    elif argv[:1] == ["--tree"]:
        out = tree(private)
    elif argv[:1] == ["--history"]:
        out = history(private)
    else:
        sys.exit(__doc__)
    for f in out:
        print("guard:", f, file=sys.stderr)
    if out:
        print(f"guard: {len(out)} finding(s); nothing real may enter this repository (docs/adr/0007)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
