# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Alsaleh 2019 (oa-W2975100131, Ch. 2) reports Balaji et al. 2017 at 85.20% for the yes/no decision, with data from all subjects pooled for training; Panachakel 2021 review lists the same 85.2%. Target Table 4 quotes ref. 11 at 73.4% (four words). | Verdict sentence 1; standing.prior_best and basis; short; new bullet in "claims outrun"; refs (balaji2017eeg) |
| 2 | accept | Rahimipour Anaraki et al. 2020 (arxiv-2008.07660, Sec. II, III-C) choose the top n of a filter ranking by classifier accuracy on a 70/30 split. A synonym pass over the whole collection also found Shah et al. 2024 (doi-10.1016-j.imu.2024.101491, Sec. 2, Table 2: forward and backward wrapper channel selection, 75.2% with 19 channels vs 71.2% with 64). Twelve prior decoders added; counts now 2 of 46 with text, 3 of 59 in all. | Audit population and design counts; M05/M06 usual approach and Appendix; slots M05/M06; refs |
| 3 | accept in part | The table cells now show the minority (2 of 46) and the M06 prose names Rahimipour Anaraki 2020 as the closest precedent, states that no prior runs a metaheuristic search over features, and gives the reason `ahead` is withheld (no unselected baseline, leaked scoring). Verdicts stay standard: M05 has three accuracy-scored channel-selection priors; M06's departure is not shown to help. | M06 and M05 sections; slots |
| 4 | accept | Rekrut 2025 (Introduction) gives wrapper, random-forest error, 14-electrode Emotiv, 27 participants, 6-8 channels and 90% maximum; Alsaleh gives 68.18% vs 70% averages. | M05 section, now credited to each source |
| 5 | accept | Sec. 2.1 does not say "random" or describe trial grouping; Sec. 2.5 names no validation split; Fig. 8a fitness above 96% equals Table 3 accuracy 0.96. | Verdict and M12 reworded as inference with evidence; question kept |
| 6 | accept | Min 2016 states separation of training and testing segments, not that feature selection is inside folds. | Count relabelled "kept out of training"; Appendix states the denominator (the target's cited comparators); slots M12 field |
| 7 | accept | Adedotun 2026 (Sec. 2): "five command classes (four actions and a neutral state)". Sereshkeh online 69.3% on a separate session is a held-out yes/no figure. | M12 state-of-the-art line |
| 8 | accept | Table 4 row [12] is a two-word yes/no comparator at 63.16%. | Verdict last sentence reworded (comparators with other protocols) |
| 9 | accept | 2 x 0.95 x 0.97 / 1.92 = 0.96, Table 3 prints 0.94. | "Claims outrun" bullet on Fig. 10a and Table 3 |

Totals: 8 accepted, 1 accepted in part, 0 rejected.
