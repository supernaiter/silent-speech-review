# Evaluation: direct-speech-reconstruction-from-sensorimotor-brain-activity-with-optimized-deep-learning

Evaluator: a language model separate from the writer

Date: 2026-12-01. Sources checked: publisher PDF (scratchpad pdf/f.pdf, sha256 de35281d…4798, matches extra.json), released code at commit eee03d7 (scratchpad code/word_decoding_HD_ECoG, `git log` confirms eee03d7fa266…, 2023-05-31), wiki texts of [2]–[6], [10], the sibling review synthesizing-speech-from-intracranial-depth-electrodes-using-an-encoder-decoder-framework, Crossref for all 21 DOIs. Gate re-run (read-only): check_review.py 0 FAIL, 1 WARN (read budget, reused tables), body 6,999 chars.

## Summary

The central code finding is true and survives; it can be stated more strongly than it is, but the cited call site is not the one that feeds Fig. 5. The test-leakage verdict is correct. M06 `standard` and M12 `standard` follow the rules and match the sibling review's setting boundary. One quote is not exact ("optimization is key"), one author concession is reported incompletely (Fig. S1), one "inconsistency" may be mean against median, and the Appendix carries a process note. Net character effect of the proposed fixes is about −60, so the body stays under 7,000.

## Findings

### 1. must-fix: the quote "optimization is key" is not in the paper
- Location: Verdict, sentence 3 ("…but "optimization is key" rests on one random draw…"); the same text in verdict.json `position` and row.json `expert_take_long`.
- Evidence: Abstract (PDF p. 1): "dedicated machine learning optimization of reconstruction models is key for achieving the best reconstruction performance". The string "optimization is key" does not occur (grep of the PDF text). The claim table row 3 quotes the full sentence, so the body quote does not match its own source.
- Fix: write `…but the claim that optimization "is key for achieving the best reconstruction performance" (Abstract) rests on…`, or drop the quotation marks and paraphrase. (+~45 chars; see the cuts in 5 and 6.)

### 2. should-fix: the word-classifier finding cites a call site that does not feed Fig. 5. The real chain is in the release, so the bound can be tighter
- Location: M12 section ("called at optuna_evaluate_per_fold.py:184"); Questions for the authors (first bullet); extra.json `verification_status.open_items` ("the paper does not say which code produced the figures"); verdict.json `short` / row `expert_take_short` ("scores target audio").
- Evidence (verified in the code):
  - `eval_word_classification.py:44`, `input_type == 'default'` branch: `pred_val = x_val.reshape(pred_val.shape[0], -1)`. The reconstruction is overwritten by the target features, so `acc_predictions` equals `acc_targets`, and with `return_proba=True`, `predict_proba(pred_val)` returns the target-feature probabilities (the median confidence of 1).
  - None of the callers passes `input_type` for the reconstruction path. These are optuna_evaluate_per_fold.py:184, eval_alt_word_classification.py:114, eval_noise_study_word_classification.py:117 and stats/eval_word_classification_perm.py:87.
  - optuna_evaluate_per_fold.py:184 writes `eval_classify_<clf>.csv` per fold, and no Fig. 5 script reads that file. The figure scripts read other files. figure5a.py:47 reads `eval_n_folds12_classify_<clf>.csv`, which eval_alt_word_classification.py:147 writes. figure5b.py:42 reads `…_classify_<clf>_prob.csv`, which eval_alt_word_classification.py:156 writes. figure5c.py:38 reads `…_noise<σ>.csv`, which eval_noise_study_word_classification.py:151 writes. Both writers call classify_words on the default path.
  - The speaker classifier is a separate function (eval_speaker_classification.py:84) that keeps `pred_val` (line 109), which fits its lower 73% (Sec. 2.3.1). The review's contrast holds.
- What the bound should be: the release's own Fig. 5a–c scripts trace to the swapped path. The only open point is whether the published figures were produced from this commit, which the paper does not state. "The paper does not say which code produced Fig. 5a–c" understates the evidence. "The 92–100% word ID scores target audio" (short summary) overstates it, and the object is the target spectrogram, not audio.
- Fix: in M12, replace "called at optuna_evaluate_per_fold.py:184" with "the released Fig. 5a–c scripts read its outputs (figure5a.py:47 ← eval_alt_word_classification.py:114)" (about +25 chars). Change the short summary to "…but in the released code the 92–100% word ID scores target spectrograms". Change the open_items text to "The release's Fig. 5a–c scripts trace to the default path; the paper does not state that the published figures came from commit eee03d7." Keep the question for the authors.

### 3. should-fix: the authors' concession is reported only in part
- Location: Verdict ("rests on one random draw as baseline, as the authors concede (Sec. 3.6)"); M06 paragraph 4 ("The baseline is the first random draw (Fig. 3 caption)…").
- Evidence: Sec. 3.6 continues: "To compensate for that, for one subject, we performed a more thorough comparison using several random parametrizations that overall confirmed previously obtained results (figure S1)." The review omits this, so the authors' own mitigation goes uncredited (rules: credit caveats the authors make themselves).
- Fix: Verdict: "…rests on a random-configuration baseline: one draw, several for one subject (Sec. 3.6, Fig. S1)". The M06 point ("shows only that tuned beats random, not a published configuration") still stands unchanged. (+~35 chars.)

### 4. should-fix: "A new state of the art in the field" is a fragment of a conditional sentence
- Location: "Where the claims outrun the evidence", bullet 3.
- Evidence: Sec. 3.3: "Highly accurate (>90% accuracy) and reliable discrete decoding of several classes of words (compared to the state-of-the-art binary decoding [31]) will help BCI devices offer more degrees of freedom to their users and thereby provide a new state of the art in the field." The authors frame it as what such decoding "will" provide, set against binary decoding [31], not as a claim to have set it. The rule is to quote claims in full.
- Fix: "Sec. 3.3 says >90% 12-word decoding will 'provide a new state of the art in the field', beside 47.1% for 50 words and 54.2% for 26 words from brain signals, yet that accuracy comes from an audio-trained classifier; the authors grant the comparison 'is not trivial'." Roughly the same length.

### 5. should-fix: the "58%–66%" inconsistency may be mean against median
- Location: "Where the claims outrun the evidence", bullet 4; extra.json open_items ("Listener medians for S2S are 67% and 66% in two places").
- Evidence: Sec. 2.3.2 first gives "median accuracy values reached 58%, 58%, 67%". The later sentence says "provided an average accuracy of 58%–66% (chance level 50%)". The second figure is labelled "average", so the two need not conflict. This is insufficient evidence for an internal inconsistency.
- Fix: delete bullet 4 (−98 chars) and the matching open_items clause.

### 6. should-fix: process note in the Appendix
- Location: Appendix, M06 bullet: "Later (first public after 2023-02): 165 candidate folders, not screened."
- Evidence: this is the "later work unscreened" process note that an earlier evaluation flagged. It tells the reader what was not done and supports no claim (the SOTA lines name their papers). The sibling review's Appendix has no such sentence. The other JSON fields are clean: open_items holds content items, matched_tier values are tier labels, the slot notes are content, and `triage: "not yet evaluated"` is a workflow field. extra.json `later_candidate_folders_not_screened` is internal metadata and can stay, or be renamed `later_candidate_folders`.
- Fix: delete the sentence (−73 chars).

### 7. minor: the noise-study point should credit the paper's own Methods
- Location: M12 section ("…no loss with added noise (Sec. 2.3.1), which the code adds to training targets only (eval_noise_study_word_classification.py:116)").
- Evidence: line 116 is correct (`train_targets = apply_noise(train_targets, noise_sigma)`). But Sec. 5.4.1 already says the noise was added "to the classifier input data during training", while Sec. 2.3.1 says "to the input training and test data". The paper is internally inconsistent, and the code agrees with its Methods. The finding that matters is that the test input is the clean target, so no noise effect can appear.
- Fix: "…which Sec. 5.4.1 and the code (…:116) add to training data only" (about +15 chars), or leave as is.

### 8. minor: the checkpoint locator is a docstring usage line
- Location: M06 paragraph 4 ("code checkpoint fixed, optuna_evaluate_per_fold.py:37").
- Evidence: line 37 is inside the module docstring (an example command). The argparse default at line 230 is `min_val_loss`, and in the evaluation folds the "validation" set is the held-out test trial (optuna_test_per_fold.py:45–47). The fixed checkpoint actually comes from run_eval.sh (`--checkpoint checkpoint_$checkpoint`, with example `-c 499` in run_eval_standalone.sh) and from the hard-coded `checkpoint_499.pth` in eval_alt_word_classification.py:98 and eval_noise_study_word_classification.py:103. The paper also states the 500th-epoch model (Sec. 5.2.6). The no-leakage conclusion stands.
- Fix: replace the locator with "eval_alt_word_classification.py:98" (same length).

### 9. minor: M12 SOTA line conditions
- Location: M12 "State of the art".
- Evidence: Wairagkar (wiki pmc-12369848) gives "median word error rate (WER) was 43.75%" for naive-listener open transcription, and "mean and median accuracies were 94.34% and 100%" for matching "each of the 956 evaluation sentences with the correct transcript (choosing from 6 possible sentences of the same length)". The text does not say that the same listeners did both tests, so "the same listeners" is unsupported. The chance level for the six-option test (17%) is not given, while the target's two-option tests are at 50% chance.
- Fix: "…beside 94.34% mean accuracy when listeners matched sentences among six (chance 17%)".

## Checked and correct (no change)

- **Central swap**: true as described (finding 2 covers only the locator and the bound). It also fits the paper's own observations: no difference between optimized and non-optimized models, architectures or subjects; median confidence of 1; brain-input confidence of .3 (Sec. 2.3.1). "92% is 11 of 12 (inference)" fits 12 LOO folds per subject (optuna_test_per_fold.py:45).
- **No hyperparameter-search leakage**: correct. In the search, `split_data` keeps the `test` subset out of training and the objective (optuna_decode_all_hfb_mel.py:60, 68; utils/datasets.py:52–56). Sec. 2.1.1 and 5.2.4 give one validation and one test repetition per word. Evaluation retrains per test trial with validation data added (Sec. 5.2.6). I found no leakage claim in the review to remove.
- **M06 `standard`**: follows the rules. The automated multi-parameter searches in Le Cornu & Milner 2017 (random search over layers, units, learning rate, dropout; verified in wiki text), Oneata 2021 ("chosen by a random search procedure on the validation split") and Livezey 2019 ("extensive hyperparameter search over model architectures") predate the target. The sibling review also counted cross-signal precedents (EEG [Krishna], lip video) to keep its attention encoder-decoder at `standard`, so the setting boundary is applied the same way. `ahead` would fail independently, because the gain is shown only against a random configuration. The target's extra search over preprocessing and target-audio type is partly anticipated by the group's own HFB tuning [7], which the review names. The Kohler learning-rate grid on P3 is verified (footnote 1).
- **M12 `standard`**: consistent with the sibling, which marks a no-null design `behind` and cites this paper's shift/permutation design as M12 state of the art; 8 of 13 here is 7 of 11 there plus Angrick EMBC 2021 (null) and Kohler (no null), and listener tests 3 of 13 = 2 of 11 plus Kohler. The unretrained non-speech shift null alone is lenient (speech against silence), but the 1,000 word-label permutations test word specificity, and Sec. 5.3 reports comparable p-values. Taken together, the design is not weaker than the retrained time-swap of [8], [9]. `standard`, not `behind` or `ahead`, is right.
- **Listener and STOI numbers**: medians 58/58/67% for MLP/DN/S2S, "except for some models of S3 and all models of S4"; optimized-S2S STOI p = .11; Experiment III medians .17/.25/.17 with weights of ±1; Z_S2S = 1.93, p = .03; Fig. 3 caption "first Optuna 'trial'"; "marginal" (Sec. 3.1); 47.1% / 54.2% and "not trivial" (Sec. 3.3); "open-vocabulary" (Sec. 1); "no comprehensive study … has been performed" (Sec. 1, exact across the line break); "high perceptual quality due to the model optimization procedure" (Sec. 1). All verified in the PDF.
- **Fig. 4b**: the optimized DN median is ≈0.63 on the rendered page, so "near 0.6" is fine.
- **Chen 2024**: mean PCC 0.806 (non-causal ResNet), LSTM 0.745, N = 48, "350 trials for training and 50 for testing", 50 words, per-participant. Verified; the conditions are stated and the comparison is marked as inference.
- **DOIs**: all 21 DOIs resolve on Crossref, and titles, venues, volumes and pages match the reference list. Chronology labels (prior < 2022-02, concurrent to 2023-02, later) are consistent with the bioRxiv date 2022-08-04.
- **No model names or disclaimers** in the body or JSON, apart from finding 6.

## Character budget

Cuts: finding 5 (−98) and finding 6 (−73, if the Appendix counts toward the body). Additions: findings 1 (+~45), 2 (+~25), 3 (+~35), 7 (+~15, optional), 9 (+~10). Net is about −40 to −60, so the body stays at or under 7,000.

## Scores

Procedure 8/10. Final text 7/10 before the fixes, about 8.5/10 after.
