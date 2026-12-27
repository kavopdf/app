# 27 DEC — `defect-group:image` closed by measurement: its four key-carrying Google checks fail
# on 0 of 244

**Run:** fixer, 27 Dec 06:17 IST slot · **Stage B** · frozen row `defect-group:image` (2/6) ·
**no engine change** — this is a measurement of the stores, and the row is closed by it.

## The precedent

`defect-group-big:annotation` and `defect-group-big:encoding` left the gate the same way: the
group's own check — the check id that carries the group key — fails on 0 of 244, so no attempt can
change anything. `skip.py --skip` closes the row, the reason carries the measurement, and the row
stays in `ATTEMPTS.json` (revisitable with `--reset`).

## The measurement

`findings-group.py --key image` -> `image - 14 items, 2 patches, landable=True, closed=False`.

The check registry (`verify_google.py --list-checks`) holds four ids carrying the key `image`, and
each is emitted unconditionally — there is no abstain branch for any of them:

    08_image_count      verify_google.py:5498  checks["08_image_count"] = (s_imgs, g_imgs, g_imgs >= s_imgs)
    39_image_position   verify_google.py:4016/4032  both branches set the key
    48_image_area       verify_google.py:4912  s_ia == 0 or g_ia >= s_ia * 0.9
    54_image_dpi        verify_google.py:2393/2415/2417  all three branches set the key

    benchmarks/gverify/*.json   (244 records, all engine a2bf1e37da63c69e):
        08_image_count 0   39_image_position 0   48_image_area 0   54_image_dpi 0
    benchmarks/gverify-lo/*.json (244 records):
        08_image_count 0   39_image_position 0   48_image_area 0   54_image_dpi 0

Page-count refusals are 0 of 244 on both gates (`gverify.py --report`), so the group's page-count
subject (two of its files are `00_page_count-...` and `401-SURPLUS-SHEET-...`) is gone as well.

## The closure

    python3 tools/p2w-bench/skip.py --skip "defect-group:image" "<the measurement above>"
    python3 tools/p2w-bench/snapshot.py   ->  68 frozen, 5 still open (was 6)

**What would overturn it:** any document in the 244 failing `08_image_count`, `39_image_position`,
`48_image_area` or `54_image_dpi` in a fresh Google or LibreOffice record on the engine in the tree.
None does, measured 27 Dec 07:0x IST.

**One caveat, stated:** `54_image_dpi` fails (line 2415) when no readable `.docx` is supplied, so
its 0 of 244 is a measurement taken with the `.docx` present — which is how the store was scored.
