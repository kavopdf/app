# defeB-02 (agent, 25 Dec): the construct ratchet is a proxy and it never reads the Google verdict

**Question asked:** is the construct ratchet's `w:before-any` refusal a check on document quality,
or a proxy - does a rise of 1 on a document whose Google verdict is unchanged mean it got worse?

**Answer: a proxy, and no.** `google_safe.py:403-411` (called from `regress.py:2332`) counts the
instances of `<w:spacing ... w:before="` per document (`google_safe.py:96-98`) in the emitted
`word/document.xml` and compares that count to `GOOGLE-SAFE-MARK.json`. Its own docstring:
"ANY paragraph or cell before-gap - not a defect on its own (Google honours it 1:1 except at a page
top)". It never consults the Google verdict: the comparison is bytes-vs-mark only, and the Google
verdict is read on a different leg of `regress.py`.

No route is documented to record a proxy alarm: `regress.py:2380` says "There is no override. Fix
the change or revert it", OWNERSHIP 4d says a rise is reverted in the run that made it, and
`--mark --reason` is limited to "what proves the old number was measured on something other than
this engine's output".

So the two 1-page documents the 24 Dec header-footer attempt tripped (`326_itr_computation`
69 -> 70, `381_incident_report_timeline` 62 -> 63) were measured UNCHANGED in Google on the same
bytes (44/47 and 45/47, same failing checks, same page count) - the rise is a restored `w:before`
the shave used to remove, not a worse document. Any attempt that must pass the ratchet has to
avoid restoring that attribute on those two documents.
