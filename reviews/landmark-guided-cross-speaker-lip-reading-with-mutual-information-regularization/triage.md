# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Table 3 shows the crop-free input at 10.21% against 11.50% with crops in the same framework; LipFormer's 10.24% uses a different decoder, so it is not a matched comparison. Standard rests on one dataset, four pooled test speakers and no repeated runs. | Verdict sentences 2-3; M06 evidence paragraph; M06 table note |
| 2 | accept | Target Sec. 4.1 cites Zhang 2021, Lu 2022, Yang 2020 and Huang 2021 (CALLip) for speaker-independent lipreading, and Sec. 4.3 cites Zhao et al. 2020 for MI maximization. Of the 10 keyword-matched studies, 5 have no identity adversary and are now excluded. | M03 audit (9 prior meet the rule, 7 lip-video identity removers or normalisers, MI penalty 0 of 9); M03 usual approach and novelty sentence; Verdict; Appendix M03; slots M03 n=9, matched=7 |
| 3 | accept | Jeon et al. test on 3,971 videos against 3,986 here; Kandala et al. 2019 report 7.3% on the same speakers with test-speaker i-vectors. | M12 section clause; Appendix M12 exclusion; standing basis; extra.json |
| 4 | accept | LipNet Table 2: Baseline-NoLM 13.6% unseen; LipNet uses a character 5-gram language model. | M12 section sentence on LipNet |
| 5 | accept in part | Wand and Schmidhuber 2017 is a GRID word classifier in the population list. Counts kept; the rule now states that GRID word classifiers are counted and only LRW word-level systems are excluded. | Appendix M06 inclusion rule; M06 audit inclusion rule |
| 6 | accept | The 54 of 93 is an all-years keyword count that includes later studies and the target. | M12 usual approach ("across all years"); Appendix M12; slots M12 matched set to null; audit note |
| 7 | accept | Publisher records: LipFormer 33(9), 4507-4517; Wand and Schmidhuber DOI 10.21437/Interspeech.2017-421, pp. 3662-3666. | refs.json, .bib, reference list |

Counts: 7 findings; 6 accepted, 1 accepted in part, 0 rejected. Standing unchanged: below the best (10.21% against 5.059% on the same held-out GRID speakers).
