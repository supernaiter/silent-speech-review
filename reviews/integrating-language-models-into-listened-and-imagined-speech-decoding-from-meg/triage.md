# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | arXiv:2605.08075 Appendix Table 3 reports listened R@1 0.091, R@5 0.351 (BERT + Wav2Vec2, 76 words, 1-s windows, Sec. 2.4), so the target's 1.44% is the target's rerun. `at_publication` stays "no shared measure" because no earlier work decodes words on the set; the prose now matches it. | Verdict sentences 1-2; standing (prior_best, today, basis without "like-for-like"); M06 cell set to "–" with both figures in the note; M02 State of the art; first "claims outrun" bullet |
| 2 | accept | The paper's LLM-only beam search runs GPT-2 alone over the full vocabulary (Sec. 2.4), and listened MEG stays above it at every α (Sec. 3). Teacher forcing does not separate recall from ordinary prediction. | Inference markers removed; poem point now worded as an open question about the size of the gain; LLM-only result credited in M07; `short` reworded; verification_status open item rephrased |
| 3 | accept | Moses et al. 2021 (target ref. 1) uses "a natural-language model and a Viterbi decoder" with a closed-vocabulary word classifier. | M07 Usual approach and Verdict cite it; it is stated that precedents count across signals and that weighted fusion is rare among non-invasive studies; added to References and the M07 audit read list |
| 4 | accept in part | MAD (arXiv:2406.01512) aligns "MEG signals with both low-level acoustic and high-level" features. The "[concurrent]" label in the published table belongs to another review's window (target Dec 2024), where it is correct, so that published key is left unchanged. | Verdict and M02 Usual approach; MAD added as a prior reference and to this review's M02 read list |
| 5 | accept | Reliability weighting predicts the direction with any informative prior. | Third "claims outrun" bullet now says "the size of the gain and whether it transfers to unseen text" |
| 6 | accept | arXiv:2512.03458: "We introduce a new MEG dataset containing both imagined" (Sec. I); participants practised reciting the poem excerpts (Sec. II). | Verdict sentence 1, M07 evidence, Appendix standing line; reference added |
| 7 | accept | Sec. 2.3: "we independently z-score each set of scores across the vocabulary at every word position". | M07 Usual approach |
| 8 | accept | Lévy et al. Methods: "a language model weight of 5 found using a grid search". | M07 Usual approach |
| 9 | accept | Participants are stated (13, LOSO; Sec. 2.1, Sec. 4). | Figure-label item dropped; GPT-2 item rephrased as a gap in the paper; en fields (task, vocabulary, speaker, mode, key_result, limitations) filled |
| 10 | accept | As for findings 1 and 2. | linkedin.txt rewritten |
| 11 | accept | arXiv v1 title differs from the journal title. | d'Ascoli reference note |
| 12 | accept | Double space removed; body 6,916 characters. | M07 section |
