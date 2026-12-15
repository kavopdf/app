# The floored-line unit arm, narrowed to 6 documents, clears 3 LibreOffice refusals and makes 6 Google refusals. Not landable. And the reason is structural, not a tuning problem.

**15 Dec 2026 · fixer run · built, measured on both renderers, refused on the Google leg, engine reverted ·
nothing landed except this file and the two audits it rests on**

Engine at HEAD: `d7195d02345f1a1a`. The arm built the engine to `e80749f6ce0ea495`. The arm was reverted;
the tree is back on `d7195d02345f1a1a`.

---

## 0. What was proposed, and where it came from

Two audits ran before this arm and are committed beside this file:

    FINDINGS/15DEC-LO-REFUSALS-AND-THE-NARROWED-FLOORED-LINE-Onyx-Node.md
    FINDINGS/15DEC-PER-ELEMENT-CHARGE-VS-GOOGLE-LAST-INK-onyx.md
    lo-refusals-audit.csv, floored-line-narrowing-set.csv, 15DEC-per-element-charge-audit.csv

The first audited the six LibreOffice page-count refusals, named the construct that places the surplus
page for each with file:line evidence, and proposed a narrowing of the known unit defect at
`DocxWriter.java:313/318`: a paragraph whose pitch is under one line box is written
`w:line="<pitch in twips>"` under `w:lineRule="auto"`, where that number does not mean twips. LibreOffice
clamps a proportional spacing to half a line, so it lays 7.50 pt where the page drew 0.65 pt.

The narrowing: rewrite those tokens to `w:lineRule="exact"` — which makes them mean twips again — but only
on a document where **both** clauses hold:

    CLAUSE 1   sum of max(0, round(150*sizePt/11) - w:line)  >=  1370 tw
    CLAUSE 2   exactly one distinct w:line among those paragraphs

I re-computed the selection set from the `word/document.xml` of all 244 converted documents, independently
of the audit, and got the same six:

    table-of-contents-dot-leaders              31 floors, 1 pitch, 3696 tw
    legal-indian-court-03                      24 floors, 1 pitch, 3456 tw
    script-tamil-01                            25 floors, 1 pitch, 3418 tw
    legal-pleading-us-02                       19 floors, 1 pitch, 2869 tw
    bank-statement-horizontal-rules-only       19 floors, 1 pitch, 1539 tw
    78_mixed_english_devanagari_line           10 floors, 1 pitch, 1370 tw

So the proposal was sound as a *narrowing*, and I built it.

## 1. The build

`narrowFloorUnit(String xml)` in `DocxWriter.java`, a post-pass over the finished body, called **before**
the `if (result.pages.size() != 1) return xml;` guard — not after it, where the proposal put it. The
proposal's own §5d said "add one more post-pass at 2749-2762", which is inside the single-page branch; that
would have been a no-op on `legal-indian-court-03`, a two-page document, which is one of the three refusals
the arm exists to clear. Reading the code before writing it is what caught that.

Verified on the six, `-Dp2w.narrowfloor=0` (off) against default (on), `word/document.xml` compared:

    document                                identical   auto      exact
    78_mixed_english_devanagari_line        False       31->21    0->10
    bank-statement-horizontal-rules-only    False       56->37    0->19
    legal-indian-court-03                   False       96->72    1->25
    legal-pleading-us-02                    False       69->50    7->26
    script-tamil-01                         False       41->16    21->46
    table-of-contents-dot-leaders           False       54->23    0->31

Exactly the floor counts the audit named, and no other token in any of the six moved.

## 2. The LibreOffice leg — the arm does what it claims

`soffice --headless --convert-to pdf`, page count against the source:

    document                                source   OFF   ON
    78_mixed_english_devanagari_line            1      2     1   CLEARED
    legal-indian-court-03                       2      3     2   CLEARED
    script-tamil-01                             1      2     1   CLEARED
    legal-pleading-us-02                        2      2     2   same
    bank-statement-horizontal-rules-only        1      1     1   same
    table-of-contents-dot-leaders               1      1     1   same

Three refusals cleared, three unchanged, none worse. **LibreOffice refusals 6 -> 3.** On this leg alone the
arm is exactly what was predicted.

## 3. The Google leg — the arm is refused, and it is not close

Same build, two arms, two release tags, `tools/p2w-bench/gpage.py` (unique name per upload, deletes its own
copies, hashes the docx it fetched) — so this is a before/after on one build, not two builds under one name:

    tag p2w-narrowfloor-off-15dec-0605   suffix nfoff1    6 docx sha256, 6 distinct
    tag p2w-narrowfloor-15dec-0605       suffix nf1       6 docx sha256, 6 distinct

    document                                source   Google OFF   Google ON
    table-of-contents-dot-leaders               1         1            2   NEW REFUSAL
    legal-indian-court-03                       2         2            3   NEW REFUSAL
    script-tamil-01                             1         1            2   NEW REFUSAL
    legal-pleading-us-02                        2         2            3   NEW REFUSAL
    bank-statement-horizontal-rules-only        1         1            2   NEW REFUSAL
    78_mixed_english_devanagari_line            1         1            2   NEW REFUSAL

**Six new Google page-count refusals. Google refusals 15 -> 21.** Every document the arm touches is refused
by Google afterwards, including the three it clears in LibreOffice.

The mechanism is the one the brief already states and this arm walked straight into: `lineRule="exact"` is a
construct **Google does not honour**. Google lays its own 1.18 em box and charges `w:before` on top. Writing
the pitch under `exact` fixes LibreOffice's clamp and hands Google a full line box where the page drew a
0.65 pt hairline — 10 to 31 of those on a page is a whole extra sheet.

That is the same mechanism as the 14 Dec measurement that cost 15 documents on the pixel leg, seen from the
page-count side for the first time: it is not that the arm is badly tuned. It is that the arm *must* move
the token into a construct Google ignores in order to fix LibreOffice, and Google is primary.

**Google is primary. A change that clears LO refusals and adds Google ones is not a fix.** Refused on that
leg, engine reverted, and this file is the record.

## 4. The structural conclusion — this class cannot be closed by any `w:lineRule` value

This is the part worth more than the arm. For a floored fragment (a paragraph whose pitch is under one line
box) the two renderers need **opposite declarations**:

    w:lineRule="exact", w:line="13"     LO lays 0.65 pt (honours exact)   Google lays 12.98 pt (ignores it)
    w:lineRule="auto",  w:line="13"     LO lays 7.50 pt (clamps to half)  Google lays 0.65 pt (proportional)

Measured on this pod by a probe document, at 11 pt:

    w:line="13"  auto    -> 7.50 pt pitch    (fixed half-line, independent of the number)
    w:line="13"  exact   -> 0.65 pt pitch    (13 twips to the twip)
    w:line="240" auto    -> 15.00 pt pitch   (one line of the face)

LO's clamp is a **fixed half-line**, so no `auto` value under 50 % gives less than 7.50 pt; and `exact` is
ignored by Google, so no `exact` value gives Google the drawn pitch. There is no third value. **Every**
variant of this arm — the document-wide one measured 14 Dec, this narrowed one measured today, and any
future re-tuning of the two clauses — is a choice of which renderer to break.

So the class is not a line-rule problem. A floored fragment is a **continuation of the line above it** that
the reader split into its own paragraph; the only construct that lays 0.65 pt in both renderers is one where
no line box is declared at all — i.e. the fragment is **merged into the paragraph above it** at read time, so
there is one line, not two. That is a reader-side change (`PdfToWord` / the line grouping), not a writer
spacing token, and it is the arm the next run should build.

**Named for the next run: reader-side fragment merge.** Do not build another `w:lineRule` variant of this
class. Three are now measured and all three are refusals: document-wide (14 Dec, 15 pixel regressions),
narrowed (15 Dec, 6 new Google refusals), and the auto/autoEm=1.18 construct (12 Dec, 10 cleared / 3 worse,
and worse only on multi-sheet documents).

## 5. What this run measured, and what it did not

Measured:

* the six-document selection set, recomputed from all 244 `word/document.xml` (not taken from the audit);
* the token rewrite on all six, with the exact counts;
* LibreOffice page counts for both arms on all six, and the source counts;
* **Google page counts for both arms on all six**, from one build, two suffixed arms, six distinct docx
  sha256 per arm.

Not measured:

* the pixel leg (`share@5px`) under the arm. It was not run because the arm was already refused on the
  Google page-count leg, which outranks it — a document refused by Google is never compared line by line, so
  its share5 is not a score.
* the other 238 documents under the arm. The rewrite is document-scoped and provably touched only these six
  (the selection is computed from the finished body), so the other 238 are byte-identical by construction;
  the six above are the whole change.

Nothing was deleted, no detector was silenced, and no number here was reasoned out — each comes from a
command whose output is quoted in this file.

## 6. Re-verified on the engine that is actually in the tree

The engine moved under this run: HEAD was `d7195d02345f1a1a` when the arm was built and
`1f222952ba07cfbe` by the time the work was committed (another run landed a change while this one was
measuring). A number is only true for the engine it was measured on, so the whole A/B was re-run on the
engine in the tree, and the result is identical.

The rewrite is a post-pass on the finished body, so it can be applied to the engine's own emitted
`word/document.xml` without rebuilding — that is exactly what `narrowFloorUnit` does:

    selection set recomputed from the 244 emitted bodies of 1f222952ba07cfbe : 6 documents
      78_mixed_english_devanagari_line        1370 tw, 10 tokens
      bank-statement-horizontal-rules-only    1539 tw, 19 tokens
      legal-indian-court-03                   3456 tw, 24 tokens
      legal-pleading-us-02                    2869 tw, 19 tokens
      script-tamil-01                         3418 tw, 25 tokens
      table-of-contents-dot-leaders           3696 tw, 31 tokens

    LibreOffice, soffice, both arms on 1f222952ba07cfbe:
      78_mixed_english_devanagari_line      source 1   off 2   on 1   CLEARED
      legal-indian-court-03                 source 2   off 3   on 2   CLEARED
      script-tamil-01                       source 1   off 2   on 1   CLEARED
      legal-pleading-us-02                  source 2   off 2   on 2   same
      bank-statement-horizontal-rules-only  source 1   off 1   on 1   same
      table-of-contents-dot-leaders         source 1   off 1   on 1   same

    Google, gpage.py, two suffixed arms, 6 distinct docx sha256 per arm, on 1f222952ba07cfbe:
      table-of-contents-dot-leaders         source 1   off 1   on 2   NEW REFUSAL
      legal-indian-court-03                 source 2   off 2   on 3   NEW REFUSAL
      script-tamil-01                       source 1   off 1   on 2   NEW REFUSAL
      legal-pleading-us-02                  source 2   off 2   on 3   NEW REFUSAL
      bank-statement-horizontal-rules-only  source 1   off 1   on 2   NEW REFUSAL
      78_mixed_english_devanagari_line      source 1   off 1   on 2   NEW REFUSAL

Same six documents, same three LibreOffice clears, same six Google refusals. The verdict does not
depend on which of the two engines it is measured on, and the structural reason in §4 is a property of
the two renderers, not of the engine.

    tags p2w-nf2-off-15dec-0655  and  p2w-nf2-on-15dec-0655
