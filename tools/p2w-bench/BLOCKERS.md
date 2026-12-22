# BLOCKERS

## 22 Dec 2026, fixer slot 22:21 IST

**Unresolved: the hairline-exact-line class needs an engine change, not a property, and cannot be
landed safely in the time left in this slot.**

Two rows worked and three arms measured, all refuted with numbers:

| arm | result |
|---|---|
| `-Dp2w.anchorkeep=0` | byte-identical `document.xml` on `364_event_ticket` (`zeroGapAnchored=0`) |
| `-Dp2w.lineRule=auto` | LO goes 1.6 pt → 13.4 pt worse |
| `autoEm` 1.15 / 1.18 / 1.20 | −13.4 / −14.9 / −15.8 pt, monotone away from zero |
| `-Dp2w.pagepos` | already on at HEAD (`pagepos=0` reproduces HEAD byte-for-byte) |

`364_event_ticket` and `401_trifold_brochure` are the same class: every flow paragraph is a hairline
`lineRule="exact"` line, LibreOffice honours it and is correct to ≤1.6 pt, Google does not implement
it and accumulates 74.9–85.9 pt median / 99.4–245.3 pt worst down the page. The fix is to stop
emitting the flow as hairline paragraphs — anchor the text or pay the pitch in `w:before` alone — and
that is a change to *what gets anchored*, which must be built, converted over 244 and regression
checked. Attempting it inside this slot's remaining minutes would risk a regression across the
corpus, which the non-negotiables forbid, so it is written down rather than rushed.

Full evidence: `FINDINGS/22DEC-ROW1-364-IS-GOOGLE-ONLY-AND-NEITHER-CONSTRUCT-SERVES-BOTH-22DEC-fixer.md`.

## Table (the release gate reads a row dated today whose `unresolved` cell starts with yes)

| date | what I was doing | the obstacle | unresolved |
|---|---|---|---|
| 2026-12-22 | Stage B, rows 1 and 2 (`364_event_ticket`, `401_trifold_brochure`) | the hairline-`lineRule="exact"` class needs an engine change in what gets anchored, not a property; the four cheap levers are measured and spent, and landing a construct change inside the remaining minutes would risk a corpus-wide regression | yes |
