# The hairline construct cannot be resolved by moving the box — two arms refuted on Google

**Date:** 18 Dec 2026 · **Run:** fixer, slot claimed 21:54 IST · **Engine in tree:** `4c4ab5349244b4f2`

**Stage at the time:** STAGE A. `gverify.py --report` — Google refused **3**, LibreOffice refused **0**.
Both refusal counts must reach 0 before anything else may be touched (OWNERSHIP.md §4).

The three Google refusals:

| document | Google | source |
|---|--:|--:|
| `041122-Account_Opening_Form` | 12 | 9 |
| `Account_Opening_Form_Fillable_filled` | 12 | 9 |
| `Prakashan_Print_Fidelity_Handbook` | 11 | 10 |

---

## 1. What the three documents have in common

Google Docs does not implement `w:lineRule="exact"`. The engine writes its pitch as
`w:before` plus a hairline `w:line` and relies on `exact`; LibreOffice and Word honour it, Google
lays its own line box and charges `w:before` on top. That is the whole defect class, and it is
already written down in `DocxWriter.java` in three places.

The two Account forms are the extreme case: **937 paragraphs** whose every run is `w:sz="2"`
(1 pt) and whose spacing is `w:before + w:line="1" lineRule="exact"`, on a page with
`w:pgMar` all zero. Google charges each of them a ~2.25 pt floor line box where the page drew
0.05 pt. Measured with `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1` on `041122-Account_Opening_Form`:

```
p1 16436 · p2 16436 · p3 6363 · p4 16436 · p5 18510 (+1674 over) · p6 18240 (+1404 over)
p7 16730 · p8 16644 · p9 12392          (sheet = 16836 tw)
```

Pages 5 and 6 are emitted **over the paper** while the flow model reads `needTw` 16728 / 16716,
i.e. the page passes its own budget while being 84 pt and 70 pt over the sheet. The total Google
charge across the nine pages is 28 282 tw = 1 414 pt = **1.68 A4 sheets** of line box the writer
never charged.

## 2. Why the gap-shaving arms cannot pay it — the pipeline already says so

`DocxWriter.java` around the even-shave arm states it directly:

> A page whose debt is larger than its gaps — the two Account_Opening_Form documents, where Google
> lays 12 sheets for 9 — is left exactly as it is for an arm that can pay it, because a partial
> shave there is displacement bought for no page.

Correct. 1 414 pt of line box cannot come out of `w:before` gaps.

## 3. ARM A — the `autoBox` advance identity. REFUTED. Google 12 → 14.

`spacing()` already carried the argument that the auto construct's licence is "leave the advance
unchanged", which holds only when the box taken out of `w:before` is exactly 240 twips:

```java
if ("advance".equals(System.getProperty("p2w.autoBox")) && autoScopeOk()) boxTw = 240;
```

Making 240 the default was tried (`if (!"em".equals(...)) boxTw = 240;`), engine rebuilt, the three
documents re-converted, uploaded to release `p2w-arm-box240-18dec-fixer` and rendered through
`gpage.py --suffix box240a`.

**What the engine model said:** it was *right* by its own arithmetic.

```
AUTOPAGE exact=16728 google=23917 extra=7189 budget=16836 auto=16728   (was 33437 with the em box)
FLOW page=5 writtenTw=16728 ... page=6 16716 ... all nine pages under 16836
```

The em box was emitting a **2.0x page** (33 437 tw against the exact page's 16 728) on every page
the rewrite fired, which is the mechanical reason every earlier attempt on these documents moved
their bytes and not their page count.

**What Google said:**

```
041122-Account_Opening_Form    14      (was 12)
```

Worse. The reason is decisive and general: the auto construct emits `w:line="240" lineRule="auto"`,
and Google lays `max(240, natural)` — a **12 pt minimum per line**. On a document built out of 937
sub-point fragments that is a 12 pt charge per fragment. The advance identity is exact on paper and
catastrophic in Google, because the thing Google refuses to honour is not `w:before` but the box.

Reverted to HEAD. No source change landed.

## 4. ARM B — `p2w.pitchinline=1`. REFUTED. Google 12 → 19.

The existing property moves the whole pitch into `w:line` and leaves `w:before="0"`, which removes
the double charge entirely for a reader that ignores `exact`. Property only, no source change:
converted the three documents with `-Dp2w.pitchinline=1`, release `p2w-arm-pitchinline-18dec-fixer`,
`gpage.py --suffix pili`.

```
041122-Account_Opening_Form    19      (was 12)
```

Far worse. With `w:before="0"` Google has nothing to compensate with and lays its own minimum on
every one of the 937 fragments with no counterweight at all. This also re-confirms the 08 Dec
rejection of pitch-in-line document-wide (median −25.18 on the LibreOffice score): it is not merely
expensive, it is wrong in the direction that matters.

## 5. The wall, stated plainly

**The hairline construct is already the least-bad of the three.** Moving the box up (240) costs 2
pages; removing `w:before` costs 7. Neither is a fix, and no constant in `spacing()` can be: Google's
floor is 12 pt per line and the page needs 0.05 pt.

The only route left is to stop emitting **937 separate 1 pt paragraphs**. Many of these fragments sit
on one baseline — they are continuation runs of one line, split by the extractor. Coalescing
fragments that share a baseline into a single paragraph with several runs would collapse 937 floor
charges into a few dozen, and it changes no ink. That is an emission-side change in the extractor /
`pageBody` path, not a spacing constant, and it has **not** been attempted or measured.

Anyone taking this row next should start there, not at `spacing()`.

## 6. What is proved, for the next run

1. Google's line-box floor is 12 pt and it applies per paragraph, not per run — so paragraph count,
   not line count, is the quantity to reduce. (Arm A, measured.)
2. The `autoBox` em box doubles the rewritten page (33 437 vs 16 728 tw). That is a real bug in the
   rewrite's own sum, independent of Google. It was not landed because with 240 the page count got
   worse, and a construct that doubles a page must not be made default.
3. `p2w.pitchinline` is not an escape hatch for this class. (Arm B, measured.)
4. `Prakashan_Print_Fidelity_Handbook` is a **different** carrier of the same law — 8–9 consecutive
   sub-point `exact`-line fragments inside a `w:cantSplit` / `w:trHeight="1270" hRule="atLeast"` table
   cell, where `spacingTw` deliberately charges cell paragraphs nothing (the row's `trHeight` is
   charged instead). Its `writtenTw` is **under** budget by 92.75 pt while Google needs 71.5 pt more
   than the sheet. The Account-form arms above cannot reach it. It needs the per-face line-height
   table (`Noto-Nastaliq-Urdu` measured at 2.26–2.75 em on its own export), which is a face metric
   and therefore a general rule, not a per-document one.

## 7. Measurement note — the instrument was validated first

Before any arm, `gpage.py --tag p2w-baseline-18dec-fixer --suffix base18f` on the three HEAD `.docx`
returned **12 / 12 / 11**, exactly the store's verdicts. So both arm numbers above are comparable to
the baseline, and the two Account-form `.docx` were confirmed byte-identical to the judged bytes
(`word/document.xml` sha256 `eb49bacc…` / `69cbd546…`).
