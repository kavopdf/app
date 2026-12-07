# THE .TXT GATE COULD NOT START. WITH TWO LINES IT RUNS, AND IT NAMES THREE DOCUMENTS.

07 Dec, fixer slot. Engine `fcd536d1c5423b13`, corpus 244 of 244 converted on this pod.

## What was broken

`bash tools/p2w-bench/txt-gate/regress-txt-gate.sh` is the gate a `TxtWriter` change must pass. Run
as the prompt gives it, on this tree:

    == converting c3
    done: 82 files, 0 failed
    done: 81 files, 0 failed
    Traceback (most recent call last):
      File "tools/p2w-bench/txt-gate/gate_metrics.py", line 57, in <module>
        import verify_txt as V
    ModuleNotFoundError: No module named 'verify_txt'

It converts the whole corpus twice - 163 documents, 0 failures, about four minutes - and then dies
before measuring anything. The cause is one default:

    BENCH = os.environ.get("P2W_BENCH", "/scratch/work/repo/tools/p2w-bench")

No clone lives at `/scratch/work/repo`. With `P2W_BENCH` set by hand it dies a second time, further
in, on the same path:

    FileNotFoundError: [Errno 2] No such file or directory:
      '/scratch/work/repo/tools/p2w-bench/txt-rows.py'

The shell half of this same bug was found and fixed on 06 Dec - `regress-txt-gate.sh` derives `REPO`
from its own location and its header records why - and the Python half was left. A gate that cannot
start reads exactly like a gate that refused, so nothing downstream could tell the difference.

## The fix

Two lines, no engine change:

- `gate_metrics.py` derives `BENCH` from its own location, `os.path.dirname(HERE)`, instead of
  guessing `/scratch/work/repo`. `P2W_BENCH` still overrides for a bench tree checked out elsewhere.
- `regress-txt-gate.sh` exports `P2W_BENCH="$BENCH"`, so the shell and the Python half cannot
  disagree about where the bench directory is.

## What it says now that it runs

    GATE: FAIL   (244 documents compared against 244 in the baseline)
    regressed 3    improved 0    unmeasured 0

The three, and they are all the same construct - a two-column page with a pull quote:

    315_gazette_notification              rows 12/21 intact -> 8/21 intact   (4 broken)
    62_two_col_newsletter_pull_quote      rows 28/31 intact -> 26/31 intact  (2 broken)
    magazine-2col-pullquote-spanning      rows 29/35 intact -> 27/35 intact  (2 broken)

**And the denominator moved on all three.** The gate records it as INFO on every one:

    315_gazette_notification           t08 population 26 -> 33
    62_two_col_newsletter_pull_quote   t08 population 30 -> 36
    magazine-2col-pullquote-spanning   t08 population 38 -> 42

The `.txt` carries seven, six and four MORE rows than it did when the baseline was taken, so rows that
did not exist on 05 Dec are being counted as "became broken". The honest reading is not "three
documents regressed" and not "nothing regressed": it is that **the baseline is five days older than the
engine and its row population no longer matches**, so this gate cannot answer its own question until
the baseline is re-recorded against the current engine.

That re-record is not done here on purpose. `--baseline-from-txt` re-records from `.txt` files already
on disk, and re-recording a baseline from the output of the change you are testing is how a gate stops
being a gate. The next run should either re-record from a known-good tree or work the three documents.

## Reproduce

    bash tools/p2w-bench/txt-gate/regress-txt-gate.sh        # exit 1, GATE: FAIL, 3 regressed
    python3 -c "import json;d=json.load(open('/scratch/work/gate-run/report.json'));print(d['gate'],len(d['regressed']),len(d['improved']))"
