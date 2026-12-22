# Where a rotated stamp run becomes a sheared custGeom text box with no `a:xfrm rot`

Repo `kavopdf/app` @ `137cac8` (depth 1). Paths relative to `app/src/main/java/com/kavopdf/app/engine/`.

## 1. The emitting method: `DocxWriter.stampBox` — DocxWriter.java:8216-8413

Signature 8216-8217: `private static void stampBox(StringBuilder sb, java.util.List<PdfToWord.Box> lines, Frame frame, float lineAngle, Ctx ctx)`
Called once per stamp at 5826: `stampBox(sb, stampLines, frame, lineAngle, ctx);`

- 8219-8235: the frame's four corners are built already rotated (`double th = Math.toRadians(lineAngle); double ux = Math.cos(th), uy = Math.sin(th);` then `corners[][]`), and their axis-aligned bbox `bx0..by1` becomes the box.
- 8341-8362: the outline. `Shape merged = frame.shape.mergedShape;` (8344) → its `freeform` vertices are copied, re-based to the box origin, into `local.freeform` (8349, `new float[]{type, c[1] - bx0, c[2] - by0}`), then `String geomXml = geom(local, cx, cy);` (8362) → `a:custGeom`/`a:pathLst` with `moveTo`/`lnTo` (DocxWriter.java:5419-5447, points via `pt()` 5450-5457). Because those vertices are page-space corners of a rectangle drawn at 15°, inside an axis-aligned extent they are a sheared parallelogram.
- 8368-8389: the text is written as ordinary horizontal paragraphs in `inner` (spacing + `w:ind w:left`, no rotation element).
- 8402-8403: `anchorShape(box, ctx, bx0, by0, 0f, 0f, bw, bh, 0f, geomXml, lnXml, inner.toString(), 0f, 0f);` — the eighth argument is `rotDeg` and it is the literal `0f`.

The vertices come from `mergedFrame` (DocxWriter.java:8480-8513), whose doc comment states the design: "The rotation is in the coordinates… There is no `a:xfrm rot` on a stamp frame and there must not be" (8474-8478). Its `cmds` (8505-8511) are `cs[k][i]` page corners, so the shear is intentional.

## 2. Is the angle available there? Yes — passed in, and deliberately discarded

- `lineAngle` is a parameter of `stampBox` (8217), supplied by the caller at 5769: `float lineAngle = mirrored(b) ? 180f : b.angle;` (that `b` is the same `PdfToWord.Box` that appears in `stampLines`).
- `PdfToWord.Box` carries it: PdfToWord.java:240-242 `public boolean rotated;` / `/** The baseline's angle in degrees, clockwise. */ public float angle;`, assigned at PdfToWord.java:5960 (`box.angle = line.angle;`) and 4682.
- Inside `stampBox` the angle is used only as geometry for placement: 8219-8221, 8251 (`dirX`), 8266-8267 (ink overhang), 8315 (`ly[i] = py + (L/2.0*uy) + INK_MID_EM*b.size*(1f-ux)`), i.e. the upright text is positioned to centre its ink on the rotated ink. It is never written as a rotation. 8313-8314 says so explicitly: "NOTHING IS ROTATED AND NOTHING MOVES BUT THE TEXT."

## 3. Existing `rot="` writer that a fix can reuse: `DocxWriter.anchorShape` — DocxWriter.java:8597-8723

Only emission site in the file (8701):
```
8699:        if (rotDeg != 0f) {
8700:            long rot = Math.round(((rotDeg % 360f) + 360f) % 360f * 60000f);
8701:            out.append(" rot=\"").append(rot).append("\"");
```
placed on the `<a:xfrm` opened at 8698. The offset it writes is solved for rotation about the box centre (8601-8618, doc 8508-8530), and the page-edge clamp at 8635 applies only when `rotDeg == 0f`. `anchorAt` (8533/8547/8556) is the wrapper that supplies `prstGeom rect` (8569-8570) plus a non-zero `rotDeg`; its rotated callers already pass the real angle: 5892 (ring), 5918 (general rotated line), 7789 (`anchor`), while the quarter-turn branch 5900-5920 uses `vert270`/`vert` with `0f` and no `rot`.

## 4. Judgement

Adding `rot` to the existing `a:xfrm` on the stamp box alone would rotate the shape a second time: `mergedFrame` has already baked the angle into the path vertices (8474-8478, 8505-8511) and `stampBox` has already sized the box to the rotated corners' bbox (8227-8235), so `rot` would turn an already-sheared parallelogram and, via `anchorShape`'s centre-solving offset (8601-8618), also move it. The rotation has to be applied exactly once, so the geometry must become an upright frame — a plain `a:prstGeom prst="rect"` (what `anchorAt` writes at 8569-8570) or the same freeform expressed in the unrotated frame — with the angle carried by `rot` instead of by the coordinates. That is the safer route because it reuses the existing, already-measured rot path (8597-8723) that the ring and general rotated-line branches use, and it is the construct the comments at 5819-5821 say rendered correctly on device; the sheared-custGeom-plus-rot combination has no measured behaviour in this codebase, and note that LibreOffice ignores `a:xfrm rot` on a text box (comment 8680-8683), so the two renderers would disagree about a double-rotated shape. Trade-off to be aware of: a plain rect loses the two-rules-in-one-path property D-25 asked for (8176-8178), and a rotated box needs the frame's centre as its anchor rather than `lx=ly=0` (8402).

Not determined: which of the 244 documents' stamps take this path versus the `vert`/`vert270` quarter-turn branch (5900-5920), and whether the checker `35_rotation` reads `rot` from XML or from rendered output — neither is visible in this file.

---

## Where this leaves the next run (written by the 22 Dec fixer, not by the agent above)

The mechanism is now located, and one thing in it decides the whole approach:

* the stamp frame's angle is **already baked into the vertices** and the extent is already the rotated
  bbox, so adding `a:xfrm rot` to the existing `a:xfrm` would rotate it **twice**;
* and the engine's own comment at `DocxWriter.java:8680-8683` records that **LibreOffice ignores
  `a:xfrm rot` on a text box**.

The second point is the one that matters for the goal: a change that makes the stamp rotate in Google
and not in LibreOffice would take `35_rotation` from failing on both legs to failing on one, which is
not a document becoming clean — Google is primary, LO must reach 243 as well. Before any rotation
patch is written, the first thing to measure is therefore **whether LibreOffice honours `a:xfrm rot`
on a `wps:wsp` text box at all** on this build. That is one hand-edited `.docx` and one `soffice`
export, the same shape of probe this run used for the line box, and it costs minutes rather than a
slot. If LO ignores it, the angle has to come from the geometry (which is what the shear is doing) and
the defect is not "no `rot`" but "the text inside the sheared frame is not sheared with it".

12 of 244 documents fail `35_rotation`. On row 1's document it is a **standing** defect — it fails on
every dated record in `benchmarks/gverify/` from 25 Nov to 20 Dec — so it is not that document's
regression, and closing it closes a class, not a row.
