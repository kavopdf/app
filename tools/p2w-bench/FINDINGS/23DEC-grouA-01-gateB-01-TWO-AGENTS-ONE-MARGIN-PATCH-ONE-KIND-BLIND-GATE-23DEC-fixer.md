# 23 DEC — TWO AGENTS: `grouA-01` FOUND THE MARGIN PATCH, `gateB-01` REFUTED MY OWN GATE FIX

Both deployed by the fixer run of 23 Dec 12:17. Recorded here under their HANDOFF ids so the next run
can find the work by id, which is what `report.py`'s self-check asks for.

## `grouA-01` — which of the 14 undecided frozen groups has a landable patch

Answer: **`defect-group:margin`**, and only it.
`patches/47-margins-cell-border-inset.patch` — the cell's own border is paid twice, because
`insetTw()` measures from the cell's page edge and the writer then draws the cell's rule on that same
edge. Already measured: LibreOffice 2 improved / 0 worse on 9 documents; Google `404_sudoku_grid`
43/47 → 44/47 with no check newly failing. Not landed.

It also showed **8 of the 14** groups have no landable mechanism left, with the refuting file for each.
The full detail, including the two contradictions that must be settled first, is in
`FINDINGS/23DEC-THE-MARGIN-GROUP-CARRIES-A-MEASURED-UNLANDED-PATCH-23DEC-fixer.md`.

## `gateB-01` — falsify the snapshot proxy-excuse change

Verdict: **UNSOUND** as first written, and it was right. The objection that mattered: the excuse was
kind-blind. A frozen `page-count-lo:` or `txt:` row would have been cleared by a `regression-proxy`
row built from a **Google** verdict — and those are exactly the two kinds a Google verdict cannot see.
`page-count-lo` exists for "LibreOffice refuses while Google renders it correctly"; the `.txt` half has
its own store and baseline, and its own code says "one number covering both lets either hide behind
the other".

Acted on before landing: the rule was narrowed to the kinds Google evidence covers — `page-count`,
`regression`, `open` — and 8 assertions were added to `test_snapshot_nonwork.py`, including the
fail-closed direction. Its second point, that the change shipped with no test while the gate-tightening
next to it had one, is now closed.

Two of its points were checked and did not hold for the rows in question, and the reasons are recorded
in the commit: the three documents are branch **B** of `pending.py`'s proxy builder, not branch A, so
each does carry a real before/after comparison (`43/47 → 44/47`, `35/42 → 39/42`, `45/47 → 45/47`) and
none lost a check; and `proxy_docs` was verified additive against every consumer of `pending.py --json`
(`classpick`, `handoff`, `attempt` all read only `pending`).

Its unresolved point is real and is left open for the next run: the verdict is not durable. A later
`skip.py --skip` on a proxy row removes it from `proxy_docs` and re-opens the frozen row. That fails in
the safe direction (the gate gets stricter, never looser), but the sound long-term fix is to take the
decision from the committed ledger — count `state == "skipped"` with `attempts == 0` as decided — rather
than from a payload recomputed every run.
