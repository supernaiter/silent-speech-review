# Triage: MindSpeech review (evaluation of 2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | applied | The paper generates free-text continuations given the true context (Sec. 2.5.1), so "open-vocabulary" contradicted the review's own criticism. | Verdict sentence 1, short, standing task and basis, M08 note, linkedin.txt; the open-vocabulary criticism is kept. |
| 2 | applied | Table 2: with 0.05/2 over BLEU-1 and BERT P, participant 4 holds on BERT P (p = 0.01); the seven-metric family is the one the paper tests. | Verdict sentence 4 names the seven-metric family; M12 adds the two-metric result. |
| 3 | applied | BrainLLM arXiv v1 Table II: Huth 0.1899 vs 0.1668, Narratives 0.1375 vs 0.1269, Pereira 0.3333 vs 0.3249. | M06 now gives 0.008 to 0.023 (3% to 14%); standing basis; notes entry b6; linkedin.txt. |
| 4 | applied | The v1 title is "Language Generation from Human Brain Activities". | Reference note for BrainLLM (refs.json, .bib, .md). |
| 5 | applied | arXiv v1 of both papers was submitted 25 Jul 2024; published keys left untouched. | Slug-suffixed candidate_notes key in both audits (first_public 2024-07, design label for the target). |
| 6 | applied | The Fig. 3 caption and Sec. 2.5.2 say only "another sentence randomly chosen" from the participant. | M12: marker removed from the inference, wording "mostly pairs sentences from other topics"; marker added to the spread comparison. |
| 7 | applied | The abstract reads "for three out of four participants". | linkedin.txt quotes it exactly; finding-1 wording applied. |
| 8 | applied | The denominator was only in the field text. | slots.json M06 and M12: n = 9. |
