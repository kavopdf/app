# The carrier merge is not lost - the cache key cannot see the post-processor

**03 Dec 2026, subagent, read-only investigation. Patch in FINDINGS/carrier-merge-key.patch, not landed.**

The carry-over said: `_merge_carriers()` is wired into both corpus paths, a direct call folds 25->1 and
36->1 on `65_two_col_full_width_figure_caption` and `69_two_col_legal_numbered_clauses`, yet after a corpus
conversion both keep 25 and 36 carrier paragraphs, and the helper catches every exception and returns 0.

## The mechanism

`write_key()` / `doc_fresh()` (tools/p2w-bench/corpus-convert.py:420-461) record and compare
`{engine, pdf, docx, at}`, where `engine` is a hash over `app/src/main/java/com/kavopdf/app/engine/*.java`.
`merge-anchor-carriers.py` is not in that directory, and it is the last thing that writes the `.docx`. So
a key issued for an unmerged document is byte-identical to the key a merged run writes, `doc_fresh()`
returns True, `corpus-slice.missing()` skips it (corpus-slice.py:142) and the merge is never offered the
file again. Three entrances produce such a key:

1. the pre-08:37 shard path, or any `.docx` written into `out/` by `benchmarks/p2w.py` via `ConvertOne`;
2. `adopt_legacy()` (corpus-convert.py:463-486) - the only key-issuing path with no merge in front of it;
3. `convert_shard()`'s `except TimeoutExpired` / `except Exception` (corpus-convert.py:598-604), which
   return without merging the `.docx` files the JVM already wrote before the 280 s ceiling.

The silent `except` is why nobody saw it; instrumented, no exception fires - the helper is simply never
called.

## Ruled out, with evidence

| hypothesis | evidence |
|---|---|
| different path written than read | one `CACHE` constant; write and read agree |
| merge runs before the write | called at :539, after ConvertAll returns and the file exists |
| worker result discarded | both drivers consume `ex.map`; the write is a side effect in the worker |
| a second write overwrites the merged file | nothing else writes `out/` during a slice |
| concurrency on one output file | disjoint shards, one key per stem; reproduced single-worker |
| the silent except as the cause | instrumented; never entered for 65/69 |

Positive proof: with `_merge_carriers` stubbed out, `convert_shard` on 65 and 69 writes keys with carriers
25 and 36, `doc_fresh()` is True for both, and `corpus-slice.py --only` says "already converted on this
engine - nothing to do". The keys are indistinguishable from a merged run's.

## The fix, and what it was verified on

Four edits in corpus-convert.py: the key names the merge fingerprint; a key without it is stale; adoption
merges before it keys; the killed-shard path merges what it wrote. Verified by the agent on a poisoned
cache (65 and 69 re-queued and folded 25->1, 36->1; keys now carry `merge=e7e2a8ad1b00bc7d`), on the
killed-shard entrance (carriers 1/1 even though the shard still times out), and on a full 244-document
rebuild (244 converted, 0 failed, stamp written).

**Not landed.** It invalidates all 244 per-document keys, so it owes a full corpus conversion plus
`regress.py --check` before it can be committed; this slot ran out before that could be done honestly.
