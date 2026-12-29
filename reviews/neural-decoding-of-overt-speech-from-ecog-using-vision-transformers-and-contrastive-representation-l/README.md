# Neural Decoding of Overt Speech from ECoG Using Vision Transformers and Contrastive Representation Learning

Mohamed Baha Ben Ticha, Xingchen Ran, Guillaume Saldanha, Gaël Le Godais, Philémon Roussel, Marc Aubert, Amina Fontanell, Thomas Costecalde, Lucas Struber, Serpil Karakas, Shaomin Zhang, Philippe Kahane, Guillaume Charvet, Stéphan Chabardès, Blaise Yvert. arXiv preprint, 2025. [arXiv:2512.04618](https://arxiv.org/abs/2512.04618)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt reading, two participants | Overt production |  | ● Standard (Both speak aloud.) |
| M02 Teacher signal | CLIP term on encoder, training only | Regression loss only, of 25 | 25 of 8,995 | ● Standard (Gain mixed across measures.) |
| M03 Train / calibrate | Transfer between participants; repetition swapping | Per-participant neural stage, of 29 | 28 of 8,995 | ● Standard (Not matched for data.) |
| M04 Use-time act | Vowel sequences and French sentences | Read words or sentences |  | ● Standard (Offline.) |
| M05 Sensing | Epidural WIMAGINE, 32 contacts (CLIN); subdural grid (P5) | Surface ECoG, of 29 | 19 of 8,995 | ● Standard (Probably preceded by the group's 2024 paper; low F1 in CLIN.) |
| M06 Decoding | ViT encoder, bi-LSTM decoder | Non-transformer encoder, of 29 | 21 of 8,995 | ● Standard (Weak CNN baseline; non-causal.) |
| M07 Runtime aids | No language model | No language model |  | ● Standard (–) |
| M08 Output | WORLD vocoder parameters | Spectrogram or vocoder parameters |  | ● Standard (No intelligibility test.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Recorded audio; vowel by least MCD | Recorded audio |  | ● Standard (Chance F1 unstated.) |
| M12 Evaluation | 10-fold trial split; PCC, MCD, vowel F1 | Within-participant split |  | ● Standard (Vowel F1 on trained sequences.) |
| M13 Hardware & limits | Wireless epidural implant; offline | Clinical grids or arrays |  | ● Standard (No online use.) |

</details>

## Verdict

No earlier result shares the paper's measure: its best decoder reaches a mean correlation of 0.564 (subdural participant P5) and 0.570 (epidural participant CLIN) over 29 vocoder parameters, silences included (Table 2) [[1]](#ref-1); the nearest earlier number on P5 is a best median Mel-cepstrum correlation of 0.47 from linear decoders [[2]](#ref-2), and the best ECoG acoustic regression, 0.806 spectrogram correlation over 48 participants on another corpus, is unchanged today [[3]](#ref-3). No component is ahead: the epidural decoding claimed as a first was, we infer, already in the group's 2024 paper on two overt-speech ECoG datasets co-authored by the implant team [[4]](#ref-4)<!--calc-->, and its other changes appeared earlier [[5]](#ref-5), [[6]](#ref-6). The main overreach is the claim that no direct acoustic regression had produced intelligible speech from ECoG, which a cited study had reported [[7]](#ref-7), while this paper measures no intelligibility and compares only with its own baselines.

## Against the field, component by component

### M05 Sensors: epidural recording from a chronic wireless implant

**Usual approach:** Of 29 earlier intracranial acoustic decoders, 19 use surface ECoG, 6 depth sEEG, 3 intracortical arrays, 1 surface and depth together; none of the other 28 reports epidural recording, and the abstract of the group's 2024 paper names no placement [[4]](#ref-4) (Appendix).

**State of the art:** No epidural acoustic decoder outside this group up to 2025 (Appendix); the best subdural result (2024), 0.806 [[3]](#ref-3), uses another target and corpus.

The 2024 paper ran the same ViT-against-CNN and DTW-augmentation comparison "on two ECoG datasets obtained in participants performing an overt speech task", with the WIMAGINE engineers Costecalde, Struber and Charvet among its authors [[4]](#ref-4); we infer that CLIN was one of them<!--calc-->. Outside the group the closest are acute "subdural or epidural grids" used for speech event detection [[8]](#ref-8). Verdict: standard; the first-attempt claims of the Abstract and Conclusion omit that earlier report [[4]](#ref-4). The level is low: vowel F1 0.29 in CLIN against 0.43 in P5 (Table 2).

### M06 Processing: vision-transformer encoder

**Usual approach:** 21 of 29 earlier decoders encode the neural input without self-attention; 8 use a transformer, among them [[9]](#ref-9), [[10]](#ref-10) and the group's 2024 vision transformer [[4]](#ref-4) (Appendix).

**State of the art:** In 2024 a convolutional ResNet reached 0.806 and a Swin transformer 0.792; a causal ResNet 0.797 [[3]](#ref-3).

Its baseline is three 2D convolution layers per time frame (§II.F), beaten by +0.053 correlation on P5 and +0.014 on CLIN, +12.4% and +2.6% from 0.426 and 0.532 (Table 2)<!--calc-->. Verdict: standard. The bidirectional LSTM decodes whole sentences (§II.E), leaving the Abstract's streaming goal untested, as the authors concede (Sec. IV).

### M02 Training-only supervision: contrastive term

**Usual approach:** 0 of 25 earlier decoders with text add a contrastive term (Appendix); across signals, Défossez et al. aligned brain and speech representations "with a contrastive loss" [[5]](#ref-5), as the authors credit (Sec. IV).

**State of the art:** None in intracranial acoustic decoding up to 2025 (Appendix).

With the ViT, correlation rises from 0.479 to 0.518 on P5 and 0.546 to 0.557 on CLIN, +8.1% and +2.0%<!--calc-->, while F1 drops on P5 and MCD rises on CLIN, as the authors report (§III.B). Verdict: standard.

### M03 Training: transfer between participants

**Usual approach:** 28 of 29 earlier decoders train the neural stage on one participant, 1 across participants [[6]](#ref-6) (Appendix); for an isolated-word classifier, Metzger et al. (2023) "initialized the decoder using weights from our previous work" with a new first layer for the electrode count [[11]](#ref-11).

**State of the art:** None between subdural and epidural recordings up to 2025 (Appendix).

Transfer raises correlation from 0.529 to 0.564 on P5 and 0.563 to 0.570 on CLIN, +6.6% and +1.2%<!--calc-->, but the transferred model also trains on the other participant's data, with no pooled-data control. Verdict: standard; the DTW augmentation is the group's earlier method (§II.I).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt reading, two participants | Overt production | – | standard |
| M02 Training-only supervision | CLIP term on encoder, training only | Regression loss only, of 25 (25) | – | standard |
| M03 Training and adaptation | Transfer between participants; repetition swapping | Per-participant neural stage, of 29 (28) | – | standard |
| M04 Use-time action | Vowel sequences and French sentences | Read words or sentences | – | standard |
| M05 Sensors | Epidural WIMAGINE, 32 contacts (CLIN); subdural grid (P5) | Surface ECoG, of 29 (19) | – | standard |
| M06 Processing and decoding | ViT encoder, bi-LSTM decoder | Non-transformer encoder, of 29 (21) | – | standard |
| M07 Lexicon and LM | No language model | No language model | – | standard |
| M08 Output | WORLD vocoder parameters | Spectrogram or vocoder parameters | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Recorded audio; vowel by least MCD | Recorded audio | – | standard |
| M12 Evaluation | 10-fold trial split; PCC, MCD, vowel F1 | Within-participant split | – | standard |
| M13 Device and cost | Wireless epidural implant; offline | Clinical grids or arrays | – | standard |

## Where the claims outrun the evidence

- Intelligibility. The paper states there has been "no demonstration of intelligible speech reconstruction from ECoG signals through a direct decoding pipeline" (Sec. I); Berezutskaya et al., which it cites, concluded that "direct reconstruction from sensorimotor brain activity produces intelligible speech", on 12 words, with listeners at 58%–66% against 50% chance [[7]](#ref-7). The paper tests none (§II.L).
- Baseline. Table 2 omits the group's linear decoders on P5, best median 0.47 [[2]](#ref-2).
- Vowels. Folds hold out 10% of trials (§II.K) of four fixed vowel sequences repeated 28 to 63 times (§II.B), so vowel F1 measures recall of trained sequences, not generalisation.
- Sources. P5's saliency weights the superior temporal gyrus (§III.F), which during overt reading also hears the speaker's own voice.
- Inconsistencies. §III.A gives P5 MCD "0.4119 ± 0.726" against 4.119 ± 0.526 in Table 2.

## What the field needs next

- M12: intelligibility tests, speech-only correlation and sentence-level held-out splits, beside the linear baseline of [[2]](#ref-2).
- M06: a causal decoder evaluated in streaming mode [[3]](#ref-3).

## Questions for the authors

- Did the 2024 paper [[4]](#ref-4) include CLIN's epidural data?
- Are repetitions of a test item excluded from training, validation and augmentation pairs?
- What are the chance and shuffled-target F1 values?

## Appendix: literature search

Decoder population (used for M02, M03, M05, M06): human studies that regress or synthesize speech acoustics from intracranial recordings during produced speech, first public before 2025-06 (target arXiv v1 2025-12; [concurrent] 2025-06 to 2026-06). Drawn from the 180 unique studies with keyword matches in the intracranial-synthesis topic table after removing non-neural, EEG, listening-only, text-only, review and dataset-only work, versions merged, plus three decoders the target cites that are not in the collection ([[9]](#ref-9), [[4]](#ref-4), [[12]](#ref-12)): 29 unique studies, 25 with text. Members include [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15), [[16]](#ref-16), [[7]](#ref-7), [[2]](#ref-2), [[17]](#ref-17), [[11]](#ref-11), [[3]](#ref-3), [[6]](#ref-6), [[10]](#ref-10). Excluded as listening-only: [[18]](#ref-18). Date unresolved: one sEEG dataset baseline (2025). [concurrent]: [[19]](#ref-19), the same work as a thesis. Design labels were assigned per study.

- M05 intracranial-synthesis-electrode-type. Inclusion rule: the decoder population classified by electrode placement; an epidural ground or reference does not count. Topic table: 180 unique studies with keyword matches. Designs among 29 prior: surface ECoG 19 (18 stated under the dura; the abstract of the group's 2024 paper [[4]](#ref-4) names two overt-speech ECoG datasets without their placement), depth sEEG 6, intracortical 3, surface and depth together 1, stated epidural 0. Whole-collection check for "epidural|extradural" in the main text: 60 matching passages (54 unique studies) with a speech-related record, all read; none outside the group is an earlier speech decoder recording from an identified epidural array; closest [[8]](#ref-8). Read at the matching passage: [[8]](#ref-8), [[3]](#ref-3). Known-item recall of the topic pattern: 1.0 (10 of 10 intracranial acoustic decoders the target cites that are in the collection).
- M06 intracranial-synthesis-decoder-architecture. Inclusion rule: the decoder population classified by whether a transformer encodes the neural input. Topic table: 180 unique studies with keyword matches; usual design in the table, recurrent sequence model, 79 of 180. Designs among 29 prior: transformer encoder 8, other 21. Read: [[3]](#ref-3), [[2]](#ref-2), [[10]](#ref-10). Known-item recall: 1.0 (same 10 decoders).
- M02 contrastive-alignment-of-non-acoustic-and-audio-latents. Inclusion rule: decoders of the population with a training-only contrastive term between the neural latent and the acoustic target or an audio latent; wav2vec 2.0 pretraining on audio does not count. Topic table: 55 unique studies with keyword matches; 31 studies in the whole collection have a slot-filled training-only supervision record. Designs among the 25 prior with text: contrastive term 0. Cross-signal prior read: [[5]](#ref-5).
- M03 cross-subject-pooled-training. Inclusion rule: decoders of the population whose neural stage is trained on more than one participant, by pooling or transfer with participant-specific input layers. Topic table: 370 unique studies with keyword matches (all years). Designs among 29 prior: per-participant neural stage 28, across participants 1 [[6]](#ref-6). Deciding prior read: [[11]](#ref-11).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ben Ticha, M. B., Ran, X., Saldanha, G., Le Godais, G., Roussel, P., Aubert, M., et al. “Neural Decoding of Overt Speech from ECoG Using Vision Transformers and Contrastive Representation Learning.” *arXiv*, 2025. doi:[10.48550/arXiv.2512.04618](https://doi.org/10.48550/arXiv.2512.04618). arXiv:[2512.04618](https://arxiv.org/abs/2512.04618). Target. arXiv v1, December 2025. [wiki: arxiv-2512.04618](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.04618/article.md)
2. <a id="ref-2"></a>Le Godais, G., Roussel, P., Bocquelet, F., Aubert, M., Kahane, P., Chabardès, S., et al. “Overt speech decoding from cortical activity: a comparison of different linear methods.” *Frontiers in Human Neuroscience*, 2023, 17, 1124065. doi:[10.3389/fnhum.2023.1124065](https://doi.org/10.3389/fnhum.2023.1124065). Prior, same group; participant P5, linear decoders of Mel cepstrum and F0. [wiki: doi-10.3389-fnhum.2023.1124065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2023.1124065/article.md) [wiki: pmc-10326283-lineardecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10326283-lineardecode/article.md)
3. <a id="ref-3"></a>Chen, X., Wang, R., Khalilian-Gourtani, A., Yu, L., Dugan, P., Friedman, D., et al. “A neural speech decoding framework leveraging deep learning and speech synthesis.” *Nature Machine Intelligence*, 2024, 6, 467-480. doi:[10.1038/s42256-024-00824-8](https://doi.org/10.1038/s42256-024-00824-8). Prior (bioRxiv 10.1101/2023.09.16.558028, 2023-09). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis) [wiki: doi-10.1038-s42256-024-00824-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-024-00824-8/article.md) [wiki: doi-10.1101-2023.09.16.558028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.09.16.558028/article.md) [wiki: pmc-12965882-nmidecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12965882-nmidecode/article.md)
4. <a id="ref-4"></a>Ben Ticha, M. B., Ran, X., Roussel, P., Bocquelet, F., Le Godais, G., Aubert, M., et al. “A Vision Transformer Architecture For Overt Speech Decoding From ECoG Data.” *2024 46th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2024, 1-4. doi:[10.1109/EMBC53108.2024.10781877](https://doi.org/10.1109/EMBC53108.2024.10781877). Prior, same group; cited by the target as ref. [33]; abstract: two overt-speech ECoG datasets, ViT versus CNN, DTW augmentation.
5. <a id="ref-5"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior. arXiv v1 25 Aug 2022. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
6. <a id="ref-6"></a>Chen, J., Chen, X., Wang, R., Le, C., Khalilian-Gourtani, A., Jensen, E., et al. “Subject-agnostic transformer-based neural speech decoding from surface and depth electrode signals.” *bioRxiv*, 2024. doi:[10.1101/2024.03.11.584533](https://doi.org/10.1101/2024.03.11.584533). Prior; cited by the target as ref. [34]. Later in Journal of Neural Engineering (2025). [wiki: doi-10.1101-2024.03.11.584533](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.03.11.584533/article.md) [wiki: pmc-10980022-satrans-decode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10980022-satrans-decode/article.md)
7. <a id="ref-7"></a>Berezutskaya, J., Freudenburg, Z. V., Vansteensel, M. J., Aarnoutse, E. J., Ramsey, N. F., van Gerven, M. A. J. “Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models.” *Journal of Neural Engineering*, 2023, 20, 056010. doi:[10.1088/1741-2552/ace8be](https://doi.org/10.1088/1741-2552/ace8be). Prior (bioRxiv 2022-08); cited by the target as ref. [14]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/direct-speech-reconstruction-from-sensorimotor-brain-activity-with-optimized-deep-learning) [wiki: doi-10.1088-1741-2552-ace8be](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ace8be/article.md) [wiki: pmc-10510111-berezutskaya](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10510111-berezutskaya/article.md)
8. <a id="ref-8"></a>de Borman, A., Wittevrongel, B., Dauwe, I., Carrette, E., Meurs, A., Van Roost, D., et al. “Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects.” *Communications Biology*, 2024, 7, 818. doi:[10.1038/s42003-024-06518-6](https://doi.org/10.1038/s42003-024-06518-6). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-event-detection-from-electrocorticography-and-its-transfer-between-speech-modes-and) [wiki: pmc-11226700-ecogevent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-ecogevent/article.md) [wiki: doi-10.1038-s42003-024-06518-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-024-06518-6/article.md)
9. <a id="ref-9"></a>Shigemi, K., Komeiji, S., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., et al. “Synthesizing speech from ECoG with a combination of transformer-based encoder and neural vocoder.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10097004](https://doi.org/10.1109/ICASSP49357.2023.10097004). Prior; cited by the target as ref. [49]; not in the collection.
10. <a id="ref-10"></a>Komeiji, S., Shigemi, K., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., et al. “Speech Synthesis from Electrocorticogram During Imagined Speech Using a Transformer-Based Decoder and Pretrained Vocoder.” *bioRxiv*, 2024. doi:[10.1101/2024.08.21.608927](https://doi.org/10.1101/2024.08.21.608927). Prior (bioRxiv v1 2024-08-22). [wiki: doi-10.1101-2024.08.21.608927](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.21.608927/article.md)
11. <a id="ref-11"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620, 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
12. <a id="ref-12"></a>Littlejohn, K. T., Cho, C. J., Liu, J. R., Silva, A. B., Yu, B., Anderson, V. R., et al. “A streaming brain-to-voice neuroprosthesis to restore naturalistic communication.” *Nature Neuroscience*, 2025, 28, 902–912. doi:[10.1038/s41593-025-01905-6](https://doi.org/10.1038/s41593-025-01905-6). Prior; cited by the target as ref. [21]; not in the collection.
13. <a id="ref-13"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior; ECoG linear regression. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md) [wiki: pmc-4034498-spectemp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-spectemp/article.md) [wiki: pmc-4034498-overtcovert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-overtcovert/article.md)
14. <a id="ref-14"></a>Angrick, M., Herff, C., Johnson, G., Shih, J., Krusienski, D., Schultz, T. “Speech Spectrogram Estimation from Intracranial Brain Activity Using a Quantization Approach.” *Proc. Interspeech 2020*, 2020, 2777-2781. doi:[10.21437/Interspeech.2020-2946](https://doi.org/10.21437/Interspeech.2020-2946). Prior. [wiki: isca-angrick20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-angrick20_interspeech/article.md)
15. <a id="ref-15"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior (bioRxiv 2020-12); sEEG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md)
16. <a id="ref-16"></a>Angrick, M., Ottenhoff, M., Goulis, S., Colon, A. J., Wagner, L., Krusienski, D. J., et al. “Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach.” *2021 43rd Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2021, 6045-6048. doi:[10.1109/EMBC46164.2021.9629711](https://doi.org/10.1109/EMBC46164.2021.9629711). Prior; sEEG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-stereotactic-eeg-using-an-electrode-shaft-dependent-multi-input-convolutional) [wiki: doi-10.1109-embc46164.2021.9629711](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-embc46164.2021.9629711/article.md)
17. <a id="ref-17"></a>Angrick, M., Luo, S., Rabbani, Q., Candrea, D. N., Shah, S., Milsap, G. W., et al. “Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS.” *Scientific Reports*, 2024, 14, 9617. doi:[10.1038/s41598-024-60277-2](https://doi.org/10.1038/s41598-024-60277-2). Prior (medRxiv 2023-07); chronic subdural ECoG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/online-speech-synthesis-using-a-chronically-implanted-brain-computer-interface-in-an-individual-with) [wiki: pmc-11053081-als-ecog-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11053081-als-ecog-synth/article.md) [wiki: doi-10.1038-s41598-024-60277-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-60277-2/article.md) [wiki: pmc-11053081-onlinesyn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11053081-onlinesyn/article.md)
18. <a id="ref-18"></a>Berezutskaya, J., Ambrogioni, L., Ramsey, N. F., van Gerven, M. A. J. “Towards Naturalistic Speech Decoding from Intracranial Brain Data.” *2022 44th Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2022, 3100-3104. doi:[10.1109/EMBC48229.2022.9871301](https://doi.org/10.1109/EMBC48229.2022.9871301). Listening task (perceived-sound reconstruction); excluded from the production population. [wiki: doi-10.1109-embc48229.2022.9871301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-embc48229.2022.9871301/article.md)
19. <a id="ref-19"></a>Ben Ticha, M. B. “Reconstruction of overt speech from Electrocorticographic (ECoG) data using deep neural networks.” *Université Grenoble Alpes*, 2025. <https://theses.hal.science/tel-05219015> [concurrent], same author; thesis reporting the same work (HAL, 2025-08-22). [concurrent] [wiki: tel-5219015-ecogthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/tel-5219015-ecogthesis/article.md)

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
- [`components/M02/contrastive-alignment-of-non-acoustic-and-audio-latents.csv`](../../components/M02/contrastive-alignment-of-non-acoustic-and-audio-latents.csv): M02 topic "contrastive-alignment-of-non-acoustic-and-audio-latents", every candidate paper with its decision (31 slot-filled, 55 pattern match, usual design in 1259, 3 read in full)
- [`components/M03/cross-subject-pooled-training.csv`](../../components/M03/cross-subject-pooled-training.csv): M03 topic "cross-subject-pooled-training", every candidate paper with its decision (1526 slot-filled, 370 pattern match, usual design in 90, 4 read in full)
- [`components/M05/intracranial-synthesis-electrode-type.csv`](../../components/M05/intracranial-synthesis-electrode-type.csv): M05 topic "intracranial-synthesis-electrode-type", every candidate paper with its decision (7329 slot-filled, 180 pattern match, usual design in 10, 6 read in full)
- [`components/M06/intracranial-synthesis-decoder-architecture.csv`](../../components/M06/intracranial-synthesis-decoder-architecture.csv): M06 topic "intracranial-synthesis-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 180 pattern match, usual design in 79, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
