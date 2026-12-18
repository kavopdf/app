# Why nothing moved

Seven arms were built and measured; all seven were refuted. The count of Google refusals stayed at 4.

The reason is not that the arms were careless. It is that the four remaining refusals are **not one
defect**, and each of the four needs a different construct fixed:

- `041122` and `Fillable` overflow because the 30-row identity table grows ~+27 pt in Google on a page
  with ~6 pt of slack, which cascades two pages, and then the trailing carrier paragraph takes a
  third. Fixing either half leaves the document refused.
- `Prakashan` emits two 2-column tables where the source has one 4-column row, so they stack for
  +122 pt.
- `eq-matrix-05` overflows by ~82 pt with no table involved at all.

So every single-construct arm can only move one of the four, and the four constructs are in different
subsystems: table row heights, table merging, and the page budget model.

The seven arms this run killed were the cheap ones — the attributes on the anchored text box
(`behindDoc`, `wrap`), the text-box width, the tiny-line fold, and the fit reserve the previous run
had handed forward. Killing them is the work: five of the seven were plausible enough that the next
run would have rebuilt them. The reserve in particular was the one open task in the repo, and it is
now measured as **worse** (12/12/12/2 → 14/14/19/2), so it can be closed rather than carried.

What is left is a table-layout arm, which is a real engine change with a blast radius the corpus can
measure statically before anything is built. That is what the next run should take, and the finding
names it with its numbers.
