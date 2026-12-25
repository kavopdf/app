# 25 Dec — a probe was recorded as an attempt on `defect-group-big:header-footer`

Read from `ATTEMPTS.json` this run (25 Dec, 05:50 IST):

    defect-group-big:header-footer  attempts 2
      2026-12-24 15:53  reverted  ATTEMPT 2 (24 Dec) ... the band cap + continuation top gap ...
      2026-12-25 05:10  reverted  probe live key
    defect-group:header-footer      attempts 1
      2026-12-24 13:51  reverted  ATTEMPT 1 (24 Dec) ...

The 05:10 entry has the reason `probe live key`. It is not an attempt: no change, no build, no
measurement - it is a probe of the live ledger key, and it now spends one of the row's ten.

With the re-key sum landed this run (`skip.py:attempts_for`, commit `17c8024b5`), the row reads
**3 of 10** (2 big + 1 old) where the ledger's real attempts are 2. That is one attempt of the
budget on a frozen row consumed by a probe.

Not fixed here: taking an entry out of `ATTEMPTS.json` is a deletion, and the pipeline's rule is
that nothing is deleted. The honest repair is for the next run to decide the probe's reason is
not an attempt - a probe recorded through `skip.py --attempt` should be refused by the recorder
(no change in the tree, no build) the same way `attempt.py` refuses a re-attempt under
`MIN_REAL_SECS`.

Same probe recorded twice in the ledger around 05:10 (two `probe live key` history rows appear in
commit `2b76b5ca3`); one of them is the one counted above.
