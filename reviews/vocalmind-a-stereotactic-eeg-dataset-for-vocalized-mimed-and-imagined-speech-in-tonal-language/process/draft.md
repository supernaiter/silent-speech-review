# VocalMind: a Stereotactic EEG Dataset for Vocalized, Mimed, and Imagined Speech in Tonal Language

He T, Wei M, Wang R, Wang R, Du S, Cai S, Tao W, Li H. Scientific Data 12:657, 2025. [doi:10.1038/s41597-025-04741-2](https://doi.org/10.1038/s41597-025-04741-2)

## Verdict

The baseline's headline, a DTW correlation of about 0.79 for imagined words in one participant (Fig. 5a) [[1]](#ref-1), shares no measure with earlier work and has no chance value; the nearest earlier sEEG result was 0.32 for imagined words against a chance of 0.17 [[2]](#ref-2), and today the only later analysis of these recordings finds its imagined and mimed sentence reconstructions barely sentence-specific (area above chance 0.07 and 0.06, vocalized 0.59) [[3]](#ref-3). The recording design (M04) is ahead: none of 11 earlier Mandarin speech-production decoders recorded more than one condition or any non-overt speech intracranially, and none of 6 earlier acoustic decoders from non-overt speech covered both mimed and imagined speech (Appendix). The reference construction (M11) is standard. The evaluation (M12) is behind and undoes the validation claims for mimed and imagined speech: every test item also occurs in training, the DTW and pitch scores do not separate imagined from vocalized speech, and the chance level has no value, although DTW alone lifts a resting-state control above zero [[4]](#ref-4).

## Against the field, component by component

### M04 Use-time action: vocalized, mimed and imagined Mandarin from sEEG

**Usual approach:** All 11 earlier Mandarin speech-production decoders record one condition: overt speech in 7, imagined in 3 (scalp EEG), silent articulation in 1; all 6 intracranial ones record overt speech, e.g. tonal syllables from ECoG [[5]](#ref-5) (Appendix).

**State of the art:** On these recordings, the [later] reanalysis (2026) ranks imagined and mimed sentence reconstructions only slightly above chance (0.07 and 0.06) [[3]](#ref-3).

Soroush et al. recorded overt, mouthed and imagined speech from 7 English-speaking sEEG participants but detected speech activity, without acoustic decoding [[6]](#ref-6); the earlier acoustic decoders cover covert [[4]](#ref-4), mimed [[7]](#ref-7), or whispered and imagined speech [[2]](#ref-2), never mimed and imagined together (Appendix). Verdict: ahead by design, the first Mandarin intracranial set with both, at word and sentence level (Appendix). It is narrow: one participant, nine right-hemisphere shafts, no stated language dominance (Methods).

### M11 Reference construction: the vocalized recording of the same item

**Usual approach:** Of 6 earlier acoustic decoders from non-overt speech, 3 train on overt speech and score the non-overt output after DTW to the overt recording [[4]](#ref-4), [[7]](#ref-7), [[2]](#ref-2); one trains against the spoken recording through DTW [[8]](#ref-8), one by protocol timing [[9]](#ref-9) (Appendix). Here each mode is trained on its own trials with the same item's vocalized spectrogram as target, aligned by trial onset.

**State of the art:** Closest design: covert ECoG trained with the sentence audio placed by protocol timing (2024, prior) [[9]](#ref-9).

Verdict: standard; it rewards the item's vocalized template at the cued time, which M12 must rule out.

### M12 Evaluation: seen items, DTW scores and an unreported chance level

**Usual approach:** Of 6 earlier acoustic decoders from non-overt speech, 4 test against a decoder-level null and 3 pass it through the same DTW: resting-state reconstructions [[4]](#ref-4), a randomly selected sentence [[7]](#ref-7), non-speech segments with chance 0.17 [[2]](#ref-2) (Appendix).

**State of the art:** Angrick et al. (2021, prior), sEEG: imagined words 0.32 against chance 0.17 after DTW, with the authors' note that DTW correlations "are not directly comparable" to unwarped ones [[2]](#ref-2).

This undoes the claims that "essential temporal patterns in both mimed and imagined speech can be captured" and that "pitches in the speech are preserved" (Technical Validation). Each word test fold holds one sample of each of the 20 words and each sentence occurs twice, so every test item has repetitions in training<!--calc-->. The DTW correlation for imagined words, about 0.79, equals that for vocalized words, and pitch correlation stays between about 0.92 and 0.94 in all modes (Fig. 5a), so neither score separates speaking from imagining. The null, retraining on time-swapped audio, is reported only as "all metrics outperformed the chance level", with no value and no item-mismatched control. Unwarped imagined sentences, about 0.61, equal mimed ones, about 0.60 (Fig. 5b), which fits speech-versus-silence timing locked to the cue, the pattern Verwoert et al. found to drive such correlations [[10]](#ref-10). Verdict: behind the best comparable work [[2]](#ref-2); three earlier studies meet the condition (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued trials, each mode trained on its own | Cued trials | – | standard |
| M02 Training-only supervision | Same item's vocalized spectrogram | Paired audio | – | standard |
| M03 Training and adaptation | One participant, six folds | Within participant | – | standard |
| M04 Use-time action | Vocalized, mimed, imagined Mandarin, sEEG | One condition per study, of 11 (11) | [[3]](#ref-3) (2026): 0.07 imagined, 0.06 mimed | ahead |
| M05 Sensors | Nine right-hemisphere shafts | Clinical sEEG | – | standard |
| M06 Processing and decoding | Conv1D-BiGRU to mel; HiFi-GAN | Recurrent regression to mel | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Mel spectrogram and waveform | Spectrogram and waveform | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Same item's vocalized recording; DTW at scoring | Overt-trained, DTW at scoring, of 6 (3) | – | standard |
| M12 Evaluation | Seen items; chance without values | DTW-matched null, of 6 (3) | [[2]](#ref-2) (2021): imagined 0.32 vs chance 0.17 after DTW | behind |
| M13 Device and cost | Offline; data and code public | Clinical implant, offline | – | standard |

## Where the claims outrun the evidence

- That "some samples are intelligible and understandable" (Technical Validation) rests on inspection; the earlier Mandarin ECoG synthesis had listeners identify tones at 81.7 to 92.3% [[5]](#ref-5). No tone or word identification is reported, although tones motivate the data.

## What the field needs next

- M12: score non-overt output against a different item's vocalized reference through the same DTW, and against inter-trial segments, as [[4]](#ref-4) and [[7]](#ref-7) did.
- M12 and M04: hold out whole sentences so that test items are unseen.
- M04: monitor articulators during imagined trials; add participants with left-hemisphere coverage.

## Questions for the authors

- What were the chance values per metric and mode, and was DTW applied to the null outputs?
- Which hemisphere is language-dominant in the participant?
- Was articulator movement monitored during mimed and imagined trials?

## Appendix: literature search

Dating: target published 2025-04-19 (received 2024-11-18), no preprint; prior before 2024-10-19, [concurrent] to 2025-10-19, [later] after.

**M04, mandarin-intracranial-non-overt-speech-production.** Inclusion rule: decoders run on scalp EEG, MEG, ECoG, sEEG or intracortical recordings made while people produce Mandarin speech units overtly, silently or in imagery (a dataset paper counts when it reports a decoding check); perception, silent reading, reviews, handwriting decoders, analyses without a decoder and reuse of another group's data excluded; versions count once. Counts: 5,595 slot-filled unique studies; 183 keyword matches (unique), screened with their versions and two cited studies outside the collection; 11 prior studies, each labelled by recording type and condition (confirmed): one condition 11 of 11 (overt 7, imagined 3, silent 1), intracranial 6, intracranial non-overt 0. Across languages, the M11 population below: mimed and imagined acoustic decoding in one participant 0 of 6; three-mode sEEG without acoustic decoding [[6]](#ref-6). Read in full: [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7), [[4]](#ref-4); state of the art [[3]](#ref-3). Known-item recall: 1.0 (1 of 1 Mandarin decoder cited by the target). Recall sample: a main-text search for Mandarin near intracranial and non-overt terms returned 78 records; no prior intracranial non-overt Mandarin decoder among them.

**M11, imagined-speech-acoustic-reference.** Inclusion rule: acoustic synthesis from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) during imagined, covert or mimed speech; overt-only synthesizers, attempted speech by paralysed participants, perception, text or class decoders, analyses and data sets excluded; prior before 2024-10. Counts: 234 slot-filled; 179 keyword matches (unique); 6 prior studies, designs checked in text (confirmed): overt-trained with DTW at scoring 3 of 6, DTW target in training 1 of 6 [[8]](#ref-8), protocol timing 1 of 6 [[9]](#ref-9), not stated 1 of 6.

**M12, neural-speech-synthesis-null-reference.** Inclusion rule: the M11 population; design compared: a decoder-level null, and a null passed through the same DTW. Counts: 6,960 slot-filled; 179 keyword matches (unique); 6 prior studies (confirmed): decoder-level null 4 of 6, DTW-matched null 3 of 6. Read in full: [[2]](#ref-2), [[4]](#ref-4), [[7]](#ref-7), [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [vocalmind-a-stereotactic-eeg-dataset-for-vocalized-mimed-and-imagined-speech-in-tonal-language.bib](vocalmind-a-stereotactic-eeg-dataset-for-vocalized-mimed-and-imagined-speech-in-tonal-language.bib).

1. <a id="ref-1"></a>He, T., Wei, M., Wang, R., Wang, R., Du, S., Cai, S., et al. “VocalMind: a Stereotactic EEG Dataset for Vocalized, Mimed, and Imagined Speech in Tonal Language.” *Scientific Data*, 2025, 12, 657. doi:[10.1038/s41597-025-04741-2](https://doi.org/10.1038/s41597-025-04741-2). Target. Published 2025-04-19 (received 2024-11-18, accepted 2025-02-28). [wiki: doi-10.1038-s41597-025-04741-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-025-04741-2/article.md) [wiki: pmc-12009324-vocalmind](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12009324-vocalmind/article.md) [wiki: pmc12009324_vocalmind](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc12009324_vocalmind/article.md) [wiki: nemar-251-vocalmind](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/nemar-251-vocalmind/article.md)
2. <a id="ref-2"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
3. <a id="ref-3"></a>Maghsoudi, M., Chillale, R., Shamma, S. A. “Relating the Neural Representations of Vocalized, Mimed, and Imagined Speech.” *arXiv preprint*, 2026. arXiv:[2602.22597](https://arxiv.org/abs/2602.22597). Later; reanalysis of the VocalMind recordings. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/relating-the-neural-representations-of-vocalized-mimed-and-imagined-speech) [wiki: arxiv-2602-22597-vmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602-22597-vmi/article.md) [wiki: arxiv-2602.22597](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.22597/article.md) [wiki: arxiv-2602.22597-vmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.22597-vmi/article.md) [wiki: isca-maghsoudi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-maghsoudi26_interspeech/article.md)
4. <a id="ref-4"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md) [wiki: pmc-4034498-overtcovert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-overtcovert/article.md) [wiki: pmc-4034498-spectemp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-spectemp/article.md)
5. <a id="ref-5"></a>Liu, Y., Zhao, Z., Xu, M., Yu, H., Zhu, Y., Zhang, J., et al. “Decoding and synthesizing tonal language speech from brain activity.” *Science Advances*, 2023, 9(23), eadh0478. doi:[10.1126/sciadv.adh0478](https://doi.org/10.1126/sciadv.adh0478). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-and-synthesizing-tonal-language-speech-from-brain-activity) [wiki: doi-10.1126-sciadv.adh0478](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adh0478/article.md) [wiki: pmc-10256166-tonal-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonal-synth/article.md) [wiki: pmc-10256166-tonaldecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonaldecode/article.md)
6. <a id="ref-6"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The nested hierarchy of overt, mouthed, and imagined speech activity evident in intracranial recordings.” *NeuroImage*, 2023, 269, 119913. doi:[10.1016/j.neuroimage.2023.119913](https://doi.org/10.1016/j.neuroimage.2023.119913). Prior (bioRxiv 2022-08; NeuroImage 2023). [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
7. <a id="ref-7"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568(7753), 493-498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md) [wiki: pmc-9714519-speechsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9714519-speechsynth/article.md)
8. <a id="ref-8"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030-6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech) [wiki: arxiv-2301-07173-neurotalk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301-07173-neurotalk/article.md) [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md) [wiki: doi-10.1609-aaai.v37i5.25745](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v37i5.25745/article.md)
9. <a id="ref-9"></a>Komeiji, S., Shigemi, K., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., et al. “Speech Synthesis from Electrocorticogram During Imagined Speech Using a Transformer-Based Decoder and Pretrained Vocoder.” *bioRxiv*, 2024. doi:[10.1101/2024.08.21.608927](https://doi.org/10.1101/2024.08.21.608927). Prior. [wiki: doi-10.1101-2024.08.21.608927](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.21.608927/article.md)
10. <a id="ref-10"></a>Verwoert, M., Ottenhoff, M. C., Goulis, S., Colon, A. J., Wagner, L., Tousseyn, S., et al. “Dataset of Speech Production in intracranial Electroencephalography.” *Scientific Data*, 2022, 9, 434. doi:[10.1038/s41597-022-01542-9](https://doi.org/10.1038/s41597-022-01542-9). Prior. [wiki: doi-10.1038-s41597-022-01542-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01542-9/article.md) [wiki: doi-10.1101-2022.04.05.487183](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.04.05.487183/article.md) [wiki: pmc-9307753-spproddata](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9307753-spproddata/article.md)
