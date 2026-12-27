# 27 DEC — `defect-group-big:stamp` closed by measurement: its own check `35_rotation` fails
# on 0 of 244 in both stores on the engine in the tree

**Run:** fixer, 27 Dec 07:0x IST slot · **Stage B** · frozen row `defect-group-big:stamp` (5/10) ·
**no engine change** — this is a measurement of the stores, and the row is closed by it.

## The precedent

`defect-group-big:annotation` (25 Dec), `defect-group-big:encoding` and `defect-group:image`
(27 Dec) left the gate the same way: the group's own check fails on 0 of 244, so no attempt can
change anything. `skip.py --skip` closes the row, the reason carries the measurement, and the row
stays in `ATTEMPTS.json` (re-openable with `--reset`).

## The measurement (taken 27 Dec 07:3x IST)

    benchmarks/gverify/*.json     244 records, all engine a2bf1e37da63c69e:  35_rotation fails 0
    benchmarks/gverify-lo/*.json  244 records:                              35_rotation fails 0
    gverify.py --report  244 verified | 28 clean | 0 refused; google 244 of 244 current on the tree
                         engine, libreoffice 244 of 244 current; CLEAN google 28 measured on THIS
                         engine, libreoffice 75.

`35_rotation` is not a vacuous pass. `verify_google.py:3762` sets `c["35_rotation"] = (0, 0, True)`
only when the source draws **no** rotated run (`len(s_rot) == 0`); a document that draws one is
either measured (`:3758`, kept angle within `ROT_ANGLE_TOL`, and `ROT_INVENTED_MAX = 0` anchors the
page never drew) or it fails — the un-measurable branch at `:3722-3725` sets `False`. So 0 of 244
means: no document in the corpus draws a rotated run that the `.docx` does not carry at the right
angle.

## Why `35_rotation` is this group's own check

The key test of `findings-group.py::closed_is_measured` cannot name it — **no registry check id
carries the key "stamp"** (measured: `verify_google.py --list-checks` has no id containing `stamp`).
That is the one deviation from the annotation/encoding/image closures, and it is stated rather than
hidden. `35_rotation` is this group's check on three independent measurements:

1. the group's own census names it as the failing check and counts the same 12 documents:
   `FINDINGS/35-ROTATION-CUSTGEOM-MECHANISM-22DEC-agent.md:59` — "12 of 244 documents fail
   `35_rotation`" (22 Dec, before attempt 1);
2. attempt 1 (23 Dec, KEPT) measured **10 documents +10 checks, every one of them `35_rotation`**:
   01, 02, 06, 07, 08, 09, 11, 13, 15, 43 — all stamp documents;
3. attempt 5 (27 Dec, KEPT) measured **03 and 04 +`35_rotation`**, both stamp documents.

10 + 2 = the 12 of the 22 Dec census. No non-stamp document was in the failing set, and no other
defect group claims the check (38 findings mention `35_rotation`; the stamp group's files are the
ones that carry it as their own subject).

## The closure

    python3 tools/p2w-bench/skip.py --skip "defect-group-big:stamp" "<the measurement above>"
    python3 tools/p2w-bench/snapshot.py   ->  68 frozen, 4 still open (was 5)

**What would overturn it:** any document failing `35_rotation` in a fresh Google or LibreOffice
record on the engine in the tree; or a registry check id added that carries the key `stamp`.
