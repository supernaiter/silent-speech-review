# EEG-based Neural Representation and Decoding of Imagined Phonemes

Ziyue Zhu, Rishan Patel, Merlin Kelly, Emmanuel Garrison-Hooks, Youngjun Cho, Tom Carlson. 2025 IEEE International Conference on Systems, Man, and Cybernetics (SMC), 6899–6904, 2025. [doi:10.1109/SMC58881.2025.11342466](https://doi.org/10.1109/SMC58881.2025.11342466)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Phoneme read aloud, then imagined once | Cued imagery trials |  | ● Standard (Overt reading precedes imagery.) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Per-participant FBCSP-SVM per pair | Per-participant classifiers |  | ● Standard (Ten participants, one day each.) |
| M04 Use-time act | Six phonemes, 15 pairs; best pair per participant | One class set fixed for all | 25 of 25 | ● Standard (Per-subject ranking shown in 2016.) |
| M05 Sensing | 32 gel electrodes, 512 Hz | Multichannel wet EEG |  | ● Standard (No EMG channels.) |
| M06 Decoding | Filter-bank CSP (4–44 Hz), RBF SVM | Hand-crafted features, shallow classifier |  | ● Standard (Gamma cluster above the 44 Hz bank.) |
| M07 Runtime aids | None | None |  | – Not applicable (Isolated classes.) |
| M08 Output | One of two phoneme labels | Class label |  | ● Standard (Binary output.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No feedback.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No correction.) |
| M11 Eval reference | Cue identity as label | Cue identity |  | ● Standard (No check of imagery content.) |
| M12 Evaluation | Best of 15 pairs per participant vs 50% | Accuracy of a pre-fixed class set | 25 of 25 | ▼ Behind (Pair picked on its own test folds.) |
| M13 Hardware & limits | Offline analysis | Offline |  | – Not applicable (Offline.) |

</details>

## Verdict

At publication, the headline 60.22% (each of 10 naive participants' best of 15 binary phoneme pairs, 10-fold cross-validation) [[1]](#ref-1) sat below the best vowel-versus-vowel pairs of Min et al. (2016), 70.38% to 99.02% in the three subjects that list one [[2]](#ref-2), and below the 82.5% mean two-class accuracy of Yoshimura et al. (2016) over /a/, /i/ and no imagery with 32 active electrodes and an fMRI-informed source model [[3]](#ref-3); no concurrent or later study ranks pairs per participant (Appendix). The class set (M04), the one component the paper changes, is standard: that each participant decodes a different pair best repeats Min et al., and the proposed pre-selection is left to future protocols (§ IV). The evaluation (M12) is behind: the headline is a maximum over 15 pairs per participant, which none of the 25 earlier studies makes its headline (Appendix), and against a selection-matched chance level the group-average claim of § IV does not hold. The strongest overreach is a 37–70 Hz all-channel cluster read as speech imagery without EMG control (§ III.A).

## Against the field, component by component

### M04 Use-time action: per-participant phoneme pairs

**Usual approach:** all 25 earlier scalp-EEG decoders of imagined sub-word units (Appendix) fix one class set in advance for every participant, from one syllable pair [[4]](#ref-4) to five vowels and mute [[2]](#ref-2). The paper screens 15 pairs of six phonemes and argues for each participant's best pair (Abstract, § I).

**State of the art:** Min et al. (2016) ranked all pairs of five vowels and a mute condition per subject; the best vowel-versus-vowel pairs were 86.47% (S1), 99.02% (S2) and 70.38% (S3), all /a/ vs /i/, while S4 and S5 list only mute pairs in their top five [[2]](#ref-2).

The paper's central observation, that the best pair differs between participants (§ III.B, Fig. 3b), restates the uncited Min et al.: "the pairwise combinations with the highest accuracies (see Table 2) differed in each subject" [[2]](#ref-2). Their features from 60 of 64 channels and 3 s of imagery in 30 voted segments [[2]](#ref-2) differ from 32 channels and 1.5 s here (§ II.A), so the gap to the paper's best participant, 78.57% (§ III.B), says nothing about pair choice. What would be new is the proposed screen that "pre-selects the best phoneme pairs" before formal data collection (§ I); the authors defer it to follow-up protocols (§ IV), and no pair here is chosen on one set of trials and scored on another. Verdict: standard.

### M12 Evaluation: best pair chosen on its own test folds

**Usual approach:** none of the 25 earlier studies makes a per-participant maximum over class pairs its headline (Appendix); Min et al. list per-subject top pairs from their own folds but compare classifiers on accuracies "averaged over all pairwise classifications" [[2]](#ref-2), and Yoshimura et al. give a per-participant best over analysis conditions beside a fixed-prior result [[3]](#ref-3).

**State of the art:** no offline pair study removes the selection; the closest design that does, Bhadra et al. (2023), fixed two syllables before recording and scored them online in 15 participants, 55% rising to 70% over five days [[4]](#ref-4).

The 60.22% takes each participant's highest of 15 ten-fold accuracies (§ II.D, § III.B); § IV calls it "significantly above chance (60.22 %)". With at most 60 to 100 trials per phoneme (10 per session over 6–10 sessions, before amplitude rejection; § II.A–B), the best of 15 independent pairs with no phoneme information would average roughly 56–58%<!--calc-->. Against that mean, the paper's own across-participant t-test (SD 6.59) gives t = 1.1 to 2.0 and p = 0.07 to 0.31, so the group-average claim fails<!--calc-->. The group test for /i:/ vs /u:/ (p = 0.035) is one of 15 uncorrected tests, while the Benjamini–Hochberg correction is applied only within participants (Fig. 3). The corrected result holds: 30% of participants had at least one pair significantly above chance (§ III.B). Verdict: behind; all 25 earlier studies report a headline that is not a maximum over evaluated pairs, and the best comparable one read, Bhadra et al., fixed its pair before recording [[4]](#ref-4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Phoneme read aloud, then imagined once | Cued imagery trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-participant FBCSP-SVM per pair | Per-participant classifiers | – | standard |
| M04 Use-time action | Six phonemes, 15 pairs; best pair per participant | One class set fixed for all (25) | [[2]](#ref-2) (2016): best vowel pairs 70.38–99.02%, three of five subjects | standard |
| M05 Sensors | 32 gel electrodes, 512 Hz | Multichannel wet EEG | – | standard |
| M06 Processing and decoding | Filter-bank CSP (4–44 Hz), RBF SVM | Hand-crafted features, shallow classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of two phoneme labels | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cue identity as label | Cue identity | – | standard |
| M12 Evaluation | Best of 15 pairs per participant vs 50% | Accuracy of a pre-fixed class set (25) | – | behind |
| M13 Device and cost | Offline analysis | Offline | – | not applicable |

## Where the claims outrun the evidence

- The /b/ vs /u:/ cluster at 37–70 Hz over all 32 channels (§ III.A) is read as "distinct speech imagery activities". Gamma at every scalp channel is where muscle activity appears; ICA removed only components above 90% eye or muscle probability (§ II.C.1), and no EMG was recorded. The authors capped the filter bank at 44 Hz "while reducing the muscle artefact" (§ II.D), so cluster and decoder rest on different bands.
- Each trial opens with the phoneme read aloud (§ II.A); no condition without overt reading rules out residual articulation as the carrier.
- The mean correlation of 0.258 between latent distance and accuracy (§ III.C) is read as the decoder learning "meaningful physiological features" (§ II.C.2), but both use 4–44 Hz power from the same trials<!--calc-->; 4 of 10 participants are significant (Table II).

## What the field needs next

- M04: choose each participant's pair on screening sessions and score it on new sessions or online, as Bhadra et al. did with a fixed pair [[4]](#ref-4).
- M12: report the best-of-15 figure against a label-permutation null that repeats the selection, and correct group tests across all 15 pairs.
- M05: add facial and neck EMG to separate the gamma cluster from muscle activity.

## Questions for the authors

- How many trials per pair remained after amplitude rejection, and were folds drawn across sessions?
- What does the best-of-15 accuracy reach with shuffled labels?

## Appendix: literature search

- **M04 / imagined-subword-eeg-class-set-and-pair-selection** (also used for M12). Inclusion rule: decoders that classify imagined, covert or inner speech at the sub-word level (phonemes, vowels, consonants, syllables or phonological categories) from scalp EEG, first public before 2025-04 (prior); 2025-04 to 2026-04 is [concurrent], later is [later]; versions of one study count once; reviews, neural analyses without such a decoder, intracranial recordings, word- or sentence-level class sets and datasets without a sub-word decoder are excluded; decoders the target cites are included. Collection counts: 5,595 unique studies with the slot filled; 75 unique studies from the record keyword pattern, 2 further known items added by identifier, 4 works cited by the target added (all excluded); every candidate given an include or exclude decision. Population after merging versions by title: 25 prior, 3 [concurrent], 3 [later]. Design counts (confirmed, 25 prior): one class set fixed for all participants 25 of 25; class pairs ranked per participant 1 of 25 (Min et al. 2016 [[2]](#ref-2)); headline accuracy a per-participant maximum over class pairs 0 of 25; class set chosen per participant and scored on new data 0 of 25. No [concurrent] or [later] include ranks pairs per participant. Usual design: one class set fixed in advance for every participant, 25 of 25. Headline or reported result a per-participant maximum over any analysis choice: 1 of 25 (Yoshimura et al. 2016 [[3]](#ref-3), best over analysis conditions). Coretto et al. 2017, cited by the target, and DaSalla et al. 2009 (doi:10.1016/j.neunet.2009.05.008, imagined /a/ and /u/ with common spatial patterns, cited by Min et al.) have no record in the collection and are not counted. Known-item recall 0.67 (2 of 3 seeds; the missed seed, Deng et al. 2010, added by identifier). Read in full or at the matching passage: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhu, Z., Patel, R., Kelly, M., Garrison-Hooks, E., Cho, Y., Carlson, T. “EEG-based Neural Representation and Decoding of Imagined Phonemes.” *2025 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2025, 6899–6904. doi:[10.1109/SMC58881.2025.11342466](https://doi.org/10.1109/SMC58881.2025.11342466). Target; BMI Workshop, SMC 2025, Vienna, 5-8 October 2025; accepted manuscript at UCL Discovery (eprint 10215954) [wiki: doi-10.1109-smc58881.2025.11342466](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-smc58881.2025.11342466/article.md) [wiki: ucl-smc25-1960-phonemes](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ucl-smc25-1960-phonemes/article.md)
2. <a id="ref-2"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md)
3. <a id="ref-3"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
4. <a id="ref-4"></a>Bhadra, K., Giraud, A., Marchesotti, S. “Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity.” *Communications Biology*, 2025, 8, 271. doi:[10.1038/s42003-025-07464-7](https://doi.org/10.1038/s42003-025-07464-7). bioRxiv preprint 10.1101/2023.09.11.557181 (2023-09) [wiki: pmc-11842755-bcilearning](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11842755-bcilearning/article.md) [wiki: pmc-pmc11842755](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11842755/article.md) [wiki: biorxiv-2023.09.11.557181](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2023.09.11.557181/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M04/imagined-subword-eeg-class-set-and-pair-selection.csv`](../../components/M04/imagined-subword-eeg-class-set-and-pair-selection.csv): M04 topic "imagined-subword-eeg-class-set-and-pair-selection", every candidate paper with its decision (5595 slot-filled, 75 pattern match, usual design in 25, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
