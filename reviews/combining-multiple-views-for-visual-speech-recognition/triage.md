# Triage: combining-multiple-views-for-visual-speech-recognition

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | accepted | Navarathna et al. 2013 has no source text in the collection; its design is known only from the target's Sec. 2, which is compatible with subset reporting. Fusion of three or more views predates the target (four views, Navarathna 2013; five OuluVS2 views, Lee 2016 and the authors' ACCV 2016 paper); the complete subset sweep is evaluation breadth on one corpus in one run. | M05 downgraded to standard: Verdict sentence 2, M05 section verdict, slots M05, verdict.json short/position, audit deciding-priors note, extra.json verdicts, linkedin.txt |
| 2 | accepted | Table 2, row 0+30+60+90, Rec: 83.3 is the highest sentence correctness; Sec. 1 also cites the four-view set. | Verdict standing (83.3%, 83.1% named as the abstract's headline), 13.5-point gap, M05 single-view lift, standing.paper, short, row key_result, linkedin.txt |
| 3 | accepted | Target Sec. 4.2.2: "we do not perform a simple 10-class classification"; [4] Table 3 reports classification accuracy. | Clause added to the first Verdict sentence (10.8-point gap to 94.1% exceeds the metric difference) |
| 4 | accepted | Sepas-Moghaddam Sec. 4.3: 12 test, 12 validation, remaining speakers for training. | standing.basis rewritten; notes entry s3 |
| 5 | accepted | Earlier paper (Sec. 4): 0+30 feature fusion word accuracy 81%, so decision fusion (79.9, 80.8) is level, not lower. | M06 section sentence |
| 6 | accepted | Hueber 2009 counted under both concatenation and multi-stream HMM. | M06 usual approach "(one decoder [10] uses two)"; Appendix "(one counted twice)" |
| 7 | accepted | Petridis 2017 Sec. 2 describes Lucey and Potamianos 2006 (MMSP, doi:10.1109/MMSP.2006.285261) as frontal+profile DCT concatenation into one HMM. | Added as prior two-view feature-concatenation decoder: population 35, two views 5, concatenation 4, one view 27 of 35; refs.json; audit decisions |

Counts: 7 findings, 7 accepted, 0 in part, 0 rejected.
