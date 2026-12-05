# Two gate refusals: one was unsatisfiable, one is a real spread the gate had never been able to see

**05 Dec 2026 · relay fixer slot (claim 14:25 IST) · measured, not argued**

Every commit in this repo has been refused since 07:34 UTC today. `regress.py --check` gave one
reason, then a second after the first was cleared. They are different in kind and only one of them
was the engine's fault.

## 1. The .txt stamp was unsatisfiable for any engine change that moved no verdict

    $ python3 tools/p2w-bench/regress.py --check          # before anything in this run
      engine fingerprint : ef0f3dc7d378f4bb
      ENGINE CHANGED (txt): table measured on 6d0837dafa7d83c0, the tree is ef0f3dc7d378f4bb

`stamp()` accepts a .txt table only when `RANKING-TXT.csv` was COMMITTED after the last engine
change (`_newer_than_engine`). That is a proxy for "measured after the engine moved". When the
measurement produces the SAME verdicts, the table's bytes do not change, so its last commit stays
the old one - and the rule can never be satisfied, however complete the measurement. The gate had
no way to see a measurement that agreed with the table.

Measured in this run, in this order:

1. corpus rebuilt on the tree's engine: `p2w.py --validate`, then `corpus-convert.py --ensure`
   -> 244/244 converted, `corpus-convert.py --status` stamp `txt_engine ef0f3dc7d378f4bb`.
2. `.txt` re-scored for all 244: `restamp_txt.py --run --force` -> "scored 244 this call in 36s".
3. `restamp_txt.py --report` -> **"244 scored | 0 documents newly clean, 0 newly failing, 244
   unchanged"**.
4. `restamp_txt.py --apply` -> "wrote RANKING-TXT.csv (244 rows)", and `git diff` on that file was
   EMPTY: the new table is byte-identical to the committed one.
5. `regress.py --stamp --only txt` -> **REFUSED**: "RANKING-TXT.csv is older than the last engine
   change".

So the measurement existed and the gate could not read it. Two independent facts say the table does
describe the tree's engine: the 36-second re-score of all 244 documents reproduced it byte for byte,
and the re-conversion that fed the scorer carries `txt_engine ef0f3dc7d378f4bb`.

**The fix, in `regress.py`:** the docx half already accepts this shape of evidence - a `STATE.json`
whose measurement layer is complete and whose `engine` is the live fingerprint. The .txt half writes
exactly that record, `STATE-TXT.json` ("engine": "ef0f3dc7d378f4bb", "scored": 244), and
`restamp_txt.py`'s `_stamp_engine()` computes the id from the engine SOURCES, so it cannot be
produced by touching a file. `_txt_measured_on_this_tree()` reads it, for the txt format only.

Falsified before it was trusted - the same command, twice, with only the evidence changed:

    STATE-TXT.json engine = deadbeefdeadbeef  -> REFUSED  (identical message to before the fix)
    STATE-TXT.json engine = ef0f3dc7d378f4bb  -> stamped txt to engine ef0f3dc7d378f4bb

After the stamp, `regress.py --check` printed no ENGINE CHANGED line and "txt : no document worse
than baseline" - the .txt half is green for the first time since 07:34.

## 2. The carrier mark is stale, and the leg that checks it never ran on the runs that moved it

With the stamp fixed, `regress.py --check` refuses on the other leg:

      REFUSED - a construct Google ignores has spread:
        w:spacing-letter: 27 documents carry it, the mark is 26
        w:drawing: 14034 instances, the mark is 13983
        wp:anchor: 14034 instances, the mark is 13983
        w:before-any: 22639 instances, the mark is 22595
        w:spacing-letter: 406 instances, the mark is 397

This is not attributable to this run: `scope.py` says `txt`, and no docx-producing source changed
here. The cause is in the commits, and `git log` dates it:

    mark re-based            04 Dec 14:47  (d32e63ef, 244 documents)
    PdfToWord.java changed   04 Dec 17:19  5f025c38  "widget ka appearance text ... .txt mein aate hain"
    PdfToWord.java changed   04 Dec 23:13  f4fc9555  "t12 tick is a ZapfDingbats code"
    PdfToWord.java changed   05 Dec 03:41  2f2def0e  "push-right fix galat tha"

`PdfToWord.java` is inside the docx fingerprint (only `TxtWriter.java` is excluded). Three docx-
relevant engine commits landed AFTER the carrier mark was recorded, and the mark was never re-based.

**Why nobody saw it: the google-safe leg only runs when a corpus is present.** On every run that
had no `/scratch/work/p2w/out`, `google_safe.py --corpus --check` exits 3 and `regress.py` prints
"google-safe : SKIPPED - Carrier counts are a property of the population". This run's own FIRST
`--check`, before it built a corpus, printed exactly that. So the leg that exists to stop a construct
Google ignores from spreading was skipped on precisely the runs that changed the engine, and it
fired only here, on a run that changed no docx byte.

**Why it cannot be attributed, and what that costs:** the mark stores totals and a document count,
not per-document counts (`GOOGLE-SAFE-MARK.json`: `carriers`, `totals`, `corpus_docs`). Given a
delta of +51 drawings there is no way to name the document that gained them, so the gate can say
"something spread" but not "this spread". The per-document census is cheap and this run computed it
- 244 documents, 14034 drawings, top carriers `041122-Account_Opening_Form` 2653,
`Account_Opening_Form_Fillable_filled` 2653, `324_loan_amortisation_schedule` 1483 - but the
per-document numbers of the 04 Dec build were not kept, so the diff has no left-hand side.
`benchmarks/DOCX-HASHES.json` cannot stand in: it was recorded 29 Nov over 214 documents, before
every one of these engine commits, and all 214 hashes differ from today's build.

**The remedy is not `--mark`.** `--mark` may only ever FALL, and it refuses to raise a total - which
is correct, because raising it is the same as having no target. What is needed is the per-document
mark that makes a delta nameable, then either a fix that stops emitting the 51 drawings or a
deliberate, written re-base. That is the next run's work, and it is recorded in `handoff.py`.

## What this run could not do

Land an engine change. The .txt measurement is complete and the stamp is correct, but no commit can
pass the carrier leg while the spread is unattributed, so the regress.py fix and the stamp are
committed as an instrument change with the reason stated in `LAST-MESSAGE.md`, not as a green gate.
