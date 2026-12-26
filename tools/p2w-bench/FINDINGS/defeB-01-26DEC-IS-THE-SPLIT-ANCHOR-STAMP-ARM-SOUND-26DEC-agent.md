# defeB-01 (agent, 26 Dec): is the split-anchor arm for `defect-group-big:stamp` sound?

Read-only clone of `kavopdf/app`, plus hand-built .docx copies in the agent's own sandbox.

Answer: **sound**, with one blocker. Splitting the stamp into two `wps:wsp` anchors - anchor A the
existing custGeom outline with no rot and no `wps:txbx`, anchor B a `prstGeom rect` with `a:noFill`,
`<a:ln><a:noFill/></a:ln>`, the same `txbxContent` and `a:xfrm rot=lineAngle` - passes `35_rotation`:
`docx_rot_anchors` on a hand-built split returns `(270.0, ...)` for 03 and `(180.0, ...)` for 04 and
every source run is contained in anchor B's text (3/3 and 2/2). LibreOffice leaves the text where it
is (attempt 2's own measurement: 0 checks lost) and paints nothing for a shape with no fill and no
line, so the outline ink that killed attempt 2 is not moved.

Risks named: (1) `google_safe.py --corpus --check` REFUSES the arm - `w:drawing`/`wp:anchor` rise
22->23 on 03 and 16->17 on 04 against GOOGLE-SAFE-MARK.json; (2) anchor A must omit `wps:txbx`
rather than write an empty `w:txbxContent` (no corpus .docx has one); (3) `stampBox`'s
`indexOf("<w:r>") .. lastIndexOf("</w:r>")` slice must be taken per anchor or the second `<w:p>`
lands inside a `w:r`; (4) the `rotDeg == 0f` clamp in `anchorShape` must become an explicit flag.

The patch written from this read was built, measured and reverted this run - see
FINDINGS/26DEC-STAMP-ATTEMPT-3-THE-SPLIT-ANCHOR-ARM-CLEARS-35-ROTATION-IN-BOTH-RENDERERS-AND-THE-CONSTRUCT-RATCHET-REFUSES-IT-26DEC-fixer.md.
