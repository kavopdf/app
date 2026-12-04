# Arm C is refuted in Google: it takes two CLEAN documents to 41/42 and buys one. Do not land it.

**04 Dec 2026, fixer slot 08:25.** Arm C — disabling the cell-fill block in `DocxWriter.java`
(`if (vspan <= 1 && ...)` at line 7011 → `if (false && vspan <= 1 && ...)`) — has been the top of
`pending.py` for two days on the strength of a LibreOffice table: debt against the 15 Nov baseline
**84 → 31**, "clean, 0 worse measured", and 23 documents driven to share5 0.00. It was never
Google-rendered on a one-check document.

It has been now. **Arm C is dead.** It regresses two documents that are clean today.

## The measurement

Engine `c03d4fd8f72edd54` (Arm C) against engine `e2e92d44fae74de4` (HEAD), both rendered by Google
Docs through `probe-docx.sh` and scored by `verify_google.py`. The HEAD numbers are the store rows in
`benchmarks/gverify/` and were re-confirmed by a live control probe (below).

| document | HEAD in Google | Arm C in Google | verdict |
|:--|:--|:--|:--|
| `362_price_list_dense` | **42/42 PASS** | 41/42 FAIL `18_displacement` | **REGRESSION** |
| `16_right_aligned_amounts_txtpos` | **42/42 PASS** | 41/42 FAIL `18_displacement` | **REGRESSION** |
| `74_balance_sheet_indented_subitems` | 41/42 FAIL `18_displacement` | **42/42 PASS** | gain |

Net clean count in Google: **−1** (two lost, one gained). The LibreOffice table said +23.

## The control that makes this a measurement and not a flake

`probe-docx.sh` is deterministic in its content hash, so the same document on the same engine cannot
be scored twice by accident. `362_price_list_dense` was probed three times:

| build | docx content hash | engine | Google |
|:--|:--|:--|:--|
| HEAD | `755fb064` | `e2e92d44fae74de4` | 42/42 PASS |
| Arm C | `fc9739cc` | `c03d4fd8f72edd54` | 41/42 FAIL |
| HEAD again, after `git checkout` + rebuild | `755fb064` | `e2e92d44fae74de4` | 42/42 PASS |

The bytes and the engine move together and the score moves with them. The 41/42 is Arm C.

## Why: the block is doing the work the check is asking for

`18_displacement` compares the vertical position of every text run against the source. The failure
detail is the whole story — a negative `dy` means the render sits **above** the source:

| document | Arm C `med_dy` | Arm C `worst_dy` | Arm C `n_out` | HEAD |
|:--|--:|--:|--:|:--|
| `362_price_list_dense` | −5.3 | 7.6 | **253** of 257 runs out | 0 out, worst 2.8 |
| `16_right_aligned_amounts_txtpos` | −2.8 | 4.6 | **24** of 64 runs out | 0 out |
| `74_balance_sheet_indented_subitems` | +0.6 | 2.5 | 0 out | fails (41/42) |

The cell-fill block raises a cell's leading by exactly the row's shortfall (`cellBeforeTw =
rowHeightTw - cellBoxTw`). On a dense price list that shift is *what the source does*: 362's rows sit
at the bottom of a declared row height, so removing the pad lifts 253 runs by up to 7.55 pt at once.
On 74 the same pad overshoots and Arm C is right to remove it. **One rule, two opposite answers.**

The 27 Nov measurement in `benchmarks/gverify/` agrees and was there all along: the cell-fill block
is what took `362_price_list_dense` 41/42 → 42/42 and `16_right_aligned_amounts_txtpos` 41/42 → 42/42
in Google. Arm C's LibreOffice table *rewards* undoing that (16_right 3.83 → 0.00 share5), which is
the proxy disagreeing with the renderer in the direction that would have cost two clean documents.

## What this closes

* `02DEC-ARM-C-PAYS-DEBT-84-TO-31-NOT-LANDED-fixer.md` — **do not land.** Its "0 worse measured" is
  a LibreOffice verdict. In Google it is 2 worse. Debt 84 → 31 is a proxy artefact, not progress.
* `02DEC-JOINT-REVERT-PAYS-84-DEBT-TO-ZERO-fixer.md` — the joint revert contains this hunk and is
  already refuted on 8 documents in its own finding. It is now refuted twice. Do not land.
* The general rule the queue kept getting wrong: **a share5 improvement in the LibreOffice table is
  not evidence about a Google check.** 53 of the 84-debt paydown lands on documents that are already
  42/42 in Google, where it cannot help and can only hurt.

## The open lead (this is the next run's question, not a failure)

The discriminator between `74` (wants the pad removed) and `362`/`16_right` (want it kept) is a real
engine rule worth having, and it is now a *measured* question instead of a guess. The pad is correct
when the source's rows sit at the bottom of the declared height (362, 16_right: text needs to move
down 4–7 pt) and wrong when the declared height already matches the content (74: the pad adds
nothing the source has). A candidate discriminator, not yet tested: apply the pad only when the
deficit is at least one full line of the cell's own font size (362's is ≈ 7.45 pt at 5.8 pt text;
74's is not), which is the opposite direction from the existing `deficitTw * 4 <= rowHeightTw` bound.

Settling that costs three probes (~20 s each) and one build (~35 s). Do not land anything from it
without probing `362`, `16_right` and `74` together — those three are the whole test.

## Method note for the next run

`probe-docx.sh` is the only instrument here that answers "which documents become CLEAN". It costs
about 20 seconds a document once the pod is warm. Three probes — the two documents a change must not
break and the one it must fix — is a complete attempt and fits inside five minutes. The LibreOffice
`rank.py` pass costs 21 minutes and answered the wrong question for two days.
