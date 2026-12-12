# The flow-paragraph lead is on no refused page, and 17 of the 20 are already over in the model

**12 Dec 2026 · fixer slot 14:54 IST · STAGE A · attempt 2 on `page-count:newspaper-2col-fullwidth-headline`**
**Engine in tree `30b5fab92ee3657c` (unchanged) · Google refused 20 · LibreOffice refused 7**

## What was going to be built, and the one measurement that killed it

The 03:54 finding named the next arm in its own words:

> "The next arm should measure the flow the model charges nothing for at all: `flowParagraph` … That
> is the only emitter in the writer that both halves of the model are blind to, and it is one
> function."

`flowParagraph` (`DocxWriter.java:6571`) writes no `w:spacing` at all, so `spacingTw` (`:633`)
charges the paragraph 0 and `googleExtraTw` (`:5381`, `:6312`) charges it 0, while Google lays a full
line box for it. The hypothesis: every page whose flow carries such a paragraph is judged short by a
line box per line.

**It cannot touch a single one of the 20 refusals.** Counted on the built `.docx` of all 20, the
number of paragraphs that carry the flow shape - `<w:pPr>` with `snapToGrid`, no `w:spacing`, no
`w:drawing`, no text box - is zero in every one of them:

| document | paragraphs | flow-shaped |
|:--|--:|--:|
| `041122-Account_Opening_Form` | 1273 | **0** |
| `Account_Opening_Form_Fillable_filled` | 1307 | **0** |
| `Prakashan_Print_Fidelity_Handbook` | 1273 | **0** |
| `390_wide_data_appendix` | 404 | **0** |
| `341_shipping_manifest` | 305 | **0** |
| `price-list-2col-dense-right-aligned` | 250 | **0** |
| `bus-timetable-station-left-times-right` | 173 | **0** |
| `eq-matrix-05` | 172 | **0** |
| `price-list-right-aligned-amounts` | 159 | **0** |
| `itr-computation-with-slab-table` | 142 | **0** |
| `newsletter-3col-header-footer` | 117 | **0** |
| `320_balance_sheet_statutory` | 88 | **0** |
| `360_restaurant_menu` | 78 | **0** |
| `newspaper-2col-fullwidth-headline` | 61 | **0** |
| `300_prescription_rx` | 56 | **0** |
| `59_landscape_mixed_portrait` | 54 | **0** |
| `330_cad_drawing_sheet` | 51 | **0** |
| `363_warranty_card` | 34 | **0** |
| `script-devanagari-heavy-08` | 33 | **0** |
| `401_trifold_brochure` | 28 | **0** |

The arm was not built. It is refuted for this refusal set, not for the corpus - a document whose
filled form values or annotations route through `:4971` would still be the case it addresses, and
none of the 20 is that document today.

## The census that came out of it, and what it says about the class

`-Dp2w.debugBudget=1` on all 20, HEAD engine, one page each unless stated. `written` is the page's
own sum, `extra` the Google excess the model charges, `budget` the paper:

| document | written | extra | written+extra | budget | over by |
|:--|--:|--:|--:|--:|--:|
| `320_balance_sheet_statutory` | 15640 | 1271 | 16911 | 16836 | **75** |
| `363_warranty_card` | 15681 | 2985 | 18666 | 16836 | **1830** |
| `390_wide_data_appendix` | 11227 | 727 | 11954 | 11904 | **50** |
| `bus-timetable-station-left-times-right` | 16159 | 1299 | 17458 | 16836 | **622** |
| `price-list-2col-dense-right-aligned` | 16215 | 933 | 17148 | 16836 | **312** |
| `price-list-right-aligned-amounts` | 16056 | 1077 | 17133 | 16836 | **297** |
| `itr-computation-with-slab-table` | 16773 | 866 | 17639 | 16836 | **803** |
| `300_prescription_rx` | 16002 | 2751 | 18753 | 16836 | **1917** |
| `360_restaurant_menu` | 15441 | 1187 | 16628 | 16836 | under 208 |
| `330_cad_drawing_sheet` | 11339 | 766 | 12105 | 11904 | **201** |
| `341_shipping_manifest` | 11507 | 750 | 12257 | 11904 | **353** |
| `401_trifold_brochure` | 6233 | 2074 | 8307 | 11904 | under 3597 |
| `script-devanagari-heavy-08` | 12791 | 2717 | 15508 | 16836 | under 1328 |
| `eq-matrix-05` | 8447 | 4560 | 13007 | 16836 | under 3829 |
| `newsletter-3col-header-footer` | 16847 | 19944 | 36791 | 16836 | **19955** |
| `newspaper-2col-fullwidth-headline` | 16389 | 12863 | 29252 | 16836 | **12416** |
| `59_landscape_mixed_portrait` (p1) | 16117 | 3302 | 19419 | 16836 | **2583** |

**Seventeen of the twenty are already over the sheet in the writer's own model.** For those the
class is NOT "a model that under-counts and writes the page as it stands": the page test sees the
overrun, the ladder rewrites the page, and Google still answers two sheets. Measured on `320`:

```
BUDGET   written=15640 flow=15808 extra=1271 pinned=1814 cellGrow=3507 budget=16836
FOOTERGAP grow=3507 gave=199 auto=15809 budget=16836
AUTOPAGE exact=15640 google=16911 extra=1271 budget=16836 auto=15809
```

The rewrite lands the page at **15809 twips, 1027 twips under the paper**, and Google still puts a
sheet 2 on it. So on these documents the rewritten page's own sum is at least 1027 twips short of what
Google lays - and `cellGrow=3507` with `gave=199` says where the uncharged height is: **3308 twips of
table growth the rewrite's own sum never sees.** That is a different arm from the one that was
refuted on 12 Dec at 13:20 (charging growth to a page that fits), because here the page is already
being rewritten: the scope is "a page the ladder has already decided to rewrite", not the corpus.

Three of the twenty are **under** the budget in the model and are refused anyway
(`360_restaurant_menu` 208 tw of slack, `script-devanagari-heavy-08` 1328, `eq-matrix-05` 3829) - the
genuine under-count shape, and `360` is already recorded as a wrapped leader-dot line (a width
defect, not a height one).

## The three LibreOffice-only refusals are not a box problem, and closing them by `exact` would be a clip

`78_mixed_english_devanagari_line` (1 -> 2), `script-tamil-01` (1 -> 2) and `legal-indian-court-03`
(2 -> 3) are refused in LibreOffice and fine in Google. The 11 Dec finding measured that writing the
floored auto box as `lineRule="exact"` takes all three to their source count. This run measured why
that is not a fix:

```
script-tamil-01              BUDGET written=13680 flow=13805 extra=10114
                             AUTOPAGE exact=13680 google=23794 auto=13482
```

`exact` is 13680 twips for 26 drawn lines at a 29.1 pt median pitch - the engine's `w:line` on those
paragraphs is a hairline, and LibreOffice **honours** `exact`. So the document's one-page LibreOffice
render today is a page whose lines are squeezed to boxes far below their type, exactly the shape the
12 Dec `LO-TRHEIGHT-EXACT-IS-A-HARD-CLIP` finding measured on a table row. Writing `exact` to close
these three refusals would close them by clipping. The honest number for those documents is the two
LibreOffice sheets the auto construct already gives.

## What is NOT claimed

No document became clean, no refusal moved: Google **20**, LibreOffice **7**, before and after. No
engine change is in the tree; the corpus is the tree engine's own build and `regress.py --check`
prints PASS.

## What the next run should do with this

1. **Do not build the flow-paragraph charge for this refusal set.** It reaches none of the 20.
2. The arm the census points at: on a page the ladder has ALREADY decided to rewrite, charge the
   table growth the rewrite does not pay (`cellGrowTw - gaveTw`) to the rewrite's own sum, so the
   squeeze factor is computed against what Google lays. `320` names it: 3308 twips uncharged against
   a 1027-twip clearance, and the page still breaks in Google.
3. `newsletter-3col-header-footer` and `newspaper-2col-fullwidth-headline` are over in the model by
   12416 and 19955 twips - an excess larger than the whole sheet, which no squeeze can pay. Those two
   are not height arithmetic; they are a construct that Google lays at a different height entirely,
   and they should be measured as their own shape before another arm is spent on them.
