# Why nothing moved

No document became clean and no refusal was cleared, so this is the honest account of the attempt.

The row was `00_page_count`, the only legal row in STAGE A (Google 7 refused, LibreOffice 0).

The measurement is in FINDINGS/17DEC-THE-MODEL-IS-SHORT-ON-ITS-OWN-REFUSED-PAGES-7-LEFT-17DEC-fixer.md.
In one line: **Google flows every anchored text box as a line of text instead of overlaying it at the
page offset it was given, and the writer charges nothing for that.** 189 boxes on
041122-Account_Opening_Form account for its 3 surplus pages; 35 on eq-matrix-05 account for the 296 pt
its page 1 is short by. LibreOffice honours the offset, which is why the same bytes render at the source
page count there and why the model - which is written against LO's behaviour - says the page fits.

That is a construct difference, not a number, and it is the same shape of trade the 14 Dec atLeast arm
already measured on the full corpus: the Google half is real, the LibreOffice half costs documents. The
repo has the number: a dosed w:before shave clears 6 of the 9 refusals in Google and takes share5 from
1.69 to 47.36 on script-devanagari-heavy-08 and 23.67 to 38.79 on eq-matrix-05 - five of six worse.
Landing a charge of the same size without measuring its LibreOffice half would repeat that.

What would re-open it, concretely: a page-level scope that selects a page by the boxes it carries
(a page with anchored `txbx` whose summed extent crosses the budget) rather than by a constant, measured
on the full corpus in LibreOffice before the Google half is believed. That is a build, a full-corpus
convert and a 20-minute score - two legs, not one - and it did not fit this window.

## Addendum, after attempt 2

Attempt 2 was built and measured: charging each anchored `txbx`'s extent into the page's Google
estimate. It made `eq-matrix-05` 23.67 -> 30.52 and `Prakashan_Print_Fidelity_Handbook` 68.53 -> 68.95
in LibreOffice, left the other five unchanged, and cleared no page count — the rewrite fired
(`extra` 4560 -> 12960, `AUTOPAGE auto=8324` kept) and the document still renders two pages in Google,
because a rewrite changes the layout and the cause is the construct. Reverted on its own numbers.
