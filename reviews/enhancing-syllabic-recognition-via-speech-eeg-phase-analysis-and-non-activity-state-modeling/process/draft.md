# Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling

Rini Sharon, Hema Murthy. Interspeech 2025, pp. 2910–2914, 2025. [doi:10.21437/Interspeech.2025-1725](https://doi.org/10.21437/Interspeech.2025-1725)

## Verdict

The headline, about 33% syllabic-unit accuracy on KARA ONE and about 22% on the authors' continuous-speech set from the imagined phase alone (Fig. 3) [[1]](#ref-1), shares no measure with other work because the class count and partition are not stated; the closest earlier figure, 35.82% for the 11 KARA ONE prompts on unseen subjects, came from the same authors' 2020 decoder, which already used non-activity labels [[2]](#ref-2), and no later study reports the measure. The one changed component, non-activity states in the decoder labels (M06), is standard: the authors placed non-activity labels around the imagery region on KARA ONE in 2020 [[2]](#ref-2) and modelled beginning, between-unit and end silence states with an EEG activity detector the same year [[3]](#ref-3), and cite neither. The claimed gain conflicts with itself: 1.8 points for continuous and 1.15 for isolated speech in the Abstract, 1.47 and 2.13 in Sec. 4.2, so the Introduction's claim that continuous speech benefits most is contradicted by Sec. 4.2. With no class count, chance level, partition or repeated runs (Sec. 2; Sec. 4.2), a gain of one to two points is not separated from run variation.

## Against the field, component by component

### M06 Decoder labels: non-activity states inside the trial

**Usual approach:** 9 of 12 classified earlier speech-EEG decoders (Appendix) label the whole imagery window with its prompt, such as the 5-s imagined state on KARA ONE [[4]](#ref-4); 1 adds rest as a trial-level class; 2, both by the present authors, split the trial into activity and non-activity states [[2]](#ref-2), [[3]](#ref-3). The paper adds non-activity classes around and between syllables, an EEG silence detector for the continuous set and label propagation across phases (Sec. 3.2).

**State of the art:** the 2020 Interspeech decoder, on 128-channel heard EEG within session, reports 43.8% with plain unit labels, 45.6% with a non-speech state and 49.4% with a hierarchical activity detector [[3]](#ref-3); on KARA ONE the 2020 multi-phase decoder with non-activity labels reached 35.82% on 11 prompts, leave-one-subject-out [[2]](#ref-2).

The paper presents the state as its first contribution (Sec. 1) and credits the silence detector to its reference 16, not to either 2020 paper. The with-and-without comparison is label-matched, with the same data, features and classifier (Fig. 3); but the "without" side drops a component the authors' 2020 KARA ONE pipeline already had [[2]](#ref-2). The gains, 1.47 and 2.13 points (Sec. 4.2), match the 1.8-point gain of a plain non-speech label in 2020 and fall below the 7.8 points of the 2020 hierarchical detector [[3]](#ref-3)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Hear, imagine and speak each prompt; DS2 listen, internalise, repeat | Cued imagery trials, often with an overt phase | – | standard |
| M02 Training-only supervision | Spoken- and articulation-phase EEG as support phases in training | Class labels only | – | standard |
| M03 Training and adaptation | Per-dataset GMM-HMM/DNN training; partition not stated | Per-participant or leave-one-subject-out models | – | not reported |
| M04 Use-time action | Imagined KARA ONE prompts (14 participants); imagined sentences (DS2, 9 participants) | Small closed sets of imagined prompts | – | standard |
| M05 Sensors | 64-channel cap, 10 channels kept; 128-channel net, 36 kept | Wet-gel caps with a speech-area channel subset | – | standard |
| M06 Processing and decoding | WMCnet features; GMM-HMM/DNN with non-activity labels; EEG silence detector | Whole imagery window labelled with its prompt (9 of 12) (9) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Syllabic unit label | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Flat start and template matching for imagined phase; labels propagated across phases | Cue-locked windows or labels copied from a paired overt or heard phase | – | standard |
| M12 Evaluation | Accuracy shown only as bars; class count, chance, partition not stated | Accuracy with a stated partition and chance level | – | not reported |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- Gains are reported three ways: Abstract and Conclusion, 1.8 points continuous and 1.15 isolated; Sec. 4.2, 2.13 (SD 0.7) for isolated DS1 and 1.47 (SD 0.25) for continuous DS2; Fig. 3, about 0.6 to 1.9 points per bar pair.
- The number of syllabic classes, chance level, partition and what the SDs run over are not stated (Sec. 2; Sec. 4.2).
- The higher BEST-ALL bars decode with all support phases (Fig. 3 caption), including production EEG the authors describe as dominated by low-frequency muscle artefacts (Sec. 4.1); only BEST-I is imagined-speech decoding.
- The claim of a "systematic evaluation" across continuous and isolated speech offered as a first (Sec. 1) holds only as one paper covering both; the authors evaluated phrase-level EEG [[3]](#ref-3) and isolated KARA ONE prompts [[2]](#ref-2) in 2020 (Appendix).
- Reference 12, the baseline called state of the art (Sec. 3), carries the volume and article number of an unrelated Signal Processing article [[5]](#ref-5); the work matching its description and 18.2% figure is the authors' 2025 journal paper [[6]](#ref-6). Reference 18 gives arXiv:2501.04844 with an author list that does not match the arXiv record [[7]](#ref-7).

## What the field needs next

- M06: compare the non-activity labels with the 2020 hierarchical activity detector [[3]](#ref-3) on the same KARA ONE partition, so the larger 2020 gain is tested on isolated imagined speech.
- M12: report class count, chance level, partition, per-subject accuracies and repeated runs for the syllabic-unit measure, so that it can be compared with 11-prompt KARA ONE results.
- M11: check the flat-start and template-matched imagined-phase boundaries against an independent timing reference, such as the completion click recorded in DS2 (Sec. 2.2).

## Questions for the authors

- How many syllabic classes do DS1 and DS2 have, and what is chance?
- Were the Fig. 3 accuracies obtained within subject, across sessions or on unseen subjects?
- Which gains are correct: 1.8 continuous and 1.15 isolated (Abstract), or 1.47 continuous and 2.13 isolated (Sec. 4.2)?
- Does the "without NA" baseline omit the non-activity labels used in the 2020 KARA ONE pipeline?
- Over what units (subjects, sessions, phases) are the SDs of Sec. 4.2 computed?

## Appendix: literature search

**M06 speech-eeg-non-activity-state-labels: non-activity or silence states inside the trial in speech-EEG unit decoders.** Inclusion rule: scalp-EEG decoders of speech units (imagined, heard or spoken) first public before 2025-02 (target first public 2025-08; [concurrent] 2025-02 to 2026-02), taken from every KARA ONE decoder in the collection (keyword matches for KARA ONE or Zhao and Rudzicz), the authors' own earlier speech-EEG decoders, and every EEG speech decoder the target cites; reviews, dataset papers, intracranial and EMG studies and neurophysiology without a decoder are excluded; versions merged by title.

- Collection counts: this component recorded in 7,345 unique studies (slot-filled); keyword matches 16 unique for KARA ONE and 2 full-text matches for within-trial silence or non-activity states (both records of the target).
- Population: 17 prior studies; 12 classified from their methods, 5 unclassified (Zhao and Rudzicz 2015 and Hernandez-Galvan et al. 2023 without text in the collection; the authors' ICASSP 2019 and IEEE Access 2020 papers without text; the 2025 IEEE Open Journal of Signal Processing paper [[6]](#ref-6), abstract only).
- Design counts (of 12 classified): whole imagery or stimulus window labelled with its prompt, 9 (Saha et al. 2019, two papers; Panachakel et al. 2019 and 2020 [[4]](#ref-4); Rahimipour Anaraki et al. 2020; Clayton et al. 2020; Rusnac et al. 2022; Carvalho et al. 2024; Lee et al. 2025 with a CTC blank token only [[7]](#ref-7)); rest as a separate trial-level class, 1 (Singh and Gumaste 2020); non-activity states inside the trial, 2 (Sharon and Murthy 2020, both [[2]](#ref-2), [[3]](#ref-3)).
- Keyword matches (main text) for silence, non-speech, non-activity, voice activity and rest were read at the matching passage in all 12 classified texts. Known-item recall of the KARA ONE and full-text search: 0.5, 1 of 2 (the Interspeech 2020 decoder [[3]](#ref-3) was added from the authors' own earlier work).
- Read at the passages holding the cited designs and values: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7); abstract of [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [enhancing-syllabic-recognition-via-speech-eeg-phase-analysis-and-non-activity-state-modeling.bib](enhancing-syllabic-recognition-via-speech-eeg-phase-analysis-and-non-activity-state-modeling.bib).

1. <a id="ref-1"></a>Sharon, R., Murthy, H. “Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling.” *Interspeech 2025*, 2025, 2910–2914. doi:[10.21437/Interspeech.2025-1725](https://doi.org/10.21437/Interspeech.2025-1725). Target [wiki: isca-sharon25-syllabic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharon25-syllabic/article.md) [wiki: isca-sharon25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharon25_interspeech/article.md)
2. <a id="ref-2"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *Workshop on Speech, Music and Mind (SMM 2020)*, 2020. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)
3. <a id="ref-3"></a>Sharon, R. A., Murthy, H. A. “The “Sound of Silence” in EEG — Cognitive voice activity detection.” *Interspeech 2020*, 2020, 2767–2771. doi:[10.21437/Interspeech.2020-2383](https://doi.org/10.21437/Interspeech.2020-2383). arXiv:[2010.05497](https://arxiv.org/abs/2010.05497). [wiki: isca-sharon20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharon20_interspeech/article.md) [wiki: arxiv-2010.05497](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.05497/article.md)
4. <a id="ref-4"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “Decoding Imagined Speech using Wavelet Features and Deep Neural Networks.” *2019 IEEE 16th India Council International Conference (INDICON)*, 2019. doi:[10.1109/INDICON47234.2019.9028925](https://doi.org/10.1109/INDICON47234.2019.9028925). arXiv:[2003.10433](https://arxiv.org/abs/2003.10433). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks) [wiki: arxiv-2003.10433](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.10433/article.md)
5. <a id="ref-5"></a>Darawsheh, H. Y., Tarczynski, A. “Antithetical stratified sampling estimator for filtering signals with discontinuities.” *Signal Processing*, 2021, 180, 107910. doi:[10.1016/j.sigpro.2020.107910](https://doi.org/10.1016/j.sigpro.2020.107910).
6. <a id="ref-6"></a>Sharon, R., Sur, M., Murthy, H. “Harnessing the Multi-Phasal Nature of Speech-EEG for Enhancing Imagined Speech Recognition.” *IEEE Open Journal of Signal Processing*, 2025, 6, 78–88. doi:[10.1109/OJSP.2025.3528368](https://doi.org/10.1109/OJSP.2025.3528368).
7. <a id="ref-7"></a>Lee, J., Feng, T., Kommineni, A., Kadiri, S. R., Narayanan, S. “Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction.” *arXiv preprint*, 2025. arXiv:[2501.04844](https://arxiv.org/abs/2501.04844). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction) [wiki: arxiv-2501.04844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04844/article.md)
