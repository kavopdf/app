# TOOL INDEX - every tool, one line each

THIS IS A LOOKUP, NOT A DOCUMENT. Do not read it whole to learn what exists.
Grep it for the thing you need: `grep -i 'measure' tools/p2w-bench/TOOL-INDEX.md`.

216 tools. Generated from each file's own docstring, so a line here is what the tool says it does.

| tool | what it says it does |
|:--|:--|
| `18disp_rank1.py` | 18DISP-RANK1-CEILING — does moving DocxWriter's table-cell FALLBACK placement from |
| `19DEC-breakrpr.py` | 19DEC-breakrpr.py - give the tiny paragraph's RUNS the paragraph mark's own size. |
| `19DEC-brkbefore.py` | 19DEC-brkbefore.py - a page break with no paragraph of its own. |
| `19DEC-carrierfront.py` | carrierfront.py - a page-relative anchor carrier belongs at the TOP of its page, not after the |
| `19DEC-margindrop.py` | margin-drop.py - remove the duplicated 1 pt margin-column paragraphs from a .docx. |
| `19DEC-pagefit.py` | pagefit.py - the three-construct page fit, applied to a .docx, for measurement. |
| `19DEC-rowdiffuse.py` | rowdiffuse.py - declare table rows on Google's 0.75 pt lattice, DIFFUSING the rounding |
| `19DEC-segfit.py` | Prototype: make every page segment fit the sheet Google lays, by shaving table row |
| `19DEC-variant.py` | 19DEC-variant.py - the pagefit arms applied selectively, for measurement. |
| `22DEC-pitch-declared-vs-source.py` | Compare the pitch a row declares in the .docx against the source PDF's own text, for one document or the corpu |
| `_assemble_report.py` | Assemble /tmp/report.md from report.py's own body plus this run's prose, in one pass. |
| `allreports.py` | Every cron's last report, in one place, for the run that has to act on them. |
| `anchors.py` | anchors.py - how much of the corpus's text is inside an anchored DrawingML text box. |
| `archive.py` | archive.py - keep the repository to what the pipeline actually uses. |
| `attempt.py` | attempt.py - record a fixer attempt against a real problem class. |
| `audit.py` | audit.py - the checks that catch the kinds of bug this pipeline actually produces. |
| `audit_sim.py` | audit_sim.py - run the pipeline as a model and see whether it actually finishes. |
| `beacon.py` | beacon.py - a liveness mark that every run-facing tool leaves behind. |
| `blockers.py` | blockers.py - append a BLOCKERS row with the time taken from the clock, not from memory. |
| `bodycharge.py` | bodycharge.py - write Google's own line box into w:line, in the BODY only. |
| `cache-vs-build.py` | cache-vs-build.py - does the tree's engine still emit the .docx the store measured? |
| `calibrate.py` | calibrate.py - measure what Google Docs actually does, before blaming it. |
| `cause.py` | cause.py - why is this document wrong, not just how wrong. |
| `chain.py` | chain.py - start the next run the moment this one ends, instead of waiting for the hour. |
| `charter.py` | charter.py - keep the numbers in FIXER-BRIEF's CHARTER measured, not remembered. |
| `check-writer-independence.py` | check-writer-independence.py - the .txt must be a function of the PDF, not of the .docx write. |
| `checkbody.py` | checkbody.py - what a check ASKS, as a digest. Not what it is called. |
| `classify.py` | classify.py - group failures into classes FROM THE DATA, and keep a ledger of attempts. |
| `classify_gate.py` | Is the classify phase finished? One question, one answer. |
| `classify_google.py` | Regenerate benchmarks/DEFECT-CLASSES-GOOGLE.md from the Google and LibreOffice measurements. |
| `classify_test.py` | classify_test.py - does the classifier see every check, and group honestly? |
| `classify_txt.py` | classify_txt.py - the .txt's own class table, census and cause record. |
| `classpick.py` | Which class this run works on. Rotation, by how many documents each one costs. |
| `classrow.py` | classrow.py - refresh the class file from the measurement, instead of by hand. |
| `code.py` | code.py - the part of the engine you need, instead of the file you don't. |
| `code_test.py` | code_test.py - does code.py actually save what it claims? |
| `compare_strokes.py` | Compare the strokes the PDF draws against the table borders the .docx emits. |
| `corpus-changed.py` | Which .docx did the last engine change actually touch? |
| `corpus-convert.py` | corpus-convert.py - build the converted corpus once per engine, in parallel, and keep it. |
| `corpus-slice.py` | corpus-slice.py - build the corpus cache in slices that each fit one 290 s call. |
| `counts.py` | One rule for every count that is printed beside its own base. |
| `cronreport.py` | The report for the five crons that do not have one. Generated, never written. |
| `dejavu_audit.py` | DejaVu face audit for a PDF corpus. |
| `diagnose.py` | For one document: which constructs it carries, which checks it fails, and which cause which. |
| `docnames.py` | docnames.py - the exact documents this run measured, ready to paste into a commit message. |
| `docpick.py` | Which check, if closed, turns the most documents CLEAN. |
| `docs-rank.py` | Regenerate benchmarks/DOCS-RANKING-GOOGLE.md - every document, and its distance to clean. |
| `docx-content-changed.py` | docx-content-changed.py - the changed list P2W_CHANGED_ONLY needs, hashed by CONTENT. |
| `docx-diff.py` | docx-diff.py - compare two directories of .docx by CONTENT, not by bytes. |
| `docx-moved.py` | docx-moved.py - which .docx does THIS build emit differently from the committed HEAD manifest. |
| `docxtables.py` | Read the TABLE MODEL out of a .docx - the thing the 43 checks never open. |
| `dy.py` | dy.py - per-run vertical displacement in the REAL Google render, for one document pair. |
| `edgeprobe.py` | Print, per column, the source's right edge against Google's, and the slack 60 allows. |
| `edit-rowheight.py` | Rewrite w:trHeight on chosen table rows of a .docx: edit-rowheight.py <src> <dst> "idx:height,idx:height". |
| `engine-bisect.py` | engine-bisect.py - measure ONE document at every Nth engine commit, with a CLEAN build each step. |
| `exempt.py` | Documents the pipeline is allowed to stop trying. |
| `falsify.py` | falsify.py - THE FALSIFIABILITY GATE. Can every check be made to fail? |
| `findings-group.py` | findings-group.py - one topic, one group, across both FINDINGS trees. |
| `fold-zeroparas.py` | fold-zeroparas.py - delete the paragraphs that declare no height and draw nothing. |
| `fragrow.py` | fragrow.py - the fragment-row census and the regroup probe, for the page-count class. |
| `gaps.py` | gaps.py - every silent stretch in a run, measured to the second. |
| `gate.py` | Per-document regression gate for PDF->Word. |
| `gate_debt_test.py` | Falsification test for the debt-freeze in regress.py docx_regressions(). |
| `gate_decompose.py` | Decompose the commit gate's refusal into the documents a candidate change would release. |
| `gate_test.py` | Tests gate.py's --advance. SUPERSEDED: gate.py is retired, the live measurement is benchmarks/p2w.py and the p |
| `gcheck.py` | gcheck.py - run the WHOLE corpus through Google's renderer and the 42 checks, from a release tag. |
| `gdisp.py` | gdisp.py - WHERE THE INK LANDED: matched-line displacement of a render against its source. |
| `gh-to-drive.py` | gh-to-drive.py - put the corpus .docx into Drive from GitHub release assets, no human step. |
| `gink.py` | gink.py - GOOGLE'S OWN INK, per page, beside the engine's judged height. |
| `gmeasure.py` | gmeasure.py - put ONE .docx through Google Docs and read where Google lays it. |
| `gone.py` | gone.py - put ONE built .docx through Google Docs, keep Google's render on disk, and score it. |
| `google-needed.py` | Which documents actually need a Google measurement, and which LibreOffice already answers. |
| `google_safe.py` | Which constructs in an emitted .docx does Google Docs ignore? |
| `gpage-all.py` | gpage-all.py - the whole-corpus Google page-count leg, concurrent and resumable. |
| `gpage-ink.py` | gpage-ink.py - Google page count AND per-page ink extents for a set of staged .docx. |
| `gpage-local.py` | gpage-local.py - how many pages Google Docs makes of a .docx that exists only in this sandbox. |
| `gpage-record.py` | gpage-record.py - write a measured Google page count into the verdict store. |
| `gpage.py` | gpage.py - how many pages Google Docs makes of a .docx, by a name nobody else is using. |
| `gpagecarry.py` | gpagecarry.py - carry a MEASURED Google page count onto the engine in the tree, on a byte proof. |
| `gprofile.py` | gprofile.py - WHERE the surplus height is, page by page, instead of only that there is one. |
| `grefresh.py` | grefresh.py - put the built .docx into Drive as Google Docs, export Google's render, trash the doc. |
| `grender.py` | grender.py - render a .docx through Google Docs, the renderer the users actually open. |
| `grestamp.py` | grestamp.py - carry a Google/LibreOffice verdict onto the engine in the tree, on a byte proof. |
| `gstamp-docxml.py` | gstamp-docxml.py - write the `word/document.xml` hash into store records that provably carry it. |
| `gvbatch.py` | Score a slice of Google renders against their source PDFs and write verdicts. |
| `gverify.py` | gverify.py - run the corpus through Google's renderer and the 42 checks, in batches. |
| `gvrecord.py` | One definition of "a scored Google/LibreOffice result", for every tool that reads the store. |
| `handoff.py` | handoff.py - one file that answers "what is happening, and what do I do next". |
| `health.py` | health.py - is the pipeline moving, or has it stopped and nobody noticed. |
| `hypothesis.py` | hypothesis.py - carry what has already been tried from one attempt to the next. |
| `ingap-census.py` | Measure vertical gap (w:before) declared INSIDE table cells, relative to table row heights. |
| `instrument.py` | instrument.py - how many checks are there, and which ones. Asked, never assumed. |
| `lastmessage.py` | lastmessage.py - store the exact text the run is about to send, so it can be read afterwards. |
| `linebox.py` | linebox.py - raise a paragraph's exact line box to Google's floor, and pay for it out of |
| `looked.py` | Did anyone actually look at every page? |
| `measure-moved.py` | measure-moved.py - measure ONLY the documents whose .docx bytes moved, on both legs' instrument. |
| `measure-parallel.py` | measure-parallel.py - measure the corpus across processes, in p2w.py's own record format. |
| `measure1.py` | measure1.py - measure ONE document on the engine that is in the tree right now. |
| `measure_gate.py` | Is the measure phase finished? One question, one answer. |
| `merge-anchor-carriers.py` | merge-anchor-carriers.py - one line box per page instead of one per anchored box. |
| `merge-baseline-paragraphs.py` | merge-baseline-paragraphs.py - one paragraph per baseline, instead of one per fragment. |
| `minimal-repro.py` | minimal-repro.py - the smallest .docx that carries the ONE construct a check is known to fail on. |
| `ocr-sidecar.py` | ocr-sidecar.py - give the measurement harness the OCR the app already has. |
| `overrun-census.py` | overrun-census.py - which pages the ENGINE ITSELF says are over the paper. |
| `page-fit.py` | page-fit.py - the third corpus post-pass: make a page segment fit the sheet Google lays. |
| `pagecount-fix.py` | pagecount-fix.py - correct a Google page count in the store FROM A NAMED RENDER, with its |
| `pagecount.py` | pagecount.py - the page-delta table for every refused document. THE INSTRUMENT STAGE A LACKED. |
| `pending.py` | pending.py - nothing new starts while anything is unfinished. |
| `pgcensus.py` | pgcensus.py - per-page census of a .docx's word/document.xml: what the writer DECLARED |
| `pgcharge.py` | pgcharge.py - what Google Docs CHARGES for one paragraph, measured, not modelled. |
| `pgfloor.py` | pgfloor.py - measure what Google Docs charges for ONE hairline paragraph. |
| `pixab.py` | pixab.py - score two builds of the SAME document name on the pixel leg, without confusing them. |
| `pixbatch.py` | Score pixel fidelity for a slice of the corpus, appending to one CSV. |
| `pixel-score.py` | pixel-score.py - how closely does the render look like the original, in pixels? |
| `position.py` | G5 - where did the text actually end up? |
| `postpass-cellbox-natural.py` | postpass-cellbox-natural.py - the repair that lets 59_shape_anchor pass on the un-fitted bytes. |
| `postpass.py` | postpass.py - run the corpus post-passes on ONE .docx, the same ones corpus-convert runs. |
| `predict-outcome.py` | If a construct were fixed, how many documents would go CLEAN - before anything is built. |
| `prefill.py` | Fill the p2w prerender cache for documents the scoring budget never reached. |
| `preflight.py` | Can this pod do a fixer attempt at all? Answer in under a minute, before the slot is spent. |
| `probe-cellbox-exact.py` | probe-cellbox-exact.py - what a renderer charges a TABLE CELL line box written lineRule="exact". |
| `probe-cellbox.py` | probe-cellbox.py - read the natural line height a renderer lays inside a TABLE CELL, per face. |
| `probe-exact-line.py` | probe-exact-line.py - what an exact line box ACTUALLY does in LibreOffice. |
| `probe-face-em.py` | probe-face-em.py - measure a face's single line height as a multiple of its font size, on this pod. |
| `probe-lo.py` | probe-lo.py - score a NAMED SET of documents on the LibreOffice leg, without the full corpus. |
| `probe-rowpitch.py` | probe-rowpitch.py - ask Google and LibreOffice the same question about one construct. |
| `probe-trheight.py` | probe-trheight.py - what LibreOffice does with w:trHeight, per value and per hRule. |
| `probe.py` | probe.py - measure a LOCALLY BUILT .docx against Google Docs, in one command. |
| `progress.py` | progress.py - one dated row per day, so two months of work is visible as a trend. |
| `prove_audit.py` | Prove audit.py both ways: does it catch a planted bug, and does it stay quiet otherwise? |
| `prove_checks.py` | prove_checks.py - prove every check can fire, using real documents. |
| `raise-line-probe.py` | Probe what a line's w:line and spacing do to a document: raise-line-probe.py <src> <dst> <outdir>. |
| `rank.py` | rank.py -- publish benchmarks/RANKING.csv and benchmarks/STATE.json from a measured corpus. |
| `ratchet.py` | ratchet.py - a document may improve freely; it may never go backwards. |
| `ratchet_google.py` | ratchet_google.py - the ratchet, asked of the renderer the user opens. |
| `realworld.py` | realworld.py - keep REALWORLD-RANKING.csv a live subset of RANKING.csv. |
| `record-offered.py` | record-offered.py - make "clean" falsifiable by recording which checks were offered. |
| `record.py` | record.py - keep the numbers the verifier already computed, so nobody measures twice. |
| `reduce-repro.py` | reduce-repro.py - shrink a REAL corpus .docx that fails exactly one check, keeping its construct. |
| `reflow.py` | The structure gate: is this a Word document, or a PDF wearing one? |
| `refresh-google.py` | refresh-google.py - the whole Google loop in one command, with no human step. |
| `refusal-map.py` | refusal-map.py - WHY each refused document refuses, measured off the two renders. |
| `refused_class_test.py` | The gate's REFUSED-CLASS rule, tested rather than argued. |
| `regress.py` | regress.py - THE COMMIT GATE. Nothing lands without a full-corpus regression check. |
| `report.py` | report.py - the eight numbers, computed from committed data only. |
| `repro.py` | repro.py - prove a measurement is reproducible, or say exactly what was not. |
| `reset_round.py` | reset_round.py - put the pipeline back to round 1, phase measure, with nothing measured. |
| `restamp_txt.py` | restamp_txt.py - re-score every .txt with the current verifier and record what moved. |
| `round.py` | round.py - the state machine that runs the whole thing three times. |
| `rowband.py` | rowband.py - static detector: does a document's column-band row overflow its own sheet? |
| `rowbucket-page.py` | rowbucket-page.py - the 0.75 pt row bucket, SCOPED to the page that overflows. |
| `rowbucket.py` | rowbucket.py - declare a row one 0.75 pt bucket under its height, so Google lays the height. |
| `rowfit.py` | rowfit.py - fit a table row's cell content inside the row's own declared w:trHeight. |
| `rowgap.py` | rowgap.py - carry a table's start gap in row 0 instead of in a spacer paragraph. |
| `rowheight.py` | rowheight.py - rewrite w:trHeight on one table of a built .docx, for a Google arm. |
| `rules_census.py` | rules_census.py - how many rules each corpus document draws, and on how many pages. |
| `runclock.py` | How long has this run been going - and is it time to write the report yet? |
| `scope.py` | scope.py - which formats a change can move, proved rather than claimed. |
| `score-slice.py` | score-slice.py - score the converted corpus in slices that each fit one 290 s call. |
| `screen.py` | Measure one class's own documents, resuming across calls, and say if a corpus pass is worth it. |
| `seed-dist.py` | Seed the per-document measurement cache from the published table, so a restamp costs only what changed. |
| `seed.py` | seed.py - every document in the corpus gets a row in BASELINE.md, or nothing measures it. |
| `seed_test.py` | seed_test.py - does seed.py add exactly the missing rows and nothing else? |
| `selfcheck.py` | Does every tool in tools/p2w-bench/ still start? |
| `sidebyside.py` | The visual check that is actually looked at. |
| `skip.py` | Attempt counts and the skip rule, for the rows in ATTEMPTS.json. Skip after the kind's limit. |
| `snapshot.py` | Freeze the queue that blocks the gate, so the queue cannot outrun the work. |
| `spacer-probe.py` | spacer-probe.py - test the non-displacing payment of a table row's shortfall, on ONE document. |
| `span-drift.py` | Measure real vertical growth: match text spans by their text, not by their index. |
| `stage.py` | stage.py - the one file every cron reads to know what to do next. |
| `status.py` | status.py - is the fixer actually working, or has it wedged? |
| `step.py` | Everything mechanical in one call, so a run spends its turns on the work instead of on setup. |
| `step_txt.py` | step_txt.py - what to fix in the .txt, worst class first, in one call. |
| `tablecheck-mutations.py` | Mutation matrix for the table-geometry checks 61-65. |
| `tablechecks.py` | The table-geometry checks the 43 never had. |
| `tablegap-screen.py` | tablegap-screen.py - decide, without a human, whether `tablegap.py` is SAFE on a document. |
| `tablegap.py` | tablegap.py - carry a table's placing gap in row 0 instead of an empty spacer paragraph. |
| `tablegrid.py` | Reconstruct a page's TABLE GRID from the rules it draws. |
| `tail-check-probes.py` | tail-check-probes.py - reproduce every constructed claim in the 13 Nov tail report. |
| `test_bodysha.py` | Tests instrument.py's check-id marks. RETIRED: instrument.py is the old check-id instrument, the live pipeline |
| `test_checks.py` | test_checks.py - does each check in verify_google.py actually fire? |
| `test_claim_needs_a_beat.py` | test_claim_needs_a_beat.py - a claim that never beat is not evidence the slot is alive. |
| `test_claim_remote.py` | test_claim_remote.py - the claim must read the REMOTE, never its own working file. |
| `test_gverify_checks_stamp.py` | The check stamp is its own key, is stable across clones, and moves on an edit. |
| `test_gverify_download_shape.py` | test_gverify_download_shape.py - the two shapes GOOGLEDRIVE_DOWNLOAD_FILE has returned. |
| `test_heartbeat_owns_slot.py` | test_heartbeat_owns_slot.py - a beacon may only be written by the sandbox that holds the slot. |
| `test_rank.py` | Fixture test for tools/p2w-bench/rank.py. |
| `test_run_window.py` | test_run_window.py - a run's clock starts at ITS OWN CLAIM, and a dead claim is recovered. |
| `test_txt_checks.py` | test_txt_checks.py - does each check in verify_txt.py actually fire, and does it stay |
| `test_unmeasured.py` | test_unmeasured.py - does the gate actually behave the way it now claims to? |
| `toolbox_check.py` | toolbox_check.py - make sure TOOLBOX.md still describes the tools that exist. |
| `toolfind.py` | toolfind.py - ask the repo a question, get one line back. |
| `trace.py` | trace.py - what the run actually did, written by the tools it called. |
| `truth-watch.py` | Say the clean count only when it changes. |
| `truth.py` | The one number, and the proof it is true. |
| `truth_check.py` | truth_check.py - where the measurement's reference text cannot be trusted. |
| `truthnow.py` | The one number, derived on every read, so it can never be stale. |
| `txt-fresh.py` | Make the .txt corpus CURRENT on this tree's engine, then measure it. One command. |
| `txt-guard.py` | Snapshot and compare what is INSIDE a folder of .docx files. |
| `txt-position.py` | txt-position.py - does every word sit at the column the page drew it at? |
| `txt-rows.py` | Does a PDF's row survive as ONE line in the .txt? |
| `txt-structure.py` | Four .txt checks that no existing check makes. Separate tool: verify_txt.py is untouched. |
| `txt_gap.py` | Documents that have a .docx score but no .txt score. |
| `txt_gate.py` | txt_gate.py - the .txt half runs its own gate, and cannot move a .docx number. |
| `txt_rank.py` | txt_rank.py - score the .txt the way the .docx is scored, so the fixer can see it. |
| `unmeasured.py` | unmeasured.py - may a commit pass through a gap in the ratchet, and on what terms. |
| `variant-convert.py` | Convert a set of PDFs through several engine variants in parallel and keep each variant's .docx for comparison |
| `verify-change.py` | verify-change.py - measure only the documents an engine change actually moved. |
| `verify.py` | Verify a finding against the PDF before anyone fixes anything. |
| `verify_commit.py` | Measure a sample of the corpus at one engine commit, using p2w.py's own conversion and scoring. |
| `verify_google.py` | verify_google.py - compare a Google-Docs-rendered PDF against the source PDF. |
| `verify_toolbox.py` | verify_toolbox.py - test what TOOLBOX.md claims, not just which flags it names. |
| `verify_txt.py` | verify_txt.py - does the .txt describe the same document as the source PDF? |
| `verify_visual.py` | Visual verification without a device. |
| `visual.py` | G6 - the eight questions, answered by measurement where measurement can answer. |
| `visual_score.py` | Score every document on how closely its .docx matches its PDF. |
