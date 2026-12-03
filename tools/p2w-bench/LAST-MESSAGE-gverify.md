**Google verify - run report**

Stage: **measure-google**. The corpus is 214 documents; 129 now carry a Google result, 121 of them scored and 8 refused on page count. Next step: measure 20 more through Google.

**What this pass added.** Sixty-one documents went through the renderer the users open this run - upload, convert to a Google Doc, export to PDF, then the 42 checks. Every one of them scored or was refused; none were skipped. Each Google Doc was deleted after its export, so the verify folder is empty again.

**Measured so far**

| | count |
|---|---:|
| measured through Google | 129 |
| pass every check offered | 33 |
| fail at least one check | 88 |
| refused - page count did not match | 8 |

**The checks that cost the most documents** (a document can fail several)

| check | documents |
|---|---:|
| `18\_displacement` | 53 |
| `04\_chars\_missing` | 34 |
| `60\_text\_column\_right\_edge` | 33 |
| `59\_shape\_anchor` | 32 |
| `13\_text\_colours` | 23 |
| `47\_margins` | 19 |
| `45\_char\_accuracy` | 19 |
| `17\_matched\_runs` | 17 |

**The capability table - Google Docs against LibreOffice, same source PDF, same instrument**

| | of 206 documents |
|---|---:|
| pass every check in LibreOffice | 88 |
| pass every check in Google Docs | 52 |
| Google half measured on the engine in the tree | 121 |
| LibreOffice half measured on the engine in the tree | 47 |

Engine in the tree: `e2e92d44fae74de4`. Read a row as "a construct Google drops" only for the 47 pairs where both halves were measured on this engine; the other LibreOffice halves describe a .docx an older engine wrote.

The widest gaps are all one direction. Google loses text the source had (`04\_chars\_missing`, 54 against 2 in LibreOffice), runs past the column edge (`60\_text\_column\_right\_edge`, 48 against 15), drops colour (`13\_text\_colours`, 32 against 1) and puts content on the wrong baseline (`18\_displacement`, 107 against 89). Only `14\_filled\_shapes` is stricter in LibreOffice.

**Blocked, and recorded.** The batch could not be gathered in one program: a staged upload's file key belongs to the session that issued it, so every create call made from inside a program was refused as another session's key. Upload then create is two turns per document, and that is the real cost of a pass. Written up in `BLOCKERS.md` with the exact error.
