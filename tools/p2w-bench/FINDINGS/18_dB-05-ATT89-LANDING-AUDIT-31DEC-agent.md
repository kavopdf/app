# 18_dB-05 - audit of the attempt 89 landing (agent B, 31 Dec 2026)

Read-only audit of commit `d3d5ece23` from the committed files, after rebuilding the tree
engine and its parent and converting all 244 PDFs.

**Verdict: the store is sound; one manifest field was stale (since fixed).**

1. `benchmarks/gverify/53_single_space_body_15_headings.json` and its `gverify-lo` twin:
   `docxml` 1bcbbb4b... is exactly what the tree's DocxWriter emits (the parent build emits
   dad7be4b...); `failed` empty in both, 42/42; `engine` 6ba4baa7553355bf equals
   regress.engine_fingerprint('docx') and txt/ENGINE-STAMP.json; `checks_stamp`
   sha1:7f52ee3e28ef4e46 equals gverify._checks_now().
2. Clean counts: **Google 43 of 244, LibreOffice 77 of 244, 0 page_count_refused** —
   `gverify.py --report` agrees (43 = 1 on this engine + 42 carried; 77 = 1 + 76).
3. Stale records against the tree build: **0**. Tree and parent differ on exactly one
   document (53), confirming "1 of 244 moved".
4. No leftover from the superseded arms att89/89b/89c: only 53 has `at` after 22:00, both
   stores' `docxml` agree on all 244, and no record carries a hash no build emits.
5. `regress.py --check` exit 0.

**Inconsistency found:** `benchmarks/DOCX-HASHES.json` still named the parent engine's hash for
53 and `benchmarks/DOCX-CHANGED.json` still said engine f3653aef41a937d4, so the gate's .docx
half could not run. Fixed in this run with `corpus-changed.py --record` (244 recorded, 1
changed).
