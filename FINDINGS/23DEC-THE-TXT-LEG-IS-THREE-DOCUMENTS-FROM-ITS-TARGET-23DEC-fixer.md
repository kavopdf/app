# THE .TXT LEG IS THREE DOCUMENTS FROM ITS TARGET - AND THEY ARE NAMED, WITH THEIR NUMBERS

23 Dec 2026, fixer. Read from `tools/p2w-bench/txt/RANKING-TXT.csv` (244 rows) and measured with
`verify_txt.py` on the source PDF against the `.txt` this engine writes. Nothing changed in the tree:
this is the diagnosis the next run needs, because the `.txt` is one of the three measurements the
order asks for at 243 of 244 and it is the CLOSEST of the three.

    .txt   240 of 244 clean (98.4%)   <- 4 documents, 7 failing check-instances
    Google  28 of 244 clean           <- 208 documents fail 18_displacement alone or with others
    LibreOffice 74 of 244 clean

## The four documents

| document | failing checks | the number |
|:--|:--|:--|
| `Prakashan_Print_Fidelity_Handbook` | `t01_word_accuracy`, `t03_symbols`, `t07_symbol_counts`, `t12_word_invention` | 4 of 11 checks, the only multi-check failure |
| `eq-inline-01` | `t01_word_accuracy` | 92.3 % against the 99 % floor |
| `legal-pleading-us-02` | `t08_line_order` | source=18, txt=17 - ONE pair out of order |
| `script-telugu-03` | `t12_word_invention` | source=1028 chars, **exactly one** invented character |

Three of the four are ONE check, and two of those are one character or one pair.

## What each one actually is

**`script-telugu-03` - one Telugu letter too many.** The surplus character is `ల` (U+0C32), one
instance, on the line `పాఠశాలలో ఉచిత పుస్తకాల పంపిణీ`. That is a cluster-decoding difference, not a
lost or doubled line: the source's own text layer holds one fewer `ల` than the glyphs the writer
decodes. It is the `TXT_INDIC_CLUSTER_SPLIT` class, which is already OPEN in the ledger at 2 of 3
attempts - this is the document to finish it on, and the budget is 1.

**`legal-pleading-us-02` - one inversion, at the top of page 1.** The page carries a margin
line-number column (1..25 at x=56/50) beside a body set at x=90. The heading
`IN THE UNITED STATES DISTRICT COURT` sits at y=63.36 and the number `1` at y=66.68, so the page
draws the heading first; the `.txt` writes `1` first. The tie is 3.3 pt - inside the column-band
reorder in `TxtWriter` (`:729` `blocksInReadOrder`, `:764` and its ~40 documented traps). **This is
the one to leave alone until the class is chosen deliberately**: that reorder has destroyed reading
order on several documents before (its own comments at `:955`-`:1003` record the cases), and one
document is not worth the risk to 240 clean ones.

**`eq-inline-01` - 92.3 % word accuracy.** Already root-caused on 23 Dec in
`FINDINGS/23DEC-eq-inline-01-TXT-T01-THE-LOSS-IS-SUPERSCRIPT-PLACEMENT-NOT-LIGATURES-23DEC-fixer.md`:
the loss is superscript placement, not ligature naming. Read that first; do not re-derive it.

**`Prakashan_Print_Fidelity_Handbook` - four checks at once.** It is the 10-sheet handbook that every
page-count arm since 12 Dec has had to scope out ("the multi-sheet reflow for the three forms",
FIXER-BRIEF). Treat it as its own class, not as a `.txt` defect.

## Where the next run's `.txt` attempt belongs

`script-telugu-03` first: one character, a class already open with one attempt left, and the check's
own comment (`verify_txt.py`, `t12`) says a surplus that is not alphanumeric can be forgiven from a
control-code budget - but `ల` IS alphanumeric, so that budget cannot reach it. That is the honest
statement of why it is still failing.

The `.txt` loop is cheap and needs no Drive: rebuild the engine (8 s), reconvert (the writer emits
both formats), `verify_txt.py <source.pdf> <out.txt>`. A full `.txt` restamp is
`restamp_txt.py`. That is why three documents here are worth more per hour than one Google round trip.
