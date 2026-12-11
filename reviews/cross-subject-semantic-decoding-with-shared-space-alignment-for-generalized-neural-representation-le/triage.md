# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Bhattacharjee et al., Results: "Both SRM and encoding models were estimated and evaluated separately at each lag relative to word onset"; Methods: 200-ms windows at 161 lags. The same-data SRM prior already fits one SRM per 200-ms window. | Verdict sentence 4; M06 Usual approach and evidence; new bullet in Where the claims outrun the evidence; slots M06 field and note; linkedin.txt |
| 2 | accept | Goldstein et al., Methods: "We plotted the weighted ROC-AUC according to the word's frequency in the test set"; target §II-C.4 averages one-versus-rest AUC over classes. | Verdict sentence 1; M03 State of the art; verdict.json standing.basis |
| 3 | accept | The former line named a component, not a result. | M06 State of the art |
| 4 | accept | "studies read" described the review process. | M06 Usual approach rewritten |
| 5 | accept | Exact two-sided signed-rank p-values for n = 9 do not include 0.54688 or 0.84375; Goldstein et al., Methods: one of nine participants removed. | Where the claims outrun the evidence, first bullet |
| 6 | accept | The seeds pmc-8904253-humanlm and arxiv-2208.12266-natmi test no held-out participant and fall outside the population; the other three seeds are found. | Appendix; audit known_item_recall_population (3 of 3) |
| 7 | accept | doi-10.1038-s41467-026-75455-1 and five pmc-13490415 records are versions of the 2025-08 bioRxiv study. | Audit relabelled merged; Appendix counts 32 merged, 153 concurrent or later |
| 8 | accept | Bhattacharjee et al. is an encoding study included for its time-segment identification in a left-out participant. | Verdict sentences 1 and 3; M03 Usual approach; linkedin.txt |
| 9 | accept | Target §II-A, §II-C, Tables I-II give participants, single listening session, perceived speech, offline evaluation and the headline values. | Row en fields (task, vocabulary, speaker, session, mode, key_result, limitations) |

Counts: 9 accepted, 0 accepted in part, 0 rejected.
