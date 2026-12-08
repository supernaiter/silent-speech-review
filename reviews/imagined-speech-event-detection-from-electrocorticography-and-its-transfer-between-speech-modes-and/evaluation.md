# Evaluator: a language model separate from the writer

Target: de Borman et al., "Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects", Communications Biology 7:818 (published 2024-07-05; received 2023-08-22). Evaluated 2026-12-08 against the target source text (PMC11226700, the article itself, not a different version), the named priors' source texts and the work-folder JSON/audits.

Checks that passed: the source text is the target article (the manifest's author list is wrong but unused); bibliographic line matches the paper; no preprint found, so the window (prior before 2024-01, [concurrent] 2024-01 to 2025-01) holds; all eight DOIs resolve to the right records; the authors' "To the best of our knowledge" hedge is quoted correctly (Introduction) and the EMG caveat is credited (Discussion); the population-model fold structure ("The same proportion of each subject's trials were present in each fold of the cross-validation, both in the train and validation sets", Results, Transfer between subjects) is reported correctly; the authors' own caveat on recursive electrode selection is quoted correctly (Methods, Multi-electrode model); no same-group earlier detector found (the group's ECoG speech-mode paper is 2025, [later]); no Japanese, process notes, tool or model names, or banned words in the review text or in JSON values (rendered "pattern match" labels, `[wiki: …]` labels and `wiki_commit` only).

Severity counts: major 3, moderate 4, minor 7 (14 findings).

---

## 1. Major: the main confound is overstated, and the authors' own visual-cue control is not credited

- Location: Verdict, sentence 3; M11 paragraph, sentences 2–3; verdict.json `position`.
- Evidence: The review says detection in 10 of 16 subjects "is not separated from cue-locked activity" and that "a detector of the visual cue scores above chance (inference)". But the authors built the passive dataset for exactly this: "This dataset was used to define an exclusion criterion to reject electrodes that are likely to respond to visual cues rather than to imagined speech events" (Methods, Imagined speech timing). The 10 of 16 count also required the passive test: "permutation test on both an active and passive dataset, both had to be significant" (Results, Speech detection performance). The task cue is also a visual event. So a generic visual-onset detector is partly controlled. What is left is (a) activity specific to the go cue (execution or attention set) and (b) a weak control. On (b), "no speech" samples are "selected before the go cue" (Methods), and the 4 s passive window centred on the task cue may fall in that same pre-go-cue period. If it does, the model is trained to call that period silence, so passing the passive test says little (inference; the paper does not state how far before the go cue no-speech samples were drawn). The review says the control is on "a different event" but does not credit its stated purpose, and it does not make the sharper point.
- Fix (about the same length): Verdict: "...so above-chance detection in 10 of 16 subjects is not separated from go-cue-locked activity: the authors' passive control, built to reject visual-cue responses (§Methods), is centred on the task cue, and its window may lie in the pre-go-cue period that supplies the 'no speech' training samples (inference)." In M11, replace "so a detector of the visual cue scores above chance (inference). The passive control is centred on the task cue, a different event 2 to 4 s earlier (inference)." with "The authors reject electrodes that fail a passive window centred on the task cue (§Methods), but that cue comes 2 to 4 s before the go cue, so go-cue-specific activity is not tested (inference)." Add under Questions: "How far before the go cue were 'no speech' samples drawn, and do they overlap the passive window?" Make the matching change in verdict.json `position`.

## 2. Major: the imagined hit-rate comparison with Soroush et al. is not like-for-like

- Location: M06 paragraph: "Its hit rate is below the sEEG precedent: 10 of 16 subjects had an above-chance imagined electrode (§Results), against all 7 of Soroush et al. [3]".
- Evidence: Soroush et al.'s "all 7" comes from multi-channel models. Chance there came from a randomization test in which "all labels were randomly shuffled and the 10-fold cross-validation process was repeated for 1,000 separate randomizations" at p < 0.05 (Sec. II, Sec. III.B), after channels from the auditory pre-screening were removed. The target's count is the best single electrode per subject. It uses 10,000 trial-wise permutations at p < 0.01 ("We did not shuffle the labels per time point, but instead per trial ... which renders the test more conservative", Methods, Statistics) and also requires the passive test. Electrode type (sEEG depth vs ECoG grid), model (multi-channel vs single electrode) and null (frame-shuffle vs trial-wise, p < 0.05 vs p < 0.01 plus the passive test) all differ. The review breaks its own rule here: two sentences later it says the 86.81% maxima "do not rank against" the 69% median.
- Fix: delete the hit-rate sentence (saves about 150 characters), or write: "The 10-of-16 count (best single electrode, trial-wise permutation, p < 0.01, passive test; §Methods) and Soroush et al.'s 7 of 7 (multi-channel models, frame-label shuffling, p < 0.05) [3] use different nulls and cannot be ranked."

## 3. Major: the M03 state of the art (Ko et al. 2025, [later]) is stated without chance level and is not a held-out-subject result

- Location: M03 "State of the art" line; 13-components table M03 cell ("Held-out EEG subject, 10% calibration: 0.781 accuracy"); slots.json M03 `sota`; extra.json M03 `state_of_the_art`.
- Evidence: Ko et al. Table I ("Performance comparison between subject-dependent and subject-independent evaluation schemes") shows plain accuracy on imbalanced classes. Under strict LOSO, accuracy is 0.694 (N=5, R=6) and 0.670 (N=3, R=10), but MCC is 0.044 and 0.123 and AUC 0.562 and 0.619. So about 0.69 accuracy is close to the majority-class rate, and 0.781 (SC-LOSO, 10%, N=3, R=10) corresponds to MCC 0.382 and AUC 0.801. Further conditions: 500 ms windows with a 50 ms shift, scalp EEG, 6 subjects, labels "temporally aligned using an overt-speech-based ground-truth labeling method" (Sec. II). Calibrating on 10% of the test subject's data means the subject is not held out. The rules require the deciding conditions, chance level included, on any state-of-the-art line, and the review should not imply that 0.781 accuracy is comparable to the target's balanced frame accuracy (chance 50%).
- Fix: "Ko et al. (2025) [later], scalp EEG, 6 subjects, 500 ms windows: AUC 0.619 on unseen subjects without calibration, 0.801 after calibration on 10% of the test subject's data (accuracy on imbalanced classes, MCC 0.382) [8]." Table cell: "EEG, unseen subject AUC 0.619; 0.801 with 10% calibration [8] [later]". This makes a stronger field point: strict subject-independent imagined detection is near chance even in the best [later] work. The notes need an entry quoting the Table I strict-LOSO row.

## 4. Moderate: the M06 state of the art is not confirmed in the cited source, cites a different version from the target, and ignores later imagined detectors

- Location: M06 "State of the art" line; table M06 cell; Verdict last sentence; reference [3].
- Evidence: (a) The 69% median is taken from the target's Discussion. The version the review cites (bioRxiv 2022) shows the result only as a figure (Fig. 10 box plot), and verification_status lists this as open. SKILL step 3 requires the state-of-the-art value to be confirmed in its source. (b) The target cites the NeuroImage version (Soroush et al., NeuroImage 269, 119913, 2023, doi:10.1016/j.neuroimage.2023.119913), not the preprint. (c) "State of the art" means the best work now, [later] included. The Appendix lists five [later] imagined-mode detectors (Ko 2025, Sharon 2025, Van Dyck 2026, Warren 2026, a 2026 EEG cross-dataset study), all scalp EEG. The review already uses Ko 2025 as the M03 state of the art, so one setting definition across the slots needs M06 to say why the 2022 sEEG value still stands: no [later] intracranial imagined detector exists in the Appendix population.
- Fix: confirm 69% in the NeuroImage text and cite it (or write "median of 7 in Fig. 10, about 0.7" if only the figure is available). Add to the State-of-the-art line, at the cost of about 60 characters: "no [later] intracranial imagined detector (Appendix)". Add the NeuroImage DOI to reference [3].

## 5. Moderate: the Martin 2017 counterexample is fair to the literal claim, but its conditions are missing and it is held to a lower standard than the target

- Location: Verdict sentence 2; M06 paragraph sentence 1; "Where the claims outrun the evidence", bullet 1 ("[2] reports it").
- Evidence: The authors' exact claims are "To the best of our knowledge, imagined speech event detection from ECoG has not yet been attempted." (Introduction) and "To the best of our knowledge, there are no reports of imagined speech event detection from ECoG." (Discussion). Martin's thesis (EPFL thesis no. 7740, presented 14 July 2017, public on Infoscience) does report it: "In the imagined speech condition, the classification accuracy was significant in subject 2 (mean I = 61%; p<0.01), but not significant in subject 1 (mean I = 55%; p>0.1 ...)" (Sec. 3.4.2). The metric is the mean of true positive and true negative rates, from a two-state high-gamma GMM in 2 subdural patients. So it is a valid prior, and the thesis was public 6 years before the target was received. Three conditions are missing from the review: (i) the chapter is "adapted from the following article ... in preparation" (Ch. 3 header), so it was never published in a journal; (ii) only 1 of 2 patients was significant; (iii) imagined timing came from "a karaoke-like task, in which visual words scrolling on the screen were divided into their phonemic representations" (Sec. 3.1), so "speech" frames coincide with moving text on screen. That visual confound is stronger than the go-cue confound the review charges against the target. The target cites three other Martin papers (2014 Front Neuroeng; 2016 Sci Rep; 2018 Front Neurosci) but not the thesis.
- Fix: Verdict: "Martin's 2017 ECoG thesis separated imagined speech from silence in one of two patients, with labels paced by scrolling text [2]". "Where the claims outrun" bullet: "[2] reports it (one of two patients, 61% balanced accuracy, unpublished thesis chapter)." In M06, drop the duplicated "two patients, significant in one (61%), not in the other (55%)" detail if the Verdict carries it, to save characters.

## 6. Moderate: Sharon and Murthy (2020) is overstated as a held-out-subject test of a speech-state detector

- Location: Verdict sentence 2 ("tested an EEG speech-state detector on held-out subjects"); M03 Usual approach ("one tests held-out subjects [4]"); reference [4] annotation.
- Evidence: The leave-one-subject-out scenario (Sec. 4.1, "Inter-subject: Leave-one-subject out testing was performed") is reported in Table 1 as unit classification accuracy ("Unit classification Accuracy(%)"). The detector's own accuracy ("The accuracy of the activity detection classifier is ≈76%", Sec. 5.1) is reported next to the inter-session result. The paper gives no held-out-subject score for the detector stage itself.
- Fix: "Sharon and Murthy evaluated an EEG pipeline with a speech-state stage leave-one-subject-out, scoring the unit classifier [4]". This is the same length. Keep the M03 count, since the design (held-out-subject testing) is still met at the pipeline level.

## 7. Minor: "introduced the same overt-timed labels" overclaims for Soroush et al.

- Location: Verdict sentence 2; verdict.json `position`.
- Evidence: Soroush et al. Sec. II.E defines the surrogate labels "for the mouthed and imagined speech modes [36]", where [36] is Pei et al. 2011 (Neuroimage 54:2960). The target cites Pei 2011 for the same timing.
- Fix: "used" instead of "introduced" (saves 5 characters).

## 8. Minor: priors missed or misdated in the M06 population

- Location: Appendix M06 counts (22 prior, 2 date unresolved); M06 Usual approach (14 of 22).
- Evidence: (a) Soroush, Angrick, Shih, Schultz, Krusienski, "Speech activity detection from stereotactic EEG", IEEE SMC 2021, pp. 3402–3407 (doi:10.1109/SMC52423.2021.9659058). It is an overt sEEG frame-level detector, cited as [2] in the Soroush 2022 text read in full, and it is absent from the counts. (b) Angrick et al., "Online speech synthesis using a chronically implanted brain–computer interface in an individual with ALS", posted on medRxiv 2023-07-01 (doi:10.1101/2023.06.30.23291352). It is prior, not date unresolved, and it is an ECoG overt or attempted speech detector, so the ECoG count goes from 14 to 15. (c) Rabbani et al., "Iterative alignment discovery of speech-associated neural activity", J Neural Eng 21(4):046056, 2024, has a resolvable date ([concurrent] by journal date, unless an earlier preprint is found). (d) Kanas et al. 2014 TBME and Kanas et al. 2014 DSP may report the same recordings and should be checked under the dedupe rule. No verdict changes, but every count that depends on these (22, 14, 18 mode-classified, 2 date unresolved) shifts.
- Fix: update the audit and Appendix counts (prior 24 or 23 after the Kanas check; ECoG overt or attempted 15; date unresolved 0 or 1) and the M06 Usual approach line.

## 9. Minor: the electrode-selection point (Fig. 7) can be stated more strongly and cited correctly

- Location: M03 paragraph ("The transfer electrodes are each subject's best imagined electrodes (Fig. 7), chosen on the test data (inference)").
- Evidence: The Fig. 7 caption says "The same electrodes as in Figs. 5 and 6 were used with the exception of subject P3". The Fig. 5 caption restricts subjects to "those participants for which the accuracy at the best imagined speech detection electrode was above chance level with p < 0.001 for all speech modes", and for P11 uses the second-best electrode chosen by functional mapping. So both the electrodes and the subjects were selected on the test-mode data. That is a stated fact, not only inference.
- Fix: "Transfer used each subject's best imagined electrode, and only subjects whose best electrode reached p < 0.001 in all modes (Figs. 5–7 captions), so both were selected on the test data." Drop "(inference)". The length is about the same.

## 10. Minor: the filter inference uses the weaker point and misses the authors' own caveat

- Location: M06 paragraph, last sentence before the verdict ("Envelopes are low-pass filtered below 0.25 Hz ... add almost no context (inference)").
- Evidence: The filter is "a 4th-order zero-phase Butterworth filter" (Methods, ECoG signal features). Zero-phase filtering is non-causal, so each frame's features include several seconds of future signal and the detector cannot run online as specified. The authors concede the sentence-length dependence: "However, the used filter could be adapted if shorter sentences were considered" (Methods). The review should credit this before criticising it.
- Fix: "Envelopes pass a zero-phase (non-causal) filter below 0.25 Hz tuned to sentence length, as the authors note (§Methods), so frame accuracy measures a slow trial-phase signal and the detector is offline only (inference)." This is about 40 characters longer; cover it with the cut in finding 2.

## 11. Minor: tier naming is inconsistent with the fixed terms

- Location: M06 Usual approach "(term search, Appendix)"; Appendix "term search"; slots.json `matched_tier` "regex term search (unique studies, prior to target; count in field)"; extra.json `tier: "term search"`. The rendered table says "pattern match 14".
- Evidence: The glossary's fixed tiers are slot-filled and pattern match (unique studies). The same count appears under three tier names.
- Fix: use "pattern match" everywhere (text, slots.json `matched_tier`, extra.json `tier`). This also removes "regex" from a JSON value.

## 12. Minor: M12 is listed as incidental with no component section

- Location: extra.json `component_review.incidental: ["M12"]`; the review has no `### M12` section.
- Evidence: SKILL step 5 requires one `###` section per changed or incidental component. The M12 points (best-electrode selection, permutation only on the best electrode) sit in "Where the claims outrun the evidence".
- Fix: remove M12 from `incidental`. Adding a section is not possible within the 7,000-character limit.

## 13. Minor: the subject-transfer result is undersold by "held-out subjects" framing

- Location: M03 paragraph and "What the field needs next" (M03).
- Evidence: Pairwise subject transfer (train on one subject, test on another; Fig. 7a, Results, Transfer between subjects) is a held-out-subject test at the subject level. Its limits are the electrode and subject selection (finding 9) and region matching ("Performance above chance level could be obtained for subjects with electrodes in similar brain regions"). The review shows only the pooled model as "not a held-out-subject test", so a reader may think no held-out-subject test was run.
- Fix: add four words after the pooled-model clause: "(pairwise transfer is, Fig. 7a)", or merge into the sentence from finding 9.

## 14. Minor: the 2–4 s interval rests on one reading of the jitter

- Location: M11 paragraph ("a different event 2 to 4 s earlier (inference)").
- Evidence: "the task cue was shown for 1 s ... Following an empty screen, lasting 2 s with a maximal jitter of 1 s, a white circle appeared" (Methods, Experimental design). Task-cue onset to go cue is 2–4 s if the jitter is ±1 s, and 3–4 s if it is +0–1 s. The range is defensible but should be stated from onset.
- Fix: "2 to 4 s after task-cue onset". No length change.

---

Length budget: finding 2 (delete, −150), finding 5 (de-duplicate the M06 detail, −70) and finding 7 (−5) cover the additions in findings 3, 4, 10 and 13 (about +190). Findings 1, 6, 9 and 14 are length-neutral.
