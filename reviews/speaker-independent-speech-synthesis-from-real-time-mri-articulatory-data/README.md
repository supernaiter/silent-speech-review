# Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data

Yuto Otani, Shun Sawada, Hidefumi Ohmura, Kouichi Katsurada. Interspeech 2026. [doi:10.21437/Interspeech.2026-3379](https://doi.org/10.21437/Interspeech.2026-3379)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read and spontaneous speech, 51 of 75 speakers | Read speech in the scanner |  | ● Standard (Nonce syllables included in the read material.) |
| M02 Teacher signal | Parallel denoised audio and a frozen audio x-vector | Parallel audio |  | ● Standard (Audio further enhanced with a mask-based neural enhancer.) |
| M03 Train / calibrate | Speaker vector predicted from the MRI, cosine-aligned to an x-vector | Reference-audio speaker embedding, of 22 | 12 of 22 | ● Standard (Input-derived speaker vectors existed for ultrasound (2021) and lip video (2023, 2024; V2SFlow uses the same cosine alignment); first use for MRI. No ablation of the speaker path.) |
| M04 Use-time act | Audible read and spontaneous speech | Audible speech |  | ● Standard (No silent or mouthed condition.) |
| M05 Sensing | Midsagittal rtMRI, 83.28 fps, 84x84 | Midsagittal rtMRI corpus |  | ● Standard (Higher frame rate than USC-TIMIT.) |
| M06 Decoding | EfficientNetV2-B0, E-Branchformer, FiLM, F0 head, BigVGAN-v2 | Image encoder, sequence model, neural vocoder |  | ● Standard (Encoder from the group's earlier system; vocoder fine-tuned on predicted mel-spectrograms.) |
| M07 Runtime aids | No reference speech, no language model | None |  | ● Standard (Speaker information comes from the MRI alone.) |
| M08 Output | Speech waveform | Speech waveform |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Recognizer transcripts of the original audio | Corpus transcripts |  | ● Standard (The corpus has no verbatim transcripts.) |
| M12 Evaluation | 43/4/4 held-out speakers; dWER, F0, SECS; one split | Per-speaker models, of 14 | 8 of 14 | ● Standard (Held-out speakers tested before (5 of 14); no earlier system run on the split; no ablation; 4 test speakers.) |
| M13 Hardware & limits | Offline; one GPU, 4 hours, 33M parameters | Offline laboratory study |  | ● Standard (MRI scanner required.) |

</details>

## Verdict

There was no earlier number on the same measure: speech decoded from the MRI of four held-out USC 75-Speaker speakers reaches dWER 8.2-23.5% (4.5-11.1% on read speech) [[1]](#ref-1), while the closest earlier held-out-speaker result, 17.06% WER over ten folds, scores text predicted on another corpus [[2]](#ref-2), and no later system reports one (Appendix). Both changed components are standard: a speaker vector predicted from the articulatory input and aligned to an audio speaker embedding (M03) existed for ultrasound [[3]](#ref-3) and lip video [[4]](#ref-4), and held-out test speakers (M12) were used by five of 14 classified earlier MRI-to-speech systems (Appendix). The strongest confound is the missing run without the speaker path (Sec. 5), so the paper does not show that the MRI-derived vector carries either score. As the authors concede (Sec. 5), same-gender pairs score like the diagonal in Table 4; beyond that, cross-gender pairs score only 0.02-0.07 lower<!--calc-->, on the embedding type the model was trained to match, so even the gender separation rests on a small margin.

## Against the field, component by component

### M03 Training: speaker representation learned from the MRI

**Usual approach:** 12 of 22 classified earlier multi-speaker systems that synthesize speech from a non-acoustic signal take the speaker embedding from reference audio (Appendix), as in the TaL ultrasound and lip models [[5]](#ref-5). The paper predicts the vector from the MRI, matched to a frozen x-vector by a cosine loss (Sec. 3, Eq. 1), with no reference speech at use time (Sec. 4.3).

**State of the art:** No MRI system reports speaker similarity, so there is no matched value. In lip video, a video-derived embedding reaches 0.664 similarity on unseen LRS3 speakers (2024) [[4]](#ref-4), on another corpus and embedding model, so the target's 0.95-0.96 cannot be placed against it.

Seven of the 22 earlier systems already derive the speaker representation from the input signal (Appendix), starting with an ultrasound x-vector network that gave only a marginal reduction in spectral error inside a speech decoder [[3]](#ref-3) and a vision-guided embedding [[6]](#ref-6). The exact design, a time-pooled speaker encoder trained by cosine loss to a frozen speaker-verification embedding, is V2SFlow's [[4]](#ref-4); its ablation without that path lowers similarity from 0.664 to 0.587 but leaves WER at 28.7% against 28.5%. Standard: a known design moved to MRI. That ablation shows what the target lacks: a run without the speaker path would test the similarity claim, not the dWER.

### M12 Evaluation: held-out speakers for MRI-to-speech

**Usual approach:** Eight of 14 classified earlier MRI-to-speech systems train and test on the same speaker or build one model per speaker (Appendix) [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), including the group's own systems [[10]](#ref-10), [[11]](#ref-11). The paper uses a 43/4/4 speaker split of 51 speakers (Sec. 4.2).

**State of the art:** Held-out speakers were tested before with spectrogram error on two short utterances in cine and tagged MRI (2022-2023) [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15) and with 11.71-18.5% WER on the three folds shown (17.06% over ten) for text predicted on USC-TIMIT (2024) [[2]](#ref-2), which scores synthesized audio (15.18-17.32% WER) only for speakers seen in training; a 2025 system on the same 75-speaker data splits 8:2 without naming the unit and reports no intelligibility score [[16]](#ref-16). Corpus and reference differ, so no gap can be stated.

Standard, not a first demonstration: audio was decoded for held-out MRI speakers before [[14]](#ref-14), and intelligible speech was produced for unseen speakers through text [[2]](#ref-2); what the target adds is a measurement of direct decoding, without an anchor: no earlier system, including the group's speaker-dependent model, is run on the released split, and the audio path differs from the MRI path only in the speaker vector (Sec. 5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read and spontaneous speech, 51 of 75 speakers | Read speech in the scanner | – | standard |
| M02 Training-only supervision | Parallel denoised audio and a frozen audio x-vector | Parallel audio | – | standard |
| M03 Training and adaptation | Speaker vector predicted from the MRI, cosine-aligned to an x-vector | Reference-audio speaker embedding, of 22 (12) | – | standard |
| M04 Use-time action | Audible read and spontaneous speech | Audible speech | – | standard |
| M05 Sensors | Midsagittal rtMRI, 83.28 fps, 84x84 | Midsagittal rtMRI corpus | – | standard |
| M06 Processing and decoding | EfficientNetV2-B0, E-Branchformer, FiLM, F0 head, BigVGAN-v2 | Image encoder, sequence model, neural vocoder | – | standard |
| M07 Lexicon and LM | No reference speech, no language model | None | – | standard |
| M08 Output | Speech waveform | Speech waveform | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Recognizer transcripts of the original audio | Corpus transcripts | – | standard |
| M12 Evaluation | 43/4/4 held-out speakers; dWER, F0, SECS; one split | Per-speaker models, of 14 (8) | – | standard |
| M13 Device and cost | Offline; one GPU, 4 hours, 33M parameters | Offline laboratory study | – | standard |

## Where the claims outrun the evidence

- Speaker identity (Sec. 6). The authors concede limited within-gender discrimination (Sec. 5). The data go further: with two test speakers per gender, in three of four rows of Table 4 the other same-gender speaker scores as high as the true one, and in the fourth 0.01 lower<!--calc-->. SECS uses X-vector embeddings (Sec. 4.4), the type the MRI path is trained to imitate (Sec. 3), and no impostor test or listening test is reported.
- Linguistic accuracy (Sec. 6). "Favorable" has no comparator on the same speakers; dWER varies nearly threefold across the four test speakers<!--calc-->. The 51 speakers remain after 24 of 75 were removed<!--calc-->, 22 by a threshold on speaker-embedding dispersion (Sec. 4.2), with no results for them and one random split.
- Prosody (Sec. 5). The F0 correlation of 0.38-0.57 is read as relative F0 learned from the MRI, but there is no run without the F0 loss and no flat-contour baseline (Table 3).

## What the field needs next

- M03: the speaker path removed, fixed or swapped within gender, scored by a verification model not used in training, by listeners, and against MRI-free controls such as a cohort template [[17]](#ref-17) [concurrent].
- M12: the group's speaker-dependent model [[10]](#ref-10) and a text-route system [[2]](#ref-2) on the released split, test speakers rotated over all 51, and results on the excluded speakers.
- M05: a second rtMRI corpus and language, which the authors plan (Sec. 6).

## Questions for the authors

- Is the SECS X-vector the same checkpoint as the frozen training target?
- Were dWER references transcribed from enhanced or original audio?
- What do the 22 excluded speakers, other seeds and other splits give?

## Appendix: literature search

**M03 speaker-embedding-conditioning.** Inclusion rule: systems that synthesize speech audio from a non-acoustic speech signal (articulatory imaging including rtMRI, EMA/PMA, EMG, lip or face video) with one model shared across speakers and a speaker representation fed to the decoder, classified by where that representation comes from at use time (reference audio, speaker label, or the input signal itself); recognition-only systems, enhancement or separation with audio input, conversion from acoustic input and synthesis without a speaker representation are excluded; versions count once. Counts: 1,526 slot-filled unique studies; 42 unique studies by keyword matches (main text). All 53 keyword candidate records plus 3 added (the target, the MRI system it cites and one lip-to-speech system) received a decision: 33 records included, 23 excluded. Included: 23 earlier systems (first public before 2026-03), 22 classified: reference audio 12, derived from the input signal 7, speaker label 3; 1 unclassified; 1 [concurrent]. Usual design: speaker embedding from reference audio, 12 of 22 (confirmed). Papers read: [[3]](#ref-3), [[6]](#ref-6), [[4]](#ref-4) (deciding priors; the last also the state of the art in another signal). Known-item recall 1.0 (3 of 3).

**M12 rtmri-decoding-test-split.** Inclusion rule: systems that produce speech audio or vocoder-ready acoustic features from recorded vocal-tract MRI, classified by the speaker relation between training and test (per-speaker models, held-out test speakers, or a pooled split whose unit is not stated); MRI recognition, inversion, segmentation, analysis, acquisition, articulatory synthesizers not driven by a recorded MRI sequence and non-MRI decoders are excluded; versions count once. Counts: 6,960 slot-filled unique studies; 88 unique studies by keyword matches (main text). All 90 keyword candidate records plus 13 added from the target's reference list and arXiv received a decision: 20 records included, 83 excluded. Included: 16 earlier systems, 14 classified: per-speaker models 8 [[18]](#ref-18), [[7]](#ref-7), [[8]](#ref-8), [[10]](#ref-10), [[9]](#ref-9), [[19]](#ref-19), [[11]](#ref-11), [[20]](#ref-20), held-out speakers 5 [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15), [[2]](#ref-2), pooled split with unstated unit 1 [[16]](#ref-16); 2 unclassified, speaker setting not stated [[21]](#ref-21), [[22]](#ref-22); 2 [concurrent]: one from the same group, unclassified [[23]](#ref-23), one with held-out speakers [[17]](#ref-17); no later system. Usual design: per-speaker models, 8 of 14 (confirmed). Papers read: [[2]](#ref-2), [[12]](#ref-12), [[14]](#ref-14), [[16]](#ref-16), [[8]](#ref-8), [[10]](#ref-10), [[9]](#ref-9). Known-item recall 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Otani, Y., Sawada, S., Ohmura, H., Katsurada, K. “Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data.” *Proc. Interspeech 2026*, 2026, 5429-5434. doi:[10.21437/Interspeech.2026-3379](https://doi.org/10.21437/Interspeech.2026-3379). Target. First public September 2026 (Interspeech 2026). [wiki: isca-otani26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-otani26_interspeech/article.md)
2. <a id="ref-2"></a>Shah, N., Kashyap, A., Karande, S., Gandhi, V. “MRI2Speech: Speech Synthesis from Articulatory Movements Recorded by Real-time MRI.” *Proc. IEEE ICASSP 2025*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889895](https://doi.org/10.1109/ICASSP49660.2025.10889895). arXiv:[2412.18836](https://arxiv.org/abs/2412.18836). Prior; arXiv v1 25 Dec 2024; held-out-speaker folds on USC-TIMIT MRI.
3. <a id="ref-3"></a>Shandiz, A. H., Tóth, L., Gosztolya, G., Markó, A., Csapó, T. G. “Neural Speaker Embeddings for Ultrasound-Based Silent Speech Interfaces.” *Proc. Interspeech 2021*, 2021, 1932-1936. doi:[10.21437/Interspeech.2021-1466](https://doi.org/10.21437/Interspeech.2021-1466). arXiv:[2106.04552](https://arxiv.org/abs/2106.04552). Prior; arXiv v1 June 2021. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-speaker-embeddings-for-ultrasound-based-silent-speech-interfaces) [wiki: isca-shandiz21-usspeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shandiz21-usspeaker/article.md) [wiki: isca-shandiz21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shandiz21_interspeech/article.md) [wiki: arxiv-2106.04552](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.04552/article.md) [wiki: doi-10.21437-interspeech.2021-1466](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2021-1466/article.md)
4. <a id="ref-4"></a>Choi, J., Kim, J., Li, J., Chung, J. S., Liu, S. “V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow.” *Proc. IEEE ICASSP 2025*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889780](https://doi.org/10.1109/ICASSP49660.2025.10889780). arXiv:[2411.19486](https://arxiv.org/abs/2411.19486). Prior; arXiv v1 29 Nov 2024. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/v2sflow-video-to-speech-generation-with-speech-decomposition-and-rectified-flow) [wiki: arxiv-2411.19486](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.19486/article.md)
5. <a id="ref-5"></a>Ribeiro, M. S., Sanger, J., Zhang, J., Eshky, A., Wrench, A., Richmond, K., et al. “TaL: A Synchronised Multi-Speaker Corpus of Ultrasound Tongue Imaging, Audio, and Lip Videos.” *Proc. IEEE Spoken Language Technology Workshop (SLT)*, 2021, 1109-1116. doi:[10.1109/SLT48900.2021.9383619](https://doi.org/10.1109/SLT48900.2021.9383619). arXiv:[2011.09804](https://arxiv.org/abs/2011.09804). Prior; arXiv 2011.09804. [wiki: arxiv-2011.09804](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.09804/article.md)
6. <a id="ref-6"></a>Choi, J., Hong, J., Ro, Y. M. “DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding.” *Proc. IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 7778-7787. doi:[10.1109/ICCV51070.2023.00718](https://doi.org/10.1109/ICCV51070.2023.00718). arXiv:[2308.07787](https://arxiv.org/abs/2308.07787). Prior; arXiv 2308.07787. [wiki: arxiv-2308.07787-diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.07787-diffv2s/article.md) [wiki: cvf23-choi_diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-choi_diffv2s/article.md)
7. <a id="ref-7"></a>Csapó, T. G. “Speaker Dependent Articulatory-to-Acoustic Mapping Using Real-Time MRI of the Vocal Tract.” *Proc. Interspeech 2020*, 2020, 2722-2726. doi:[10.21437/Interspeech.2020-15](https://doi.org/10.21437/Interspeech.2020-15). arXiv:[2008.00889](https://arxiv.org/abs/2008.00889). Prior; arXiv 2008.00889. [wiki: isca-csapo20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20_interspeech/article.md) [wiki: arxiv-2008.00889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.00889/article.md)
8. <a id="ref-8"></a>Yu, Y., Shandiz, A. H., Tóth, L. “Reconstructing Speech from Real-Time Articulatory MRI Using Neural Vocoders.” *Proc. 29th European Signal Processing Conference (EUSIPCO)*, 2021, 945-949. doi:[10.23919/EUSIPCO54536.2021.9616153](https://doi.org/10.23919/EUSIPCO54536.2021.9616153). arXiv:[2104.11598](https://arxiv.org/abs/2104.11598). Prior; arXiv 2104.11598. [wiki: arxiv-2104.11598](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.11598/article.md)
9. <a id="ref-9"></a>Wu, P., Li, T., Lu, Y., Zhang, Y., Lian, J., Black, A. W., et al. “Deep Speech Synthesis from MRI-Based Articulatory Representations.” *Proc. Interspeech 2023*, 2023, 5132-5136. doi:[10.21437/Interspeech.2023-2316](https://doi.org/10.21437/Interspeech.2023-2316). arXiv:[2307.02471](https://arxiv.org/abs/2307.02471). Prior; arXiv 2307.02471. [wiki: isca-wu23k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu23k_interspeech/article.md) [wiki: arxiv-2307.02471](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.02471/article.md)
10. <a id="ref-10"></a>Otani, Y., Sawada, S., Ohmura, H., Katsurada, K. “Speech Synthesis from Articulatory Movements Recorded by Real-time MRI.” *Proc. Interspeech 2023*, 2023, 127-131. doi:[10.21437/Interspeech.2023-286](https://doi.org/10.21437/Interspeech.2023-286). Prior; same group as the target. [wiki: isca-otani23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-otani23_interspeech/article.md)
11. <a id="ref-11"></a>Otani, Y., Sawada, S., Ohmura, H., Katsurada, K. “Investigating F0 Estimation in Speech Synthesis from Real-time MRI Articulatory Data.” *Proc. IEEE ICASSP 2025*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10890069](https://doi.org/10.1109/ICASSP49660.2025.10890069). Prior; same group as the target.
12. <a id="ref-12"></a>Liu, X., Xing, F., Stone, M., Prince, J. L., Kim, J., El Fakhri, G., et al. “CMRI2SPEC: Cine MRI Sequence to Spectrogram Synthesis via a Pairwise Heterogeneous Translator.” *Proc. IEEE ICASSP 2022*, 2022, 1481-1485. doi:[10.1109/ICASSP43922.2022.9746381](https://doi.org/10.1109/ICASSP43922.2022.9746381). Prior; leave-one-subject-out on two nonce words. [wiki: pmc-9544268-cmri2spec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9544268-cmri2spec/article.md)
13. <a id="ref-13"></a>Liu, X., Xing, F., Prince, J. L., Zhuo, J., Stone, M., El Fakhri, G., et al. “Tagged-MRI Sequence to Audio Synthesis via Self Residual Attention Guided Heterogeneous Translator.” *Proc. MICCAI 2022, Lecture Notes in Computer Science*, 2022, 376-386. doi:[10.1007/978-3-031-16446-0_36](https://doi.org/10.1007/978-3-031-16446-0_36). arXiv:[2206.02284](https://arxiv.org/abs/2206.02284). Prior; arXiv 2206.02284.
14. <a id="ref-14"></a>Liu, X., Xing, F., Prince, J. L., Stone, M., El Fakhri, G., Woo, J. “Synthesizing audio from tongue motion during speech using tagged MRI via transformer.” *Proc. SPIE Medical Imaging 2023*, 2023. arXiv:[2302.07203](https://arxiv.org/abs/2302.07203). Prior; arXiv 2302.07203.
15. <a id="ref-15"></a>Liu, X., Xing, F., Stone, M., Zhuo, J., Fels, S., Prince, J. L., et al. “Speech Audio Synthesis from Tagged MRI and Non-Negative Matrix Factorization via Plastic Transformer.” *Proc. MICCAI 2023*, 2023. arXiv:[2309.14586](https://arxiv.org/abs/2309.14586). Prior; arXiv 2309.14586.
16. <a id="ref-16"></a>Li, Y., Jiang, H., Ma, Y., Qin, S., Woo, J., Xing, F. “Speech Audio Generation from Dynamic MRI via a Knowledge Enhanced Conditional Variational Autoencoder.” *Proc. MICCAI 2025, Lecture Notes in Computer Science*, 2025, 619-629. doi:[10.1007/978-3-032-04947-6_59](https://doi.org/10.1007/978-3-032-04947-6_59). arXiv:[2503.06588](https://arxiv.org/abs/2503.06588). Prior; arXiv v1 9 Mar 2025.
17. <a id="ref-17"></a>Vrancic, K., Xing, F., Zhuo, J., Stone, M., Prince, J. L., Woo, J. “Evaluating Cine and Tagged MRI-to-Speech Synthesis with Complementary Metrics and MRI-Free Controls.” *arXiv preprint*, 2026. arXiv:[2611.33786](https://arxiv.org/abs/2611.33786). Leave-one-subject-out folds with MRI-free controls. [concurrent]
18. <a id="ref-18"></a>Toutios, A., Sorensen, T., Somandepalli, K., Alexander, R., Narayanan, S. S. “Articulatory Synthesis Based on Real-Time Magnetic Resonance Imaging Data.” *Proc. Interspeech 2016*, 2016, 1492-1496. doi:[10.21437/Interspeech.2016-596](https://doi.org/10.21437/Interspeech.2016-596). Prior; one speaker. [wiki: isca-toutios16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toutios16_interspeech/article.md)
19. <a id="ref-19"></a>Wu, P., Yu, B., Scheck, K., Black, A. W., Krishnapriyan, A. S., Chen, I. Y., et al. “Deep Speech Synthesis from Multimodal Articulatory Representations.” *arXiv preprint*, 2024. arXiv:[2412.13387](https://arxiv.org/abs/2412.13387). Prior. [wiki: arxiv-2412.13387](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.13387/article.md)
20. <a id="ref-20"></a>Foley, S., Lee, J., Huang, K., Shi, X., Lee, Y., Goldstein, L., et al. “A long-form single-speaker real-time MRI speech dataset and benchmark.” *arXiv preprint*, 2025. arXiv:[2509.14479](https://arxiv.org/abs/2509.14479). Prior; one speaker.
21. <a id="ref-21"></a>Tanji, R., Ohmura, H., Katsurada, K. “Using Transposed Convolution for Articulatory-to-Acoustic Conversion from Real-Time MRI Data.” *Proc. Interspeech 2021*, 2021, 3176-3180. doi:[10.21437/Interspeech.2021-906](https://doi.org/10.21437/Interspeech.2021-906). Prior; same group as the target.
22. <a id="ref-22"></a>Trencsenyi, R., Czap, L. “Ultrasound- and MRI-based Speech Synthesis Applying Neural Networks.” *Proc. 25th International Carpathian Control Conference (ICCC)*, 2024, 1-6. doi:[10.1109/ICCC62069.2024.10569956](https://doi.org/10.1109/ICCC62069.2024.10569956). Prior.
23. <a id="ref-23"></a>Otani, Y., Sawada, S., Ohmura, H., Katsurada, K. “Speech synthesis from real-time MRI articulatory data with precise F0 reproduction.” *Acoustical Science and Technology*, 2026, 47(4), 314-323. doi:[10.1250/ast.e25.75](https://doi.org/10.1250/ast.e25.75). Same group as the target. [concurrent]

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
- [`components/M03/speaker-embedding-conditioning.csv`](../../components/M03/speaker-embedding-conditioning.csv): M03 topic "speaker-embedding-conditioning", every candidate paper with its decision (1526 slot-filled, 42 pattern match, usual design in 20, 4 read in full)
- [`components/M12/rtmri-decoding-test-split.csv`](../../components/M12/rtmri-decoding-test-split.csv): M12 topic "rtmri-decoding-test-split", every candidate paper with its decision (6960 slot-filled, 88 pattern match, usual design in 11, 5 read in full)


## More reviews in Other sensors

- [An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech](../an-in-sensor-communication-electronic-textile-for-imperceptible-and-ultrarobust-silent-speech/) (2026). No shared benchmark with earlier neck-worn or radio-frequency speech sensors (98.7% on five phrases); its surface-wave textile is new, but no aphasic user was tested.
- [Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces](../metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph/) (2026). First EMG-speech result for enrolling unseen silent words from one example (82.85%, 20 words); the scheme existed on lip video since 2017, and the best setup still trains on each new user.
- [Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication](../optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu/) (2026). Below the best matched result on its own data (64.9% vs 67.19%, uncued intended yes/no). The 7-8-sensor gain is a selection-curve peak with no independent held-out score; no movement control.
- [Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control](../personalizing-myoelectric-silent-speech-interfaces-via-cross-speaker-training-and-voice-timbre-contr/) (2026). First causal silent-EMG voice synthesis with a selectable voice (32 ms, 17 speakers); silent-speech error rates stay at 60.1-68.6% and the cross-speaker gain is set against from-scratch models.
- [Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers](../tongue2speech-real-time-speech-synthesis-from-tongue-ultrasound-videos-via-spatiotemporal-transformers/) (2026). Lowest reported tongue-only error on the TaL speaker (15.93% vs 27.9% earlier), but scored by another recognizer without a natural-speech reference, and three of six baselines failed.
- [UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions](../ultraunet-real-time-ultrasound-tongue-segmentation-for-diverse-linguistic-and-imaging-conditions/) (2026). No shared yardstick: Dice 0.855 ties the authors' own U-Net (0.853) within spread; 250 fps follows 287 fps in 2022; annotator agreement never measured; widest one-source cross-corpus test.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
