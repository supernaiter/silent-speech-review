# VocalMind: a Stereotactic EEG Dataset for Vocalized, Mimed, and Imagined Speech in Tonal Language

He T, Wei M, Wang R, Wang R, Du S, Cai S, Tao W, Li H. Scientific Data 12:657, 2025. [doi:10.1038/s41597-025-04741-2](https://doi.org/10.1038/s41597-025-04741-2)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued trials, each mode trained on its own | Cued trials |  | ● Standard (–) |
| M02 Teacher signal | Same item's vocalized spectrogram | Paired audio |  | ● Standard (–) |
| M03 Train / calibrate | One participant, six folds | Within participant |  | ● Standard (–) |
| M04 Use-time act | Vocalized, mimed, imagined Mandarin, sEEG | One condition per study, of 11 | 11 of 11 | ▲ Ahead (–) |
| M05 Sensing | Nine right-hemisphere shafts | Clinical sEEG |  | ● Standard (–) |
| M06 Decoding | Conv1D-BiGRU to mel; HiFi-GAN | Recurrent regression to mel |  | ● Standard (–) |
| M07 Runtime aids | None | None |  | – Not applicable (–) |
| M08 Output | Mel spectrogram and waveform | Spectrogram and waveform |  | ● Standard (–) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (–) |
| M10 Correction | Offline | Offline |  | – Not applicable (–) |
| M11 Eval reference | Same item's vocalized recording; DTW at scoring | Overt-trained, DTW at scoring, of 6 | 3 of 6 | ● Standard (–) |
| M12 Evaluation | Seen items; chance without values | Decoder-level null, of 6 | 4 of 6 | ✕ Not reported (–) |
| M13 Hardware & limits | Offline; data and code public | Clinical implant, offline |  | ● Standard (–) |

</details>

## Verdict

VocalMind is the first acoustic decoding of mimed and imagined Mandarin from intracranial recordings; on the shared measure, DTW correlation for imagined words, its about 0.79 (Fig. 5a) [[1]](#ref-1) is far above the nearest earlier sEEG result, 0.32 against chance 0.17 [[2]](#ref-2), under other language, vocabulary and training and without a chance value; today a [later] retraining on these recordings again scores imagined above vocalized speech (0.8326 against 0.8184) [[3]](#ref-3), and sentence identification by envelope rank is barely above chance for imagined speech (0.07, vocalized 0.59) [[4]](#ref-4). The recording design (M04) is ahead: none of 11 earlier Mandarin speech-production decoders recorded more than one condition or any non-overt speech intracranially, and none of 6 earlier acoustic decoders from non-overt speech covered both mimed and imagined speech (Appendix). The reference construction (M11) is standard. The evaluation (M12) is not reported where it matters, and this undoes the validation claims for mimed and imagined speech: every test item also occurs in training, the DTW and pitch scores do not separate imagined from vocalized speech, and the chance level has no value, although DTW alone lifts a resting-state control above zero [[5]](#ref-5).

## Against the field, component by component

### M04 Use-time action: vocalized, mimed and imagined Mandarin from sEEG

**Usual approach:** All 11 earlier Mandarin speech-production decoders record one condition: overt speech in 7, imagined in 3 (scalp EEG), silent articulation in 1; all 6 intracranial ones record overt speech, e.g. tonal syllables from ECoG [[6]](#ref-6) (Appendix).

**State of the art:** On these recordings, the [later] reanalysis (2026) ranks imagined and mimed sentence reconstructions only slightly above chance (0.07 and 0.06) [[4]](#ref-4).

Soroush et al. recorded overt, mouthed and imagined speech from 7 English-speaking sEEG participants but detected speech activity, without acoustic decoding [[7]](#ref-7); the earlier acoustic decoders cover covert [[5]](#ref-5), mimed [[8]](#ref-8), or whispered and imagined speech, the closest pairing [[2]](#ref-2), never mimed and imagined together (Appendix). Verdict: ahead by design, the first Mandarin intracranial set with both (Appendix), repeated across two item sets, 20 words and 100 sentences, in one participant with right-hemisphere shafts only (Methods).

### M11 Reference construction: the vocalized recording of the same item

**Usual approach:** Of 6 earlier acoustic decoders from non-overt speech, 3 train on overt speech and score the non-overt output after DTW to the overt recording [[5]](#ref-5), [[8]](#ref-8), [[2]](#ref-2); one trains against the spoken recording through DTW [[9]](#ref-9), one by protocol timing [[10]](#ref-10) (Appendix). Temporal alignment of target and trial is not stated here.

**State of the art:** Closest design: covert ECoG trained with the sentence audio placed by protocol timing (2024, prior) [[10]](#ref-10).

Verdict: standard: it departs from the overt-trained design but matches [[9]](#ref-9) and [[10]](#ref-10) in training non-overt trials on the item's vocalized audio, which rewards the item's template at the cued time.

### M12 Evaluation: seen items, DTW scores and an unreported chance level

**Usual approach:** Of 6 earlier acoustic decoders from non-overt speech, 4 test against a decoder-level null, and 2 pass acoustic output through the same DTW: resting-state reconstructions [[5]](#ref-5) and non-speech segments with chance 0.17 [[2]](#ref-2) (Appendix); Anumanchipalli et al. used a random-sentence DTW null for decoded kinematics [[8]](#ref-8).

**State of the art:** On these recordings, the [later] retraining (2026) gives DTW correlations of 0.8326 imagined and 0.8184 vocalized [[3]](#ref-3); the nearest prior notes that DTW correlations "are not directly comparable" to unwarped ones [[2]](#ref-2).

This undoes the claims that "essential temporal patterns in both mimed and imagined speech can be captured" and that "pitches in the speech are preserved" (Technical Validation). Each word test fold holds one sample of each of the 20 words and each sentence occurs twice, so every test item has repetitions in training<!--calc-->; Angrick et al. also scored words present in training [[2]](#ref-2). The DTW correlation for imagined words, about 0.79, equals that for vocalized words, and pitch correlation stays between about 0.92 and 0.94 in all modes (Fig. 5a), so neither score separates speaking from imagining. The chance level, from retraining on time-swapped audio, is reported only as "all metrics outperformed the chance level", with no value and no item-mismatched control. Unwarped imagined sentences, about 0.61, equal mimed ones, about 0.60 (Fig. 5b), which fits cue-locked speech-versus-silence timing; Verwoert et al. found speech versus silence to drive such correlations even for vocalized speech [[11]](#ref-11)<!--calc-->. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued trials, each mode trained on its own | Cued trials | – | standard |
| M02 Training-only supervision | Same item's vocalized spectrogram | Paired audio | – | standard |
| M03 Training and adaptation | One participant, six folds | Within participant | – | standard |
| M04 Use-time action | Vocalized, mimed, imagined Mandarin, sEEG | One condition per study, of 11 (11) | [[4]](#ref-4) (2026): 0.07 imagined, 0.06 mimed | ahead |
| M05 Sensors | Nine right-hemisphere shafts | Clinical sEEG | – | standard |
| M06 Processing and decoding | Conv1D-BiGRU to mel; HiFi-GAN | Recurrent regression to mel | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Mel spectrogram and waveform | Spectrogram and waveform | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Same item's vocalized recording; DTW at scoring | Overt-trained, DTW at scoring, of 6 (3) | – | standard |
| M12 Evaluation | Seen items; chance without values | Decoder-level null, of 6 (4) | [[3]](#ref-3) (2026): DTW r 0.8326 imagined, 0.8184 vocalized | not reported |
| M13 Device and cost | Offline; data and code public | Clinical implant, offline | – | standard |

## Where the claims outrun the evidence

- That "some samples are intelligible and understandable" (Technical Validation) rests on inspection; the earlier Mandarin ECoG synthesis had listeners identify tones at 81.7 to 92.3% [[6]](#ref-6). No tone or word identification is reported.

## What the field needs next

- M12: score non-overt output against a different item's vocalized reference through the same DTW, and against inter-trial segments, as [[5]](#ref-5) and [[2]](#ref-2) did.
- M12 and M04: hold out whole sentences so that test items are unseen.
- M04: monitor articulators during imagined trials.

## Questions for the authors

- What were the chance values per metric and mode, and was DTW applied to the null outputs?
- Which hemisphere is language-dominant in the participant?

## Appendix: literature search

Dating: article published 2025-04-19 (received 2024-11-18), no preprint; the data record was first deposited on 2024-11-07 without the baseline, so the window follows the article: prior before 2024-10-19, [concurrent] to 2025-10-19, [later] after. With the data date, the cutoff moves to 2024-05-07; no verdict changes, as all Mandarin studies in between record overt speech.

**M04, mandarin-intracranial-non-overt-speech-production.** Inclusion rule: decoders run on scalp EEG, MEG, ECoG, sEEG or intracortical recordings made while people produce Mandarin speech units overtly, silently or in imagery (a dataset paper counts when it reports a decoding check); perception, silent reading, reviews, handwriting decoders, analyses without a decoder and reuse of another group's data excluded; versions count once. Counts: 5,595 slot-filled unique studies; 183 keyword matches (unique), screened with their versions and two cited studies outside the collection; 11 prior studies, each labelled by recording type and condition (confirmed): one condition 11 of 11 (overt 7, imagined 3, silent 1), intracranial 6, intracranial non-overt 0. Across languages, the M11 population below: mimed and imagined acoustic decoding in one participant 0 of 6; three-mode sEEG without acoustic decoding [[7]](#ref-7). Read in full: [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8), [[5]](#ref-5); state of the art [[4]](#ref-4). Known-item recall: 1.0 (1 of 1 Mandarin decoder cited by the target). Recall sample: a main-text search for Mandarin near intracranial and non-overt terms returned 78 records; no prior intracranial non-overt Mandarin decoder among them.

**M11, imagined-speech-acoustic-reference.** Inclusion rule: acoustic synthesis from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) during imagined, covert or mimed speech; overt-only synthesizers, attempted speech by paralysed participants, perception, text or class decoders, analyses and data sets excluded; prior before 2024-10. Counts: 234 slot-filled; 179 keyword matches (unique); 6 prior studies, designs checked in text (confirmed): overt-trained with DTW at scoring 3 of 6, DTW target in training 1 of 6 [[9]](#ref-9), protocol timing 1 of 6 [[10]](#ref-10), not stated 1 of 6.

**M12, neural-speech-synthesis-null-reference.** Inclusion rule: the M11 population; design compared: a decoder-level null, and a null passed through the same DTW on acoustic output. Counts: 6,960 slot-filled; 179 keyword matches (unique); 6 prior studies (confirmed): decoder-level null 4 of 6, DTW-matched acoustic null 2 of 6 (a random-sentence DTW null for kinematics in [[8]](#ref-8)). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[8]](#ref-8), [[11]](#ref-11); state of the art [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>He, T., Wei, M., Wang, R., Wang, R., Du, S., Cai, S., et al. “VocalMind: a Stereotactic EEG Dataset for Vocalized, Mimed, and Imagined Speech in Tonal Language.” *Scientific Data*, 2025, 12, 657. doi:[10.1038/s41597-025-04741-2](https://doi.org/10.1038/s41597-025-04741-2). Target. Published 2025-04-19 (received 2024-11-18, accepted 2025-02-28). [wiki: doi-10.1038-s41597-025-04741-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-025-04741-2/article.md) [wiki: pmc-12009324-vocalmind](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12009324-vocalmind/article.md) [wiki: pmc12009324_vocalmind](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc12009324_vocalmind/article.md) [wiki: nemar-251-vocalmind](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/nemar-251-vocalmind/article.md)
2. <a id="ref-2"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
3. <a id="ref-3"></a>Maghsoudi, M., Mishra, A. “Mechanistic Interpretability of Brain-to-Speech Models Across Speech Modes.” *arXiv preprint*, 2026. arXiv:[2602.01247](https://arxiv.org/abs/2602.01247). Later; retrains the VocalMind baseline on the VocalMind recordings. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mechanistic-interpretability-of-brain-to-speech-models-across-speech-modes) [wiki: arxiv-2602-01247-mechint](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602-01247-mechint/article.md) [wiki: arxiv-2602.01247](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.01247/article.md) [wiki: arxiv-2602.01247-mib2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.01247-mib2s/article.md)
4. <a id="ref-4"></a>Maghsoudi, M., Chillale, R., Shamma, S. A. “Relating the Neural Representations of Vocalized, Mimed, and Imagined Speech.” *arXiv preprint*, 2026. arXiv:[2602.22597](https://arxiv.org/abs/2602.22597). Later; reanalysis of the VocalMind recordings. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/relating-the-neural-representations-of-vocalized-mimed-and-imagined-speech) [wiki: arxiv-2602-22597-vmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602-22597-vmi/article.md) [wiki: arxiv-2602.22597](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.22597/article.md) [wiki: arxiv-2602.22597-vmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.22597-vmi/article.md) [wiki: isca-maghsoudi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-maghsoudi26_interspeech/article.md)
5. <a id="ref-5"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md) [wiki: pmc-4034498-overtcovert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-overtcovert/article.md) [wiki: pmc-4034498-spectemp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-spectemp/article.md)
6. <a id="ref-6"></a>Liu, Y., Zhao, Z., Xu, M., Yu, H., Zhu, Y., Zhang, J., et al. “Decoding and synthesizing tonal language speech from brain activity.” *Science Advances*, 2023, 9(23), eadh0478. doi:[10.1126/sciadv.adh0478](https://doi.org/10.1126/sciadv.adh0478). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-and-synthesizing-tonal-language-speech-from-brain-activity) [wiki: doi-10.1126-sciadv.adh0478](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adh0478/article.md) [wiki: pmc-10256166-tonal-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonal-synth/article.md) [wiki: pmc-10256166-tonaldecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonaldecode/article.md)
7. <a id="ref-7"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The nested hierarchy of overt, mouthed, and imagined speech activity evident in intracranial recordings.” *NeuroImage*, 2023, 269, 119913. doi:[10.1016/j.neuroimage.2023.119913](https://doi.org/10.1016/j.neuroimage.2023.119913). Prior (bioRxiv 2022-08; NeuroImage 2023). [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
8. <a id="ref-8"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568(7753), 493-498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md) [wiki: pmc-9714519-speechsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9714519-speechsynth/article.md)
9. <a id="ref-9"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030-6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech) [wiki: arxiv-2301-07173-neurotalk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301-07173-neurotalk/article.md) [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md) [wiki: doi-10.1609-aaai.v37i5.25745](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v37i5.25745/article.md)
10. <a id="ref-10"></a>Komeiji, S., Shigemi, K., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., et al. “Speech Synthesis from Electrocorticography during Imagined Speech Using a Transformer-Based Decoder and a Pretrained Vocoder.” *bioRxiv*, 2024. doi:[10.1101/2024.08.21.608927](https://doi.org/10.1101/2024.08.21.608927). Prior. [wiki: doi-10.1101-2024.08.21.608927](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.21.608927/article.md)
11. <a id="ref-11"></a>Verwoert, M., Ottenhoff, M. C., Goulis, S., Colon, A. J., Wagner, L., Tousseyn, S., et al. “Dataset of Speech Production in intracranial Electroencephalography.” *Scientific Data*, 2022, 9, 434. doi:[10.1038/s41597-022-01542-9](https://doi.org/10.1038/s41597-022-01542-9). Prior. [wiki: doi-10.1038-s41597-022-01542-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01542-9/article.md) [wiki: doi-10.1101-2022.04.05.487183](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.04.05.487183/article.md) [wiki: pmc-9307753-spproddata](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9307753-spproddata/article.md)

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
- [`components/M04/mandarin-intracranial-non-overt-speech-production.csv`](../../components/M04/mandarin-intracranial-non-overt-speech-production.csv): M04 topic "mandarin-intracranial-non-overt-speech-production", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M11/imagined-speech-acoustic-reference.csv`](../../components/M11/imagined-speech-acoustic-reference.csv): M11 topic "imagined-speech-acoustic-reference", every candidate paper with its decision (234 slot-filled, 179 pattern match, usual design in 3, 3 read in full)
- [`components/M12/neural-speech-synthesis-null-reference.csv`](../../components/M12/neural-speech-synthesis-null-reference.csv): M12 topic "neural-speech-synthesis-null-reference", every candidate paper with its decision (6960 slot-filled, 179 pattern match, usual design in 9, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
