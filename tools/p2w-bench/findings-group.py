#!/usr/bin/env python3
"""findings-group.py - one topic, one group, across both FINDINGS trees.

WHY THIS EXISTS. Measured 07 Dec: the two trees hold 1137 files - 998 .md and 95 .patch - and the
queue carried them as individual rows. A fixer that opens each one spends three attempts on it, which
is thousands of attempts, and its own prompt forbids taking a new class until the list is empty. So the
backlog stopped all work instead of feeding it.

WHAT A GROUP IS, and this is the whole design decision: ONE THING A DOCUMENT DOES WRONG.

Earlier attempts grouped by the FILENAME's first tokens, and the user rejected it in one line -
"agar ek cheez se related sabhi problems ek jagah ho toh sahi rahega... main sabhi problems ke liye
bol raha hoon". They were right. Twelve files about stamps came out as eleven groups called `stamp`,
`stamps`, `stamp_as`, `stamp_general`, `engine_stamp`, `restamp`, `restamp_cost`, `the_gate`,
`the_pass`, `armca`, `00_pstamp` - one topic shredded by its own bookkeeping. A filename is how one
person filed a note; a topic is what the note is about.

THE FILENAME DECIDES, THE BODY ONLY BREAKS TIES. Measured on the first topic pass: two files about
stamps landed in `image` because their bodies say "image" forty times and their names say "stamp"
once. A finding's body is about everything it touched on the way; its name is what the author chose to
lead with. So a word in the name scores ten and a word in the body scores one, capped at three.

NO TOPIC IS A FORMAT. Measured on the second pass: with "txt" as a keyword, txt-structure took 86
items whose only shared word was the format - RESTAMP-TXT, T17-BARE-DELIMITER, TXT-31-MISSING,
INDIC-TXT - four different defects filed as one. A topic names a defect; "the .txt half" is a place,
not a defect.

    python3 tools/p2w-bench/findings-group.py              # the groups, ranked
    python3 tools/p2w-bench/findings-group.py --json       # the same, for pending.py
    python3 tools/p2w-bench/findings-group.py --key <k>    # every file in one group
    python3 tools/p2w-bench/findings-group.py --topics     # the vocabulary and what it catches
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
FINDINGS = os.path.join(HERE, "FINDINGS")

_LAND_WORDS = ("land this", "apply this", "git apply", "apply the patch", "land the",
               "must land", "needs landing", "patch is ready", "patch verified")
_REFUTE_WORDS = ("refut", "not landable", "cannot land", "does not fire", "no discriminator")

# THE VOCABULARY. One entry is one thing a document does wrong, in the user's terms.
#
# `infra: True` marks the ones that are not defects in the product - how the pipeline measures, gates
# or records itself. A reader must be able to tell "the converter gets this wrong" from "our own
# tooling gets this wrong"; they are different jobs with different owners.
#
# More specific topics are listed before the general ones they overlap, so a two-column table's column
# defect reads as `column` and not `table`.
TOPICS = [
    # --- product defects: what the converter does wrong ---
    ("stamp",         False, ["stamp", "seal", "pstamp", "one-image", "stamp-as"]),
    ("column",        False, ["column", "columns", "interleav", "reorder", "two-col", "2col",
                              "sidebar", "pull-quote", "pullquote"]),
    ("text-position", False, ["displacement", "position", "baseline", "indent", "right-edge",
                              "right_edge", "far-out", "shape-anchor", "shape_anchor", "snap",
                              "rung", "pitch", "txtpos"]),
    ("chars-missing", False, ["chars-missing", "chars_missing", "missing", "dropped", "lost-text",
                              "content-present", "glyph-claim", "gap-cap", "gapcap"]),
    ("margin",        False, ["margin", "pgmar", "inset", "page-setup"]),
    ("colour",        False, ["colour", "color", "fill", "shade", "highlight"]),
    ("font",          False, ["font", "typeface", "kerning", "letter-spacing", "small-caps",
                              "bold", "italic", "ligature"]),
    ("page-count",    False, ["page-count", "page_count", "phantom", "overflow", "split-page",
                              "extra-page"]),
    ("table",         False, ["table", "cell", "trheight", "grid", "border", "stroke-line",
                              "stroke_lines", "spanning", "merged", "row-rung", "row_rung"]),
    ("ocr",           False, ["ocr", "scan", "handwritten", "tesseract", "sidecar"]),
    ("header-footer", False, ["header", "footer", "page-number", "running-head"]),
    ("image",         False, ["image", "picture", "xobject", "inline-image", "drawing", "figure"]),
    ("annotation",    False, ["annotation", "comment", "review", "markup"]),
    ("hyperlink",     False, ["hyperlink", "link", "url"]),
    ("field",         False, ["field", "form", "checkbox", "widget"]),
    ("line-order",    False, ["line-order", "line_order", "reading-order", "t08"]),
    ("symbol",        False, ["symbol", "bullet", "dot-leader", "dot_leaders", "t03", "t07"]),
    ("encoding",      False, ["encoding", "fffd", "replacement-char", "mojibake", "t06", "t12",
                              "word-invention", "invent"]),
    ("page-width",    False, ["page-width", "page_width", "t15", "line-too-long"]),
    ("txt-structure", False, ["t16", "t17", "t18", "token-split", "structure-check"]),
    # --- infrastructure: how the pipeline measures and records itself ---
    ("restamp",       True,  ["restamp", "engine-stamp", "engine_stamp", "engine-identity"]),
    ("gate",          True,  ["gate", "regress", "ratchet", "pre-commit", "postcommit"]),
    ("measurement",   True,  ["google", "gverify", "measure", "share5", "ssim", "ranking",
                              "baseline", "census"]),
    ("ledger",        True,  ["ledger", "attempt", "handoff", "claim", "round", "skip"]),
    ("audit",         True,  ["audit", "review", "sweep", "inventory"]),
]

_DATE = re.compile(r"[-_]\d{2}(?:NOV|DEC|JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT)\b", re.I)
_CLOCK = re.compile(r"[-_]\d{4}(?:\b|$)")
_HASH = re.compile(r"[-_][0-9a-f]{4,8}(?:\b|$)", re.I)
_ROLE = re.compile(r"[-_](?:fixer|agent|relay|subagent|f1x|worker|agenta|agentb|agentc)\b", re.I)
_STATUS = re.compile(
    r"[-_](?:NOT[-_]LANDED|NOT[-_]LANDABLE|LANDED|FIXED|REFUTED|REVERTED|REGRESSES|"
    r"MEASURED|PARTIAL|ONLY|DONE|CLOSED|PARKED|SKIPPED|BLOCKED)\b", re.I)

_NUMBER_ALIAS = {
    "18": "text-position", "60": "text-position", "59": "text-position",
    "32": "table", "47": "margin", "04": "chars-missing", "45": "chars-missing",
    "13": "colour",
}

NAME_WEIGHT = 10
BODY_WEIGHT = 1
BODY_CAP = 3


def _files():
    """Every finding file in both trees, as (dir, name). The same pair _findings() returns."""
    out = []
    for d in (FINDINGS, os.path.join(ROOT, "FINDINGS")):
        try:
            for f in os.listdir(d):
                if f.endswith((".md", ".patch")) and f != "README.md":
                    out.append((os.path.abspath(d), f))
        except Exception:
            pass
    return out


def _stem(name):
    s = name
    for ext in (".md", ".patch"):
        if s.endswith(ext):
            s = s[:-len(ext)]
    s = _DATE.sub("", s)
    s = _CLOCK.sub("", s)
    s = _HASH.sub("", s)
    s = _ROLE.sub("", s)
    s = _STATUS.sub("", s)
    s = s.strip("-_ ")
    return re.sub(r"[-_\s]+", "_", s).strip("_").lower()


def topic_of(name, body):
    """The one topic this file is about, or None when nothing in the vocabulary matches."""
    stem = _stem(name)
    low = body.lower()
    best, best_score = None, 0
    for topic, _infra, words in TOPICS:
        score = 0
        for w in words:
            if w in stem:
                score += NAME_WEIGHT
            score += min(BODY_CAP, low.count(w)) * BODY_WEIGHT
        if score > best_score:
            best, best_score = topic, score
    if best:
        return best
    m = re.match(r"^(\d{2})(?:_|$)", stem)
    if m and m.group(1) in _NUMBER_ALIAS:
        return _NUMBER_ALIAS[m.group(1)]
    return None


# A POINTER IS NOT A FINDING, AND A GROUP BUILT FROM ONE IS NOT A DEFECT.
#
# Measured 24 Dec: `defect-group:instrument_failure_retirement` and
# `defect-group:p2w_general_purpose_01_instrument_failur` were two of the 23 frozen snapshot rows
# still owed, and each was a group built from exactly ONE file: a `# Moved` stub whose whole body
# is a pointer to the file the finding was really written in. The work they name is landed -
# `FINDINGS/p2wA-01-INSTRUMENT-FAILURE-RETIREMENT-01DEC-fixer.md` is the real finding and its
# change is committed as `7059f34c` - so no attempt on either row can ever close anything: the
# group has no defect, no check and no document. The row could only leave the queue by its kind's
# limit, which is six attempts spent on a file that says `# Moved`.
#
# The stub exists so the agent id stays in a filename for report.py's subagent check. It is a
# redirect, not a measurement, so the group build does not read it. The file itself is untouched.
def _is_pointer_stub(body):
    """True when the file's whole content is a `# Moved` pointer to another finding."""
    for line in (body or "").splitlines():
        if not line.strip():
            continue
        return line.strip().lower() == "# moved"
    return False


def build():
    """{topic: {...}} - one entry per thing a document does wrong."""
    groups = {}
    for d, name in _files():
        try:
            body = open(os.path.join(d, name), encoding="utf-8", errors="replace").read()
        except Exception:
            body = ""
        if _is_pointer_stub(body):
            continue
        key = topic_of(name, body) or _stem(name)[:40] or "unfiled"
        low = body.lower()
        g = groups.setdefault(key, {"key": key, "items": 0, "patches": 0, "landable": False,
                                    "refuted": False, "docs": set(), "files": [],
                                    "infra": False})
        g["items"] += 1
        if name.endswith(".patch"):
            g["patches"] += 1
        if any(w in low for w in _LAND_WORDS):
            g["landable"] = True
        if any(w in low for w in _REFUTE_WORDS):
            g["refuted"] = True
        g["files"].append(name)
        for m in re.finditer(r"\b(\d{3}_[a-z0-9_]{3,60})\b", body):
            g["docs"].add(m.group(1))

    for topic, infra, _w in TOPICS:
        if topic in groups:
            groups[topic]["infra"] = infra

    for g in groups.values():
        g["docs"] = sorted(g["docs"])[:12]
        g["files"] = sorted(g["files"])[:12]
        g["closed"] = g["refuted"] and not g["landable"]
    return groups


def bodies_by_topic():
    """{topic: [body, ...]} - every finding body, grouped by the topic build() gives it.

    WHY THIS EXISTS. `closed` is derived from a keyword scan of prose (`refuted and not landable`),
    and pending.py consumed it as if it were a measurement. Measured 23 Dec: the `symbol` group is
    filed closed while `Prakashan_Print_Fidelity_Handbook` - a document its own files name - still
    fails t03_symbols and t07_symbol_counts in the .txt store, so the group was carried as
    `defect-group-closed` with ONE attempt, and that attempt's verification failed.
    """
    out = {}
    for d, name in _files():
        try:
            body = open(os.path.join(d, name), encoding="utf-8", errors="replace").read()
        except Exception:
            body = ""
        if _is_pointer_stub(body):
            continue
        key = topic_of(name, body) or _stem(name)[:40] or "unfiled"
        out.setdefault(key, []).append(body)
    return out


def closed_is_measured(bodies, failing, docs, checks, key=""):
    """[(document, [check, ...])] that refute a prose-`closed` group, from the stores alone.

    A CLOSED GROUP IS A CLAIM, NOT A RESULT. Every file refuting is a statement about what the
    files say; the corpus is the thing that decides. A document the group's own files name, still
    failing a check that is THE GROUP'S OWN, is positive evidence that the group is NOT closed -
    and the caller must carry it as an open defect group so it gets the attempts its size earns.

    THE CHECK MUST BE THE GROUP'S OWN, AND ITS NAME IS HOW THAT IS PROVED. A group's files mention
    a great many checks that belong to other rows: measured 24 Dec, the `ocr` group's 29 files
    mention 18_displacement, 44_header_footer and 59_shape_anchor beside a table document, and a
    rule that accepted any named check re-filed `ocr` open on a document that has a text layer and
    is not one of the eight scans the group is about (the eight are 41/41 in both renderers). So a
    check counts only when its id carries the group's own key - `t03_symbols` and
    `t07_symbol_counts` for `symbol`, `t08_line_order` for `line-order` - with `_` and `-` read as
    the same character. A document is matched only when its name IS one of the 244.
    """
    text = "\n".join(bodies or ())
    if not text:
        return []
    _k = (key or "").lower().replace("_", "-")
    named_checks = {c for c in checks if c in text}
    if _k:
        named_checks = {c for c in named_checks if _k in c.lower().replace("_", "-")}
    if not named_checks:
        return []
    out = []
    for d in sorted(docs):
        if d not in text:
            continue
        hit = sorted(set(failing.get(d) or ()) & named_checks)
        if hit:
            out.append((d, hit))
    return out


def ranked(groups):
    """Product topics before infrastructure, landable first, then size."""
    def k(g):
        return (0 if g["closed"] else 1,
                0 if g["infra"] else 1,
                1 if g["landable"] else 0,
                g["patches"],
                g["items"])
    return sorted(groups.values(), key=k, reverse=True)


def main(argv):
    groups = build()
    order = ranked(groups)

    if "--topics" in argv:
        for topic, infra, words in TOPICS:
            g = groups.get(topic)
            n = g["items"] if g else 0
            print("%-15s %-8s %3d items   %s" % (topic, "infra" if infra else "PRODUCT", n,
                                                 ", ".join(words[:6])))
        return 0

    if "--json" in argv:
        print(json.dumps({"total_groups": len(order),
                          "total_items": sum(g["items"] for g in order),
                          "groups": [{k: v for k, v in g.items() if k != "files"} for g in order]},
                         indent=1))
        return 0

    if "--key" in argv:
        want = argv[argv.index("--key") + 1]
        g = groups.get(want)
        if not g:
            print("no such group: %s" % want)
            return 1
        print("%s - %d items, %d patches, landable=%s, closed=%s"
              % (g["key"], g["items"], g["patches"], g["landable"], g["closed"]))
        for f in g["files"]:
            print("  %s" % f)
        return 0

    print("%d topics from %d files - one topic is one fix" % (len(order),
                                                              sum(g["items"] for g in order)))
    print("")
    for g in order[:45]:
        tag = "CLOSED " if g["closed"] else ("INFRA  " if g["infra"] else "PRODUCT")
        print("%s %-24s %3d items  %2d patch  %2d docs"
              % (tag, g["key"][:24], g["items"], g["patches"], len(g["docs"])))
    if len(order) > 45:
        print("... %d more" % (len(order) - 45))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
