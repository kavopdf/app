# A RENDER THAT CANNOT NAME ITS BYTES IS A RUMOUR WITH A NUMBER ON IT

15 Dec 2026 (the :50 slot, relayed after the :50 claim was found dead) — engine in the tree
`ee5a5b45773ee07f`, corpus rebuilt on it (244/244).

## The hole

`gpage.py` — the tool that asks Google how many pages it makes of a .docx — wrote

    {"300_prescription_rx": 2, ...}

and nothing else. `gpage-all.py`'s JSONL records carried `{stem, pages, t, at}`. Neither named the
bytes it uploaded. The .docx came from a GitHub release asset (`<stem>.docx` at a tag), and no run
recorded which asset, let alone which bytes.

That is how 14 Dec ended with two page counts for what was believed to be one build —

    12 / 12 / 13 pages     (3 renders)
    14 / 14 / 19 pages     (5 renders)

for `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`,
`Prakashan_Print_Fidelity_Handbook` — and no record anywhere that could say whether the bytes
differed or the renderer did. A sub-agent spent a run on it this evening and could only return
"not established", because the repository does not contain the answer. It still does not. What this
run fixed is that no future one will be in that position.

## The fix

`gpage.py` fetches the release asset **once**, hashes it, and carries three hashes with the count.
`--json` is unchanged (`{stem: pages}`, every consumer keeps working); the provenance goes beside it
as `<json>.provenance.json`:

    {"300_prescription_rx": {"stem": ..., "tag": "p2w-head-full-14dec-relay", "suffix": "relay15b",
                             "docx_bytes": 15732,
                             "docx_sha256":         "7b80e76e73e5bfed...",
                             "docx_content_sha256": "ec84af9b725b31b2...",
                             "pdf_sha256":          "6ffbb220d639e776...",
                             "pages": 2, "why": null}}

`gpage-all.py` carries `docx_sha256`, `docx_content_sha256`, `docx_bytes` and `pdf_sha256` on every
JSONL record. The asset fetch it needs is the one it was already doing to validate the document, so
the arm costs one GET, not two.

## Two things measured while building it, and both change what the hashes mean

**1. The file hash of a .docx is not a stable identity, and recording only it would have made a new
lie.** This tree's `300_prescription_rx.docx` and the same document on
`p2w-head-full-14dec-relay` are the same build — 15,732 bytes each, `word/document.xml` identical —
and their file sha256 differ:

    local   file 69274a84bddc959b   content ec84af9b725b31b2
    release file 7b80e76e73e5bfed   content ec84af9b725b31b2
    CONTENT IDENTICAL: True

A zip stores an mtime per entry. So `content_sha256` was added: sha256 over the sorted list of
(part name, sha256 of the part's bytes). Two runs whose **content** hashes differ measured two
documents whatever they called them; two runs whose content hashes agree and whose page counts do
not have found something in Google's import, not in the engine. That is the question 14 Dec could
not ask.

**2. The exported PDF's hash is not stable either.** Two renders of `300_prescription_rx` minutes
apart, same 15,732-byte input, both 2 pages:

    relay15a  pdf_sha256 57214dad4491cef6...
    relay15b  pdf_sha256 6ffbb220d639e776...

Google stamps its own export. `pdf_sha256` is therefore evidence that an export happened and which
export it was, **not** evidence that two exports are the same document. Do not diff it.

## What the arm actually measured

Both stems re-rendered through Drive on the tree engine, hash-attributed, with `--suffix relay15a`
(unique per arm, so the 13 Dec stale-name defect cannot apply):

    300_prescription_rx                 2 pages, source 1   REFUSED
    newspaper-2col-fullwidth-headline   2 pages, source 1   REFUSED

Both confirm the store. The Google refusal count is unchanged at 15, which is the point: this run
did not change a document, it made the next run able to trust what it measures.

## Falsification

The claim "the file hash is unstable and the content hash is stable" is wrong if the two local
files were not the same build. They are: equal byte length, and `content_sha256` — a hash over every
zip part — is equal, so every part of the two archives is byte-identical. The reverse would show up
as two different content hashes for two equal page counts on the same tag.
