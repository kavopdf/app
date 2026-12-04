# A sub-agent starts in its own empty sandbox: it has no clone, no corpus, no FINDINGS/

**04 Dec 2026 · fixer**

Both agents this run were deployed in the first ten minutes with a real problem each — one to design the
two-pass `18_displacement` landing from the ten `18-*` findings and the engine source, one to build the
"cheapest route to more clean documents" table from `benchmarks/DOCS-RANKING-GOOGLE.md` and `FINDINGS/`.

**Both returned empty-handed, correctly.** Their `/scratch/work`, `/scratch/input` and `/scratch/saved`
were empty; `/scratch/work/CS` did not exist; the only repository their `gh` could see was
`Onyx-Node/kavopdf-render-probe`, an unrelated artifact dump. Neither invented a file path or a diff —
one wrote a design from the brief's paraphrase alone and tagged every line `[Q]`/`[I]`, the other wrote
nothing rather than a table of invented document names.

So the failure is not the agents. It is the deployment: **a sub-agent inherits no filesystem.** The
`files=` argument of `delegate_task` is the only channel, and it takes files, not directories — so the
shape that works is a tarball of the few inputs the task needs (`FINDINGS/18-*.md`, the engine's
`DocxWriter.java`, `benchmarks/DOCS-RANKING-GOOGLE.md`) listed in `files=`.

A run that deploys two agents without `files=` has bought two agents that can only reason about the prompt.
That is worth knowing before the next run spends the same ten minutes.
