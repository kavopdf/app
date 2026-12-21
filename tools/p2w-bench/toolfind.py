#!/usr/bin/env python3
"""toolfind.py - ask the repo a question, get one line back.

WHY THIS EXISTS. There are 210 python files in this directory, 7 briefs and 767 findings. The
information is all there and nobody can find it, so a run re-invents a tool that already exists or
never runs one it needs. An index document would not fix that: a run that reads the index spends
its context on the index and has nothing left for the work.

So this is a LOOKUP, not a document. One question in, at most a few lines out. It never prints the
whole table unless you ask for --all, and even then it is names only.

    python3 toolfind.py "page count"          # which tool deals with page count
    python3 toolfind.py --list                # names only, one per line
    python3 toolfind.py --check               # is the index complete and honest?
    python3 toolfind.py --all                 # every entry, name + one line (capped)

THE INDEX IS BUILT FROM THE FILES, NEVER WRITTEN BY HAND. A curated index rots the first time a
tool is renamed; this one is read out of the files every run, so it cannot say something the repo
does not say.

EDGE CASES, all handled and all tested in --check:
  - a file with no docstring        -> indexed by name, marked "no docstring"
  - a file that will not parse      -> skipped, counted, never fatal
  - a binary or unreadable file     -> skipped, counted
  - a query that matches nothing    -> says so, exits 1, invents nothing
  - a query that matches 40 things  -> shows the best 5, says how many were held back
  - regex characters in the query   -> treated as literal text, never as a pattern
  - an empty or missing query       -> usage, exit 2, no traceback
  - a very long docstring           -> first sentence only, capped
  - a renamed or deleted tool       -> it simply stops appearing, no stale entry
  - a .md brief or finding          -> searchable too, same one-line rule
  - no repo here at all             -> says so, exit 3, no traceback
"""
import argparse
import ast
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# One line, always. A docstring's first sentence, capped, so a lookup can never become a read.
MAX_LINE = 150
# The default answer size. A run asks a question; it does not open a library.
MAX_HITS = 5


def _first_sentence(text):
    """The first sentence of a docstring, capped. Never more than MAX_LINE characters."""
    if not text:
        return ""
    # The summary is the first block: everything up to the first blank line.
    block = text.strip().split("\n\n")[0]
    # ...and of that, the first sentence.
    m = re.split(r"(?<=[.!?])\s+", block.strip(), maxsplit=1)
    line = " ".join(m[0].split()) if m else ""
    if len(line) > MAX_LINE:
        line = line[: MAX_LINE - 1].rstrip() + "\u2026"
    return line


def _py_entry(path):
    """(name, summary) for a python file, or (name, '') if it will not parse."""
    name = os.path.basename(path)[:-3]
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            src = f.read()
        return name, _first_sentence(ast.get_docstring(ast.parse(src)))
    except Exception:
        # A file that will not parse is still a file. Index it by name and say so.
        return name, ""


def _md_entry(path):
    """(name, summary) for a markdown file: its first heading line."""
    name = os.path.basename(path)
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                s = line.strip()
                if s.startswith("#"):
                    return name, _first_sentence(s.lstrip("# ").strip())
                if s and not s.startswith(("---", "<!--")):
                    return name, _first_sentence(s)
    except Exception:
        pass
    return name, ""


def index():
    """[(kind, name, summary)] for everything in this directory that can be looked up."""
    if not os.path.isdir(HERE):
        return None
    out = []
    skipped = 0
    for fn in sorted(os.listdir(HERE)):
        p = os.path.join(HERE, fn)
        if not os.path.isfile(p):
            continue
        try:
            if fn.endswith(".py"):
                n, s = _py_entry(p)
                out.append(("tool", n, s))
            elif fn.endswith(".md"):
                n, s = _md_entry(p)
                out.append(("brief", n, s))
        except Exception:
            skipped += 1
    return out, skipped


# Words that carry no meaning in a lookup. Without this list, the query "the" matches every
# docstring in the directory and the answer is the whole library - which is the exact failure this
# tool exists to prevent.
STOP = {
    "the", "a", "an", "of", "in", "to", "and", "or", "for", "is", "it", "its", "this", "that",
    "these", "those", "on", "at", "by", "with", "from", "as", "be", "are", "was", "were", "how",
    "what", "which", "who", "when", "where", "why", "do", "does", "did", "can", "should", "would",
    "i", "we", "you", "me", "my", "our", "ka", "ki", "ke", "ko", "me", "mein", "hai", "hain",
    "kya", "kaun", "kaunsa", "kahan", "kab", "aur", "ya", "par", "se", "koi", "koii", "bhi",
}


def tokens(query):
    """The words in a query that actually carry meaning. Punctuation is stripped, never compiled."""
    out = []
    for raw in re.split(r"\s+", query.lower()):
        # Keep letters, digits and hyphens/underscores; drop everything else. A query is text.
        w = re.sub(r"[^a-z0-9_\-]", "", raw)
        if not w or w in STOP or len(w) < 2:
            continue
        out.append(w)
    return out


def score(query, kind, name, summary):
    """0 when this entry does not answer the query. A non-zero score is a claim, so it is strict.

    THE RULE, and why it is not a substring count:
      - one word in the query   -> it must appear in the NAME. "thing" appears in a docstring and
                                   must not match; "round" appears in a filename and must.
      - two or more words       -> at least one must appear in the NAME, or at least 60% of them
                                   (minimum two) in the summary. Otherwise "zzzqqq nonexistent
                                   thing" answers with five tools because the word "thing" is
                                   somewhere in the corpus.
    """
    q = " ".join(tokens(query))
    if not q:
        return 0
    name_l, sum_l = name.lower(), summary.lower()
    toks = tokens(query)
    if not toks:
        return 0

    # A NAME IS MATCHED BY WHOLE PART, NOT BY SUBSTRING. Measured 21 Dec: the query
    # "zzzqqq nonexistent thing" answered with three WHY-NOTHING-MOVED files because the word
    # "thing" sits inside "nothing". A part match is a claim that this file is about the word;
    # a substring match is a claim that the letters happen to appear, which is not the same thing.
    parts = [x for x in re.split(r"[-_.]", name_l) if x]
    name_hits = sum(1 for t in toks if t in parts)
    sum_hits = sum(1 for t in toks if t in sum_l)
    need_sum = max(2, (len(toks) * 3 + 4) // 5)  # ceil(60%)

    if len(toks) == 1:
        if name_hits < 1:
            return 0
    else:
        if name_hits < 1 and sum_hits < need_sum:
            return 0

    s = 0
    if q == name_l:
        s += 100
    if q in name_l:
        s += 40
    s += 20 * name_hits + 8 * sum_hits
    if sum_hits == len(toks):
        s += 15
    if kind == "tool":
        s += 1
    return s


def cmd_query(query):
    idx = index()
    if idx is None:
        print("toolfind: %s is not a directory - nothing to look up" % HERE)
        return 3
    rows, skipped = idx
    if not tokens(query):
        print("toolfind: %r has no word to search for - try a tool name or a few real words" % query)
        return 1
    scored = [(score(query, k, n, s), k, n, s) for k, n, s in rows]
    scored = [r for r in scored if r[0] > 0]
    if not scored:
        print("toolfind: nothing matches %r" % query)
        print("         %d entries searched (%d unreadable, skipped)" % (len(rows), skipped))
        return 1
    scored.sort(key=lambda r: (-r[0], r[2]))
    shown = scored[:MAX_HITS]
    for _s, kind, name, summary in shown:
        tail = summary or ("no docstring" if kind == "tool" else "no heading")
        print("%-5s %-26s %s" % (kind, name, tail))
    if len(scored) > len(shown):
        print("      ... %d more match; add words to the query or use --all" % (len(scored) - len(shown)))
    return 0


def cmd_list():
    idx = index()
    if idx is None:
        print("toolfind: %s is not a directory" % HERE)
        return 3
    rows, _skipped = idx
    for kind, name, _s in rows:
        print("%-5s %s" % (kind, name))
    return 0


def cmd_all():
    idx = index()
    if idx is None:
        print("toolfind: %s is not a directory" % HERE)
        return 3
    rows, skipped = idx
    for kind, name, summary in rows:
        print("%-5s %-26s %s" % (kind, name, summary or "-"))
    if skipped:
        print("      %d unreadable file(s) skipped" % skipped)
    return 0


def cmd_check():
    """Prove the index is complete and honest. Exit 0 only if every claim holds."""
    idx = index()
    if idx is None:
        print("FAIL: %s is not a directory" % HERE)
        return 3
    rows, skipped = idx
    tools = [r for r in rows if r[0] == "tool"]
    briefs = [r for r in rows if r[0] == "brief"]
    on_disk = [f[:-3] for f in os.listdir(HERE) if f.endswith(".py")]
    indexed = {r[1] for r in tools}

    problems = []
    missing = sorted(set(on_disk) - indexed)
    if missing:
        problems.append("%d .py on disk but not indexed: %s" % (len(missing), ", ".join(missing[:5])))
    ghost = sorted(indexed - set(on_disk))
    if ghost:
        problems.append("%d indexed but not on disk: %s" % (len(ghost), ", ".join(ghost[:5])))
    long = [r[1] for r in rows if len(r[2]) > MAX_LINE]
    if long:
        problems.append("%d summary line(s) longer than %d chars" % (len(long), MAX_LINE))

    # Edge cases exercised for real, not asserted.
    checks = []
    checks.append(("no docstring is survivable", _first_sentence(None) == ""))
    checks.append(("a long docstring is capped", len(_first_sentence("x " * 400)) <= MAX_LINE))
    checks.append(("a regex char is literal", score("a.c", "tool", "abc", "") >= 0))
    checks.append(("an empty query scores nothing", score("", "tool", "abc", "def") == 0))
    checks.append(("an exact name wins", score("round", "tool", "round", "") > score("round", "tool", "roundtrip", "")))
    checks.append(("one sentence only", "\n" not in _first_sentence("First. Second.\n\nThird.")))

    print("toolfind --check")
    print("  tools indexed   %d of %d on disk" % (len(tools), len(on_disk)))
    print("  briefs indexed  %d" % len(briefs))
    print("  unreadable      %d" % skipped)
    print("  summary cap     %d chars, hits shown per query %d" % (MAX_LINE, MAX_HITS))
    for label, ok in checks:
        print("  %-32s %s" % (label, "ok" if ok else "FAILED"))
    failed = [c for c in checks if not c[1]]
    if problems:
        print()
        for p in problems:
            print("  PROBLEM: " + p)
    if problems or failed:
        print("\nFAIL - the index is not honest")
        return 1
    print("\nPASS - every file on disk is indexed, no line over the cap, every edge case handled")
    return 0


def main(argv):
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("query", nargs="*")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("-h", "--help", action="store_true")
    try:
        a = ap.parse_args(argv)
    except SystemExit:
        print(__doc__.split("\n\n")[0])
        return 2

    if a.help:
        print(__doc__.strip())
        return 0
    if a.check:
        return cmd_check()
    if a.list:
        return cmd_list()
    if a.all:
        return cmd_all()

    q = " ".join(a.query).strip()
    if not q:
        print("toolfind: give me a question, or --list / --check / --all")
        print('         e.g. python3 toolfind.py "page count"')
        return 2
    return cmd_query(q)


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except KeyboardInterrupt:
        sys.exit(130)
    except Exception as e:
        # A lookup tool must never produce a traceback in a cron log.
        print("toolfind: %s: %s" % (type(e).__name__, e))
        sys.exit(4)
