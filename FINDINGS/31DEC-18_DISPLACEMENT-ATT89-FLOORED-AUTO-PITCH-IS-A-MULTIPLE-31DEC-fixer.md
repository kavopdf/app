# 18_displacement, attempt 89 (31 Dec 2026) — the floored AUTO pitch is written as a MULTIPLE:
# 11 documents move, 3 LibreOffice documents become clean, one Google check is lost -> reverted

Built, converted (244 in 1.9 min), measured in Google on all 11 moved documents
(release `p2w-att89-floorrule-31dec`, suffix `att89floor`), **reverted**.

Tree back at `f3653aef41a937d4`; store restored from git; `gverify.py --report`: 244 verified /
42 clean / 0 refused; `regress.py --check` PASS.

## 0. Where the run started

Stage C: google 0 of 244 refused, libreoffice 0 of 244 refused, `snapshot.py` CLEAR, gate open.
`truthnow.py`: clean 42 of 244, engine `f3653aef41a937d4`. Class: `18_displacement`
(94.3% of the leverage, 49 documents one check from clean).

## 1. The construct

`DocxWriter.spacing()`, the AUTO branch's floor path (two sites: the `widgetAuto` arm and the
generic arm). When the pitch the page drew is shorter than the reader's box the branch floors
`w:before` at zero and writes the WHOLE pitch into `w:line` — and leaves `w:lineRule="auto"`.
Under `auto` that number is not a length: both readers read it as 1/240ths of their own single
line height. `300_prescription_rx`'s 26 pt "Rx" heading is written `w:before="0" w:line="477"
w:lineRule="auto"` for a 23.85 pt pitch and both readers lay (477/240) * r * size —
62.79 pt in Google, 59.2 pt in LibreOffice — for a line the page drew at 23.85 pt.

Change (attempt 89): when the floor fires and the pitch is longer than one 240-twip line,
write `w:lineRule="exact"` with the same `w:line`. LibreOffice honours the length, Google
ignores the rule and lays its own r*size box; neither multiplies it. Below 240 twips the
multiple is the smaller of the two and `auto` is kept.

## 2. The measurement — 11 of 244 `word/document.xml` moved, all 11 rendered in Google

| document | Google | LO |
|---|---|---|
| 300_prescription_rx | 45/47 -> 45/47, med_dy **65.5 -> 34.7** | 46/47 -> 46/47 |
| 305_vaccination_certificate | 39/47 -> 39/47, med_dy 14.4 -> 13.2 | 46/47 -> 46/47 |
| **312_affidavit_stamp_paper** | 38/42 -> **37/42, LOST 59_shape_anchor**, med_dy 28.8 -> 8.5 | 40/42 -> **42/42 CLEAN** |
| 323_credit_card_statement | 42/47 -> 42/47, med_dy 26.6 -> 25.5 | 46/47 -> 46/47 |
| 341_shipping_manifest | 46/47 -> 46/47, med_dy 20.8 -> 17.3 | 46/47 -> 46/47 |
| **361_product_catalogue_grid** | 40/42 -> **41/42, GAINED 59_shape_anchor**, med_dy 4.9 -> 2.1 | 41/42 -> **42/42 CLEAN** |
| **375_attendance_register** | 44/47 -> 44/47 | 45/47 -> **47/47 CLEAN** |
| 381_incident_report_timeline | 46/47 -> 46/47, med_dy 13.5 -> 10.5 | 46/47 -> 46/47 |
| 390_wide_data_appendix | 44/47 -> 44/47 | 44/47 -> 45/47 (gained 59_shape_anchor) |
| eq-mixed-06 | 32/42 -> 32/42 | 31/42 -> 31/42 |
| newspaper-2col-fullwidth-headline | 39/42 -> 39/42, med_dy -49.4 -> **-135.3** | 40/42 -> 40/42 |

* Google clean count: **42 -> 42** (0 gained, 0 lost).
* LibreOffice clean: **76 -> 79** (312, 361, 375 become clean) — but LO is the secondary gate.
* Google: **312_affidavit_stamp_paper lost `59_shape_anchor`** (38/42 -> 37/42). The paragraph
  the change moves there is the 20 pt "Rs. 100" stamp-paper line (`w:line="441"`); the text moves
  up 20 pt towards the source (med_dy 28.8 -> 8.5) and the offset inside the drawn stamp box no
  longer agrees. LO gained that same check on the same document.
* `newspaper-2col-fullwidth-headline` med_dy got much worse (-49.4 -> -135.3) though its failed
  set is unchanged (three 31/23 pt masthead paragraphs, `w:line` 521/441/440).

## 3. Verdict — REFUTED by the gate, reverted

`regress.py --check`:

    docx: 1 document(s) fail MORE of Google's 42 checks than the committed results:
    312_affidavit_stamp_paper  4 -> 5 failing
    REFUSED.

Google is the primary renderer and there is no override. The construct is real and large (med_dy
halved on 300, three LO documents clean), but one document gets worse in Google, so it cannot
land as written.

**Tried and rejected inside this run:** a `!pageFirst` guard (the first paragraph of a page). It
moved the same 11 documents — none of these headings carries `pageFirst`, because the flag is the
page-break flag, not "first on page". No other document-visible guard separates 312 from the
other ten: 312's paragraph is 20 pt at a 441-twip pitch, `newspaper-2col` has 23 pt at 441 and 440.

## 4. What this leaves

* The floor path is a genuine engine bug (a length written where a multiple is read) worth
  20-35 pt of displacement on 11 documents. Its blocker is one Google check on one document,
  `59_shape_anchor` on 312 — a text-to-drawn-box relation, not a displacement.
* The next run should either find the shape guard the engine already has for other arms (the
  box-exact arm's `boxExactDocOk` is "no wps:wsp", which admits all 11, so it does not separate
  this case) or land the change on documents that carry no drawn rectangle at all.
* `newspaper-2col-fullwidth-headline`'s -135.3 pt says the exact rule is wrong for a paragraph
  whose pitch is LONGER than its own box by more than a little; a `pitch >= 1.15*size` guard was
  not tried.

## 5. Sub-agents — 2 deployed, both answered

1. **Agent A (300 residual)** — decomposed the +28.4 pt left by attempt 88 on
   `300_prescription_rx` from the att88 release asset, the source PDF and the stored HEAD
   record: the biggest term is the 26 pt "Rx" paragraph written `w:line="477" w:lineRule="auto"`
   (+31.2 pt at the foot of the page, +38.94 pt on the line), and named the floor-path rule as
   the edit. Report: `/scratch/input/300_RESIDUAL.md` (also `FINDINGS/300_RESIDUAL-ATT88-31DEC-agent.md`).
2. **Agent B (risk check of that edit)** — censused the repository's committed .docx for the
   construct (30 paragraphs, 12 documents), confirmed the `pitch > 240` boundary, and measured in
   LibreOffice that the auto form lays 59.2 pt where the exact form lays 23.8 pt on a 26 pt line.
   Report: `FINDINGS/FLOOR-RULE-RISK-ATT89-31DEC-agent.md`.

## 6. Files

* release: `p2w-att89-floorrule-31dec` (11 assets, the attempt's build)
* moved list: `/scratch/work/att89_moved.txt`
