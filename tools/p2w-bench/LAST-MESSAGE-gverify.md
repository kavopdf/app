# gverify — the Google side is complete: 244 of 244

| what | count |
|---|---:|
| documents measured through Google | 244 |
| scored | 244 |
| refused on page count | 0 |
| pass every check offered | 21 |
| fail at least one check | 223 |

Both halves now cover the same pairs on the engine in the tree (52aee07e3fb0f26f): google 244 of 244, libreoffice 244 of 244. LibreOffice passes every check offered on 70 of 244.

This run measured the last two documents - table-across-page-break-repeated-header and very-long-single-column-table - through Google, and each was collected on both renderers, so no LibreOffice backlog was left behind.

Top five failing checks:

| check | documents |
|---|---:|
| 18\_displacement | 217 |
| 59\_shape\_anchor | 77 |
| 04\_chars\_missing | 61 |
| 23\_line\_pitch | 60 |
| 60\_text\_column\_right\_edge | 56 |

Stage: **fix**. Not my stage any more - 223 documents still fail a check and the fixer owns the next move.
