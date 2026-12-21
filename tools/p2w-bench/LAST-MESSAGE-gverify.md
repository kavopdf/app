**gverify, 21 Dec 22:27 IST.** Stage on arrival was `measure-google` with 1 document left; it is `measure-google` again on departure, and the one document is still unmeasured in the store. Nothing was fixed and no engine code was touched.

## Progress

| | count |
|---|---:|
| corpus documents | 244 |
| measured through Google | 243 |
| pass every check offered | 21 |
| fail at least one | 222 |
| refused on page count | 0 |

The capability table, same instrument on both sides:

| | pass every check offered |
|---|---:|
| LibreOffice | 70 of 244 |
| Google Docs | 21 of 244 |

## Why the last document did not land

`very-long-single-column-table` was measured twice through Drive, on two byte states of the same document, and the gate refuses both writes into `benchmarks/gverify/`. The document fails the same two checks in each state — `18\_displacement` and `44\_header\_footer` — so the movement is displacement, not check count, and it buys nothing.

The second defect is the one a fixer should read: `docxml` in a store row is read from `out/`, not from the file that was measured, so a row can name bytes it did not measure. Both rows were reverted to `HEAD`; no store row, no gate and no engine code was edited by hand. Every number, both byte states, and the exact refusal are in this run's `FINDINGS/` entry, with the blocker entry in `BLOCKERS.md`.

## Top five failing checks

| check | documents |
|---|---:|
| `18\_displacement` | 216 |
| `59\_shape\_anchor` | 78 |
| `04\_chars\_missing` | 61 |
| `23\_line\_pitch` | 60 |
| `60\_text\_column\_right\_edge` | 56 |

## Timing

Started 22:27 IST, finished inside the slot. The LibreOffice half needs no work — it is complete on the engine in the tree.

## Next

The stage stays `measure-google` until the last document can be written, and the blocker says why it cannot be. That is a decision about stale rows, not a measurement, and it is the next run's to make.
