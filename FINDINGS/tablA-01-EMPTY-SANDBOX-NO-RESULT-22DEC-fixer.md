# tablA-01 - NO RESULT: THE SUB-AGENT RAN WITH AN EMPTY SANDBOX

Sub-agent A, 22 Dec, was asked to locate in `PdfToWord.java` the code that turns one visual table into
two. It was deployed **without passing any repository files**, and a sub-agent does not share this
pod's `/scratch`. It found no Java file anywhere on its filesystem and reported that, rather than
inventing file:line references.

**Cost: one of this run's two sub-agent slots produced nothing.** The mistake was the deployment, not
the agent. A sub-agent that must read code has to be given the code: pass the file (or an excerpt of
it) in `files=[...]`. The second sub-agent was given a 712-line excerpt and answered properly - see
`FINDINGS/tablB-01-DUPLICATE-TABLE-PATH-PROVED-NOT-THE-ROW-TABLE-DETECTOR-22DEC-fixer.md`.
