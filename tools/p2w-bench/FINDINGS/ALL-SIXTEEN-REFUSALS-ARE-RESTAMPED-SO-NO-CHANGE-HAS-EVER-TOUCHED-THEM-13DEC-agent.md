# All sixteen refusals are restamped - no engine change has ever touched them

Measured 13 Dec. This is why the refusal count is not falling.

## What the store says

    16 refused rows
      restamped from engine 30b5fab92e    16
      measured fresh on the tree engine    0

Every one of the sixteen carries `restamp_at 2026-13-12T00:48Z` and
`restamped_from 30b5fab92e`, with `restamp_proof: every zip entry of this document's .docx is
identical`. The measurement itself is from 12 Dec 07:22.

Compare the four that DID clear today:

    320_balance_sheet_statutory     ok   at 2026-12-13T00:45   restamp: no
    341_shipping_manifest           ok   at 2026-12-13T00:45   restamp: no
    360_restaurant_menu             ok   at 2026-12-13T00:45   restamp: no
    390_wide_data_appendix          ok   at 2026-12-13T00:45   restamp: no

Freshly measured, no restamp. Their .docx bytes changed under the new engine, so they were
measured again, and four refusals cleared.

## What that means

The restamp is correct and honest: it says the .docx is byte-identical, so the old verdict still
holds. The problem it exposes is upstream of the restamp.

**The engine has changed at least five times since 30b5fab92e** (97aa1f57d, 5093a3f7c, cb833d054,
and the earlier pair) and **not one of those changes altered a single byte of any of the sixteen
refused documents.** The code paths those commits touch never execute on these documents.

So the fixer is landing page-count work, the gate passes it, and the sixteen documents do not
move. An attempt on them cannot clear a refusal while the output bytes stay identical, because
the verdict being re-stamped is the old refused one.

## The check the fixer should run before an attempt

Convert the document, then compare its .docx hash against the one the store measured. If the
bytes are identical, the refusal cannot clear and the attempt is wasted before it starts.

    the store's hash for a document: benchmarks/gverify/<name>.json  (the restamp proof names it)
    the hash after a change:          re-convert and hash the .docx

If they match, the change did not reach the document. That is not a hypothesis to test on the
document - it is a fact you can read in ten seconds.

## Why the attempts keep reverting

Six page-count attempts between 12:32 and 15:28 on 13 Dec, all reverted. If a change cannot alter
the output of the document it targets, the attempt has nothing to land. The 19 percent keep rate
and the 78-minutes-per-attempt figure are the same fact seen from two sides.

## What to do

1. **Before an attempt, prove the change reaches the document.** Convert it and compare the hash.
   If the bytes are unchanged, the class is not this document's problem - go to the next.
2. **Group the sixteen by why their bytes never change.** They share the property that no
   page-count commit has ever touched them. That property is the lead, not the individual
   documents.
3. **Do not re-measure them.** They are current by restamp and the restamp is right. Measuring
   again would produce the same refusal and spend a slot.
4. **Watch the fresh-measure signal.** A document that stops being restamped and starts being
   measured fresh is a document a change finally reached. That is the one to keep pushing.
