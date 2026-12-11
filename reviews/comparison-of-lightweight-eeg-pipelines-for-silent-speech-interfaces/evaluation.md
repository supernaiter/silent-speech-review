Evaluator: a language model separate from the writer

# Evaluation: comparison-of-lightweight-eeg-pipelines-for-silent-speech-interfaces

Target text checked: wiki papers/tugraz-093-9-064-eeg-ssi-pipelines/source/sc_text.txt (Graz BCI Conference 2026 proceedings, pp. 370-375; DOI resolves to the TU Graz repository record with the same abstract). Gates: check_review.py 0 FAIL, 0 WARN, body 6,845 characters. All quotes and page locations in the review check out against the paper (p. 370 "significantly outperform", p. 372 CSP definition, p. 373 "strictly unsupervised", 29.8% threshold, "replicate the standard ~30% baseline", p. 374 "impose severe burdens", Conclusion 44.5%). Table 1 numbers are correct. DOIs for refs 1-13 match their titles, venues and years (checked against the DOI registry; the target DOI resolves through doi.org).

## Findings

### 1. (major) The standing "level with the best" is wrong, and so is the claim that both anchors share the paper's protocol
Text at fault: verdict.json `standing.at_publication` "level with the best"; Verdict "was level with earlier per-participant results on the same words, 29.67% for EEGNet [3] and 36.12% for a BiLSTM under nested folds [4]"; M06 "The earlier figures that share the paper's per-participant random folds bracket its result, 29.67% [3] and 36.12% [4]"; `short` "Level with earlier results ... (32.41% vs 29.67-36.12%)".
Evidence:
- Even on the review's own terms the paper is below the best anchor: 32.41% against 36.12% is 3.71 points lower, and Gasparini et al.'s per-subject Table 2 runs from 31.67% to 40.17%, so the target's mean is lower than 9 of their 10 subjects. The target reports no spread, so there is no basis for "level".
- 36.12% is not on the same data. Gasparini et al. Sec. 4.1 give four-class folds of 118-142 test and 357-428 training trials per subject (475-570 in all). The target has about 224 inner-speech trials per participant (p. 371). The published Gasparini review on silent-speech-review main already concludes that "the four-class set pools conditions". The STCCA review says the same: Gasparini's fold sizes "fit only the pooled counts".
- The anchors do not "share the paper's per-participant random folds". Gasparini's networks use nested cross-validation (Sec. 4.2), which the Verdict itself says. The audit leaves van den Berg et al. 2021 "partition unclassified" because the collection has no record of it.
Fix: Rewrite the standing on a matched basis. Under per-participant folds on inner-speech trials only, the clean earlier figure is 29.67% (left-hemisphere EEGNet, protocol not stated). Every higher earlier figure either pools pronounced, inner and visualized trials (36.1%, 45.45%) or fits selection or templates on test-including data (59.55%, 81.13%), or does not state its split (99.24%, finding 4). Say "above the only comparable inner-speech figure by under 3 points, with no spread reported" or "not above the best comparable result", and drop "level with the best". Update `short`, `standing.prior_best` and `standing.basis` to match.

### 2. (major) STCCA is set aside for the wrong reason, and its same-protocol baselines go unused
Text at fault: M06 "Higher earlier figures do not share its measure: 45.45% pools all trials of a subject into five random folds [9]"; `standing.prior_best` "pool trials across folds".
Evidence: STCCA Sec. 3.2: "all EEG trials of a subject are pooled and then randomly divided into five folds ... StratifiedKFold is applied. Accuracy is used". This is the target's own protocol: per-participant stratified 5-fold over shuffled trials, scored by accuracy (p. 372-373), on the same 128-channel, 256 Hz preprocessed data. The real difference is the trial pool. STCCA Table 2 gives 400 training and 100 test trials per subject for Dataset I, and the published STCCA review shows that Dataset I pools all three conditions. The same objection applies to the 36.12% that the review keeps (finding 1), so the two papers are treated inconsistently. STCCA Table 3 also re-runs baselines on the same folds: EEGNet 30.26%, ShallowConvNet 32.69%, DeepConvNet 35.46%, Conformer 37.64% and EEG-Deformer 43.50%, each with per-subject SD. STCCA is prior: it was published 2025-10-23, before the 2026-03-14 window start.
Fix: State the trial-pool mismatch as the reason, and apply it to both STCCA and Gasparini. Use STCCA's EEGNet at 30.26% on identical folds as the anchor for "the paper's own EEGNet reproduces..." (30.48% vs 30.26%<!--calc-->) in place of van den Berg's left-hemisphere 29.67% (finding 9).

### 3. (major) The M06 usual approach names the minority design
Text at fault: table M06 "Usual approach (count)": "Hand-crafted features with a shallow classifier, of 13 prior on Thinking Out Loud (learned networks 8; Riemannian covariance features 0) (5)"; slots.json M06 `field` and `matched: 5`; extra.json `usual_n: 5`.
Evidence: The review's own design count is shallow 5 of 13 and learned network 8 of 13 (Appendix; audit `prior_time_tally_comparison-...`). The 8 are Gasparini, Sun, van den Berg, Tyrrell and Kapourchali, Ng and Guan 2023 and 2024, STCCA and BrainStack. The usual design at the target's time is therefore a learned network, not a shallow classifier.
Fix: Set the usual approach to "learned network, 8 of 13 prior decoders on these recordings (hand-crafted features with a shallow classifier 5; Riemannian covariance features 0)" and `matched: 8`. Alternatively, state explicitly that no single family dominates and justify the choice. The M06 prose needs no change beyond naming which family is usual.

### 4. (minor) The highest earlier per-participant figure is missing from the list of excluded figures
Text at fault: M06 "Higher earlier figures do not share its measure: 45.45% ..., 59.55% ..., and 81.13% ..."; `standing.prior_best`.
Evidence: Wei et al. 2022 [13], a prior decoder on Thinking Out Loud inner-speech trials, report "for each subject scheme ... accuracy: 99.24 %" (text.txt l. 47), and the audit says its partition is not stated. The review cites [13] in the Appendix only.
Fix: Add "99.24% with an unstated split [13]" to the excluded higher figures, with that reason.

### 5. (minor) The comparison with Van Dyck and Van Hulle is right in numbers and label but leaves out three points
Text at fault: Verdict "puts the same two families at 24.1% (Riemannian) and 24.4% (EEGNet) balanced accuracy against 25% chance [5] [concurrent]"; M06 "The paper's 32.41% lies about 8 points above the nested figure for its own best family".
Evidence: Table 4, Nieto 2022 row (nCV/O): xDAWN 25.0/25.1, FB-CSP 23.7/23.3, FgMDM 24.1/25.6, PSD-RF 23.0/22.0, EEGNet 24.4/28.1, FBCNet 23.5/26.9, CTNet 25.2/29.2. The row has no asterisks, so no decoder is significantly above chance. The concurrent label is correct (posted 2026-05-21, 3.8 months before 2026-09-14), and 24.1, 24.4, 23.0-25.2 and 8.31 points<!--calc--> all check. Three things are missing:
- (a) The target's Scenario 7 is Xdawn covariances in tangent space. Its nearest counterpart in the benchmark is the xDAWN pipeline, which Van Dyck and Van Hulle say "ranks highest" on Nieto 2022 and which sits exactly at chance (25.0%). FgMDM is not the only Riemannian counterpart.
- (b) The benchmark reports balanced accuracy and the target reports accuracy. With stratified folds the two are nearly equal, but the text should say so rather than compare them silently.
- (c) Even with oracle (test-informed) hyperparameter selection, the benchmark's EEGNet reaches only 28.1% and FgMDM 25.6%. Both are below the target's 30.48% and 32.41%, so nested selection alone does not explain the gap. Unstated label-driven fitting (finding 7), or other differences in windows and trials, remain candidate explanations.
Fix: Add xDAWN at 25.0%, note the metric, and add one clause on the oracle figures.

### 6. (minor) The range "4 to 8 points" is wrong
Text at fault: Verdict "rests on means 4 to 8 points apart".
Evidence: Table 1. EEGNet minus the best Euclidean pipeline is 30.48 − 26.2 = 4.28. Riemannian minus the worst Euclidean pipeline (Scenario 2) is 32.41 − 23.3 = 9.11.
Fix: Write "4 to 9 points".

### 7. (minor) The review says fold placement is not stated where the paper states it, and puts the threshold critique the wrong way round
Text at fault: "Spatial filtering is called 'strictly unsupervised' and fitted within each fold (p. 373), but ... where each is fitted relative to the folds is not stated"; M12 cell "fitting of label-driven steps relative to folds not stated"; "The 29.8% threshold ... is read against means over ten participants, where EEGNet's 30.48% clears it by under a point".
Evidence: The paper states that spatial filtering (CSP, Xdawn) is fitted "within each fold" (p. 373). It does not say this for PCA, the mutual-information selectors (Scenarios 3 and 5) or hyperparameter and band choices, so the real problem is that the filters are labelled "unsupervised" although they use labels. On the threshold: a per-participant bound applied to a mean over 2,236 trials is conservative. The one-sided 5% binomial bound for 2,236 trials at p = 0.25 is about 26.5%<!--calc-->. What is missing is how many participants clear 29.8%.
Fix: Say that CSP and Xdawn are fitted per fold but are label-driven despite being called "strictly unsupervised", and that per-fold placement is unstated only for PCA, MI selection and tuning. Rephrase the threshold point as "no per-participant accuracies, so it is unknown how many of the ten clear 29.8%".

### 8. (minor) The M12 "standard" verdict is defensible but needs a count, and the reporting gap may justify "behind"
Text at fault: table M12 "Per-participant random folds over trials | ... | standard", with `matched: null`.
Evidence: Shuffled per-participant trial folds were usual at the target's time. The audit's partition labels show this for Tasin (10-fold), Lopez-Bernal (5-fold per session), STCCA (stratified 5-fold) and Gasparini (4-fold, nested for networks). So "standard" for the split holds, and per rule 10 the review rightly puts the significance issue under "claims outrun" rather than in an M12 section. Reporting is weaker than in the priors, though. STCCA gives per-subject means with SD and a Wilcoxon test between methods (Table 3, Sec. 4). Gasparini gives a per-subject table (Table 2). The target gives only a grand mean and the best participant.
Fix: Add a design count with its denominator from the audit's partition labels (random trial folds, n of 13). Then either state in one clause why the missing per-participant results and test do not make M12 behind, or check a third prior for per-subject reporting and grade M12 behind on reporting.

### 9. (minor) "Reproduces the 2021 figure" compares different channel sets
Text at fault: "The paper's own EEGNet, at 30.48%, reproduces the 2021 figure within a point".
Evidence: van den Berg et al. used left-hemisphere channels (Gasparini Table 3: "EEGNet Raw Data (channels left hemisphere) 29.67%"). The target uses all channels at 1-40 Hz (p. 372).
Fix: Anchor the reproduction claim on STCCA's EEGNet re-run under the same folds and channels (30.26%), and note that the trial pool differs (finding 2).

### 10. (minor) The absence claim rests partly on secondary descriptions
Text at fault: Verdict "none of the 13 earlier decoders on these recordings used Riemannian covariance features".
Evidence: Five of the 13 (van den Berg, Merola, Tyrrell and Kapourchali, Ng and Guan twice) have no record and are labelled from later papers' comparison tables (Appendix). A full-collection search of Thinking Out Loud papers for "riemann" or "tangent space" turned up no earlier decoder on these recordings that uses such features. The only hits are reference-list citations of Nguyen et al., reviews, and the concurrent Van Dyck and Van Hulle FgMDM.
Fix: Write "none of the 8 decoders checked study by study, and none of the 5 described in later comparisons", or keep the sentence and leave the bound to the Appendix as now. This is low impact because M06 is standard either way.

10 findings: 3 major, 7 minor.
