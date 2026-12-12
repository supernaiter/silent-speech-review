Evaluator: a language model separate from the writer

# Evaluation: Speech Imagery Classification using Length-Wise Training based on Deep Learning (arxiv-2012.03632)

Inputs checked: the review .md, verdict.json, slots.json, the review .json, both topic audits, claims.md and notes.json, against the target text and these sources: the competition report (pmc-9354666-bcicomp), Tates et al. (essex-43678-riemann), Saha et al. (arxiv-1904.05746), Nguyen et al. (doi-10.1088-1741-2552-aa8235), Alsaleh (oa-W2975100131), the population priors arxiv-1911.04255, arxiv-2003.09374 and arxiv-2003.10433, and the later Track 3 papers doi-10.1016-j.bspc.2026.109475, arxiv-2607.03844 and doi-10.1109-tnsre.2021.3096874. The DOIs and arXiv ids were checked against Crossref and arXiv. check_review.py gives 0 FAIL and 1 WARN (read budget), with 6,821 body characters.

Confirmed correct: 59.47 (6.86) and 58.27 (9.62) with equal medians of 62 (Table II); the 1.2-point gap and the 23.1-point gap; the 300/50 trial split, the 48/12 folds and the validation set used as test (§ III). The lead is under one trial per subject: every Table II value is even, which fits scoring on 50 trials. The 60% majority rate, the 0.60 thank you to help me confusion, and the "proved" (§ III) and "remarkable improvement" (§ I) quotes all check out. In Fig. 2, the diagonal means of 54.4 / 51.8 / 48.4 / 53.4 match the models as identified from the text (DeepConvNet hello→help me 0.33; ShallowConvNet best on hello/help me/stop), and the gaps of 4.3–5.1 points are right. 82.6% is the best Track 3 entry and 75.5% is second (report § 2.3.5); no later paper reports a higher score on the released test trials. Saha's 28.08 vs 53.36 on 11 tokens and six binary categories are correct, as are Nguyen's 95% on two words with the short-versus-long pair as the best-kappa condition and the "extra degree" quote. Alsaleh's 2.25–3.94% gain, not significant, is correct. The hyper-label quote and the syllable counts are right. All four DOIs and both arXiv ids resolve to the stated titles.

## Findings

1. **Major: the Verdict and `short` blame the Track 3 decoding on word length, but the study tested length only on other data.**
   Text at fault (Verdict, also verdict.json `position`): "a later analysis of these recordings decoded above chance after imagery had ended and traced short-versus-long decoding to duration-linked artifacts [5]". `short`: "length may be a timing artifact."
   Evidence: on the Track 3 recordings, Tates et al. used only 'hello' versus 'thank you' (§ II.A). Both are long words in the target's grouping. They put the post-imagery accuracy (median 0.71) down to trial-order leakage ("the classifier was exploiting temporal artifacts rather than SI intent", § IV; "published decoding results on the BCIComp dataset are likely driven by trial temporal leakage", § V). The duration-linked artifact argument ("contrast in word length", § IV) is made only for the Nguyen data ('in' vs 'cooperate'). The review's own bullet under "Where the claims outrun the evidence" keeps the two datasets apart. The Verdict merges them.
   Fix: "A later analysis found above-chance decoding on these recordings after imagery had ended, which it attributes to trial-order leakage, and on another dataset traced short-versus-long decoding to duration-linked artifacts [5]; neither supports reading the length contrast as imagery." In `short`, replace "length may be a timing artifact" with "decoding on these recordings may reflect leakage, and length contrasts elsewhere reflect timing artifacts".

2. **Major: a later result on the target's own scoring trials is missed, so "today the best is 82.6%" and "unchanged today" are wrong as written.**
   Text at fault: Verdict "today the best on the same five classes is 82.6%"; M12 "**State of the art:** 82.6% on the released test trials (2022 report) [2], unchanged today"; the M06 and M12 state-of-the-art cells; verdict.json `standing.today`.
   Evidence: the Track 3 topic audit already lists doi-10.1016-j.bspc.2026.109475: "Progressive transfer learning Unifies Multi-Corpus EEG for robust and scalable Imagined-Speech decoding", *Biomedical Signal Processing and Control* 116, 109475, 2026. It reports per-subject five-class accuracy on Track 3 of mean 91.37% (median 93.7%, range 76–95%), against 57.33% for its own subject-specific baseline. The scores come from "validation data prepared beforehand and kept unseen during training". These are the same 10-per-class validation trials the target used as its test set. Its conditions differ in two ways: the model is pretrained on ASU, Kara One and FEIS, and early stopping uses the subject's validation split, which is also the scored set. The second point is a confound the review should name. Other later Track 3 numbers sit below 82.6%: 80.13% for CNN-SNN (arXiv 2607.03844, pooled 85/15 split), 77.8% (PMC11595501), 64.05% (Zheng 2025, cited via a review), and 48.10% for Lee et al. 2021 (TNSRE, 5-fold).
   Fix: state both numbers with their conditions. For example: "today 82.6% is the best on the released test trials [2]; on the same validation trials the paper scored, a 2026 multi-corpus transfer model reports a mean of 91.37%, with extra pretraining corpora and early stopping on the scored trials [n] [later]." Add the reference and update `standing.today`, the M12 opening line and the state-of-the-art cells. If the writer keeps 82.6% as the like-for-like anchor, say why the 91.37% result does not count (extra data, selection on the scored trials).

3. **Minor: the word-length design count in the Appendix is too low.**
   Text at fault: "word length used as a cue 2 of 21 [4] [6]".
   Evidence: the audit's category is "word length used as a cue (task contrast or feature)", and Nguyen is counted for its short-versus-long task. By that rule, three studies already in the 21-study prior population also count, and the audit lists all three as single-stage. Singh & Gumaste 2019 (arXiv 1911.04255) reports "85% on classifying one long vs. short word". Panachakel et al. 2020 (arXiv 2003.09374) and Panachakel et al. 2020 (arXiv 2003.10433) both classify the "Short-Long words ('in' and 'cooperate')" pair. Both are March 2020, which is prior.
   Fix: "word length used as a cue 5 of 21". Name the three added studies in the audit. The M06 verdict does not change; the correction makes the "length as the cue is prior" point stronger.

4. **Minor: the ratio of the lead to the standard deviations is off.**
   Text at fault: "The lead is a fifth of either standard deviation".
   Evidence: 1.2/6.86 = 0.17 and 1.2/9.62 = 0.12, so the lead is about an eighth of EEGNet's SD.
   Fix: "The lead is under a fifth of either standard deviation<!--calc-->".

5. **Minor: the Fig. 2 inference is stated as fact.**
   Text at fault: "With balanced classes that average is accuracy, so the matrices come from another evaluation."
   Evidence: the paper does not say what Fig. 2 aggregates. The baseline matrices hold only multiples of about 1/12 (0.08, 0.17, 0.25, 0.33, 0.42, 0.58, 0.67, 0.75). That fits a 12-trials-per-class cross-validation fold, not the 10-per-class validation set. This supports the inference, but it is still an inference.
   Fix: "...so the matrices most likely come from another evaluation: the baseline entries are multiples of 1/12, as in a 12-trial cross-validation fold, not the 10-trial validation set."

6. **Minor: "per subject, 15 subjects" is attributed to the paper, which states neither.**
   Text at fault: Verdict "(per subject, 15 subjects, validation trials) [1]"; slots M03 note "15 subjects trained separately."
   Evidence: § III does not state the number of subjects or per-subject training. The 15 subjects come from the competition report [2]. Per-subject training is an inference from Table II's per-subject min–max.
   Fix: cite [2] for the 15 subjects. Change the slot note to "per-subject results (Table II min–max); training scope not stated".

7. **Minor: two details given for the competition entries are not in [2].**
   Text at fault: "the top competition entry (2022 report) with per-subject models on the released test trials [2]"; Appendix "(final round 2021-02, report 2022)"; verdict.json `standing.today` "per-subject models".
   Evidence: the report's Track 3 section gives the test release (10 trials per class), 82.6% and 75.5%. Its phrase "each participant's model" refers to competitors' models. It does not state per-subject training or a February 2021 final round.
   Fix: drop "per-subject models" and "final round 2021-02", or cite a source that states them.

8. **Minor: the timing label for [2] is inconsistent.**
   Text at fault: References "[later]" for [2]; Appendix "[concurrent]: the competition entries"; M12 audit `state_of_the_art.timing` "prior"; M06 audit `state_of_the_art.timing` "concurrent".
   Evidence: the report is from July 2022, which is later. The entries' results were not public before the target, so "prior" is wrong.
   Fix: use one scheme. Label the report [later] and the entries [concurrent], and set both audit timing fields to match.

9. **Minor: the rebuttal on ocular artifacts is too absolute.**
   Text at fault: "a kernel length removes no ocular activity, and the paper reports no artifact handling."
   Evidence: a 64-sample temporal kernel at 256 Hz (0.25 s) can learn to attenuate slow components. The real problem is that nothing makes it do so, and the paper never checks.
   Fix: "a learned 0.25 s kernel is not constrained to suppress ocular activity, and the paper reports no artifact handling or check."

10. **Minor: the strongest confound for M12 is left out.**
    Text at fault: M12 section (no mention); "What the field needs next" covers only the post-imagery window.
    Evidence: Tates et al. conclude that on these recordings, released in randomized trial order, within-session cross-validation cannot be grouped and results "are likely driven by trial temporal leakage" (§ V). This applies to the target's 5-fold scheme and its validation-as-test accuracies, and also to the 82.6% and 91.37% anchors. It does not undo the paired comparison with EEGNet, but it does undo the absolute accuracy as evidence of imagery decoding.
    Fix: add one sentence to M12 citing [5] § V, and add to the next-steps bullet "with session- or block-held-out splits".

11. **Minor: no same-group priors are named.**
    Text at fault: the Appendix M06 entry lists three cited works with no record in the collection, but no same-group search.
    Evidence: the competition report's Track 3 protocol "followed that of previous studies (Lee et al., 2019a, 2020a)". The first is Lee S.-H., Lee M., Jeong J.-H., Lee S.-W., "Towards an EEG-based intuitive BCI communication system using imagined speech and visual imagery", IEEE SMC 2019, 4409–4414, which shares an author with the target. The second is Lee S.-H., Lee M., Lee S.-W., "Neural decoding of imagined speech and visual imagery as intuitive paradigms for BCI communication", IEEE TNSRE 28, 2647–2659, doi:10.1109/TNSRE.2020.3040289; it appeared in November 2020, which is [concurrent]. Both are imagined-speech decoders from the same laboratory, and their 12-word sets include the five Track 3 items. Neither is in the collection, and the Appendix does not mention them.
    Fix: name them in the Appendix as same-group works absent from the collection and excluded from the count, as is done for the three cited works.

Count: 11 findings, 2 major, 9 minor.
