# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Crossref: 10.21437/Interspeech.2017-1550 is Suresh et al.; 10.21437/Interspeech.2017-106 is Thangthai and Harvey, pp. 3657-3661 | refs.json, .bib, .refs.json, .json |
| 2 | accepted | Lan et al. 2010 report "viseme accuracy rate" only (Sec. 5) | Lan excluded from the M07 population; kept as the M06 design prior with "scored in visemes"; counts redone |
| 3 | accepted | arXiv:1809.02108 (Sec. 4), 1810.00108 (Sec. 5.3), 1806.06053, 1807.05162 and 2102.06657 are in the collection and meet the rule; a sentence-corpus scan added these and more (1911.12747, 1911.11502, 2008.02516, Zhang 2019, 1805.02924) | M07 audit recounted: 20 prior (10 not stated, 5 training-set or external text, 5 none, 0 test text); Verdict, M07 section, table, slots, extra, Appendix; behind stands |
| 4 | accepted | Only Thangthai et al. 2015 states held-out text (Sec. 4.3); Thangthai and Harvey 2017 name training-set text without a disjointness statement | category renamed "training-set or external text"; M07 prose says only one prior states the test sentences are kept out |
| 5 | accepted in part | Branchformer Table II gives VLRF 21.8 ± 3.0, which supersedes the VLRF prior anchor | today anchor adds VLRF 21.8% from the same reference; LIP-RTVE 58.4 kept as the matched figure; other-corpus figures not added to save length |
| 6 | accepted | AV@CAR split uses the same 19 users in training and test (Sec. 3.1); VLRF has no word- or phrase-level constraints (Sec. V) | Verdict first sentence; standing.prior_best; VLRF relabelled "no word-level language model" |
| 7 | accepted | Lan 2010 Sec. 4.1: "during testing the identity of the speaker is known" | claims section, citing Lan |
| 8 | accepted | body trimmed to 6,721 characters by the gate's count | several sentences shortened; corpus-count bullet kept as a question |
| 9 | accepted | wording | Appendix: "33 further records" |
| 10 | accepted | split is 43 training and 13 held-out speakers (Sec. 5) | en block filled via fill_row --en |
| 11 | accepted | ISCA archive cites "paper S7-3" | refs.json pages |

Counts: 10 accepted, 1 accepted in part, 0 rejected.
