# 26 DEC — agent read: the SCOPED `wps:txbx` text hoist is an untried, evidence-backed arm for `defect-group-big:chars-missing` (3/10)

**Agent:** read-only, 26 Dec 2026. Nothing edited, nothing built, no external service called.

## What refused the 07 Dec hoist

The **LibreOffice-leg `share@5px`** on the whole-corpus conversion: 244 converted, "better 3, same
225, worse 13" (`FINDINGS/TXBX-HOIST-PORTED-MEASURED-AND-BLOCKED-BY-THE-PROXY-07DEC-fixer.md:42-49`);
after an `inColumn` guard 12 remain, worst `eq-display-02` 9.54 → 21.10. `regress.py:7-19` refuses
any document worse by any amount. The Google verdict could not be taken in that slot (`07DEC:82-87`).

The escape hatch exists: `regress.py:1734-1743` ALLOWS a LibreOffice regression when Google's
failing-check count improved on the same document — it could not fire because no Google verdict
was taken.

## Narrower scopes — proposed vs measured

| scope | status |
|---|---|
| foot band only (`inFootBand`, 0.90) | **already landed 24 Nov** (`DocxWriter.java:698-704`; `61_two_col_abstract_spanning` 40/42 → 42/42) — not untried |
| `hoistable` flag, false on the stamp path | **proposed, never measured** (`07DEC:68-73`) — "the single change most likely to turn 12 regressions into 7" (an estimate, not a measurement) |
| only a single-line box with no fill and no border | **proposed, never tried** (`FINDINGS/364_EVENT_TICKET-CELL-BOX-IS-NOT-THE-LEVER-09DEC-fixer.md:135-137`) |
| extend flow-text conversion beyond the foot band (Prakashan, 349 boxes) | proposed with a probe, not run (`22DEC-PRAKASHAN-...-22DEC-relay.md:39-47`) |

## Ceiling

`benchmarks/gverify` × `FINDINGS/txbx_hoist_classification.csv` (04 Dec census, 51 `.docx` carry
`wps:txbx`): 61 of 244 fail `04_chars_missing`, 29 fail `44_header_footer`, 73 fail either; 50 of
the 73 join to the census, 33 predicted `CLEARS` `04`. Of the 13 single-page `44` documents, 12 are
in the census with `refused = 0`. **No document goes fully clean on the hoist alone** — no document
fails `04` alone (`txbx-01:127`).

## The code site and recoverability

`DocxWriter.java:8804`, immediately before `int id = ctx.shapeSeq++;` in the 14-argument
`anchorShape()`. Both `anchorBox` and `stampBox` reach it — which is why the hook cannot tell a
label from a stamp.

The port is committed as `FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch` (280 lines, 6 hunks,
commit `81c269bbf`) and **`git apply --check` still returns 0 at HEAD**. The stash it named is
gone (stashes are local).

## Verdict

**Untried and evidence-backed for `defect-group-big:chars-missing` (3/10)** as a scoped port with
the stamp/rotation guards; and the only named candidate for the 13 single-page `44` documents, on
indirect evidence only. The gate will refuse it again on the LO proxy unless the scope is narrowed
or a Google verdict is taken on the same documents first.
