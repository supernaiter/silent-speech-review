# Triage of the evaluation (2026-12-09)

| # | Finding | Decision | Evidence | Where applied |
|---|---|---|---|---|
| H1 | M06 "first deeper network" rests on unread priors; Denby ultrasound networks missing; deep nets existed in inversion | applied | Target Sec. 1 and Aryal and Gutierrez-Osuna Sec. 2.2 call Kello and Plaut single-layer; Uria et al. 2012 Abstract: "regression neural network with three hidden layers" (EMA inversion, before 2014-03); the two Denby studies' layer counts are not established | "first" claim removed from Verdict, M06 section and slot note; M06 calls the design a transfer of deep regression [Uria 2012]; Denby and Stone 2004 and Denby et al. 2006 added to the population; Uria 2012 added as an excluded cross-direction precedent and cited |
| H2 | M06 "ahead by result" uses the paper's own noise protocol and GMM run, the same evidence as M12; the baseline is confounded | applied | Sec. 3.1.2: GMM better on phones, P < 10^-3, no listener difference, P > 0.3; Sec. 2.1 and 2.2: different acoustic targets and Viterbi mixture sequence | M06 verdict set to standard; noisy-input lead moved to M12 and the Verdict; claims bullet 1 names both confounds |
| M1 | Standing "level with the best" overstates the clean result | applied | Sec. 3.1.2 values and tests | standing.at_publication "below the best", basis gives the listener tie; prior_best labelled as the authors' run of the GMM; Verdict sentence 1 and `short` rewritten |
| M2 | "Five times the fold spread" divides a noisy difference by a clean SD | applied | 2.75 is the clean DNN SD (Sec. 3.1.1); Sec. 3.3 reports P < 10^-4 across SNRs | Ratio removed; the authors' test is cited in M12 |
| M3 | Wu 2022 uses F0 from recorded speech; Liu 2024 is a later, stronger ASR result | applied | Wu et al. Sec. 4.1 ("estimated F0 sequences extracted using CREPE"); Liu et al. Abstract and Table 1 (6.67%, ground truth 6.589%) | M06 state-of-the-art line, Verdict, standing.today, slots M06 sota, extra.json; Liu et al. 2024 added to refs |
| M4 | Prior population incomplete | applied | Reference list of Aryal and Gutierrez-Osuna (Toda 2004, Nakamura 2006, Aryal 2013, Felps 2012, Aryal 2014); review of Csapó et al. 2017 (Denby 2004, 2006) | Population 15 -> 21 prior (13 in the collection, 8 from citing works); families recounted (GMM or HMM 6, unit selection 5, networks 4, linear 1, model-based 4, unclassified 1; data-driven 17 of 21); Aryal 2014 added as [concurrent]; audits under slug-suffixed keys, slots, Appendix, extra.json |
| M5 | M12 absence counts unread priors; later-work absence unsupported; state of the art outside the setting | applied | Tally 0 of 13 checked; Anumanchipalli measures a different quantity | Count stated as 0 of the 13 checked, with the 8 others reported separately; later-absence sentence removed; state-of-the-art line reworded as the nearest later step outside the setting (noise-aware training), not the same test |
| L1 | Twin-recording point overstated; sentences recorded once | applied | Sec. 2.1 | Bullet rewritten ("may sit in training", "would raise"); vowels, VCVs and CVC words named |
| L2 | SNR is a linear ratio | applied | Sec. 2.4.1 | Verdict says "peak-to-peak SNR of 10"; notes t57 |
| L3 | Where noise entered the reduced condition is not stated | applied | Sec. 3.3 | "Reduced input with noise"; question added |
| L4 | Claim-table quotes do not carry rows 5, 6, 25 | applied | notes c2, c3, t56, t58 | claims.md rebuilt and refilled |
| L5 | Table cells repeat counts | applied | Rendered table | Counts removed from slots `field` text; matched recounted (17, 13) |
| L6 | Missing page ranges | applied | DOI records cited by the evaluator | Pages added for Wu 2022, Engwall 2005, Toth 2009, Toutios and Narayanan 2013 |
| L7 | Process wording in verification_status | applied | Writer lessons | verification_status rewritten |
| L8 | Training data of the HMM phone decoder | applied | Sec. 2.5.2 | Question for the authors added |
| L9 | Different output targets of the two systems | applied | Sec. 2.1 | Claims bullet 1 |

Counts: 16 applied, 0 partly, 0 rejected.
