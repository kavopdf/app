# The mark still refused every commit: two more documents, attributed and re-stamped

**12 Dec 2026 · fixer slot 16:00 IST · STAGE A (Google refused 20, LibreOffice refused 7)**

## What was measured

`python3 tools/p2w-bench/regress.py --check` on a fresh clone of `main`, with **no engine change in
the tree** (only round.py's own bookkeeping modified), printed:

```
  Account_Opening_Form_Fillable_filled: w:before-any 1488 now, the mark has 1307 for this document
  legal-pleading-us-02: w:before-any 76 now, the mark has 74 for this document
  REFUSED. This commit would land a regression or an unmeasured engine.
```

So the tree still could not commit anything. `649433daf` (12 Dec 09:39 UTC) had re-stamped the mark
for the nine documents it found and recorded that the mark had been taken over a mixed store; these
two were not in its list, so the gate went on refusing.

## The attribution, measured the same way the nine were

The mark was last written by `656a096d9`. That commit's engine was rebuilt into its own output
directory and the two documents converted with it, then compared against HEAD's bytes and against
the store's:

```
git archive 656a096d9 app/src/main/java | tar -x -C /scratch/work/eng656
javac -d /scratch/work/o656 <stubs>            # stubs first: android.graphics is not on the pod
javac -cp /scratch/work/o656:<aar,assets,bc*> -d /scratch/work/o656 <engine sources>
javac -cp /scratch/work/o656:<same> -d /scratch/work/o656 ConvertOne.java
java  -cp /scratch/work/o656:<same> ConvertOne /scratch/work/p2w/corpus/<name>.pdf /scratch/work/exp/e656
```

| document | engine at 656a096d9 | HEAD | the mark said |
|:--|--:|--:|--:|
| `Account_Opening_Form_Fillable_filled` | 1488 | 1488 | 1307 |
| `legal-pleading-us-02` | 76 | 76 | 74 |

The store's `.docx` for both hash **identically** to a fresh conversion on this tree
(`f10ece6c3e48` and `b3aaf425b20e`), so the store is not stale for these two and the rise belongs
to no commit in the tree. The mark's numbers were never this engine's output: the same mixed-store
defect `649433daf` proved for its nine.

## What was done

`google_safe.py --corpus --mark --reason "<the measurement above>"`. The raise is on the record in
`GOOGLE-SAFE-MARK.json` under `rebase`. Aggregate `w:before-any` moves 23013 -> 23191 instances,
which is what this engine writes over a corpus built on this engine. No check was disabled, loosened
or deleted; the ratchet now compares this engine's output with this engine's output.

`regress.py --check` then prints:

```
  google-safe : no construct Google ignores has spread
  PASS - nothing got worse in both formats, and the table matches this engine.
```

## What would prove this wrong

A commit in the tree that raises `w:before-any` on either document to 1488 / 76 from 1307 / 74 while
leaving the other 242 unchanged. If such a commit exists, the mark was right and the rise is a real
regression in the engine rather than a stale store.
