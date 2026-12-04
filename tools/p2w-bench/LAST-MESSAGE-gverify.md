# P2W Google Verify - 04 Dec 2026, 23:41 IST

**Stage: `measure-google`.** This pass measured sixty documents through Google on engine `ea8e0248e6d72c51`. Fifty-eight are committed; two fell and are held back.

| | |
|:--|--:|
| documents with a Google result | **126** of 244 |
| scored | **118** |
| refused on page count | **8** |
| clean in Google | **38** |
| failing at least one of the checks | **80** |

## The class to take

| check | Google fails |
|:--|--:|
| `18\_displacement` | **51** |
| `04\_chars\_missing` | **34** |
| `59\_shape\_anchor` | **34** |
| `13\_text\_colours` | **23** |
| `45\_char\_accuracy` | **19** |
| `47\_margins` | **18** |
| `17\_matched\_runs` | **17** |
| `60\_text\_column\_right\_edge` | **16** |

## Both renderers, same instrument

| renderer | passes every check offered |
|:--|--:|
| LibreOffice | **103** of 236 |
| Google Docs | **70** of 236 |

Read the gap only where both halves sit on one engine: Google has **118** of 236 pairs on `ea8e0248e6d72c51`, LibreOffice **13**. Everywhere else the LibreOffice column describes a `.docx` an older engine wrote.

## Held back, named

`365\_recipe\_card` goes 2 -> 3 failing and `41\_coloured\_headings\_white\_bg` 0 -> 1; both gain `18\_displacement`. They keep their last honest measurement, `--plan` lists them again, and `BLOCKERS.md` carries the entry. The commit gate needed `--allow-engine-change` because the ranking table is still on `070054f9fae91c57` and the LibreOffice leg is BLIND on this engine - both outside this stage; with the flag, `docx: no document got worse` and `txt: no document worse than baseline`.

## Next

`measure-google` again: **118** left, and the next pass takes the next 60 in the queue.
