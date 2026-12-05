**gverify — Google measurement, stage `measure-google`**

The corpus is 244 documents and 165 now carry a Google result. Of those 165, 8 are refused on page count and are not passes. The stage says the next action is to measure 20 more.

| Google result | documents |
|:--|--:|
| verified | 165 |
| pass every check offered | 47 |
| fail at least one | 110 |
| refused (page count) | 8 |

**Top five checks failing in Google**

| check | docs |
|:--|--:|
| 18\_displacement | 78 |
| 04\_chars\_missing | 45 |
| 59\_shape\_anchor | 42 |
| 45\_char\_accuracy | 27 |
| 13\_text\_colours | 26 |

**The pair** — 236 documents, same source, same instrument: Google Docs 71 of 236 pass every check, LibreOffice 103 of 236. On the engine in the tree, 80af8cbfd6c3df35, the Google half is 157 of 236 and the LibreOffice half 126 of 236.

**What this run did.** Measured the whole planned list through Google, then rebuilt the converted corpus so all 244 documents have a .docx — the documents left over had no .docx, so they were unmeasurable rather than unmeasured. The LibreOffice half was re-measured on the current engine for as many as fit in the slot.

**Next.** Stage stays `measure-google` until every document has a Google result; the LibreOffice column still trails the Google one on the same set.
