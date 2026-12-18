# 18 Dec — the release asset is not the tree's build, and a verdict stamped with the tree's engine was measuring someone else's bytes

Fixer slot, 18 Dec 15:30 IST. Stage A (`00_page_count`). Found while chasing one page count.

## What the numbers said, and they disagreed with each other

`gverify.py --report` at 09:20 IST, engine in the tree `4c4ab5349244b4f2`:

    Google refused: 041122-Account_Opening_Form              renders 11, source 9
    Google refused: Account_Opening_Form_Fillable_filled     renders 11, source 9

The record behind that line was written at 08:53:45 with `"engine": "4c4ab5349244b4f2"`,
`"pages": 11`. The same tree, measured twice in this run, renders that document at **12** pages:

    REFUSED: 041122-Account_Opening_Form rendered to 12 page(s), the source has 9
    REFUSED: 041122-Account_Opening_Form rendered to 12 page(s), the source has 9

Two measurements, one engine stamp, two page counts. One of them is not a measurement of this tree.

## The cause, measured

`gcheck.py` renders the release asset at
`https://github.com/kavopdf/app/releases/download/<tag>/<stem>.docx` and hands the exported PDF to
`gverify.collect()`, which stamps the record with `_engine_now()` — **the engine in the tree, not the
engine that produced the asset**. That is only the same thing while the tag holds the tree's build.

Downloaded both and compared the part that decides the page count:

    release p2w-shaperun-full-18dec-relay   word/document.xml  e71e43fbecf3fd0a   153664 bytes
    this tree (4c4ab5349244b4f2)            word/document.xml  eb49bacc387c0f0b   153830 bytes

`e71e43fb` is the build from before `7b38fcc0f` was reverted, i.e. the global `w:sz w:val="2"` on
every anchored-shape run that this run removed in `5b83db014`. So the 08:53 record measured the
**sz=2** document and labelled it `4c4ab534` — the engine that no longer emits it. The one page
between 11 and 12 was that construct, and a refusal count read off the store moved with no engine
change behind it.

This is not the 17 Dec non-determinism. That finding is right that 041122's `.docx` bytes differ
between builds of one engine — verified again today: two `corpus-convert.py --force` runs gave
different `.docx` sha256 and **identical** `word/document.xml` (`eb49bacc` both times). The container
is not deterministic; the part that decides the page is. So the part that decides the page is the
part that can be compared, and that is what the guard uses.

## The fix, and what it refuses

`tools/p2w-bench/gcheck.py` now hashes `word/document.xml` in the release asset and in the local build
`/scratch/work/p2w/out/<stem>.docx` before it uploads anything, and returns **NOT MEASURED** when they
differ:

    041122-Account_Opening_Form   NOT MEASURED asset-is-not-this-build: the release holds
      word/document.xml e71e43fbecf3fd0a, this tree emits eb49bacc387c0f0b - measuring it would
      stamp a verdict with an engine that did not produce the bytes

Same tag as the run that wrote the bad record. The same document through a tag that does hold this
build measures normally and returns its 12 pages. `--allow-foreign` exists for comparing two builds
on purpose and its help text says the record is then a lie.

An unfetchable asset and a missing local build are **not** a mismatch: the guard says nothing there,
because an absence is not evidence and refusing on it would make the tool unusable where it has none.

## Why it is general

Every measurement in this pipeline that stamps a verdict with the tree's engine has the same
dependency: the bytes it rendered must be the bytes the tree emits. A release tag is a pointer a
later run can move, and the tool had no check that it still pointed at the same build. The guard is
on the part that decides the page, not on the container, so it does not fire on the documented
non-determinism.

## What it does not fix

The store can still hold a foreign-asset record written before this guard. One was found
(`041122-Account_Opening_Form`, 08:53) and re-measured in this run; the rest of the corpus was
measured in this run against `nosz2-18dec-fixer`, which was uploaded from this tree's build, and the
guard was not yet present. A run that wants certainty re-measures; the store cannot say which records
predate the guard.

## Reproduce

    gh release download p2w-shaperun-full-18dec-relay -p 041122-Account_Opening_Form.docx -D /tmp/rc
    python3 -c "import zipfile,hashlib;print(hashlib.sha256(zipfile.ZipFile('/tmp/rc/041122-Account_Opening_Form.docx').read('word/document.xml')).hexdigest()[:16])"
    python3 -c "import zipfile,hashlib;print(hashlib.sha256(zipfile.ZipFile('/scratch/work/p2w/out/041122-Account_Opening_Form.docx').read('word/document.xml')).hexdigest()[:16])"
    python3 tools/p2w-bench/gcheck.py --tag p2w-shaperun-full-18dec-relay --suffix guardtest \
        --stems 041122-Account_Opening_Form --jobs 1
