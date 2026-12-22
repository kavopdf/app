# Tracking an arbitrary row pitch in both renderers

**The invariant that decides everything.** Google lays a declared height one bucket up:
`laidTw(d) = (round(d/15)+1)*15` (DocxWriter.java:109-111). For an integer declaration the gap
`laidTw(d) - d` ranges over 8..22 twips and never falls below 8 (laid 375 needs d in [353,367];
laid 360 needs d in [338,352]). Write `g = laid - d >= 8`. LibreOffice lays `d` itself. So over
k rows, Google's error `G_k = sum(laid_i - P)` and LibreOffice's `L_k = sum(d_i - P)` satisfy
`G_k - L_k = sum(g_i) >= 8k`. You cannot bound both: bound Google and LibreOffice runs short at >= 8 tw (0.4 pt) per row; bound
LibreOffice and Google runs long at >= 8 tw/row. Everything below is that trade, spent as cheaply
as possible.

A bounded Google error forces `mean(laid) = P` exactly; laid heights are multiples of 15 and
368 = 8 (mod 15), so a period n must have 15 | n — the shortest period for P = 368 is 15 by
arithmetic, not by search.

## 1. The patterns

**P = 368 tw (18.40 pt).** 368 sits between laid 360 and laid 375; the per-row deviations available
are -8 and +7. Pattern, declared twips for rows 1..15: `367, 352, 367, 352, ... 367` — eight rows
at 367, seven at 352, i.e. odd rows declare 367, even rows 352, which Google lays as 375, 360,
375, 360, ... **Max |G_k| = 7 twips (0.35 pt); period 15.** Found by exhaustive search over all
C(15,8) orderings and all 15 phases; 6 twips is infeasible even when laid 345 and 390 are allowed.
Over 20 rows (one period plus five) the max stays 7 tw, final +5 tw. The shipped mix (mean 382.5 tw
laid) drifts +14.5 tw = +0.73 pt per row — the instrument's +0.75 pt/row, rounded — unbounded.

**P = 300 tw (15.00 pt).** 300 is itself a multiple of 15, so one declaration tracks it: declare
**292** (= 300 - 8) and Google lays 300 = P exactly. **Period 1, max |G_k| = 0** — the whole fix for
the 15.00 pt case the file documents, which today declares 300, is laid 315, and runs +0.75 pt on
every row.

## 2. What the pattern costs LibreOffice

LibreOffice honours the declaration, so its per-row error is `d - P`.

P = 368, bucket-top declarations: 367-rows cost -1 tw, 352-rows cost -16 tw; mean
(8·(-1) + 7·(-16))/15 = **-8.00 tw/row = -0.40 pt/row**, and -160 tw = -8.0 pt over 20 rows. This is
the minimum possible: every declaration sits 8 tw under its own bucket top, so
mean(d) = mean(laid) - 8 = P - 8. The declaration chosen *inside* the bucket matters as much as the
bucket sequence: the pitch-anchored 360/352 pair gives the identical Google result (max 7 tw) but
costs -11.73 tw/row, -232 tw = -11.6 pt over 20 rows.

P = 300: constant 292 costs -8 tw/row, -8.0 pt over 20 rows.

**Can it be kept within the same 8 twips? No** — not at any k >= 2 and not by any schedule, by the
invariant above. The best achievable bound is **|L_k| <= 8k twips (0.4k pt)**, and it is attained;
bounding LibreOffice instead leaves Google at >= 8k. At the file's 5 pt pixel tolerance, 0.4 pt/row buys 12 rows — the arithmetic behind
ROW_RUNG_MAX_ROWS = 10 at the old 0.5 pt rung.

Caveat: this is a model of LibreOffice, not a measurement. The measured LO dy on
bank-statement-5-pages is -0.21 pt constant, which a +14.5 tw/row drift cannot produce — there LO
lays rows at something other than trHeight, so this column is a worst case, not a prediction.

## 3. Does the existing machinery express it?

No. `laidTw()` is exactly the right primitive and needs no change. `rungRepairs(int rowHeightTw,
float pitchTw)` is stateless and returns a boolean — one bit per row ("declare rowH" or "declare
rowH - 10"), evaluated against that row alone. The pattern needs the opposite: a declaration that
depends on the row's index within the table, chosen from a running accumulator. The nearest
existing state is the excess controller (`rowRungBaseTw`/`rowExcessTw`/`rowOffBase`,
ROW_EXCESS_BUDGET_TW = 120, ROW_RUNG_DOWN_TW = 5): it carries state and bounds a cumulative
quantity, but it is a threshold-and-credit controller on a 5-tw quantum, it only subtracts, its
reference is the table's lowest declaration rather than P, and it only sees rows within 60 tw of
that base. A new index-dependent rule is needed. Lines that would have to change:

- `:132-136` `private static boolean rungRepairs(int rowHeightTw, float pitchTw)` — the signature
  must take the row index and the accumulator (or be replaced by something like
  `int declarationFor(int rowIdx, int pitchTw, int errTw)`), and the -10 rung becomes a bucket-top
  choice.
- `:9855-9858` the rung site — `if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW &&
  keepRows <= ROW_RUNG_MAX_ROWS && ...) rowHeightTw -= ROW_RUNG_UNDER_TW;` — where
  ROW_RUNG_MAX_ROWS = 10 (`:94`) refuses precisely the long tables a tracking pattern exists for.
- `:9884-9897` the excess block and its constants (`:143-158`) — subsumed by the accumulator.
- `:9991` the emission — writes whatever `rowHeightTw` is, so it needs no change.
- `:109-111` `laidTw()` unchanged; it is what the accumulator is built on.

## 4. The one risk

Declaring rows up to 22 tw below their laid height and 16 tw below the pitch makes LibreOffice and
Word lift the foot of every table by 0.4 pt a row, so on a multi-page table the accumulated 0.8 pt
at row 2 through 8 pt at row 20 can carry a running footer or an anchored shape across a page
boundary — a reflow and page-count change no per-row arithmetic predicts, which only the full
244-document regression (18_displacement plus page count, both renderers) can catch.
