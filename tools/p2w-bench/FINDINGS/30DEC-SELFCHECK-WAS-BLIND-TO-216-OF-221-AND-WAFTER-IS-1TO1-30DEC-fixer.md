# 30 DEC (fixer) — `selfcheck.py` examined 5 of 221 tools, and `w:after` is honoured 1:1

**Run:** fixer slot, 30 Dec 2026, 20:20 IST. **Engine in the tree:** `617f6a1e08ffe11c` (unchanged).
**Stage:** C. Google 40 of 244, LibreOffice 76 of 244, refused 0/0, snapshot CLEAR, .txt 243 of 244.

---

## 1. LANDED (Stage D) — `selfcheck.py` was blind to 216 of 221 tools

**The measurement, before:** `python3 tools/p2w-bench/selfcheck.py` printed

    221 tool(s), 5 start, 0 do not  (1 s)
    NOT ASKED 216 tool(s) do not answer --help, so they were NOT STARTED

The gate that decides whether a tool is started at all is `if "--help" not in _src` — a substring
search over the source, comments included — and 216 of 221 tools do not contain it. So the one
question this file exists to answer ("is a tool broken?") was answered over **5 files, 2.3 %** of the
directory, and the other 216 were reported as "0 do not" having never been run or imported.

**The fix (`59ead8f3c`).** `selfcheck.py` now IMPORTS every tool it cannot ask for `--help`, in its
own process, with `sys.argv` cleared, via `importlib.util.spec_from_file_location` +
`exec_module`. `if __name__ == "__main__":` never fires and a tool that reads `sys.argv[1]` at module
level raises IndexError instead of doing its job — the 25 Dec lesson (step.py --help claimed the
slot) is kept: this does not run main.

**The control, run this slot.** A temp tool containing only `import definitely_not_a_module_xyz`:

    selfcheck._imports('_probe_selftest_tmp.py') -> (False, "ModuleNotFoundError: ...")
    selfcheck._imports('pending.py')             -> (True, '')
    selfcheck._imports('gpage-ink.py')           -> (None, 'IndexError: list index out of range')

The old detector read "0 do not" on the injected fault. argv and environment raises stay UNKNOWN
(None); a non-zero exit with no traceback is a usage message, not a crash (screen.py does
`sys.exit(main(sys.argv))` at module level and exits 2).

**What it found.** Exactly one genuinely broken tool: `tail-check-probes.py` raised
`KeyError: '42_alignment_mix'` at line 55, because that check was retired at
`verify_google.py:4159`. Fixed in the same commit: `verdict()` returns `(None, "… is retired")` for a
check not in the universe and `claim()` SKIPS on None (a claim about a retired check is skipped, not
passed and not failed); `42_alignment_mix` removed from the "still in the universe" list.

**After:** `221 tool(s), 5 start, 0 do not (35 s)` — same headline, 216 more tools examined. 35 s
against 1 s. `regress.py --check` PASS.

**Not done:** the 5 `--help`-mentioning tools still include 2 whose source only mentions `--help` in
a comment (`toolbox_check.py`, `test_claim_needs_a_beat.py`) and which therefore run their main and
exit 1 with FAIL — the detector maps "exit 1, no traceback" to *working*. Left as a finding for the
next run.

---

## 2. ATTEMPT 79 on `18_displacement` — `w:after` is honoured 1:1 and removes the spacer's floor

**The premise, from the last run's attempt 76.** Google lays an EMPTY spacer paragraph at
`1.87 + 1.73·L` pt for a declared `w:line` of L pt — 7.85 pt for a 3.45 pt declaration — where the
engine's model charges 0.216·L. The floor is ~1.87 pt per spacer.

**The untried construct.** Move the whole table gap out of the spacer paragraph into **`w:after` of
the paragraph before the table**, and delete the spacer paragraph. `w:after` on a non-empty
paragraph has no line box of its own, so the floor goes.

**Built and measured in Google** (`gone.py --allow-foreign`, one document, release
`p2w-att79-30dec`), `303_discharge_summary`, spacer `w:before=158 w:line=69` (227 tw = 11.35 pt) on
the paragraph "MEDICATION ON DISCHARGE" (which had `w:after="0"`):

| | HEAD | w:after=227 |
|---|---:|---:|
| verdict | 46/47 | 46/47 |
| `med_dy` | 15.0 pt | **10.5 pt** |
| `worst_dy` | 15.6 pt | **11.2 pt** |
| `n_out` / runs | 37 / 45 (budget 3) | 37 / 45 (budget 3) |
| LibreOffice | 47/47 | 47/47 |

**So: `w:after` is honoured by Google 1:1** — the page moved up by exactly the 4.4 pt the spacer
paragraph's floor costs, and the LO leg did not move. The construct is exact. It does not clear
`303_discharge_summary`: `n_out` is unchanged at 37.

**Recorded** as attempt 79 (reverted, 1/244 moved). Store restored to HEAD after the probe
(`git checkout -- benchmarks/gverify/ benchmarks/gverify-lo/`).

**What it means for the class.** The spacer is not the residual on this document. That agrees with
subagent A's census (§3): the failing runs are mostly the table's **own rows**, not the text above
or below the table.

---

## 3. SUBAGENTS (2 deployed, both returned)

**A — shape of the 50 solo-18 documents.** `SUBOUT-A.md`. Re-measured from the source PDFs
(1,149 of 1,629 out-runs matched uniquely): **38 UNIFORM OFFSET, 10 RAMP, 2 unmeasured**; median
offset +9.9 pt (p25 +2.3, p75 +15.0), 43 down / 7 up; within-document IQR 2.5 pt. Simulating the
check after subtracting each document's own `med_dy`: **a single constant lever clears at most 4 of
50, robustly 2**. Failing runs by side of the first table: **28 INSIDE, 16 BELOW, 2 ABOVE**, 3 no
table, 1 unmeasured — the failing runs are the table's own rows. Also: the store's docxml hash was
checked against the built corpus this run — 244 of 244 match, 0 mismatch (the subagent's "18 of 50
differ" was measured against a different build and does not reproduce in this tree).

**B — is `selfcheck.py` a real detector?** `SUBOUT-B.md`. It is blind: 5 of 221 tools examined,
2 of the 5 are false positives that run their main. Import probe over all 221 (no main run):
208 clean, 11 raise, 2 usage; 10 of the 11 are argv/environment; **1 real — `tail-check-probes.py`
`KeyError: '42_alignment_mix'`**. Both findings became the Stage D fix in §1.
