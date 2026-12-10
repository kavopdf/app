#!/usr/bin/env python3
"""One definition of "a scored Google/LibreOffice result", for every tool that reads the store.

WHY THIS MODULE EXISTS. On 10 Dec the engine was re-measured (807d2127417fe090) and the store came
back in the shape verify_google.py writes now: a scored record is

    document, source_file, render_file, passed, total, ok, failed, checks, engine

- `status` is present ONLY when it is not ok, and the only such value is `page_count_refused`
(verify_toolbox.py:164 lists the required keys and `status` is not among them). Four tools still
tested `rec.get("status") == "ok"`, which is now true of NO scored record. Each one printed a false
number in a file other tools read:

    docs-rank.py          "documents in the store 64"  over a store holding 244
    classify_google.py    "Google Docs 0 of 244 pass every check"  over 10 that do
    ratchet_google.py     every scored document "unmeasured", so the Google ratchet measured nothing
    round.py (release)    "documents clean in Google: 0"  at the moment a run judges its own slot

The key moved too: `document` now, `name` before. Reading only one drops the other population, so
the store must be read through both functions below and never through a raw key again.
"""


def doc_name(rec):
    """The document a store record describes. New records say `document`, old ones said `name`."""
    return rec.get("name") or rec.get("document") or ""


def scored(rec):
    """Was this record compared line by line, or refused?

    A refusal is the ONLY unscored record and it says so: `status: page_count_refused`. Everything
    else that carries a `failed` list was scored, whether or not it carries a `status` at all.
    """
    if rec.get("status") == "page_count_refused":
        return False
    if rec.get("status") == "ok":
        return True
    return isinstance(rec.get("failed"), list) and ("total" in rec or "checks" in rec)


def is_clean(rec):
    """Scored, and every check it was offered passed."""
    return scored(rec) and not (rec.get("failed") or [])
