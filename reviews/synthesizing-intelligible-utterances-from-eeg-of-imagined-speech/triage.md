# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Martin 2014 applies an overt-trained model to covert speech (Abstract); Anumanchipalli 2019: "the decoder was not trained on mimed sentences"; Angrick 2021 warps "the reference articulation to the decoded spectral coefficients"; only NeuroTalk uses output DTW as the training target. | M11 usual approach, Appendix M11 design counts, slots M11 field/matched (3 of 6), M11 audit slug keys, extra.json |
| 2 | accept | Prior-art check: covert ECoG power warped onto overt ECoG power (Brumberg 2016, Methods); DTW realignment of ECoG trials in an imagined-word classifier (Martin 2016, Methods); overt-speech EEG used to decode imagined EEG (DAL 2021, Abstract); NeuroTalk links imagined EEG, spoken EEG and audio by domain adaptation (Introduction). Both parts of the design exist in prior work, so `ahead` is withheld: M11 is standard, a new combination that is untested (circular Table 1 check, no ablation). | Verdict, M11 section, slots, verdict.json, row, linkedin.txt; Martin 2016 added to references and the M11 audit |
| 3 | accept | Fig. 8 names "reference speech" without saying which; §3 references are evaluation references from the training set. Leakage now stated as conditional; `behind` rests on the missing null. | Verdict, M12 section, M08 note, verdict.json, row, linkedin.txt |
| 4 | accept | Park Table 2: 4-s condition, imagined CER 0.2474, 10 sentence classes, 12 subjects, before language-model correction. Duplicate "Later." note removed. | Verdict, standing.today, refs.json |
| 5 | accept | Komeiji Sec. 3: 42.2% is js16's minimum; group TER not below the Gaussian-noise input. | Verdict, M12 state of the art, standing.prior_best, slots M12 sota, linkedin.txt |
| 6 | accept | §1 of the target cites Angrick et al. (2021) imagined sEEG synthesis. | Claims section, first bullet |
| 7 | accept | Different metric, words and subjects; no arithmetic. Restated as a call for a classifier on the same trials; marker removed. | Claims section, second bullet |
| 8 | accept | Table 3 synthesized average 0.96 for Sub 6; text says worst above 0.95. | Claims section, MFCC bullet |
| 9 | accept | arXiv 2312.05814 (same-group embedding analysis on the NeuroTalk recordings) and Martin 2016 (classifier) listed as excluded with reasons. | Appendix, M11 audit screened list |
| 10 | accept in part | Tier set to "confirmed" in the slug-suffixed usual approaches and extra.json. The "prior before 2022-07" text is the published inclusion_rule of the reused topic tables, which are append-only; this review's rule is in the slug-suffixed inclusion_rule with the 2024-10 window. | Audits (slug keys), extra.json |
| 11 | accept | Martin 2014 Fig. 3 caption on DTW degrees of freedom. | M12 section |

Counts: 10 accepted, 1 accepted in part, 0 rejected.
