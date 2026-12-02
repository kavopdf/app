**gverify — 60 more documents measured through Google**

This run took the plan's next 60 documents and every one of them scored; the batch produced no refusals. Corpus is 214 and the stage has not moved.

| | count |
|---|---:|
| measured through Google on this engine | 68 |
| pass every check offered | 12 |
| fail at least one check | 48 |
| refused (page count) | 8 |
| LibreOffice half on the same engine | 47 |

Top failing checks, from `gverify.py --report`:

| check | documents |
|---|---:|
| 18\_displacement | 29 |
| 60\_text\_column\_right\_edge | 19 |
| 04\_chars\_missing | 18 |
| 59\_shape\_anchor | 16 |
| 13\_text\_colours | 13 |
| 45\_char\_accuracy | 10 |
| 47\_margins | 9 |

**Stage: measure-google.** 68 of 214 measured, next is 20 more through Google. Engine in the tree is e2e92d44fae74de4; Google has 60 of 206 pairs on it and LibreOffice 47 of 206, so the capability table is still not due.

Both halves were committed: benchmarks/gverify/ and benchmarks/gverify-lo/, which moved 48 documents onto the current engine this run.

One measurement worth recording: `GOOGLEDRIVE_CREATE_FILE` called from inside run_program failed on every attempt with "Failed to retrieve uploaded file content", while the identical call made directly as a tool call succeeded with the same staged key. The batch was therefore issued as direct calls, one per document, and the three-call flow in the brief (upload, create, download) held.
