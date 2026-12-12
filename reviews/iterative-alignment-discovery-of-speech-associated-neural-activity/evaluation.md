Evaluator: a language model separate from the writer

# Evaluation: Iterative alignment discovery of speech-associated neural activity (doi-10.1088-1741-2552-ad663c)

Sources checked: target source text (PMC BioC, sha256 2860086f...), Crossref record of the target (received 2023-05-01, accepted 2024-07-22, online 2024-08-28; no preprint found by web search), Angrick et al. medRxiv (PMC11451764) and JNE 2025 (PMC12498269) texts, Stuart et al. 2022, Metzger et al. 2023, Anumanchipalli et al. 2019, Angrick et al. 2021, Martin et al. 2014 texts in the collection, the M02 and M06 audits, slots.json, verdict.json, <slug>.json, Crossref for all eight DOIs, arXiv for 2106.01933 and 2301.07173.

What holds: the dates (first public 2024-08; Angrick et al. medRxiv posted 2024-09-22, so [concurrent] is right); the Soroush/Stuart/Metzger 2022 label-timing classifications; Naive ">3% to ~10%" past 100 ms onset jitter, DTW "as much as ~15%" below chance, 25 runs per condition, the priors of 460/370/600 ms, and the re-alignment to true onset before perturbation; that the target cites neither Gaddy and Klein nor Lee et al.; Stuart 94.1% (Sec. V.A); all DOIs, venues, years and arXiv ids match. No later work in the collection that cites IAD-DTW (2025-2026) reports a stronger label-timing method.

## Findings

1. **Major. The first-of-its-kind claim and the M02 `ahead` ignore neural decoders that already learned per-trial alignment during training.**
   Text: "was the first speech activity detector to learn its own per-trial label timing during training" (Verdict) and "IAD-DTW needs only population timing statistics, which is the real step. Verdict: ahead" (M02).
   Evidence: CTC-trained intracranial speech decoders learn each trial's alignment during training with no timing labels at all. Metzger et al. 2023 (Nature, prior, in the population as an unclassified detector) say so directly: "We used a CTC loss function during training to enable the RNN to learn mappings between the ECoG features and speech units ... without alignment between our participant's silent-speech attempts and the reference waveforms." Willett et al. 2023 (bioRxiv Jan 2023) and Sun et al. 2020 (Brain2Char) also train with CTC. Willett et al. 2021 (handwriting) inferred per-trial character onsets from neural data with HMM forced alignment, with no behavioural timing. The target cites all four and Graves' CTC, and its own Introduction places itself against CTC: "alignment-free approaches, such as connectionist temporal classification (CTC), allow model training without the need for strict 1:1 alignment ... However, their focus on optimization for completeness and correctness, without the additional objective of temporal precision, complicates their use for training mod[els]". The DTW-based ECoG/EEG work in the recall sample (Martin et al. 2014, Anumanchipalli et al. 2019, Angrick et al. 2021) uses DTW only for evaluation, so none of them is a counterexample. The detector-only claim survives. But the review never names the closest relatives, and "needs only population timing statistics" is not the real step against CTC: CTC needs no timing statistics, only a transcript. What CTC lacks is frame-precise speech/non-speech boundaries.
   Fix: keep "first" bounded to frame-level speech/non-speech detectors. Add one sentence to M02, and a clause to the Verdict, saying that CTC-trained sentence decoders (Metzger et al. 2023, Willett et al. 2023, Sun et al. 2020) and HMM-labelled handwriting decoding (Willett et al. 2021) already learned per-trial alignment during training without timing labels. Credit the authors' own Introduction for the contrast, and restate the step as explicit per-trial onset and duration labels learned for a detector. Record them in the audit as boundary priors.

2. **Minor. "every earlier detector fixed its labels before training" overstates the denominator.**
   Text: Verdict, and verdict.json `standing.prior_best` ("no earlier detector learned per-trial label timing").
   Evidence: the audit classifies only 12 of 24 prior detectors. Five with source text (incl. Moses et al. 2021, Metzger et al. 2023) and 7 without text are unclassified.
   Fix: "none of the 12 earlier detectors whose label source could be classified learned timing during training (Appendix)".

3. **Minor. The wording of the Gaddy and Klein / Lee et al. distinction.**
   Text: "but those needed a recording of the same utterance".
   Evidence: the distinction itself is right. Gaddy and Klein 2020 align silent EMG to a separately vocalized recording of the same sentence (DTW, refined with model outputs). The 2021 paper computes the loss on DTW-aligned pairs against that recording. Lee et al. 2023: "DTW was applied to match the alignment of EEG during spoken/imagined speech and the target spoken voice." In each case it is a separate production of the same text, not a recording of the same utterance instance.
   Fix: "but those needed a separately voiced recording of the same sentence or word".

4. **Minor. The P3 oracle figures are said to be figure-only, and the real-data result is missing from the body.**
   Text: "chance and oracle values appear only in Figs. 4-5" (Where the claims outrun the evidence); "What are the per-patient chance and oracle accuracies" (Questions); `verification_status.figure_values`.
   Evidence: § Evaluation on unperturbed data gives in text "accuracies for reading and repetition (95.1 ± 0.3% and 95.2 ± 0.2%, respectively) that were comparable to those in the oracle condition for P3 (95.0% and 95.1% accuracy, respectively)". The body cites only the oracle values (M06). It never gives IAD-DTW's own 95.1%/95.2%, the paper's only test on unperturbed data, which comes from one patient with the oracle given without spread. The figures are correct where they appear (verdict.json `standing.paper`).
   Fix: say "chance values, and oracle values for P1 and P2, appear only in figures". Add to M02 or the Verdict: "on P3's unperturbed reading/repetition cross-test, 95.1% and 95.2% against oracle 95.0% and 95.1% (one patient)". Narrow the question to P1/P2 and chance.

5. **Minor. "within 1%" is an inference from the abstract, presented as a per-condition fact.**
   Text: "it stayed within 1% absolute of the accuracy reached with audio labels"; "IAD-DTW stayed within 1%"; verdict.json "under every simulated jitter and shift".
   Evidence: the abstract says "no notable degradation (<1% absolute decrease in accuracy) ... even in the case of maximal misalignments", with no reference level named. Simulation A gives "<1% absolute change" for all DTW-based procedures, plain DTW included. Simulation B gives no number for IAD-DTW, only "nearly oracle level performance regardless of the degree of label corruption" (§ Discussion). The per-condition values are in figures that the review says it did not use.
   Fix: attribute and quote: "the authors report less than 1% absolute decrease in accuracy (Abstract) and near-oracle accuracy under all shifts (§ Discussion)". Note that in Simulation A plain DTW also stayed within 1%, so the advantage rests on Simulation B.

6. **Minor. The concurrent detector is described with the wrong speech mode and metric.**
   Text: "about 0.5 s median boundary error on dysarthric attempted speech" (M02); "misses speech boundaries by a median of about 0.5 s" (Verdict).
   Evidence: the medRxiv version (posted 2024-09-22) is titled "Real-time detection of spoken speech". The participant spoke audibly, though dysarthric, and errors are measured against "the actual spoken speech". The metric is a DTW-based median alignment error (10 ms per off-diagonal step): 530 ms on the development day and 440–645 ms across days. The JNE 2025 version gives 530 ms in the abstract and 450 ms on the development day. "About 0.5 s" and [concurrent] are correct.
   Fix: "about 0.5 s median timing error against the audio, on dysarthric spoken words".

7. **Minor. The M06 state-of-the-art cell is not like-for-like.**
   Text: table and slots.json M06 `sota`: "Overt words, 5 ECoG participants: 94.1% mean accuracy [2]".
   Evidence: the review itself says "the two are not comparable". Stuart et al. scored against cue-window labels ("0.5 seconds after the word presentation cue to 1.5 seconds"), on words and other data. The target scores against hand-annotated audio, on syllables. The rule allows a state-of-the-art cell only for the same task and condition.
   Fix: set the cell and the slots.json `sota` to "–". Keep the sentence in the text if wanted.

8. **Minor. Empty or wrong `en` fields in <slug>.json.**
   Text: `en.mode` "Not stated", `en.task` "", `en.key_result` "", `en.limitations` "".
   Evidence: the mode is overt speech (cued CV syllables), and the key result is reported.
   Fix: mode "Overt (simulated missing labels)"; task "Cued CV syllable speech activity detection"; key_result "Near-oracle frame accuracy under simulated label shifts; P3 95.1%/95.2% vs oracle 95.0%/95.1%"; limitations "Overt speech only; priors from the same patients' audio".

Format: English only. No banned or pipeline words before the Appendix. The body before the Appendix is about 7,050 raw characters including link markup, under 7,000 with citations counted as [n]. `short` has no slot codes. No M12 section.

Count: 8 findings (1 major, 7 minor).
