Evaluator: a language model separate from the writer

# Evaluation: arxiv-2306.10854 (Wilson et al. 2023, EEG-fMRI fusion for inner speech)

Sources checked: target text and Table 1 / Fig. 2 (wiki papers/arxiv-2306.10854/source/text.txt, arXiv v1 19 June 2023, only version per arXiv API); prior pilot bioRxiv v1 (papers/biorxiv-2022.05.24.492109, Abstract, Sec. 2-3, Tables A1-A2); Sci Data descriptor (PMC10264396, elocation 378, 13 June 2023, no decoder); Qin et al. 2024 (papers/applsci-14177720-crossperc, Tables 2, 3, 6); Cooney et al. TBME 2022 (papers/doi-10.1109-tbme.2021.3132861); M06 topic audit.

Points confirmed (no finding):
- Standing "below the best" is right and like-for-like enough: same four participants, same eight words, within-participant, chance 12.5%; 26.81% (Early f. aug, Table 1) against 30.29% (pilot Abstract; target Table 1 "Fusion b.line"). Fold difference (5-fold vs 4-fold) is disclosed in `basis`. No later eight-word fused result found among the included later candidates (Qin 2024 four words per category; the dual-branch and EEGNet papers are EEG-only; the 2026 thesis is pairwise). The pilot is correctly a separate, earlier paper (different title, author order and date; cited by the target as [21]; bioRxiv v1 2022-05-25), and its merge with the Sci Data descriptor as one work is correct (the DOI now resolves to the descriptor title, which the reference explains).
- Qin 2024 figures 47.2 / 36.5, concatenation 40.5 vs fMRI-3DCNN 38.3 and 29.8 vs 27.6 match Tables 2-3; published 31 August 2024 (MDPI page; PDF says 1 September) is [later].
- M06 numbers: fMRI 17.50 -> 26.40, EEG 22.19 -> 14.78, late fusion 26.41 (3.88 points, 12.8% relative), all match Table 1. Pilot used RF for EEG and kNN for fMRI and 5-fold (pilot Sec. 2-3), as stated.
- M12: per-participant fusion margins over the best unimodal model (subj-02 +0.49, subj-03 +1.26, subj-05 +1.82, subj-01 loses) recompute correctly; 15 pairs per label instance "independently for the train and test sets" is Sec. 3.2.2 verbatim; 2906 and 160 are Sec. 3.2. The M12 section names the Abstract conclusion it undoes, so it is allowed.
- Claims-outrun bullets (44.96 vs 47.50; EEG structure subj-05 vs subj-01 and 05; "notably boosted"; 480/160 vs 240/80) all check against the text.
- DOIs/arXiv ids match titles; Sci Data 10, 378 correct; linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/performance-of-data-driven-inner-speech-decoding-with-same-task-eeg-fmri-data-fusion-and-bimodal-mod exactly. No banned or pipeline words before the Appendix or in JSON; English only; `short` has no slot codes.

## Findings

1. **Major. The fMRI gain is credited as real although Fig. 2 places feature selection before cross-validation.**
   Text at fault: "The fMRI pipeline is the real contribution, 26.40% against 17.50% (Table 1)" (M06), "the one real gain, fMRI from 17.50% to 26.40%" (Verdict), and "fold-internal feature selection [is] absent" (M12).
   Evidence: Fig. 2 draws ANOVA selection on the full 320-exemplar matrices, "feat. selection (1 percentile ANOVA) shape: 320 x 2168" (1% of 216,713 voxels), EEG "320 x 657" (2% of 32,832), early fusion "320 x 2496" (1% of 249,545), and only then the "4-fold cross val." box. Selection fitted on all 320 trials, test folds included, would inflate exactly the models the review credits (fMRI SVM, early fusion). The gain is also uneven: subj-01 fMRI falls from 15.63% to 9.69%, below chance (Table 1). The review turns this from an unstated detail into a missing statement, and simultaneously calls the gain real.
   Fix: in M06 and the Verdict, make the fMRI gain conditional: "Fig. 2 draws the 1-percentile ANOVA selection on all 320 exemplars (320 x 2168) before the 4-fold split; if so, test trials informed the voxel choice and the 26.40% is optimistic; subj-01 falls to 9.69%." In M12 replace "absent" with the Fig. 2 evidence, worded as an inference from the figure. Keep the Question on fold-internal selection, citing Fig. 2.

2. **Minor. Usual approach for fusion rests on one study without justifying the narrower boundary.**
   Text at fault: "Usual approach: The one earlier decoder on these recordings concatenates per-modality probability vectors ..." and table cell "Of 1 prior: probability vectors fused by a second classifier (1)"; "Feature-level fusion is new on these recordings (0 of 1 earlier study)".
   Evidence: Cooney, Folli and Coyle, "A Bimodal Deep Learning Architecture for EEG-fNIRS Decoding of Overt and Imagined Speech", IEEE TBME 69(6), 2022 (online Dec 2021, doi:10.1109/TBME.2021.3132861) fuses per-modality subnet features of two brain signals for imagined speech, with the same marginal pattern (31.78% fused vs 30.25% / 30.62% unimodal, 4 classes; cited in the pilot's introduction). The rules ask to count precedents from any signal or justify a narrower boundary explicitly; the Appendix gives no justification.
   Fix: add one sentence in M06: "Across signals, feature fusion of two non-invasive brain modalities for imagined speech predates the paper (EEG-fNIRS, Cooney et al. 2022 [n]: 31.78% fused vs 30.62% best single, 4 classes), with the same small margin." Add the reference; state in the Appendix why the count table is limited to these recordings.

3. **Minor. Augmentation scope is internally inconsistent in the paper, and the review quotes only one side.**
   Text at fault: "The augmented version makes 15 pairs per label instance 'independently for the train and test sets' (Sec. 3.2.2)".
   Evidence: Sec. 3.2 says "Augmentation involved shuffling the EEG and fMRI data within the training set"; Sec. 3.2.2 says pairs are made for train and test sets. That contradiction is itself a finding for "Where the claims outrun the evidence".
   Fix: add a bullet: "Sec. 3.2 limits re-pairing to the training set; Sec. 3.2.2 applies it to train and test sets; the 2906 test items follow the second."

4. **Minor. "About 18 per real item" uses the 160 figure the review itself rejects.**
   Text at fault: "2906 test items against 160 unaugmented ones (Sec. 3.2), about 18 per real item<!--calc-->".
   Evidence: the review computes 80 test trials per modality per fold (claims bullet); 2906/80 is about 36, 2906/160 about 18.
   Fix: "2906 test items against 160 stated unaugmented ones (80 per modality if 320 trials are split 4-fold) (Sec. 3.2)" and drop "per real item" or give both ratios with <!--calc-->.

5. **Minor. Qin et al. comparator: chance attributed and internal inconsistency unmentioned.**
   Text at fault: "the [later] attention fusion of Qin et al. reports 47.2% and 36.5% only for four words per category, chance 25%" (Verdict and verdict.json `today`).
   Evidence: Qin et al. never state chance (the M06 audit records "chance not stated"); 25% is the review's own inference for four classes. Their Table 6 gives the best baseline above their own model (47.3 vs 47.2; 36.6 vs 36.5) while the text claims +4.6 / +4.5 points, so the figures carry a stated inconsistency.
   Fix: "... four words per category (chance 25% for four classes<!--calc-->); its leave-one-participant-out table puts the best baseline above the model (47.3 vs 47.2), so the figures are not settled."

6. **Minor. Body length just over the cap.**
   Text at fault: the body from "## Verdict" to the Appendix is 7,012 characters (7,291 including title and author line).
   Evidence: format rule 11, body 2,500-7,000.
   Fix: trim roughly 100-300 characters, e.g. the M03 "State of the art" line repeats the Verdict, or shorten the M12 "Usual approach" sentence.

Count: 6 findings, 1 major, 5 minor.
