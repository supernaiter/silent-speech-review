# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| F1 | applied | Union of the 167-study ledger pattern population and the decoders listed in the published M12 entries (Riemannian, speak-your-mind, oscillatory) gives 33 prior scalp-EEG closed-set decoders before 2021-04 (MEG, synthetic data, analyses, speech-activity detection excluded; versions merged). Recount by full-text pattern: shallow 22, CNN 10, recurrent 8, CNN and recurrent combined 5; held-out-subject term 13; chance term 20, permutation 1. Missed M12 seeds (Min 2016, Suppes 1997, Yoshimura 2016) are now in the population. | Body counts, slots.json (n 33, matched 22/20/20), extra.json, audits (at_target_time_, usual_approach_), Appendix |
| F2 | applied | No run count in the paper (notes t36, t75). | Verdict; verdict.json short; row.json and <slug>.json via fill_row.py |
| F3 | applied | arxiv-1904.04352, 1904.04358 and 1904.05746 are distinct papers; 1904.05746 tests on a held-out 14th subject (Fig. 4 text, notes p8). | Counted separately; M03 usual-approach line cites Saha's held-out-subject test; M03 audit read entry |
| F4 | applied | Tripathi 2022 Table IV lists "Jolly et.al. [14] CNN,GRU ... 77.4%" (notes p7, envisioned speech); Kumar and Scheme DOI 10.1109/ICASSP39728.2021.9413989. | M06 body and Appendix; Tripathi 2022 added as a [concurrent] reference |
| F5 | applied | Target Refs. 7, 8, 11, 13, 25, 30 have no wiki folder; Min 2016, Panachakel 2020, Lee 2020 Siamese are in the wiki and now in the 33. | Appendix |
| F6 | applied | Nguyen 2017 states chance and kappa; t-tests compare methods. Rule of three re-established on Suppes 1997 (significance), Deng 2010 (binomial), Yoshimura 2016 (permutation) and Sereshkeh 2018 (95% bound), all read. | M12 body, slots note, refs note, notes p3; Yoshimura and Suppes added (p5, p6) |
| F7 | applied | Milyani: pilot, sub-04 excluded, 10 labels with balanced weights, macro-F1 0.70, no chance (notes s5-s7). State of the art switched to Jeong 2022 within-subject Track 3 (82.6%, chance 20%) with the gap stated as inference. | M06 State of the art line, table cell, audit state_of_the_art_ |
| F8 | applied | Test count missing (Sec. 2.8), so neither above nor at chance is established. | M12 body, Verdict, verdict.json short and position |
| F9 | applied | 18.91% and 13.39% exceed 11.1%. | Verdict sentence rewritten with "far above chance (84.51%, 82.34%)" |
| F10 | applied | Sec. 3.1, Table 3 KS tests; Sec. 3.1 "very modest" (notes t78). | Verdict ("for any accuracy"), M12 table cell, Hypothesis 1 bullet |
| F11 | applied | Sec. 2.8 doubling; Table 4 reports 1, 2, 32, 256 (notes t79). | M03 body; "real contribution" removed |
| F12 | applied | Process wording. | Appendix names works and dates; audit reasons reworded; plan.json dropped_prep_topics removed; extra.json reused_published_table removed |
| F13 | applied | | inclusion_rule_<slug> added to all three audits; plan rules updated |
| F14 | applied | Crossref: pages 144-150, published 2026-06-23. | refs.json pages; first_public 2026-06 kept |
| F15 | applied | Sec. 2.1 subgroups 27+39, 63+33, 63+33 = 258. | Cohort bullet, notes t2, M05 note |
| F16 | applied | Belfrouh Sec. 2.1 lists Hello, Help me, Stop, Thank you, Yes (notes s8). | M06 State of the art line |
| F17 | applied (no change needed) | Tally regeneration only corrects counters; earlier decisions, usual approach and state of the art unchanged. | Noted for the publish step |

Verdict changes: none (M06 standard, M03 standard, M12 behind).
