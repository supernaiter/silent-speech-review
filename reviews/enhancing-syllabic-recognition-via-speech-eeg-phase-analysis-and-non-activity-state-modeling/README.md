# Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling

Rini Sharon, Hema Murthy. Interspeech 2025, pp. 2910–2914, 2025. [doi:10.21437/Interspeech.2025-1725](https://doi.org/10.21437/Interspeech.2025-1725)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Hear, imagine and speak each prompt; DS2 listen, internalise, repeat | Cued imagery trials, often with an overt phase |  | ● Standard (Multi-phase protocol of both datasets.) |
| M02 Teacher signal | Spoken and articulation (DS1) or listening and spoken (DS2) phase EEG as support phases in training | Class labels only |  | ● Standard (Support-phase training taken from the authors' earlier multi-phase work.) |
| M03 Train / calibrate | Per-dataset GMM-HMM/DNN training; partition ambiguous | Per-participant or leave-one-subject-out models |  | ✕ Not reported (Sec. 2 says only per subject and across sessions.) |
| M04 Use-time act | Imagined KARA ONE prompts (14 participants); imagined sentences (DS2, 9 participants) | Small closed sets of imagined prompts |  | ● Standard (Two existing datasets.) |
| M05 Sensing | 64-channel cap, 10 channels kept; 128-channel net, 36 kept | Wet-gel caps with a speech-area channel subset |  | ● Standard (Channel subsets fixed in advance.) |
| M06 Decoding | WMCnet features; GMM-HMM/DNN with non-activity labels; EEG silence detector | Whole imagery or stimulus window labelled with its prompt | 9 of 9 | ● Standard (Non-activity states used by the same authors in 2020.) |
| M07 Runtime aids | None | None |  | – Not applicable (No lexicon or language model.) |
| M08 Output | Syllabic unit label | Class label |  | ● Standard (Offline unit labels.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No user-facing output.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No correction loop.) |
| M11 Eval reference | Flat start and template matching for imagined phase; labels propagated across phases | Cue-locked windows or labels copied from a paired overt or heard phase |  | ● Standard (Alignment refinement not checked against an independent timing reference.) |
| M12 Evaluation | Accuracy shown only as bars; class count and chance not stated; partition ambiguous | Accuracy with a stated partition and chance level |  | ✕ Not reported (Abstract and Sec. 4.2 disagree on which dataset gains more.) |
| M13 Hardware & limits | Offline | Offline |  | – Not applicable (No device or latency claim.) |

</details>

## Verdict

The headline, about 33% syllabic-unit accuracy on KARA ONE and about 22% on the authors' continuous-speech set from the imagined phase alone (Fig. 3) [[1]](#ref-1), is below the 35.82% the same authors reported in 2020 for the 11 KARA ONE prompts on unseen subjects with non-activity labels already in place [[2]](#ref-2), although the class count and partition here are not stated; on the continuous set the closest prior is the authors' 2025 multi-phase paper on 25 units [[3]](#ref-3), and no later study reports the measure. The one changed component, non-activity states in the decoder labels (M06), is standard: the authors placed non-activity labels around the imagery region on KARA ONE in 2020 [[2]](#ref-2), which the paper does not cite, and modelled beginning, between-unit and end silence states with an EEG activity detector the same year [[4]](#ref-4). The claimed gain conflicts with itself: 1.8 points for continuous and 1.15 for isolated speech in the Abstract, 1.47 and 2.13 in Sec. 4.2, so the Introduction's claim that continuous speech benefits most is contradicted by Sec. 4.2. Sec. 4.2 gives SDs of 0.7 and 0.25 without saying what they run over, and its means are not reproduced by the Fig. 3 bars (about 0.6 to 1.9 points per pair), so the size of the gain is uncertain.

## Against the field, component by component

### M06 Decoder labels: non-activity states inside the trial

**Usual approach:** 9 of 12 classified earlier speech-EEG decoders (Appendix) label the whole imagery or stimulus window with its prompt, such as the 5-s imagined state on KARA ONE [[5]](#ref-5); 1 adds rest as a trial-level class; 2, both by the present authors, split the trial into activity and non-activity states [[2]](#ref-2), [[4]](#ref-4). The paper adds such classes, an EEG silence detector and label propagation across phases (Sec. 3.2).

**State of the art:** the 2020 Interspeech decoder, on 128-channel heard EEG within session, reports 43.8% with plain unit labels, 45.6% with a non-speech state and 49.4% with a hierarchical activity detector [[4]](#ref-4); on KARA ONE the 2020 multi-phase decoder with non-activity labels reached 35.82% on 11 prompts, leave-one-subject-out [[2]](#ref-2).

The paper presents the state as its first contribution (Sec. 1). It credits its silence detector to its reference 16, whose authors, title and locator match no publication but whose first author, year and topic fit the Interspeech 2020 paper (Appendix). The with-and-without comparison is label-matched, with the same data, features and classifier (Fig. 3); but the "without" side drops a component the authors' 2020 KARA ONE pipeline already had [[2]](#ref-2). The gains, 1.47 and 2.13 points (Sec. 4.2), match the 1.8-point gain of a plain non-speech label in 2020 and fall below the 5.6 points of the 2020 hierarchical detector in the same condition [[4]](#ref-4)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Hear, imagine and speak each prompt; DS2 listen, internalise, repeat | Cued imagery trials, often with an overt phase | – | standard |
| M02 Training-only supervision | Spoken and articulation (DS1) or listening and spoken (DS2) phase EEG as support phases in training | Class labels only | – | standard |
| M03 Training and adaptation | Per-dataset GMM-HMM/DNN training; partition ambiguous | Per-participant or leave-one-subject-out models | – | not reported |
| M04 Use-time action | Imagined KARA ONE prompts (14 participants); imagined sentences (DS2, 9 participants) | Small closed sets of imagined prompts | – | standard |
| M05 Sensors | 64-channel cap, 10 channels kept; 128-channel net, 36 kept | Wet-gel caps with a speech-area channel subset | – | standard |
| M06 Processing and decoding | WMCnet features; GMM-HMM/DNN with non-activity labels; EEG silence detector | Whole imagery or stimulus window labelled with its prompt (9) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Syllabic unit label | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Flat start and template matching for imagined phase; labels propagated across phases | Cue-locked windows or labels copied from a paired overt or heard phase | – | standard |
| M12 Evaluation | Accuracy shown only as bars; class count and chance not stated; partition ambiguous | Accuracy with a stated partition and chance level | – | not reported |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- Gains are reported three ways: Abstract and Conclusion, 1.8 points continuous and 1.15 isolated; Sec. 4.2, 2.13 (SD 0.7) for isolated DS1 and 1.47 (SD 0.25) for continuous DS2, averaging 1.8; Fig. 3, about 0.6 to 1.9 points per bar pair. The Abstract's 1.8 equals the Sec. 4.2 average of both datasets<!--calc-->.
- Class count and chance level are not stated, and the partition is ambiguous: Sec. 2 says only that metrics were assessed per subject and across sessions.
- The higher BEST-ALL bars decode with all support phases (Fig. 3 caption), including production EEG the authors call dominated by muscle artefacts (Sec. 4.1).
- The "systematic evaluation" offered as a first (Sec. 1) is new only as one paper covering both data types (Appendix).
- Reference 12, the baseline called state of the art (Sec. 3), carries the article number of an unrelated Signal Processing article [[6]](#ref-6); the work matching its description and 18.2% figure is the authors' 2025 journal paper [[3]](#ref-3). Reference 18 gives arXiv:2501.04844 with an author list and title that do not match the work [[7]](#ref-7). Six further references (5, 10, 13, 14, 16, 25) match no publication (Appendix).
- Sec. 4.3 gives mean imagination durations of 2.1 s (female) and 2.5 s (male), while Fig. 2 places female points at about 2.6 to 3.7 s and male points at about 3.7 to 4.9 s on an axis labelled "Avg time to perceive".

## What the field needs next

- M06: compare the non-activity labels with the 2020 hierarchical activity detector [[4]](#ref-4) on the same KARA ONE partition.
- M12: report class count, chance level, partition and per-subject accuracies, so the measure can be compared with 11-prompt KARA ONE results.
- M11: check the imagined-phase boundaries against the completion click recorded in DS2 (Sec. 2.2).

## Questions for the authors

- How many syllabic classes do DS1 and DS2 have, and what is chance?
- Were the Fig. 3 accuracies obtained within subject, across sessions or on unseen subjects?
- Which gains are correct: 1.8 continuous and 1.15 isolated (Abstract), or 1.47 continuous and 2.13 isolated (Sec. 4.2)?
- Is reference 16 the Interspeech 2020 paper?
- Does the "without NA" baseline omit the non-activity labels used in the 2020 KARA ONE pipeline?
- Over what are the SDs of Sec. 4.2 computed?

## Appendix: literature search

**M06 speech-eeg-non-activity-state-labels: non-activity or silence states inside the trial in speech-EEG unit decoders.** Inclusion rule: scalp-EEG decoders of speech units (imagined, heard or spoken) first public before 2025-02 (target first public 2025-08; [concurrent] 2025-02 to 2026-02), taken from every KARA ONE decoder in the collection (keyword matches for KARA ONE or Zhao and Rudzicz), the authors' own earlier speech-EEG decoders, and every EEG speech decoder the target cites; reviews, dataset papers, intracranial and EMG studies and neurophysiology without a decoder are excluded; versions merged by title.

- Collection counts: this component recorded in 7,345 unique studies (slot-filled); keyword matches 16 unique for KARA ONE and 2 keyword matches in the paper texts for within-trial silence or non-activity states (both records of the target).
- Population: 17 prior studies; 12 classified by their methods, 5 unclassified (Zhao and Rudzicz 2015, Hernandez-Galvan et al. 2023 and the authors' ICASSP 2019 and IEEE Access 2020 papers, with no source text available; the 2025 IEEE Open Journal of Signal Processing paper [[3]](#ref-3), abstract only).
- Design counts (of 12 classified): whole imagery or stimulus window labelled with its prompt, 9 (Saha et al. 2019, two papers; Panachakel et al. 2019 and 2020 [[5]](#ref-5); Rahimipour Anaraki et al. 2020; Clayton et al. 2020; Rusnac et al. 2022; Carvalho et al. 2024; Lee et al. 2025, a sequence model whose only non-target symbol is the CTC blank token [[7]](#ref-7)); rest as a separate trial-level class, 1 (Singh and Gumaste 2020); non-activity states inside the trial, 2 (Sharon and Murthy 2020, both [[2]](#ref-2), [[4]](#ref-4)).
- Keyword matches (main text) for silence, non-speech, non-activity, voice activity and rest were read at the matching passage in all 12 classified texts. Known-item recall of the KARA ONE and keyword searches: 0.5, 1 of 2 (the Interspeech 2020 decoder [[4]](#ref-4) was added from the authors' own earlier work).
- Read at the passages holding the cited designs and values: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7); abstract of [[3]](#ref-3).
- Target references 5, 10, 13, 14, 16 and 25 match no indexed publication by title and locator; reference 16 (first author Sharon, 2020, a title beginning "Sound", cited for EEG voice activity detection) fits Sharon and Murthy 2020 [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sharon, R., Murthy, H. “Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling.” *Interspeech 2025*, 2025, 2910–2914. doi:[10.21437/Interspeech.2025-1725](https://doi.org/10.21437/Interspeech.2025-1725). Target [wiki: isca-sharon25-syllabic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharon25-syllabic/article.md) [wiki: isca-sharon25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharon25_interspeech/article.md)
2. <a id="ref-2"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *Workshop on Speech, Music and Mind (SMM 2020)*, 2020. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)
3. <a id="ref-3"></a>Sharon, R., Sur, M., Murthy, H. “Harnessing the Multi-Phasal Nature of Speech-EEG for Enhancing Imagined Speech Recognition.” *IEEE Open Journal of Signal Processing*, 2025, 6, 78–88. doi:[10.1109/OJSP.2025.3528368](https://doi.org/10.1109/OJSP.2025.3528368).
4. <a id="ref-4"></a>Sharon, R. A., Murthy, H. A. “The “Sound of Silence” in EEG — Cognitive voice activity detection.” *Interspeech 2020*, 2020, 2767–2771. doi:[10.21437/Interspeech.2020-2383](https://doi.org/10.21437/Interspeech.2020-2383). arXiv:[2010.05497](https://arxiv.org/abs/2010.05497). [wiki: isca-sharon20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharon20_interspeech/article.md) [wiki: arxiv-2010.05497](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.05497/article.md)
5. <a id="ref-5"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “Decoding Imagined Speech using Wavelet Features and Deep Neural Networks.” *2019 IEEE 16th India Council International Conference (INDICON)*, 2019. doi:[10.1109/INDICON47234.2019.9028925](https://doi.org/10.1109/INDICON47234.2019.9028925). arXiv:[2003.10433](https://arxiv.org/abs/2003.10433). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks) [wiki: arxiv-2003.10433](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.10433/article.md)
6. <a id="ref-6"></a>Darawsheh, H. Y., Tarczynski, A. “Antithetical stratified sampling estimator for filtering signals with discontinuities.” *Signal Processing*, 2021, 181, 107910. doi:[10.1016/j.sigpro.2020.107910](https://doi.org/10.1016/j.sigpro.2020.107910).
7. <a id="ref-7"></a>Lee, J., Feng, T., Kommineni, A., Kadiri, S. R., Narayanan, S. “Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction.” *ICASSP 2025 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2025, 1–5. doi:[10.1109/ICASSP49660.2025.10887915](https://doi.org/10.1109/ICASSP49660.2025.10887915). arXiv:[2501.04844](https://arxiv.org/abs/2501.04844). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction) [wiki: arxiv-2501.04844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04844/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/speech-eeg-non-activity-state-labels.csv`](../../components/M06/speech-eeg-non-activity-state-labels.csv): M06 topic "speech-eeg-non-activity-state-labels", every candidate paper with its decision (7345 slot-filled, 16 pattern match, usual design in 9, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
