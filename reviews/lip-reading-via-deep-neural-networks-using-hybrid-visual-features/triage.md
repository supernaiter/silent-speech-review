# Triage: lip-reading-via-deep-neural-networks-using-hybrid-visual-features

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | arxiv-1904.01954 Table 2: 87.3 (0.7), max 88.4, odd/even split, ten runs; Benhaim et al. 2013 listed at 85.0 (9-fold). The "CUA VE" spelling escaped the keyword; a second pass over main texts matched 112 records, 55 outside the topic table, all decided; only arxiv-1904.01954 (later) was newly included. | Verdict s1; M06 State of the art; standing (prior_best 85.0, today 87.3); slots M06 sota; audit decisions, design counts and state of the art; Appendix; refs (petridis2020end, DOI 10.1016/j.patrec.2020.01.022) |
| 2 | applied | Papandreou 2009 Sec. VI-A forms the folds from rows of Fig. 5; the target does not name its folds; isolated digits with whole-digit HMMs; 83% is the best point of the Fig. 7 sweep. Petridis 2017 Table 2 lists AAM + HMM [24] at 75.7 with 6-fold cross-validation. | Verdict s1-s2 ("same 30/6 six-fold scheme", 75.7%, "likely overstates"); standing; short; slots M12 |
| 3 | applied | Petridis 2017 Table 2 rows and the caption footnote on the visemic AAM front end | Verdict s5; claims bullet 2 |
| 4 | applied | The rows of Petridis 2017 Table 2 name Papandreou 2007 and Lucey and Sridharan 2006; Petridis 2019 names Benhaim 2013; the target describes Almajai's CSAM input and credits Lan et al. 2009 | Population 17 (three without a record); combined 4 of 17; M06 evidence paragraph |
| 5 | applied | The target says "inspired from (Almajai et al., 2016)" and "had not been considered in this manner before" | Verdict s3 wording; new claims bullet |
| 6 | applied (optional) | Fig. 1 dashed line; baseline text "without concatenating the context frames" | Fig. 1 added to claims bullet 1 |
| 7 | applied | The multi-speaker split puts the first parts of all speakers in training | Tuning bullet reworded |
| 8 | applied | Yang et al. 2017 decided nothing | Removed from the text and references; replaced by the 87.3% result |
| 9 | applied in part | Volume and issue 37(2) added to ref 1. Both Wu records are kept, because the reference must list every wiki id of the same paper | refs.json |
| 10 | applied | Same as 2 | Claims bullet 2 |

Verdicts unchanged on the merits: M06 standard (the target was below the best at publication; its parts precede it), M12 standard, M09/M10 not applicable, others standard. Standing: below the best.
