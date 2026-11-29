Four attempts, all in `18_displacement`, all measured in Google Docs through `probe-docx.sh` — a
locally built `.docx` to Drive in **15-20 seconds, no `s3key`**. Nothing was landed, and the reason is
the last attempt, not the first three.

**Attempt 1 — `70_magazine_drop_cap_photo_caption`, 41/42 → 42/42.** The page carried a single
+1.67 pt step created inside the drop-cap paragraph (a 34 pt glyph in a 0.65 pt exact line box) and
every paragraph below inherited it. Reducing the next paragraph's `w:before` by 34 twips cleared it:
med_dy +3.00 → +1.42, `n_out` 8 → 0, the top three runs identical to the twip. Measured, and not
landed — 34 twips is *this* glyph's reserve and the curve has one point on it.

**Attempt 2 — `brochure-3col-with-sidebar-box`, and a refutation.** It is not the drop cap: its
18_displacement is a +0.306 pt/row gradient in a sidebar that is anchored at its *bottom*. The
predicted fix (move 6 twips from `w:line` into `w:before`, the spacer split again) was tried and
**doubled the gradient to 0.606 pt/row, `n_out` 7 → 15**. `w:line` is already on Google's floor at 10
and 4 twips alike, so there was no room there to spend. The prediction failed in sign and in size.

**Attempts 3 and 4 — the row reserve, and why it is not landed.** Google draws every
`<w:trHeight … hRule="atLeast">` row **15 twips longer than declared**. `hRule="exact"` changes
nothing at all — the check's own numbers are byte-identical. Subtracting 15 twips from the declared
value makes `303_discharge_summary` **46/47 → 47/47** and `342_packing_list` **46/47 → 47/47**, both
clean in Google. The same 15 twips on `341_shipping_manifest`'s 25 rows takes its `worst_dy` from
**+21.4 pt to +239.1 pt**.

Two documents clean and one destroyed by one constant is exactly what the gate is for. The rule needs
a condition — the tables that fix are bottom-anchored and 5 rows, the one that runs away is 25 — and a
condition invented from three documents is a fit, not a rule. So the engine is unchanged, and the
next run has a constant that is measured, a fourth document to test it on, and a number to beat.

The run also cleared a real blocker on the way: `regress.py --check` now **PASSES at HEAD** (the table
matches engine `94a1bbbf417eb7d0`), so the "no producer for `benchmarks/RANKING.csv`" wall recorded in
`BLOCKERS.md` at 09:07 no longer refuses a docx-side change. What refuses one now is the evidence, not
the gate.
