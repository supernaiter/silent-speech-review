Evaluator: a language model separate from the writer

# Evaluation: Data Augmentation for End-to-end Silent Speech Recognition for Laryngectomees (isca-cao22b-ssaugment)

I checked the target's source text against the review: all of Sec. 1-6, Table 1, Table 2 and the Fig. 2 values. I also checked these sources at the passages the review depends on: Kim et al. 2017 (PMC author manuscript: Sec. II, III, IV-D, Fig. 8, Tables I and V), Kimura et al. 2020 (whole paper), Luo et al. 2020 (Sec. 2-4, Table 2), Gonzalez et al. 2017 (training passage), Halpern et al. 2022 (Sec. 3.2-4), SSR7000 (Sec. 3) and Cao et al. 2021 (data, setup and SSR results). I verified DOIs with the DOI resolver's records. I searched the collection for later laryngectomee EMA phoneme error rates and for earlier perturbation of articulatory training data. Every number in the Verdict, M03 section and claims section matches the source. All arithmetic marked as the writer's own is correct (9.5%/10.6% relative, 46%, 25%, 23.3%, about one point). The body is 6,783 characters. I found no Japanese, pipeline words or process notes before the Appendix or in the JSON.

## Findings

1. **Major: the standing "level with the best" is not justified. It should be "no shared measure".**
   Text at fault: verdict.json `standing.at_publication` "level with the best". Verdict sentence 1: "were level with the one earlier laryngectomee PER, 56.0% … [2]". `short`: "Level at publication with the one earlier laryngectomee phoneme result (56.79% vs 56.0% error)". M03 verdict paragraph: "the resulting patient PER does not beat 56.0% for the same voicing mode [2]".
   Evidence:
   - The review admits the two results are not matched ("so the two are not matched", M03 State of the art), yet it still calls them "level".
   - The conditions differ on almost every axis that decides the value:
     - Patient data in training: the target's 56.79% is speaker-adaptive, fine-tuned on 100 phrases from the same TEP speaker (Sec. 4, Fig. 2a). Kim et al.'s 56.0% is speaker-independent, with no patient data in training (Sec. III: "all samples from two laryngectomy patients were used for testing and the samples from the twelve healthy speakers were used for training").
   - Kim et al. decode with a bigram phoneme language model trained on the training text (Sec. III). Their 12 healthy training speakers read the same 132-phrase list the patients read (Sec. II). They also apply fMLLR and i-vector normalization, which are estimated on the test speaker's own data (Fig. 8, Sec. IV-D).
   - Kim et al.'s two TE patients produced silent articulation ("we collected the silent speech data from two male laryngectomy patients", Sec. II). The target's speakers were recorded with their alaryngeal voice.
   - The target's own closest analogue to Kim's condition is its SI result: trained on healthy speakers only, no language model, different sentences (Harvard). For the TEP speaker that result is 84.76% with masking and 85.28% without (Fig. 2a), against 56.0%.
   - For the electrolarynx speaker there is no earlier PER at all, because both of Kim's patients used TE speech. So 29.85% cannot be "level" with anything.
   - The same group's 2021 study [9] reports a different metric on the same two patients and the same 100/12/20 split: frame-level phoneme accuracy of 45.84% (EL) and 28.47% (TEP) after healthy pretraining plus patient fine-tuning. The review cites [9] only for "same patients". It is the same-patient prior, and it also has no shared measure with the target.
   Fix:
   - Set `at_publication` to "no shared measure". Keep `prior_best` as Kim 2017 56.0% with the conditions listed: SI, bigram phoneme language model, shared phrase list, test-speaker fMLLR/i-vector, silent articulation. Keep `today` null.
   - Rewrite Verdict sentence 1 along these lines: "No earlier laryngectomee result shares the paper's condition. Its best values, 56.79% PER (TEP) and 29.85% (EL), use patient fine-tuning and no language model. The one earlier laryngectomee PER, 56.0% [2], was speaker-independent but used a phoneme language model, a phrase list shared with its training speakers, and silent articulation. On the nearest matched setting, healthy-only training, the paper's TEP speaker reaches 84.76%. No later study reports PER from laryngectomee articulation (Appendix)."
   - Rewrite `short` the same way.
   - Delete "and the resulting patient PER does not beat 56.0% for the same voicing mode [2]" from the M03 verdict reason. It rests on a comparison the review itself calls unmatched.
   - Optionally add [9]'s frame accuracies to the standing basis as the same-patient prior with a different metric.

2. **Minor: the Kimura et al. 2020 result is credited to time masking alone.**
   Text at fault: "the winning operation is the time mask of SpecAugment [3], which had already cut character error from 18.7% to 10.1% on ultrasound and lip-image features [4]".
   Evidence: The rest of the description of Kimura 2020 is accurate: one silent speaker, 2,342 TIMIT training utterances, DCT/autoencoder features of ultrasound and lip images, and CER 18.7% to 10.1% (Table 1). But Kimura applied the whole SpecAugment bundle ("time warp, frequency mask and time mask", Sec. 4.1) and expanded the data fourfold. They give no ablation by operation, so the drop cannot be attributed to the time mask.
   Fix: "the winning operation is the time mask of SpecAugment [3]; SpecAugment as a whole (warping, frequency and time masks) had already cut character error from 18.7% to 10.1% on ultrasound and lip-image features from one silent speaker [4]". Make the same change in the M03 section's "46% relative for SpecAugment" sentence if needed. It already says SpecAugment there, which is fine.

3. **Minor: a missed internal inconsistency.** Sec. 5.2 says: "It is unknown if they also work on extracted features or signals of other modalities (e.g., ultrasound and sEMG)." The paper's own reference [22] (Kimura 2020, which the Introduction credits with demonstrating augmentation "on the image-based silent speech recognition") already showed this working on ultrasound-derived DCT features. This is a claim that contradicts the authors' own citation, and it supports the review's `standard` verdict.
   Fix: add one bullet to "Where the claims outrun the evidence", quoting Sec. 5.2 against Sec. 1 and [4].

4. **Minor: the run count is stated as fact, but the paper does not report it.**
   Text at fault: Verdict "rest on one run per condition". M12 cell "one run per patient condition". Claims section "with one run each". Yet the Questions ask "How many training runs underlie each patient value in Fig. 2".
   Evidence: Sec. 4-5 and Fig. 2 give no run count, seeds or spread.
   Fix: write "with no repeated runs or spread reported" in the Verdict, the M12 cell and the claims bullet. Keep the question.

5. **Minor: the paper already answers one of the questions.**
   Text at fault: "Were the masking settings retuned for patient data?"
   Evidence: Sec. 3.2 says "All setup parameters (e.g., augmentation ratio and frequency of noise) for the data augmentation approaches were found in the preliminary experiments with the validation set of healthy speech data". Sec. 5.2 applies CTM with no re-tuning.
   Fix: replace it with a finding: the patient masking settings were tuned only on healthy validation data, and 0.8 s masks are applied to utterances that are much shorter phrases. Or ask instead whether patient-specific tuning was tried.

6. **Minor: the "3 of 364" denominator is not filtered by the stated inclusion rule.**
   Text at fault: Appendix "364 unique studies with articulatory or muscle-signal records and source text, first public through 2021". M03 "of 364 earlier articulatory or muscle-signal studies, three perturb their training input".
   Evidence:
   - The audit note confirms the 364 are all articulatory or muscle-signal records with source text. They are not limited to decoders, so they include reviews and non-decoders such as the tongue-contour trackers in the candidate list. Records from January-February 2022 (still "prior" under the stated window) were screened only with the first keyword set. The Appendix does not say this.
   - There is a counterexample outside the collection. Xu, Roussel, Csapó and Denby 2017 (JASA Express Letters, CNN classification of tongue gestural targets from B-mode ultrasound) is an earlier ultrasound decoder. Ji et al. 2018 (in the collection, arXiv:1709.06818) say it makes "extensive use … of data augmentation to increase the size of the training set".
   - The `standard` verdict is unaffected, because more priors only strengthen it.
   Fix:
   - Either filter the denominator to decoders and state it, or label 364 as "articulatory or muscle-signal records screened".
   - State the January-February 2022 handling in the Appendix.
   - Add Xu et al. 2017 as a fourth earlier perturbation study, labelled as known through Ji et al. 2018's description. Or bound the sentence to "in this collection".

7. **Minor: slots.json leaves the audited M03 count out of the table.**
   Text at fault: `M03.matched` null and `n` null, with `matched_tier` "confirmed (unique studies)". The rendered row reads "Unperturbed recordings; three earlier decoders perturb input" with no count.
   Fix: set `matched: 3, n: 364` (or the filtered denominator from finding 6) so that the table shows the design count. Then shorten the `field` text to "Unperturbed recordings".

8. **Minor: SSR7000 [8] is cited only to fill a concurrent slot.**
   Text at fault: "and an ultrasound corpus used time masks of up to 40 frames [8]".
   Evidence: SSR7000 uses SpecAugment on DCT features (Sec. 3) but reports no ablation with and without augmentation. Its only result on the point is a data-size curve (Table 3). The sentence supports no judgment in the review.
   Fix: drop [8] from the M03 section and the Appendix concurrent list. Or use it for a point it supports, for example that concurrent ultrasound work also treated SpecAugment as a default without measuring it. [3], [5], [6], [7] and [9] each carry a judgment. [3] and [4] are needed for the `standard` reason.

9. **Minor: venues missing in references 6 and 7.**
   - [6] Luo et al. was published at the 2021 IEEE Spoken Language Technology Workshop (SLT), doi:10.1109/SLT48900.2021.9383622, per the DOI resolver's record for that title. The review lists it as "arXiv preprint, 2020". Keep the arXiv id, add the SLT venue and DOI, and keep the 2020 first-public date for the "prior" label.
   - [7] Halpern et al. 2022 appeared at Interspeech 2022 (the collection's manifest gives the venue "arXiv preprint (cs.SD); Interspeech 2022"). Add that venue. The [concurrent] label stays correct: arXiv v1 is March 2022 and the target is September 2022.
   All other DOIs resolve to the stated titles and pages: [1] 10.21437/Interspeech.2022-10868, pp. 3653-3657; [2] 10.1109/TASLP.2017.2758999, pp. 2323-2336; [3] 10.21437/Interspeech.2019-2680, pp. 2613-2617; [5] 10.21437/Interspeech.2017-802, pp. 3986-3990; [9] 10.21437/Interspeech.2021-1842, pp. 651-655.

## Checked and correct

- **No later laryngectomee EMA PER exists, so `today` = null is right.** I searched every collection paper that mentions laryngectomy for phoneme error rates and EMA or magnetic sensing. That covers MagTrack (Cao et al., JSLHR 2023), the Sonera magnetometer study (2025), Cao et al. 2022 (Sensors), Beeson and Richmond 2023, the IR-UWB radar papers, the myoelectric thesis, and the published laryngectomy-participant topic table. None reports PER from laryngectomee articulation. Meltzner et al. 2017 reports word-level results from sEMG.
- **Characterizations of the priors.** Gonzalez 2017 adds white noise (σ = 0.5) "as a regularization technique". Luo et al. use time scaling, with WER 11.2% to 8.4% on 54 sentences (Table 2). Halpern et al. use three seeds and paired t-tests, and their noise augmentation "only mildly improved" naturalness. Kim et al. use a bigram phoneme language model and a shared phrase list. All match the sources.
- **The M03 `standard` verdict is defensible** under rule (a)/(b): time masking came from SpecAugment and had already been applied to non-acoustic features. The placement result (masking during fine-tuning helps, during pretraining hurts: 70.07 to 77.08 and 34.55 to 42.46) is correctly kept as the finding of note.
- **Chronology labels and the ±6-month window** (prior before 2022-03, concurrent 2022-03 to 2023-03) are consistent with a September 2022 first-public date.

9 findings (1 major, 8 minor).
