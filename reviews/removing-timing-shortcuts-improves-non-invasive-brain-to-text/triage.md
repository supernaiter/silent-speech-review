# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Scoring each window alone is the usual design (23 of 41 after re-dating); the 77.3%/79.4% comparator is the authors' re-run on sentences that remove overlap by construction (Sec. 3.3), one participant, five seeds; the encoder also drops the transformer (Sec. 3.1). | M06 verdict standard in slots, Verdict and M06 section; M12 remains ahead. |
| 2 | accept | The benchmark is built in the paper (Sec. 3.3, Appendix B.1, D); no earlier or later published result. Isolated 9.5% vs joint 22.3% balanced top-1 (Fig. 1). | standing at_publication "first of its kind", prior_best null; first Verdict sentences; short; M06 State of the art line. |
| 3 | accept | Text generators read sentence-level sequences of non-overlapping inputs (Wang and Ji 2022, word-level EEG feature sequence). | M06 design redefined: overlapping fixed-length word-onset windows 3, sentence models over non-overlapping inputs 15, single window or trial 23 (of 41); audit and Appendix. |
| 4 | accept | Jo et al. trained and tested on noise (Results, Fig. 1); Jayalath et al. 2025a jitter test, 6.5% top-10 vs 4.0% chance (Fig. 5). Term search over the population (8 controls, adding Wang et al. 2026 noise input and a shuffled-correspondence model) and a whole-collection term search (29 entries, 26 studies, none overlap-keeping) recorded. | Verdict, M12 section, Appendix, M12 audit fulltext_search; notes p10-p13. |
| 5 | accept | Sec. 3.1: CNN kept, 16-layer transformer removed, about 200M vs 20M parameters. | M06 Usual approach. |
| 6 | accept | Controls run on LibriBrain100, Armeni and Le Petit Prince listening; the authors note no joint gain on the two fixed-timing reading datasets (Discussion). | M12 section; LinkedIn. |
| 7 | accept | Tang et al. 2023 (fMRI) used a language-model prior with beam search; cited by the target. | Claims bullet; reference added. |
| 8 | accept | MEG-XL is not the target; Defossez et al. are the d'Ascoli/King group; the target does not mention NeuGPT; Unlocking venue is the ICML 2025 GenBio workshop (target reference list). | refs.json notes and container. |
| 9 | accept | No result on the benchmark other than the paper's own. | M06 State of the art cell "–". |
| 10 | accept | arXiv: target v1 2026-09-30; arXiv:2603.03312 2026-02-09 and arXiv:2604.16370 2026-03-23, both before 2026-03-30. | Window to the day; population 41; counts updated in text, slots, audits. |
| 11 | accept in part | Position counts follow from Appendix D; the word-level chance with known length and the 92-word vocabulary is not given (no chance row in Tables 1-2). | Question replaced by the chance question. |
| 12 | accept | Same points as 2, 4 and 6. | linkedin.txt rewritten. |

Counts: 11 accepted, 1 accepted in part, 0 rejected.
