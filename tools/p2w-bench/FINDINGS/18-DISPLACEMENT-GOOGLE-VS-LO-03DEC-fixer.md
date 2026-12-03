# 18_displacement: LibreOffice over-reports the out-runs six-fold; Google splits the class in two

Measured 3 Dec 2026, fixer run 20:26, through the real Google loop (upload -> Google Doc -> export PDF ->
`gverify.py --collect`), not the LibreOffice proxy.

This does not open new ground: Google renders of this class were already taken today
(`18-displacement-CELLBOX-HALF-ROW-REFUTED-ON-THE-SOLO-18-SET-6DOCS-12GOOGLE-RENDERS-03DEC-fixer.md`, and the
two-lever refutation on bus-timetable). What is new here is a *paired* measurement: the same three documents
scored on the LibreOffice leg and on the Google leg inside one run, which is the only way to see how far the
proxy is from the renderer the user opens.

## What was measured

Three documents built by the engine in the tree, uploaded to the KavoPDF-Verify folder
(`1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij`), converted by Google, exported to PDF and scored with the 47 checks.
Engine stamp on the results: `e2e92d44fae74de4`.

| document | Google verdict | med_dy | worst_dy | n_out / budget | runs matched |
|:--|:--|--:|--:|:--|--:|
| marksheet-university-consolidated | 46/47, fail 18_displacement | -0.6 | 2.6 | 16 / 9 | 164 |
| eway-bill | 46/47, fail 18_displacement | -2.7 | 4.7 | 67 / 7 | 129 |
| 72_bank_statement_no_rules_right_amounts | 41/42, fail 18_displacement | -1.0 | 3.5 | 7 / 4 | 80 |

## The two things this settles

**1. LibreOffice exaggerates this check, by a lot - the proxy's `n_out` is not the target.** The same three documents on the LibreOffice leg, measured
in this run: marksheet `med_dy -3.5, worst 7.48, n_out 95/164`; eway-bill `-4.0, 7.07, 86/129`; 72_bank
`+1.7, 4.31, 5/4`. Google puts the same documents at 16, 67 and 7 out-runs. On marksheet the proxy reports
**95 runs out of tolerance where Google reports 16** - a factor of six - and the sign of 72_bank's median is
the opposite of the proxy's. Every attempt this class has had measured on the proxy (attempts 205-210) was
therefore optimising a number that is not the one the user sees.

**2. The class is two shapes, not one.** eway-bill is a *systematic shift*: 67 of 129 runs out of tolerance at
a median of -2.7 pt means the whole text block sits about 2.7 pt high and accumulates down the page. marksheet
is a *scattered tail*: median -0.6 pt (inside tolerance) with only 16 runs out, worst 2.6. A single construct
cannot be the cause of both: a global offset fix leaves marksheet's tail, and a per-row fix does not move a
-2.7 pt whole-block shift. 72_bank is the unruled-table construct and is a near miss (7 out against a budget
of 4, worst 3.5 pt).

## What this means for the next attempt

Do not take the proxy's `n_out` as the target. Take eway-bill first: it is the one document in the class with a
clean, measurable, single-signature defect (uniform ~2.7 pt upward shift), it is one check from clean, and a fix
that removes a uniform shift is verifiable in Google in one round trip (~40 s a document, loop proven above).
