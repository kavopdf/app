# The 11 open frozen rows: is any closable without a build or a Google render?

Read-only audit of `kavopdf/app` at HEAD `fe21f991b` (clone `/scratch/work/CS`, left unmodified;
the one write the read-only tools themselves make — a heartbeat line appended to
`tools/p2w-bench/TIMELINE.jsonl` by `pending.py` — was reverted, `git status` clean).
All numbers below were read from the tools today; none from memory.

## State of the gate (measured)

- `python3 tools/p2w-bench/snapshot.py` → **68 frozen, 11 still open, 130 deferred (added since)**,
  snapshot taken 2026-12-07 17:06. The 11 are exactly the rows asked about.
- `python3 tools/p2w-bench/gverify.py --report` → **244 verified | 28 pass every check offered |
  216 fail at least one | 0 refused (page count)**; "current against the engine in the tree
  (42ec78fe9ea2afef): google 244 of 244, libreoffice 244 of 244". Every one of the 244 Google
  records is stamped on the tree engine (`tools/p2w-bench/txt/ENGINE-STAMP.json` docx =
  `42ec78fe9ea2afef`), so the store is current and a 0-of-244 reading is a reading on the tree.
- `python3 tools/p2w-bench/pending.py --json` → 141 rows; the 11 defect-group rows are in it, each
  emitted purely from `findings-group.py::build()` (their `what` is "N item(s), M patch(es)").

## (1) Is there a measurement-side closure rule, and is any row's own Google check at 0 of 244?

**There is no rule that closes a row by measurement.** `findings-group.py::closed_is_measured` is a
refutation rule and only ever moves a row *into* the open queue: it is called from one place
(`pending.py:645`, `_closed_group_refuted`) and only for groups whose prose already reads
`closed = refuted and not landable`; a hit re-files the group as an open `defect-group-big` /
`defect-group` "so it keeps the attempts its size earns". Nothing in `pending.py` drops a
defect-group row because a check passes.

What *does* close a row without a build is a **bookkeeping record**: `skip.py --skip <id> "<why>"`
(`cmd_skip` sets `state: skipped`; `pending.py::_apply_skip` then drops the row, and
`snapshot.status()` counts a frozen id closed once it is gone from the live queue). That is the
shape of the one precedent: `defect-group-big:annotation` — `state: skipped`,
`skipped_at 2026-12-25T19:51Z`, `why: "VERIFIED CLOSED by measurement … the group's own check is
50_annotation_text … fails on 0 of 244 documents"`. The rule that record states is the one in
`closed_is_measured`: the check must (i) appear in the group's finding files **and** (ii) carry the
group's own key (`_`/`-` read as the same character).

Own check = registry check id named in the group's files AND carrying the group key
(`findings-group.py::bodies_by_topic()` + `verify_google.py` ids), counted against
`benchmarks/gverify/*.json` (244 records, all with a `failed` list and `total` 41–47):

| row | own Google check(s) | docs failing (of 244) |
|---|---|---|
| defect-group-big:chars-missing | `04_chars_missing` | 61 |
| defect-group-big:column | `60_text_column_right_edge` (55), `62_table_columns` (5) | 56 (union) |
| defect-group-big:encoding | **none** — no registry check id carries "encoding" | — |
| defect-group-big:field | `51_field_values` | 3 (601_fillable_admission_form, Account_Opening_Form_Fillable_filled, checkbox-acroform-08) |
| defect-group-big:font | `10_font_sizes` | 10 |
| defect-group-big:table | `62`(5) `63`(6) `64`(1) `65`(3) `66`(8) | 15 (union) |
| defect-group:audit | **none** — no registry check id carries "audit" | — |
| defect-group:colour | `13_text_colours` | 34 |
| defect-group:image | **none named in the group's files** (see caveat) | — |
| defect-group-big:margin | `47_margins` | 43 |
| defect-group-big:stamp | **none** — no registry check id carries "stamp" | — |

So **no row's own Google check is at 0 of 244**. The nearest are `field` (3) and `font` (10).

Caveat on `image`, the one borderline: four registry checks *do* carry the key —
`08_image_count`, `39_image_position`, `48_image_area`, `54_image_dpi` — and all four fail on
**0 of 244** (none appears in `gverify.py --report`'s failures-by-check list; `08_image_count` and
`48_image_area` are set unconditionally in `verify_google.py`, so they are offered, not abstained).
But none of the four is named anywhere in the image group's 14 files (`08_` hits in those bodies
are `t08_line_order`), so under `closed_is_measured`'s own rule the group has no own check. A
key-match-only reading would make `image` the one row with a real (non-empty-set) 0-of-244
measurement; the recorded position is the opposite — the row's attempt 2 reason says "Group owns no
Google check so no document goes clean from it".

Counting *every* registry check the group's files name (not only own): encoding 215, audit 216,
image 214, stamp 216 of 244 still fail — so nothing about the four is measurably gone either.

Supplementary, the second product's store (`tools/p2w-bench/txt/RANKING-TXT.csv`, 244 rows, engine
`76e3ff3287cf8cef` = tree txt engine, `STATE-TXT.json` 241 clean / 3 failing): two rows have a
.txt own check at 0 of 244 and named in their files — `encoding` → `t06_encoding` (42 mentions),
`column` → `t13_amount_columns`. That is a .txt-store reading, not the Google route, and the store
records only `failed_ids` (no per-check applicability), so I cannot confirm from the store that the
check was offered rather than abstained. The .txt store's remaining 3 failures are
Prakashan_Print_Fidelity_Handbook (`t01`, `t12`), eq-inline-01 (`t01`), legal-pleading-us-02
(`t08`).

## (2) Ledger state against the tree

- **`defect-group-big:stamp` — a 'reverted' that was in HEAD.** `history[0]` (2026-12-23 18:57)
  read `outcome: "reverted"` against a reason string that says "LANDED … Committed 2449c5171 +
  6cfe2fd88, pushed". The change is in the tree: `DocxWriter.java:503`
  `STAMP_ROT = !"0".equals(System.getProperty("p2w.stampRot"))` ("DEFAULT ON since 23 Dec 2026",
  comment at :489), used at :8463. The record was corrected today — `outcome: "kept"`,
  `outcome_corrected_at "2026-12-26 08:1x IST"`, `outcomes: ["kept"]`. `state` is still `open`,
  `attempts` 1/10. `35_rotation`, the check the attempt's finding names, still fails on 2 of 244
  (`03_stamp_vertical_90deg`, `04_stamp_180deg_upside_down`).
- **`defect-group-big:margin` — one row, two ledger keys.** `defect-group-big:margin` 5 +
  `defect-group:margin` 1 = **6** by `skip.py::attempts_for` / `sibling_keys` (the sibling is the
  same group before it passed 20 items). `skip.py --status` prints 6/10; a single-key read gives
  5/10. Not at limit either way. (Same split exists for the now-closed `header-footer`: 9 + 1 = 10,
  and `skip.py --status` still prints it as OPEN "10/6" because the stale small-tier key carries
  `state: None` — a display artifact on a row that is already out of the gate, not one of the 11.)
- **Four of the 11 already carry a recorded landed ('kept') attempt and the gate still counts them
  open**: stamp (att 1), margin (att 3, 2026-12-25 17:26, "THE SZ>=8 SCOPED BORDER-INSET CHANGE,
  LANDED"), encoding (att 2, 2026-12-26 12:18, `/ActualText` content-order walk in `verify_txt.py`,
  ".txt clean 240 -> 241"), audit (att 4 and 5, 2026-12-26 12:21 and 12:24, one-line `skip.py` and
  `round.py` fixes, both kept). No rule consumes that: the only reader of `outcomes` is
  `pending.py:1601`, which gates a `ratchet` row and skips groups because no document fails a check
  named after a group key.

## (3) Vacuous rows (the group owns no Google check)

**Four: `defect-group-big:encoding`, `defect-group:audit`, `defect-group:image`,
`defect-group-big:stamp`.** For encoding, audit and stamp no registry check id carries the key at
all; for image the key-carrying checks exist but are not named in the group's files (caveat above).
A "0 of 244" over an empty own-check set is vacuous, not a measurement.

## Per-row verdict

Attempts are `skip.py::attempts_for` (sibling-summed); limits are `skip.py::LIMITS`
(`defect-group-big` 10, `defect-group` 6).

| row | att/limit | verdict |
|---|---|---|
| defect-group-big:chars-missing | 6/10 | **NOT** — `04_chars_missing` fails on 61 of 244; 4 attempts short of the limit |
| defect-group-big:column | 3/10 | **NOT** — own checks fail on 56 of 244; 7 short (a .txt own check `t13_amount_columns` is at 0/244, second product only) |
| defect-group-big:encoding | 2/10 | **NOT** — vacuous (no Google check carries the key); att 2 landed today but on the .txt product (`t12_word_invention` still fails on 1 of 244) |
| defect-group-big:field | 3/10 | **NOT** — `51_field_values` fails on 3 of 244; 7 short |
| defect-group-big:font | 3/10 | **NOT** — `10_font_sizes` fails on 10 of 244; 7 short |
| defect-group-big:table | 5/10 | **NOT** — own checks fail on 15 of 244; 5 short |
| defect-group:audit | 5/6 | **NOT by measurement** — vacuous. **One attempt from the skip limit** (its last two attempts were one-line tool edits, both kept, needing no engine build and no Google render) |
| defect-group:colour | 4/6 | **NOT** — `13_text_colours` fails on 34 of 244; 2 short |
| defect-group:image | 2/6 | **NOT** — no own check named in its files (vacuous); four key-carrying checks are at 0 of 244 but not named there; 4 short |
| defect-group-big:margin | 6/10 (5+1 split) | **NOT** — `47_margins` fails on 43 of 244; 4 short |
| defect-group-big:stamp | 1/10 | **CLOSABLE-NOW, by bookkeeping only** — see below |

## The single cheapest concrete closure available today

**`defect-group-big:stamp` — one ledger line, no build, no conversion, no Google run.**
Its only attempt landed (outcome corrected to `kept` today) and the change is in HEAD
(`DocxWriter.java:503` / `:8463`); the group owns no Google check, so no measurement can certify
it. The record is the whole cost:

    python3 tools/p2w-bench/skip.py --skip defect-group-big:stamp \
      "VERIFIED CLOSED - attempt 1 landed: STAMP_ROT default ON, DocxWriter.java:503, used at :8463; outcome recorded kept 26 Dec; group owns no Google check"
    python3 tools/p2w-bench/snapshot.py          # 68 frozen, 10 still open
    python3 tools/p2w-bench/skip.py --status     # the row now reads SKIPPED

I proved the mechanism in a scratch copy (`/scratch/work/sim`, the clone untouched): `snapshot.py`
went **11 still open → 10 still open** after exactly that one `skip.py --skip`. The same scratch
copy then showed the limit route: `skip.py --attempt defect-group:audit "…"` → "attempt 6/6 - NOW
SKIPPED" → **9 still open**. Note `cmd_skip` consults no gate (unlike `cmd_attempt`, which refuses
an id outside `open_ids`), so it will close *any* row — for the other ten such a record would be
false today.

Runner-up, and the only other route that needs neither a build nor a render: **`defect-group:audit`
at 5/6** — one more recorded, honest non-engine change (as attempts 4 and 5 were: `skip.py`'s
`outcomes` append and `round.py`'s dead-claim record, both kept today) and the row auto-skips.

## Open questions

- Whether a bookkeeping close is accepted for `defect-group-big:stamp`: the landing is in HEAD and
  in the ledger, but the group still holds 23 finding items and 1 patch, and its own check set is
  empty in the registry, so `closed_is_measured` cannot certify it. Only the owner of
  `skip.py`/the gate can rule on that.
- Whether `defect-group:image`'s four key-carrying checks (`08_image_count`, `39_image_position`,
  `48_image_area`, `54_image_dpi`, all 0 of 244, offered unconditionally) count as "the group's own"
  when the group's files never name them — the rule in `closed_is_measured` requires the name; a
  key-match-only reading would make `image` a measurement-side close today.
- Whether a .txt-store measurement (`t06_encoding` / `t13_amount_columns` at 0 of 244) can close a
  .docx defect-group row; the stores record no per-check applicability, so whether those 0s are
  passes or abstentions is not stated in the store.
