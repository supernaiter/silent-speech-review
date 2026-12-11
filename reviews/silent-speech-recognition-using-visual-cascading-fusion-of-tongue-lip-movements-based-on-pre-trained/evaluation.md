Evaluator: a language model separate from the writer

# Evaluation: silent-speech-recognition-using-visual-cascading-fusion-of-tongue-lip-movements-based-on-pre-trained

Target: Yu, Wang, Qian, EURASIP JASMP 2025:16, doi:10.1186/s13636-025-00403-8 (Crossref: online 2025-04-12). Wiki source text is the published article itself (header, pagination "Page n of 14", 2025:16). check_review.py, run by the evaluator, gives 0 FAIL, 0 WARN, body 6,740 characters, 22 references.

## What holds (checked against the sources)

- **Table 5 swap.** The TaL paper's Table 4 (arxiv-2011.09804 text, lines 315-324) gives speaker-dependent TaL1 Tongue 38.41%, Lips 51.57%, Tongue+Lips 25.09%. Table 5 of the target gives Lips 38.41 and Tongue 51.57. The corrected gains are 51.57-26.33 = 25.24 for lips and 38.41-30.93 = 7.48 for tongue. Both are right. The SSR7000 paper itself says ultrasound beat lips in TaL (doi-10.63317-2b659u3p6oeh, around line 538), which supports the swap.
- **"Decreases 5.67%".** No pair in Table 5 gives 5.67. The SSR7000 differences are 11.03 (lips), 28.04 (tongue) and 8.50 (fused). The finding is right.
- **Mandarin attribution.** Fused 50.23 against tongue 66.13 is 15.90, and against lips 54.22 it is 3.99. Sec. 3.2 says "decreases 3.99% and 15.9%, compared with that only using 'Tongue' and 'Lips', respectively", which is reversed. The finding is right.
- **Baseline identity.** Sec. 2.3.3 describes bottleneck features with LDA/MLLT/SAT-fMLLR and a TDNN. That is Ribeiro et al., Interspeech 2021 (the TaL paper used DCT features). Its TaL1 speaker-dependent modal fMLLR WER is 29.59 (arxiv-2103.00333 Table 1). Right.
- **Best earlier TaL1 result.** 25.09% (audible read speech, leave-one-session-out, errors pooled, bigram) is the lowest earlier speaker-dependent TaL1 audible WER in the wiki. Ribeiro 2021 Interspeech reports 29.59 modal, 38.42 silent and 25.07 whispered, each on a different 106-utterance test set and in a different speaking mode, so 25.09 is the right anchor for audible speech. A search over the wiki found no later TaL1 tongue-plus-lip WER.
- Table 3 (27.55 → 31.08 → 27.92 → 23.34, SD 10.13), Table 4 (75.01 → 50.23), Table 6 (56.76 / 81.26, p values) and Table 9 (47.04) match. The quotes "is not significant", "improved based on all modalities" and "no significant variation" are verbatim. The relative gains of 11.4% and 34.7% check out.
- **M06 population.** The 37 include rows merge to 19 studies, and the 17 / 1 / 1 split matches the audit. "The target cites 6 of the 19" is right (refs 27, 28, 30, 42, 43, 44).
- **Tatulli 2017.** This is the right earliest jointly trained tongue-plus-lip fusion network. Its fusion layer sits after the fully connected layers, and the authors say the gain over separate CNNs "lies within the confidence interval".
- **Xu 2024.** OJEMB 5:226-237 (Crossref), with ultrasound tongue-gesture classification as one of its two datasets. It is the earliest masked-modelling pre-training with fine-tuning on ultrasound tongue images that the wiki holds.
- **Hueber & Bailly 2016.** The replacement DOI 10.1016/j.csl.2015.03.005 resolves in Crossref to "Statistical conversion of silent articulation into audible speech using full-covariance HMM", Computer Speech & Language 36, 274-293, 2016. 10.1016/j.csl.2015.09.008 does not resolve. The citation is right.
- **Other DOIs.** Crossref confirms the titles and venues for all other DOIs: refs 1-3, 5-9, 12-18 and 20. arXiv confirms 2201.02184, 2011.09804, 2103.00333, 1709.06818 and 1903.00888.
- **Format.** No Japanese, no banned wording before the Appendix, and `short` has no slot codes.

## Findings

1. **Major. The Verdict and M06 give the wrong reason for `standard`.** Text: "Image-level fusion is standard: 17 of 19 earlier tongue-plus-lip recognizers combine per-stream features, and a jointly learned fusion layer over both image streams dates from 2017 [[3]]".
   - Evidence: the count shows the opposite of the claim. None of the 19 prior tongue-plus-lip recognizers fuses at image or early convolution level. Seventeen combine per-stream features. Tatulli's fusion layer combines the outputs of the fully connected layers (Tatulli sc_text lines 116-130: features taken "at the output of the fusion layer" or "before the fusion layer"), so it is mid-level fusion, not frame-level pixel fusion. The verdict can still be `standard`: a novel component shown without a control stays `standard`, there is no concatenation run under the same encoder, and the design is borrowed from IFCNN, a general image-fusion CNN the target cites as its inspiration (ref [48], Zhang et al. 2020, Sec. 2.1). The stated reason has to change, though.
   - Fix: "Image-level fusion departs from all 19 earlier tongue-plus-lip recognizers (17 combine per-stream features; the one jointly trained network [3] fuses after its fully connected layers) but is standard: the design is taken from general image fusion (the target's ref. 48), and no concatenation run under the same encoder shows it helps." Make the same change in the M06 section's verdict reason.

2. **Major. M06 says the multi-speaker TaL80 condition is "untested here", but the paper tests it.** Text: "the multi-speaker TaL80 condition, 47.15% silent WER in 2023 [[7]], is untested here."
   - Evidence: in the Table 6 Control Group, all TaL80 speakers are in training and test, with a fivefold utterance split, giving 56.76% WER. That is a multi-speaker condition. Earlier multi-speaker TaL80 results on audible speech are 39.34% (raw) and 39.79% (fMLLR) in Ribeiro et al. 2021 [12] (Table 1), and 26.87% voiced and 47.15% silent in Beeson & Richmond 2023 [7] (Table 2). The protocols differ, but on this second condition the paper is clearly worse than the earlier results, not untested. The review's standing leaves this out.
   - Fix: "on multi-speaker TaL80 the paper's 56.76% (Table 6, fivefold over utterances) is above 39.79% audible [12] and 26.87% voiced / 47.15% silent [7] on fixed test sets." Add a clause to `standing.basis`.

3. **Major. The M03 table cell and slots count are not a usual-approach design count.** Text: table cell "Masked image modelling on ultrasound (1)", and slots.json M03 `n: 1, matched: 1, matched_tier: confirmed`.
   - Evidence: the review's own text says "none of the 19 earlier recognizers pre-trains a deep encoder by masked prediction; 4 learn unlabelled image features with autoencoders". So the usual approach in the setting is no self-supervised pre-training. The "1" counts the self-supervised topic's whole population, 1 of 1, which is circular and has no denominator for the setting.
   - Fix: change the cell to "No self-supervised pre-training (19 of 19; autoencoder features 4)" and set n=19, matched=19 (or matched=null with no count). Change `field` in slots.json to match.

4. **Minor. The "level with the best" basis has a weak yardstick and leaves out two differences in conditions.** Text: "the 1.75-point gap is a sixth of one fold SD and crosses split, error pooling and language model".
   - Evidence: the label is defensible, and 25.09 is the right best earlier audible result (see above). However, one fold SD is not the uncertainty of a five-fold mean. The standard error is 10.13/√5 ≈ 4.5, and the gap is still well inside it. Two further mismatches are missing:
     - The TaL bigram was trained on all prompts, test prompts included (TaL Sec. 3.1: "trained on all prompts from the sources").
     - The target never says whether its 1018 utterances are audible. If they include silent prompts, the matched earlier result is 38.42 [12].
   - Fix: "inside the standard error of the five-fold mean (about 4.5 points)<!--calc-->". Add "speaking mode not stated" to the list of mismatches.

5. **Minor. The Verdict makes an unflagged comparison across protocols.** Text: "On held-out TaL80 speakers the system reaches 81.26% WER, against 59.20% for the corpus paper's recognizer [[2]]."
   - Evidence: 59.20 comes from training on TaL80 speakers 11-81 with TaL1-overlapping prompts removed, testing on speakers 1-10, and pooling errors (TaL Sec. 3.1). The 81.26 comes from 16 random held-out speakers over 5 repetitions. Elsewhere the review faults the paper for exactly this kind of comparison.
   - Fix: add "under a different speaker split and scoring".

6. **Minor. M03 states a leakage inference as a fact.** Text: "For Mandarin the pre-training pool is the whole corpus (Sec. 3.1), so test-fold inputs are seen before testing."
   - Evidence: Sec. 3.1 says only that the fine-tuned WER is 50.23% "when the pre-training model uses all self-made Chinese data corpus". Fold handling during pre-training is not described.
   - Fix: "…, which implies that test-fold inputs enter pre-training unlabelled".

7. **Minor. The M03 population misses an earlier unsupervised ultrasound-tongue study, and the inclusion rule's wording is inconsistent.**
   - Evidence: Wang, Roussel & Denby, "Representation Learning of Tongue Dynamics for a Silent Speech Interface", IEICE Trans. Inf. & Syst. E104-D(12), 2021 (wiki doi-10.1587-transinf.2021edp7090). It trains a 3D-CNN by future-frame prediction on unlabelled ultrasound tongue images from tongue-plus-lip SSI recordings. It is absent from both audits and from notes.json, because the topic pattern (self-supervis|masked|contrastive|HuBERT|pretext) does not match "representation learning" or "unsupervised". It has no fine-tuning stage, so it is an exclusion, but it predates Xu 2024 as self-supervised learning on unlabelled tongue images. Xu 2024 keeps priority for masked modelling followed by fine-tuning.
   - Evidence: the Appendix rule reads "masked prediction or reconstruction", while the audit rule reads "masked … reconstruction". Under the Appendix wording, Li 2019's denoising-autoencoder reconstruction would qualify, but it is excluded.
   - Fix: record Wang 2021 as an exclusion (no fine-tuning) in the M03 audit. Add "representation learning|unsupervised|autoencoder" to the topic pattern. Align the Appendix rule to "masked prediction or masked reconstruction".

8. **Minor. A same-group prior is not recorded.**
   - Evidence: Yu, Yu, Qian et al., "Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech", Sensors 23:2071, 2023 (wiki doi-10.3390-s23042071). It comes from the same BTBU group and fuses audio with lip encodings for low-resource ASR. It is outside the tongue-plus-lip population, but the rules require the authors' earlier designs to be checked and named.
   - Fix: name it in the Appendix as a same-group prior that is excluded from the M06 count (audio plus lips, no tongue).

9. **Minor. The `behind` for M12 does not state how the rule is met.** Text: "Verdict: behind, against the best comparable work [[7]]."
   - Evidence: the "Usual approach" line lists four earlier recognizers that score on a fixed test partition ([8], [10], [11], [7]). The verdict sentence does not say that these four meet the three-work minimum, or which one is best and why. [7] is a TaL80 multi-speaker system, not the paper's TaL1 or SSR7000 condition.
   - Fix: "Verdict: behind. Four earlier recognizers on these corpora ([8], [10], [11], [7]) report on a fixed test partition; the strongest, [11], is matched in data to the paper's SSR7000 rows."

10. **Minor. A conceded caveat is attached to the wrong comparison.** Text in M06: "…and the authors concede the fused advantage 'is not significant' (Sec. 3.2)."
    - Evidence: the authors' sentence concerns the fused system's advantage over the TaL baseline ("the advantage that our proposed method over the baseline method is not significant"). Placed after the fusion-over-lips gain, it reads as if it were about fusion against single streams.
    - Fix: "…concede that the fused system's advantage over the TaL baseline 'is not significant' (Sec. 3.2)."

Count: 10 findings (3 major, 7 minor).
