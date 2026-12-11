# Triage: Speaker-independent machine lip-reading with speaker-dependent viseme classifiers

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Cox 2008 Sec. 3 calls 0.21 "the maximum mean accuracy" over settings; its Table 2 held-out column (0.0669, 0.0495, 0.132, 0.044, 0.121) averages 0.083, the value Petridis et al. list as 8.3 (Table 4). The twelve cross-speaker cells of the target's Fig. 2 average about 0.045. "Below the best" stands with a smaller gap. | Verdict first sentence; M12 section; Appendix M06 line; verdict.json standing (paper, prior_best, today, basis) and short; M06 and M12 audit appended keys; linkedin.txt |
| 2 | accepted | The checked count is 0 of 125 for crossing one talker's confusion classes with another talker's test-talker training; Bear et al. 2014 Sec. 5 builds talker-dependent maps only; Xue 2005 and Goldschen (described in Werda et al.) cluster one talker without a cross-talker test. Rule (a) applies; the class-count confound stays as a separate finding. | M03 verdict ahead (Verdict, M03 section, slots); Appendix names Xue 2005 and Werda 2007; extra.json verdicts |
| 3 | accepted | Fig. 2 (Sec. 4.2) does test maps in recognisers that never saw the test speaker; the gap is multi-speaker training and any unseen-speaker result above chance. | M12 section sentence rewritten; Verdict "no recogniser beats chance on an unseen speaker" |
| 4 | accepted | M1(1,1) is plotted at about 0.18 in Figs. 2-4; the authors' comparison with 38.4% holds either way. | Claims-outrun bullet reworded; question kept |
| 5 | accepted | Table 8 leave-one-out maps have v01-v11 for three maps and v12 for one. | M08 table cell "11-17 classes"; notes entry t32 |
| 6 | accepted | DOI record 10.1109/ICASSP.2019.8683898 (Hu, Wang, Nie, Li, pp. 3941-3945); ISCA archive gives bear15_avsp pp. 115-120. | refs.json, .bib, references; M12 line labels 2018 as first public |
| 7 | accepted | The 29 include audio-visual recognisers (Potamianos 2001/2003, Dean 2007, Huang 2005, Seymour 2007), which the population rule admits. | Verdict and M12 usual-approach line: "lip-reading and audio-visual decoders" |
| 8 | accepted | Petridis 36.8% is a mean of ten runs with three training and one validation speaker (Sec. 5.1, Table 4). | Verdict clause; standing.today adds max 42.6% and the validation speaker |
| 9 | accepted in part | One item described how values were obtained; recast as a fact about the paper (figures give no numeric table). The Hazen item was dropped. | extra.json verification_status |

Counts: 8 accepted, 1 accepted in part, 0 rejected.
