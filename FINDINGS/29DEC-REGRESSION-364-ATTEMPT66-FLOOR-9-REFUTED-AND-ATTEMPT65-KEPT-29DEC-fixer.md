# regression:364_event_ticket attempt 66 — the 9.0 pt floor is a no-op; the row is the price of attempt 65

**29 Dec 2026 · fixer slot 22:59 IST · Stage B row reopened by attempt 65** · engine back to
`f3f2ab4802b352ad` · **attempt 66 REVERTED**

Attempt 65 (18_displacement, box-exact exact branch, 9.5 pt floor dropped) made
`304_package_insert_small_print` and `317_rti_response` clean in Google (clean 36 -> 38 of 244) but
also moved this document's 6.5-8.5 pt hairline paragraphs: LibreOffice share@5 1.64 -> 2.23 while
its Google failed set did not change (5 before, 5 after; med_dy 50.7 -> 46.9, worst_dy 210.2 ->
60.7). `snapshot.py` re-opened the frozen row `regression:364_event_ticket` (1 still open).

Attempt 66 put the floor back at 9.0 pt (`size < 9.0f` in `boxExactExactEm`): engine
`0165878d51ac3e79`, 244/244 converted, 18 of 244 word/document.xml moved, all 18 measured in Google
(release `p2w-att66-floor9-29dec`, suffix `att66floor9_29decA`). Result: **0 documents clean** -
304 back to 2 failed, 317 back to 1, 392 back to 3; the state is exactly attempt 64's. The 9.0-9.5
band adds nothing: 317's clean came from its 8.5 pt paragraph, and 364 has an 8.5 pt paragraph too,
so no floor separates them.

REVERTED to the attempt 65 engine `f3f2ab4802b352ad`; corpus reconverted 244/244; the 18 records
re-measured (`p2w-att65-floor-29dec`, suffix `att65floor29decB`); Google clean 38 of 244, LO 77,
refused 0/0, `regress.py --check` PASS.

The row stays open (attempt 1 of 5). Restoring 364 costs the 2 documents attempt 65 made clean.
