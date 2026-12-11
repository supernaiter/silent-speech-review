# Continuous and discrete decoding of overt speech with scalp electroencephalography (EEG)

Alexander Craik, Heather Dial, Jose Luis Contreras-Vidal. Journal of Neural Engineering 22(2), 2025; first public as a bioRxiv preprint, May 2024. [doi:10.1088/1741-2552/ad8d0a](https://doi.org/10.1088/1741-2552/ad8d0a) · [bioRxiv:10.1101/2024.05.23.595510](https://doi.org/10.1101/2024.05.23.595510)

## Verdict

The continuous headline, a mel-cepstral distortion (MCD) of 25.91 against 28.37 for a mean predictor across nine people reading aloud (Table 4) [[1]](#ref-1), shares no measure with the earlier scalp-EEG result on spoken MFCCs, 5.737 on 13 coefficients [[2]](#ref-2), as coefficient sets and scales differ; today [later] work reports 4.18 from overt-speech EEG alone on 30 unseen sentences and 3.81 with facial EMG added [[3]](#ref-3). Both changed components are standard: continuous acoustic output from overt-speech EEG has four earlier instances with source text, and two of them already removed muscle artifacts (Appendix) [[2]](#ref-2), [[4]](#ref-4). The new element is a side-by-side test of three removal pipelines against uncleaned data, and it cuts against the paper's conclusion: uncleaned data decode best in the discrete tasks (Sec. 4.2.1) and the least aggressive cleaner decodes best in the continuous task (Sec. 4.2.6). The claim that acoustic features "can be decoded from non-invasive EEG" rests on an 8.7% gain over chance<!--calc--> that is never separated from the two lip EMG channels the paper recorded.

## Against the field, component by component

### M08 Output: continuous MFCCs beside discrete phoneme classes

**Usual approach:** 3 of 6 earlier decoders of acoustic or articulatory output from overt-speech EEG regress spectral features: MFCCs [[2]](#ref-2), vocoder parameters [[5]](#ref-5) or a mel spectrogram [[4]](#ref-4); one predicts tongue images [[6]](#ref-6) and two cited by the paper are unclassified [[7]](#ref-7), [[8]](#ref-8) (Appendix).

**State of the art:** [later] MFCC reconstruction from 128-channel overt-speech EEG alone reaches an MCD of 4.18 on 30 unseen sentences across 15 participants (2025) [[3]](#ref-3); the paper's 25.91 sits on another scale.

The paper compares itself only with intracranial decoding at 5.5 to 7.1 MCD [[9]](#ref-9) (Sec. 4.2.6), not with the scalp-EEG value of 5.737 it cites [[2]](#ref-2). Neither comparison holds: the formula of Sec. 3.9 averages over 25 coefficients with no decibel factor, and per-participant values span 22.14 to 30.91 (Table 4). Verdict: standard.

### M06 Processing: muscle-artifact removal before decoding

**Usual approach:** of the four classified earlier decoders, 2 apply one removal pipeline, ICA [[2]](#ref-2) or blind source separation referenced to EMG [[4]](#ref-4), and 2 state none [[5]](#ref-5), [[6]](#ref-6); 0 compare pipelines on decoding (Appendix).

**State of the art:** [later] work keeps facial EMG as an input instead of removing it, reporting EEG alone (MCD 4.18) and EEG with EMG (3.81) (2025) [[3]](#ref-3).

The comparison is new in design but does not show that cleaning helps. In the architecture search every cleaned version scores below uncleaned data, 11.32% to 12.24% against 12.69% above chance (Table 1); the authors themselves suggest "that the still-present EMG contamination" helped (Sec. 4.1.1). The cleaners that removed up to 99% of upper-gamma power (Sec. 4.2.2) give the worst continuous scores, 26.85 and 26.73 against 25.91 (Table 4). Verdict: standard.

### M12 Evaluation: no control isolates the brain signal

**Usual approach:** 0 of the 4 classified earlier decoders train a model on muscle channels alone (Appendix); an EMG-only classifier had already served as a bias check for imagined syllables [[10]](#ref-10).

**State of the art:** in [later] work, adding facial EMG as an input lowers MCD from 4.18 to 3.81 (2025) [[3]](#ref-3): muscle activity carries acoustic information in this task.

This undoes the conclusion of Sec. 4.2.6. The two paralabial EMG channels (Sec. 3.1) never get a decoder of their own, and the centred 0.3 s window lets each MFCC frame see 150 ms of EEG after the sound, when responses to the speaker's own voice arrive<!--calc-->. Dropping FP1 and FP2 raised the best all-phoneme accuracy from 15.9% to 18.5% (chance 2.8%) (Sec. 4.2.3): removing the channels nearest the face helped, but no test sets the remaining channels against an EMG-only decoder (Sec. 4.2.3). Verdict: standard, since the earlier studies lack the control too.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read-aloud passages prompted on screen | Prompted overt speech | – | standard |
| M02 Training-only supervision | Audio for phoneme onsets and MFCC targets | Parallel audio as target | – | standard |
| M03 Training and adaptation | Per-participant models; leave-one-out pooling | Per-participant training | – | standard |
| M04 Use-time action | Three balanced passages read aloud | Read or repeated sentences or words | – | standard |
| M05 Sensors | 63-channel EEG, EOG, 2 lip EMG sensors | Laboratory scalp EEG | – | standard |
| M06 Processing and decoding | ICA-ICLabel, EEMD-ICA, EEMD-CCA vs uncleaned; compact CNN | Artifact removal only or none, 4 of 4 classified (4) | – | standard |
| M07 Lexicon and LM | None | No language model | – | not applicable |
| M08 Output | Phoneme classes and 25 MFCCs | Spectral acoustic features, 3 of 6 (3) | MCD 4.18 from EEG alone, 30 unseen sentences [[3]](#ref-3) | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Forced-aligned phoneme labels | Stimulus or alignment labels | – | standard |
| M12 Evaluation | Dummy-model chance; leave-one-out; no EMG-only control | No EMG-only decoder, 4 of 4 classified (4) | – | standard |
| M13 Device and cost | Offline laboratory | Offline laboratory | – | standard |

## Where the claims outrun the evidence

- **"Tackling the issue of EMG interference" (Sec. 5).** Uncleaned data outperformed every cleaned version in discrete decoding (Sec. 4.2.1), and the authors note the models may still use "channels that could be contaminated with EMG noise" (Sec. 5). The caveats are theirs; the conclusion drops them.
- **Common neural correlates (Sec. 4.2.5).** Without the participant's own data, decoding beat chance in only two class formations; the gain from adding it can come from more data or shared muscle patterns as much as from shared brain activity.

## What the field needs next

- M12: EMG-only and audio-envelope decoders through the same pipeline and splits, with the EEG gain reported over both.
- M06: cleaning judged by the EMG-predictable variance left in the EEG, not by decoding accuracy.
- M08: MCD in decibels on a stated coefficient set and on held-out sentences, comparable with [[2]](#ref-2) and [[3]](#ref-3).

## Questions for the authors

1. Were the training, validation and test sets formed by block, by sentence or by random windows, given that the same 52 sentences recur in every block?
2. What do the two paralabial EMG channels alone score on the discrete classes and on MFCC prediction?
3. Was the architecture search scored on test or on validation data?
4. Does the MCD of Sec. 3.9 include the energy coefficient, and what is it in decibels on 13 coefficients?
5. Do the continuous results hold with an EEG window that ends at the acoustic frame?

## Appendix: literature search

M08 overt-speech-eeg-continuous-acoustic-output. Inclusion rule: decoders that output a continuous acoustic or articulatory representation (MFCC, mel spectrogram, vocoder parameters, waveform or tongue images) from scalp EEG recorded while the participant speaks aloud, with the overt condition decoded; perception-only, imagined-only, mouthed or whispered-only decoders, intracranial, MEG and fMRI recordings, classifiers and text decoders whose acoustic features serve only as a training target, fusion decoders with no EEG-only result, datasets, reviews and neurophysiology without a decoder are excluded; versions count once; works the target cites are screened by the same rule. Prior = first public before 2023-11; [concurrent] 2023-11 to 2024-11; [later] after 2024-11 (target bioRxiv v1 2024-05-23). One population for M06, M08 and M12.

- Counts: 3,268 slot-filled studies for the output slot; 56 unique studies (64 records) with keyword matches. Every record screened: 48 excluded, 1 target, 2 [concurrent], 6 [later], 7 included (4 unique prior studies after merging versions). Two prior studies the target cites have no source text and are added, [[7]](#ref-7) and [[8]](#ref-8), giving 6 unique prior studies.
- Designs among the 6 prior studies (confirmed, unique studies): MFCC 1, vocoder parameters 1, mel spectrogram 1, ultrasound tongue images 1, unclassified (no source text) 2. Usual design: spectral acoustic features, 3 of 6.
- Read at the matching passage: [[2]](#ref-2) (Sec. 3, Table 11), [[5]](#ref-5) (Secs. 2.4, 5.3, Table 5), [[4]](#ref-4) (Pre-processing, Results), [[6]](#ref-6) (Secs. 2.1-3.2), [[3]](#ref-3) [later] (Sec. IV.A).
- Known-item recall of the keyword matches: 1.0 (4 of 4).

M12 overt-speech-eeg-muscle-contamination-control. Inclusion rule: the same population and rule as above.

- Counts: 6,960 slot-filled studies for the evaluation slot; the same 56 unique studies with keyword matches, plus 4 records from a search of the source texts for muscle contamination near decoding of overt speech (one imagined-syllable study, excluded); the same 6 unique prior studies.
- Designs among the 6 prior studies (confirmed, unique studies): artifact removal only 2, none stated 2, comparison of removal pipelines on decoding 0, EMG-only decoder 0, unclassified (no source text) 2.
- Read at the matching passage: the four classified studies above and [[10]](#ref-10) (Methods, Electromyography analysis; outside the population).
- Known-item recall: 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [continuous-and-discrete-decoding-of-overt-speech-with-scalp-electroencephalography-eeg.bib](continuous-and-discrete-decoding-of-overt-speech-with-scalp-electroencephalography-eeg.bib).

1. <a id="ref-1"></a>Craik, A., Dial, H., Contreras-Vidal, J. L. “Continuous and discrete decoding of overt speech with scalp electroencephalography (EEG).” *Journal of Neural Engineering*, 2025, 22(2). doi:[10.1088/1741-2552/ad8d0a](https://doi.org/10.1088/1741-2552/ad8d0a). Target. First public as bioRxiv preprint 10.1101/2024.05.23.595510 (v1, 23 May 2024, titled without 'scalp'); journal version online 2025-03-14. [wiki: doi-10.1088-1741-2552-ad8d0a](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad8d0a/article.md)
2. <a id="ref-2"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv*, 2019. doi:[10.48550/arXiv.1908.05743](https://doi.org/10.48550/arXiv.1908.05743). arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior. Cited by the target as [81]. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
3. <a id="ref-3"></a>Kim, D., Lee, S., Yin, K., Lee, S. “Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication.” *arXiv*, 2025. doi:[10.48550/arXiv.2510.27247](https://doi.org/10.48550/arXiv.2510.27247). arXiv:[2510.27247](https://arxiv.org/abs/2510.27247). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun) [wiki: arxiv-2510.27247](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.27247/article.md)
4. <a id="ref-4"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030-6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Prior (NeuroTalk); spoken-EEG condition used here. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech) [wiki: arxiv-2301-07173-neurotalk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301-07173-neurotalk/article.md) [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md) [wiki: doi-10.1609-aaai.v37i5.25745](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v37i5.25745/article.md)
5. <a id="ref-5"></a>Clayton, J., Wellington, S., Valentini-Botinhao, C., Watts, O. “Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset.” *Interspeech 2020*, 2020. doi:[10.21437/Interspeech.2020-2745](https://doi.org/10.21437/Interspeech.2020-2745). Prior. [wiki: isca-clayton20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-clayton20_interspeech/article.md)
6. <a id="ref-6"></a>Csapó, T. G., Arthur, F. V., Nagy, P., Boncz, Á. “Towards Ultrasound Tongue Image prediction from EEG during speech production.” *Interspeech 2023*, 2023. doi:[10.21437/Interspeech.2023-40](https://doi.org/10.21437/Interspeech.2023-40). arXiv:[2306.05374](https://arxiv.org/abs/2306.05374). Prior. [wiki: isca-csapo23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo23_interspeech/article.md) [wiki: arxiv-2306.05374](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.05374/article.md)
7. <a id="ref-7"></a>Krishna, G., Tran, C., Han, Y., Carnahan, M., Tewfik, A. H. “Speech Synthesis Using EEG.” *ICASSP 2020 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2020, 1235-1238. doi:[10.1109/ICASSP40776.2020.9053340](https://doi.org/10.1109/ICASSP40776.2020.9053340). Prior. Cited by the target as [11].
8. <a id="ref-8"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Advancing Speech Synthesis using EEG.” *2021 10th International IEEE/EMBS Conference on Neural Engineering (NER)*, 2021, 199-204. doi:[10.1109/NER49283.2021.9441306](https://doi.org/10.1109/NER49283.2021.9441306). Prior. Cited by the target as [80].
9. <a id="ref-9"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568, 493-498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). Prior; intracranial comparison used by the target ([3]). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md)
10. <a id="ref-10"></a>Bhadra, K., Giraud, A. L., Marchesotti, S. “Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity.” *bioRxiv*, 2023. doi:[10.1101/2023.09.11.557181](https://doi.org/10.1101/2023.09.11.557181). Prior; imagined syllables; journal version Communications Biology 8 (2025), doi 10.1038/s42003-025-07464-7. [wiki: biorxiv-2023.09.11.557181](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2023.09.11.557181/article.md) [wiki: doi-10.1038-s42003-025-07464-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-025-07464-7/article.md)
