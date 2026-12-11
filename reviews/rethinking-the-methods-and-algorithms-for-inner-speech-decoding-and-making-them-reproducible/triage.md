# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Target Sec. 1: backbone "based on the work of Cooney et al. [7]" = Cooney, Folli, Coyle 2019 SMC; the 24.90% in Cooney et al. 2020 is EEGNet under one hyperparameter mode, so 26.66 vs 24.90 mixes network, mode and split. | Reference network now cited as Cooney 2019 (Verdict, M06); 1.76-point argument removed from Verdict, M12, slots M12 note, verdict.json position and linkedin.txt; M12 rebuilt on the pooled-trial one-tailed t-tests (Sec. 6) and the non-significant 128 vs 1024 Hz vowel result (Sec. 4.1.1), inference marked. |
| 2 | accepted | Alzahrani et al. 2024 table lists Kamble 2022 (60.42%) and 2023 (72.36%) on Coretto six classes, subject-independent (consistent with the published Siamese-network review); Warren 2026 lists Mahapatra 2022 at 96.49%. | Verdict sentence 2; Appendix [Later] and [Concurrent] lists; M06 audit screen key; standing.today; extra.json open item (Kamble 2023 dataset conflict between listings). |
| 3 | accepted | Singh and Gumaste 2020 Sec. 4.1: dataset3 "sampling frequency is 1024Hz"; Alzahrani lists Biswas 2018 and Garcia-Salinas 2018 as downsampled to 128 Hz. | M06 usual approach (5 of 10 at 128 Hz, 1 native); Appendix; slots M06 field; audit prior-time tally; extra.json. Verdict standard unchanged. |
| 4 | accepted | Sec. 6 restricts the fair comparison to work without transfer learning. | Verdict sentence 3 now credits the restriction and states that Sec. 7 drops it. |
| 5 | accepted | Sec. 2.4 "first four layers", Sec. 4.1.3 "initial three layers". | Verdict wording "early layers"; new bullet in claims-outrun section. |
| 6 | accepted | Van Dyck and Van Hulle Table 2 is pairwise balanced accuracy. | Removed from the standing sentence; M12 state-of-the-art line labels it a different, two-class measure. |
| 7 | accepted | "with source text" describes the collection. | M12 usual approach and slots M12 field reworded ("whose test protocol is reported in detail"). |
| 8 | accepted | Alzahrani lists Biswas and Sinha 2018 at 33.63%, six words, subject-dependent. | Verdict sentence 1 and claims-outrun bullet. |

Accepted 8, in part 0, rejected 0. Standing unchanged: below the best at publication (29.21% vs 45.00%).
