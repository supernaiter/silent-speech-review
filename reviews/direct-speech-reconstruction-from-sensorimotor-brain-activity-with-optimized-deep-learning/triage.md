# Triage

| # | applied/rejected/unverified | Evidence | Where applied |
|---|---|---|---|
| 1 (must) | applied | Abstract reads "dedicated machine learning optimization of reconstruction models is key for achieving the best reconstruction performance"; the string "optimization is key" is absent (notes t12). | Verdict sentence 3 now quotes "is key for achieving the best reconstruction performance" (Abstract); verdict.json position and row expert_take_long synced. |
| 2 | applied | figure5a.py:47 reads eval_n_folds12_classify_<clf>.csv (metric default "classify"), written at eval_alt_word_classification.py:147; figure5b.py:42 reads the _prob.csv written at :156; figure5c.py:38 reads the _noise<σ>.csv written at eval_noise_study_word_classification.py:151. Both writers call classify_words without input_type (:114, :117). Notes k10–k15. | M12 paragraph (chain locator replaces optuna_evaluate_per_fold.py:184); verdict.json short; extra.json open_items; notes question 2. |
| 3 | applied | eval_alt_word_classification.py:98 loads checkpoint_499.pth (notes k9); Sec. 5.2.6 states the 500th-epoch model is used (t8). | M06 paragraph 4 locator. |
| 4 | applied | Sec. 3.6: "To compensate for that, for one subject, we performed a more thorough comparison using several random parametrizations that overall confirmed previously obtained results (figure S1)." Sec. 3.3: "...will help BCI devices offer more degrees of freedom to their users and thereby provide a new state of the art in the field." Notes t61, t49 (quote widened). | Verdict sentence 3 ("several for one subject (Sec. 3.6; figure S1)"); claims bullet 3 rewritten with the full prospective sentence. |
| 5 | applied | Sec. 2.3.2 gives medians 58/58/67% and later "an average accuracy of 58%–66%"; average and median differ, so this is not an inconsistency. | Claims bullet 4 deleted; open_items clause on 67%/66% removed. |
| 6 | applied | The sentence supports no claim in the body. | Appendix M06 bullet sentence removed; extra.json key renamed later_candidate_folders. |
| 7 (minor) | applied | Sec. 5.4.1: "We iteratively added incremental amounts of white noise to the classifier input data during training and recomputed their performance on test data." (notes t62), while Sec. 2.3.1 says training and test. | M12 paragraph: "which Sec. 5.4.1 and the code (...:116) add in training only". |
| 8 (minor) | applied | Same evidence as finding 3. | Covered by finding 3. |
| 9 (minor) | applied | Wairagkar et al. do not say the transcript-matching listeners were the same people as the open-transcription listeners; matching chose "from 6 possible sentences of the same length" (notes c22). | M12 state-of-the-art line: "when listeners matched sentences among six (chance 1 in 6)". |

Verdicts unchanged: M06 standard, M12 standard.
