# REFUTED BY ITS OWN AUTHOR: share@5px is NOT inverted. LOW is good.

This file replaced an earlier one that claimed the report and the gate read share@5px backwards, and that
the "84 regressions" were 84 improvements. **That claim was wrong, and this is the record of how it was
wrong, because the reasoning that produced it is the reasoning that will produce it again.**

## What the wrong version argued

`RANKING.csv` puts `041122-Account_Opening_Form` at **rank 1** on **share5 98.65** and
`412_page_labels_roman` at **rank 213** on **0.0**. The highest number sits at the best rank, so high must
be good. Both tools compared `v > base` as worse, so both were inverted.

That reads like proof. It is not, because it assumes the rank column means what its name says.

## What refutes it

**`p2w.py:1053`, in the function that turns a score into a problem name:**

```python
if share5 <= 1.0:          return "none"   # 99 %: at most 1 % of ink over 5 px away
```

`share5 <= 1.0` is **no problem at all**. So `share@5px` is the share of ink that is **more than 5 px from
where it belongs**, and low is good.

**`median_pt` agrees, independently, on the same two documents:**

| document | rank | share5 | median_pt |
|---|---:|---:|---:|
| `041122-Account_Opening_Form` | 1 | 98.65 | **477.6 pt** |
| `412_page_labels_roman` | 213 | 0.0 | **0.0 pt** |

Rank 1 carries a 477-point median displacement and rank 213 carries none. **Rank 1 is the worst document,
not the best.**

**And that is a real, separate bug: `p2w.py:2033` sorts `key=lambda x: (-x['share5'], -x['max_pt'])`, so the
rank column is published worst-first.** A column called `rank` whose 1 is the worst is what made a wrong
reading of the metric look airtight.

## What this means

- **The original comparisons were right.** `improved = v < base` and `worse = v > base`. They are restored,
  with the proof written above them so the next reader does not have to re-derive it.
- **`382db53` was right.** `gain` is `(base - now)`, negative when the corpus moves away, and the sentence
  must say **FURTHER** on a negative. The original `-23.4% closer` was the only real bug there.
- **The 84 regressions are regressions.** The user's reading was correct and this agent's was not, twice:
  first chasing a spacer that moved nothing, then inverting the whole metric.
- **The gate is not blind.** It refuses a rise, which is what a regression is.

## The lesson, stated so it can be tested against

**A field called `rank` is not evidence about a direction. A number's sign is not evidence about a
direction. The only evidence is the code that assigns the meaning** - here `share5 <= 1.0 -> "none"` - **and a
second metric that must agree with it** - here `median_pt`. Both were available in the repository the whole
time. Neither was consulted before two commits were made.
