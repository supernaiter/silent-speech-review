# Triage: Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | TAP-ETS Table 1 gives "Gaddy [2] ... 25.12" with Whisper-medium on the 98-utterance silent test and no guidance; it is concurrent. The 25.12-26.75 range (1.63 points) exceeds the 1.61-point gain. | Verdict sentences 1 and 4; M03 state of the art; Appendix M12; verdict.json standing.today and basis; slots M03 sota cell; audits state_of_the_art |
| 2 | accept | MONA App. A.5 Table 7 lists 10 runs "differing only by initial seed" with test WER 20.72-22.54. | M12 state of the art; Appendix M12 label; slots M12 note and sota cell; M12 audit basis |
| 3 | accept | MONA Sec. 4.3 aligns silent-EMG latents to vocalized-EMG latents by DTW, then applies contrastive losses; Kashiwagi et al. Sec. 3.2.1 is a direct output KL. | Verdict sentence 2; M03 paragraph; Appendix M03 labels; slots M03 note; M03 audit basis |
| 4 | accept | Mohapatra et al. 2025 Table 1 reports WER mean ± SD over three folds on Gaddy closed-vocabulary unvoiced EMG. Added as "spread over folds"; inclusion rule now names open- and closed-vocabulary sets; 7 of 9 classified. | M12 usual approach; Verdict; Appendix M12; M12 audit; refs |
| 5 | accept | Kanagachalam and Kim 2026 (doi:10.1016/j.bspc.2025.108700) added as unclassified to both populations; Chen et al. 2025 excluded with reason (voiced EMG only); Mohapatra et al. excluded from M03 (no paired voiced recordings). | Appendix M03 and M12; both audits |
| 6 | accept | Body trimmed; check_review now counts 6,679 characters (raw text with links under 7,000 by any count). | Whole body |
| 7 | accept | Field cells changed to "(of 19 classified)" and "(of 9 classified)" so the rendered cell reads "(10 of 19)" style. | slots.json M03, M12 |
| 8 | accept | State of the art cells now give unguided values on the same condition (25.12%, TAP-ETS) for M03 and the 10-seed test spread (MONA) for M12; GETS kept in prose. | slots.json M03, M12 |
| 9 | accept | verification_status rewritten as data; reprint provenance dropped from Reference 2. | extra.json, row JSON, refs.json |
| 10 | accept | Lee et al. 2025 Sec. IV-A3 "experiments were repeated 10 times" and Sec. IV-C paired t-tests, over sampled voices. | M12 paragraph; Appendix M12; refs |

Counts: 10 accepted, 0 in part, 0 rejected. Standing unchanged at publication (level with the best); "today" now states the unguided 25.12% (concurrent) and the guided 11.89% (concurrent).
