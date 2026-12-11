Evaluator: a language model separate from the writer

# Evaluation: generalizable-real-time-neural-decoding-with-hybrid-state-space-models (arxiv-2506.05320)

Sources checked: wiki `papers/arxiv-2506.05320/source/sc_text.txt` (arXiv v2, 7 Nov 2025); arXiv v1 PDF (2506.05320v1, 5 Jun 2025, fetched from arxiv.org, sha256 eaa9967bfff690c5ab20feabad242b844ff5b5965789194c5862520d5e5fb3b2), Table 3, Table 7 and Sec. 3.3; wiki text of Willett 2023 (Table 1, ED Fig. 5 legend) and the ED Fig. 5 image from nature.com; Li et al. 2411.10657 (Table 1, Table 6, App. A.6); BIT 2511.21740 (Tables 3, 4, Sec. on limitations); Brain-to-Text '24 lessons 2412.17227 (Sec. 2); Feghhi 2507.02800 (Tables 1, 2, 4); Willett 2021 handwriting (wiki doi-10.1038-s41586-021-03506-2); Boccato et al. 2026 (J. Neural Eng., later) for "today"; Crossref for DOIs.

What holds: every number in the body matches the paper and the comparators (27.32, 30.06, 39.16, 29.70, 32.19, 35.99, 21.74, 19.80, 25.80, 27.86, 55M/32M, 2.44/5.65 ms CPU, 97.37/95.82/3.41; BIT 14.39/15.95/18.67/21.35; DCoND 15.34; Transformer 39.58 vs GRU 16.63; Feghhi 9.4M). All `<!--calc-->` arithmetic is right (2.74, 2.06, 1.94, 2.04, 4.45, 1.55, 1.56). v1 confirmed: Table 3 had 27.32% and no two-feature rows; the "preliminary" two-feature rows are v2 only. Labels are right: DCoND (2024-11) prior; lessons (2024-12-23), Feghhi (2025-07), BIT (2025-11) concurrent within the window ending 2025-12-05. No later T12 result below BIT's 14.39% was found (Boccato et al. 2026 report 16.1%). Body is about 6,800 plain characters; no banned or pipeline words before the Appendix; `short` has no slot codes; state-of-the-art cells only on M03/M06.

## Findings

1. **major — standing misses a stronger prior causal figure from the paper it cites.**
   Text at fault (Verdict, verdict.json `prior_best`/`basis`, `short`, Question 2): "the nearest prior causal figure is the original GRU's 19.7% online with both feature types ... with both feature types (added in v2) POSSM gives 19.80%, level with the 2023 figure"; "Why does the retrained GRU with both feature types score 21.74% when the same architecture reported 19.7% online?"
   Evidence: Willett et al. 2023 Table 1 also reports, offline with the same causal RNN and both feature types, 17.0% PER (95% CI 15.7–18.3) on the "proximal test set", where "training sentences occur much closer in time to testing sentences". A held-out partition drawn from the training sessions, as in the public benchmark data POSSM uses, is closer to this condition than to the online one (test on new blocks after daily retraining). The prior DCoND paper [3] Table 1 also gives the benchmark's own NPTL baseline at 16.62% PER (Table 6: GRU 16.63 ± 0.19), though its App. A.6 describes a bidirectional RNN, so that figure is not causal. Against 17.0%, POSSM's 19.80% is 2.8 points behind<!--calc-->, not level, and the in-house GRU's 21.74% is 4.74 points worse than the published figure<!--calc-->, which makes the review's own "weak retrain" point stronger.
   Fix: Verdict sentence 1: "...the best prior causal figures are 19.7% online and 17.0% offline with test sentences near the training data, both with both feature types [2]; with both feature types (v2) POSSM gives 19.80%, 2.8 points behind the offline causal figure<!--calc-->...". Update verdict.json `prior_best` (add 17.0%, proximal test set) and `basis`. `short`: "...19.8% with both feature types, behind the 17.0% the 2023 causal recurrent decoder reached offline...". Question 2: cite 17.0% (proximal) beside 19.7% (online). Replace "2.04 points above the 19.7%" with the gap to both figures.

2. **major — the "strongest overreach" attacks the title rather than a claim the paper makes for speech; the review's speech-only scope is never stated.**
   Text at fault (Verdict last sentence; LinkedIn "Caveat"): "The strongest overreach is the 'generalizable, real-time' framing for speech: that decoder is trained from scratch on one participant, scored on an unstated split, and given no latency figure".
   Evidence: the paper's main claims are motor-decoding claims tested outside speech: cross-session/subject/task generalization through multi-dataset pretraining on monkey reaching (Sec. 2.3, 3.1), CPU latency of 2.44/5.65 ms per chunk (Sec. 3.1), and cross-species transfer to human handwriting, called "a key contribution" (Sec. 5). For speech, Sec. 3.3 claims only "robustness of the POSSM architecture to variability in data preprocessing and its flexibility with respect to input modalities, further strengthening its case as a feasible real-world decoder", and states it "focused primarily on the causal, uni-directional case, as it is more relevant for real-time decoding". Limiting the component analysis to the speech decoder is fair for this collection, but criticizing the speech experiment for not testing generalization it never claimed there misstates the paper. The claim that the speech data really do overreach is in the abstract: "In all of these tasks, we find that POSSM achieves decoding accuracy comparable to state-of-the-art Transformers, at a fraction of the inference cost (up to 9× faster on GPU)". For speech, no Transformer is run (POYO is ruled out, Sec. 3.3), no inference time is measured, and the best field result (BIT, a Transformer, 14.39%) is far ahead.
   Fix: add one sentence early in the Verdict saying the review judges the speech decoder, and that the generalization and latency claims are tested on monkey reaching and human handwriting. Re-anchor the overreach on the abstract sentence quoted above: "The abstract's 'In all of these tasks ... comparable to state-of-the-art Transformers, at a fraction of the inference cost' does not hold for speech: no Transformer is run, no inference time is measured (Sec. 3.3, App. B.5), and the best Transformer encoder on these recordings is 5.4 points lower<!--calc-->." Keep "trained from scratch, unstated split" as supporting facts. Mirror this in linkedin.txt.

3. **minor — the handwriting baseline repeats the weak-baseline pattern, and the review does not say so.**
   Text at fault ("Where the claims outrun the evidence", third bullet): it discusses only the 1.55-point pretraining gain.
   Evidence: the paper says "All of the POSSM models achieve state-of-the-art performance on this task, with the finetuned o-POSSM variants considerably outperforming the baseline PCA-KNN" (Sec. 3.2), with its PCA-KNN reimplementation at 81.36 ± 7.53% (Table 2). Willett et al. 2021 report that "a k-nearest neighbor classifier applied offline to the neural activity" classified the characters "with 94.1% accuracy (95% CI = [92.6, 95.8])". Class set and windowing differ (POSSM uses 1.6 s windows over 9 sessions and includes straight lines), so this is not like-for-like, but a 12.7-point drop<!--calc--> for the method's own reimplementation undercuts the "state-of-the-art" wording. Handwriting-to-characters is a brain-to-text task, so it is within scope where it carries the cross-species claim.
   Fix: add to the bullet: "The 'state-of-the-art' claim for handwriting is measured against a PCA-KNN reimplementation at 81.36% (Table 2), where the source study reported 94.1% offline k-nearest-neighbour accuracy [Willett 2021] under a different window and class set." Add the reference.

4. **minor — unequal tuning of the speech baselines is not named.**
   Evidence: App. C.3: baselines used "a batch size of 64 and a base learning rate of 0.02" with fixed schedules; POSSM got "a hyperparameter sweep on the learning rate schedule via cross-validation on the training split" (batch 16, lr 1e-4 cosine). This is a direct, paper-internal cause for the in-house GRU running below published figures (finding 1), and it covers the binned Mamba/S4D baselines too.
   Fix: add to the first "claims outrun" bullet: "only POSSM's learning-rate schedule was tuned (App. C.3); the baselines kept fixed settings".

5. **minor — the concurrent state-space result is described one-sidedly.**
   Text at fault (M06): "POSSM's Mamba and S4D baselines trail it (32.19%, 35.99%, Table 3), as a deep state-space model did on word error in the [concurrent] benchmark report [7]".
   Evidence: lessons Sec. 2: "The best performing deep SSM matched the CTC loss and phoneme error rate of the baseline GRU but it achieved a 11.05% word error rate". On PER, the metric used here, the tuned Mamba matched the GRU. POSSM's binned Mamba trailing its own GRU by 2.13 points<!--calc--> therefore looks like under-tuning, not a backbone property.
   Fix: "...trail it (32.19%, 35.99%, Table 3), whereas a tuned deep state-space model matched the GRU's phoneme error in the [concurrent] benchmark report and fell behind only on word error [7]."

6. **minor — BIT's 21.35% threshold-only figure needs its training condition.**
   Text at fault (M06): "With thresholded spikes alone BIT's bidirectional encoder reaches 21.35% [4]".
   Evidence: BIT Table 3 is a feature ablation (21.35 / 18.64 / 17.26%). Its both-feature value equals BIT-TFS in Table 4 (17.26%), which suggests the ablation is the T12-only variant without cross-species pretraining. That is an inference and should be worded as one.
   Fix: "...BIT's bidirectional encoder, in the feature ablation whose both-feature value (17.26%) matches its variant without pretraining, reaches 21.35%...".

7. **minor — Willett 2023 ED Fig. 5c could anchor the threshold-only condition.**
   Text at fault (Verdict): "a condition no earlier study reports".
   Evidence: the claim holds for PER. ED Fig. 5c (read in the Appendix) shows the same causal RNN with threshold crossings alone at about 30% word error against about 17% with spike band power added (values read off the plot). So the field already knew that the v1 input condition is much weaker.
   Fix: "...a condition for which no earlier study reports phoneme error; Willett et al. showed threshold crossings alone raise word error from about 17% to about 30% (ED Fig. 5c) [2]".

8. **minor — the target's proceedings DOI is missing.**
   Text at fault (ref 1 and .bib): "doi:10.48550/arXiv.2506.05320".
   Evidence: Crossref lists the NeurIPS 2025 version as 10.52202/085713-1725, *Advances in Neural Information Processing Systems 38*, pp. 57572–57599, with the same seven authors. The other DOIs check out (10.1038/s41586-023-06377-x; 10.21437/Interspeech.2024-382, pp. 1495–1499; 10.52202/085713-3112, pp. 103247–103272), as do all arXiv ids against their titles.
   Fix: give 10.52202/085713-1725 with volume 38 and pages; keep the arXiv id.

9. **minor — the M08 row is internally inconsistent.**
   Text at fault (table): "M08 Output | Phoneme sequence | Sentence text | – | standard".
   Evidence: the usual-approach cell says sentence text, yet the paper outputs phonemes only and the verdict is "standard". The benchmark encoder papers [3], [4] report PER of the phoneme encoder before any LM, so phoneme output is standard for an encoder comparison.
   Fix: set the usual approach to "Phoneme sequence scored before the language model, then sentence text" or similar, or explain the difference in the row.

10. **minor — seeds and SD are v2 additions.**
    Text at fault (M06, M12 row): "means of 3 seeds with SDs below 0.1% (Tables 3, 7)".
    Evidence: the v1 Table 3/7 captions say only "We report the phoneme error rate"; "over 3 seeds. All SDs<0.1%" appears in v2. The standing at first public uses v1 numbers.
    Fix: "means of 3 seeds with SDs below 0.1% (v2, Tables 3, 7)".

11. **minor — linkedin.txt inherits findings 1 and 2 and overstates two points.**
    Text at fault: "level with the 19.7% the original 2023 recurrent decoder reached online"; "Caveat: for speech the 'generalizable, real-time' framing is untested"; "its 2-3 point lead" (the both-feature lead is 1.94); "Does a hybrid attention plus state-space decoder beat..." (the speech model's backbone is a GRU, as the review itself says).
    Fix: "19.80%, behind the 17.0% the 2023 causal decoder reached offline (19.7% online)"; re-anchor the caveat on the abstract's "comparable to state-of-the-art Transformers, at a fraction of the inference cost" claim; "a 2-point lead"; open with "Does adding a per-bin attention front end to a recurrent decoder beat...".

Count: 11 findings (2 major, 9 minor).
