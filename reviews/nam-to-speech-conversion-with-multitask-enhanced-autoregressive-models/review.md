# NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models

Neil Shah, Shirish Karande, Vineet Gandhi. Interspeech 2025, 2025. DOI: [10.21437/Interspeech.2025-1537](https://doi.org/10.21437/Interspeech.2025-1537)

## Verdict

Trained on 83.52 h of real and synthetic pairs, more than any comparator, the paper [[1]](#ref-1) set the lowest NAM-to-speech WER on three of four speakers of two public corpora, 16.97% on StethoText S01 against 20.78% for the best StethoSpeech configuration [[2]](#ref-2) (Tables 1-2) and 17.85% on MultiNAM S1 against 26.38% for the group's pooled StethoSpeech [[3]](#ref-3), but not on MultiNAM S2 (40.10% against 32.61%); no later study reports on these corpora (Appendix). The gain comes from an alignment-free autoregressive decoder (M06), character heads and about 60 h of synthetic pairs together, and no run isolates the decoder; its design follows speech-to-speech translation [[4]](#ref-4), and an attention sequence-to-sequence whisper converter without time alignment appeared in 2019 [[5]](#ref-5), uncited. Trained on one speaker the system scores 89.16% against 20.78% (Table 1). The character decoders and text-to-speech target (M02) are standard; an intermediate-layer phone decoder served whisper conversion in 2020 [[6]](#ref-6). The 59.19% headline uses a StethoSpeech trained with synthetic pairs that the authors say harm it (§4.2), and intelligibility rests on one recognizer, without listeners or repeated runs.

## Against the field, component by component

### M06 Processing and decoding: pairing of input and output time

**Usual approach:** Of 30 earlier murmur or whisper converters (Appendix), 18 map frames synchronously on time-aligned or duration-matched pairs, from GMM mapping [[7]](#ref-7) to a k-frame-to-k-frame whisper transformer [[6]](#ref-6); 7 preserve the input length without aligned pairs; 3, all from this group, decode non-autoregressively onto a time-aligned simulated target [[8]](#ref-8), [[2]](#ref-2), [[3]](#ref-3); one decodes whisper with attention and no time alignment [[5]](#ref-5). The paper does this for murmur, to 100 HuBERT units (§3.3), as in [[4]](#ref-4).

**State of the art:** The paper (2025) is the latest result on StethoText and MultiNAM, except MultiNAM S2, where the pooled aligned decoder (2024) at 32.61% remains best [[3]](#ref-3); [concurrent] and [later] whisper converters (2025-2026) still pair frames (Appendix).

With data, split and recognizer matched, it reaches 18.44% WER on all speakers against 45.19%, and is lower for each of the four speakers (Table 2). The decoder alone, without heads, gives 39.48% (Table 3), above the 26.38% and 32.61% of the pooled aligned decoder on MultiNAM [[3]](#ref-3), on different test sets. On the smallest speaker, MultiNAM S2 (2.30 h), the pooled aligned decoder stays ahead, suggesting the aligned route still suits speakers with little data<!--calc-->. Verdict: ahead on result, as the best system of its time on three of four speakers, with more training data than the comparators and no repeated runs.

### M02 Training-only supervision: target and auxiliary text loss

**Usual approach:** Of the same 30 converters, 18 train on recorded speech or whisper time-aligned with the input, one on unaligned recorded pairs [[5]](#ref-5), 3 on synthesized time-aligned targets, none on a synthesized target without alignment (Appendix). Of 28 with a known design, 3 add a text or phone loss: a triphone decoder after N encoder sub-layers [[6]](#ref-6) and a CTC head [[8]](#ref-8), [[3]](#ref-3). Outside this population, atypical speech was converted into one voice with spectrogram and phoneme decoders [[9]](#ref-9).

**State of the art:** The group's pooled CTC-head decoder (2024) gives 26.38% and 32.61% on MultiNAM [[3]](#ref-3); the heads here are not ablated on those test sets.

The heads carry the largest single effect, 39.48% to 18.44% WER (Table 3), but their layers come from "preliminary experiments" on unnamed data (§3.3). Verdict: standard; the placement is new, the idea is not.

### M12 Evaluation: baseline configuration and listener test

**Usual approach:** Of 28 earlier converters with a known protocol, 18 report a listener rating or transcription and 8 an ASR error rate (Appendix). Here whisper-medium WER on a 5% split only (§4).

**State of the art:** Listener dictation of converted murmur, ten listeners (2005) [[7]](#ref-7); the held-out speakers S03 to S12 come with the StethoText design [[2]](#ref-2) (§4).

The baseline condition undoes the 59.19% headline. Table 2 trains StethoSpeech with synthetic pairs that reduce "its performance" (§4.2); Table 4 drops them (§4.4). Its MultiNAM rates, 75.89% and 135.30%, are 2.9 and 4.1 times the 26.38% and 32.61% of the group's pooled run [[3]](#ref-3)<!--calc-->, whose per-speaker rows equal Table 1. Against the best earlier numbers the reduction is 18%, 32%, 32% and minus 23% for the four speakers<!--calc-->. The zero-shot gap, 27.72% against 32.37% for S11, also reflects about 60 h more synthetic training data (§4.4), which §4.4 omits. Verdict: behind; 18 earlier converters, the best read being [[7]](#ref-7), test listeners.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Healthy speakers murmuring read sentences | Read sentences | – | standard |
| M02 Training-only supervision | Unaligned TTS target; character heads | Recorded, time-aligned target (18) | – | standard |
| M03 Training and adaptation | Pooled speakers plus about 60 h synthetic pairs | Per-speaker training | – | standard |
| M04 Use-time action | Murmur | Murmur or whisper | – | standard |
| M05 Sensors | Clinical stethoscope behind the ear | NAM microphone or stethoscope | – | standard |
| M06 Processing and decoding | Autoregressive NAM-to-unit transformer | Frame-synchronous on aligned pairs (18) | – | ahead |
| M07 Lexicon and LM | None at use time | None | – | standard |
| M08 Output | Speech in one voice via unit HiFi-GAN | Speech audio | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Transcript text | Prompt text | – | standard |
| M12 Evaluation | Whisper-medium WER, no listeners | Listener rating or transcription (18) | – | behind |
| M13 Device and cost | Offline; compute not reported | Offline | – | standard |

## Where the claims outrun the evidence

- "Highly intelligible speech consistently" (§4.2): MultiNAM S02 stays at 40.10% WER (Table 2), by one recognizer.
- §4.4 gives the zero-shot range as 27.72% to 33.70%, but the "all male" row is 34.81% (Table 4); the "intra-gender" test is cross-gender.

## What the field needs next

- M06: both decoders on the same pooled data without synthetic pairs, and a curve over hours per speaker.
- M02: auxiliary layers chosen on a validation split.
- M12: fixed public splits for StethoText and MultiNAM, listener transcription next to ASR, repeated runs.

## Questions for the authors

- Are the 5% test splits those of StethoSpeech and the MultiNAM paper, and do test transcripts occur in training text?
- What does StethoSpeech score on the pooled test without synthetic pairs?
- Which data chose the auxiliary layers? How much do error rates vary across runs?

## Appendix: literature search

- Population for all topics: systems converting non-audible murmur or whisper into audible speech audio; electrolaryngeal input, recognizers, enhancement without conversion, analysis studies, normal-to-whisper synthesis, speaker verification, corpora without a converter and overviews excluded; versions merged by real title. Dated at the target's first public date, 2025-08: prior before 2025-02, [concurrent] 2025-02 to 2026-02, [later] after. Earlier population 30 unique studies (16 murmur, 14 whisper); three have no source text in the collection (StethoSpeech, Mspec-Net, [[5]](#ref-5)) and are labelled from their abstracts and the citing papers. Design counts below are at the tier pattern match (keyword matches), each study labelled at its passage.
- M06 nam-whisper-converter-time-mapping. Inclusion rule: as above, classified by how input and output time axes are paired. Candidates: 60 unique studies among the whisper-conversion keyword matches, plus a main-text keyword search for sequence-to-sequence or autoregressive terms near murmur or whisper over the whole collection (2 further matches read at the matching passage, 1 included) and studies named in the citing papers; every candidate entry carries an include or exclude decision with its reason. Earlier 30: frame-synchronous on aligned or duration-matched pairs 18, length-preserving without aligned pairs 7, non-autoregressive with durations onto a time-aligned simulated target 3, attention or autoregressive without time correspondence 1, not stated 1. [concurrent] 1 and [later] 2 whisper converters, all frame-paired. Known-item recall 0.83 (5 of 6 seeds). Read in full: [[6]](#ref-6), [[8]](#ref-8), [[3]](#ref-3), [[7]](#ref-7), [[10]](#ref-10), target.
- M02 whisper-to-normal-training-pairing. Inclusion rule: topic table (whisper, NAM or alaryngeal speech converted to voiced speech, classified by supervision) with this review's filter. Earlier 30: recorded time-aligned target 18, recorded pairs without alignment 1, unpaired 4, no voiced target 3, not stated 1, synthesized time-aligned 3, synthesized without alignment 0; auxiliary text or phone loss 3 of 28 with a known design. Read in full: [[6]](#ref-6), [[8]](#ref-8), [[3]](#ref-3).
- M12 whisper-conversion-evaluation. Inclusion rule: topic table (same population, classified by evaluation measure) with this review's filter. Earlier 28 with a known protocol: listener rating or transcription 18, spectral distance 15, ASR error 8, none stated 3 (a study counts under every measure). Read in full: [[7]](#ref-7), [[3]](#ref-3), target.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Shah, N., Karande, S., Gandhi, V. “NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models.” *Proc. Interspeech 2025*, 2025, 5608-5612. doi:[10.21437/Interspeech.2025-1537](https://doi.org/10.21437/Interspeech.2025-1537). Target. [wiki: isca-shah25-nammultitask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah25-nammultitask/article.md) [wiki: isca-shah25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah25_interspeech/article.md)
2. <a id="ref-2"></a>Shah, N., Sahipjohn, N., Tambrahalli, V., Subramanian, R., Gandhi, V. “StethoSpeech: Speech Generation Through a Clinical Stethoscope Attached to the Skin.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2024, 8(3), 1-21. doi:[10.1145/3678515](https://doi.org/10.1145/3678515). Same group; the target's baseline (ref. [1]).
3. <a id="ref-3"></a>Shah, N., Karande, S., Gandhi, V. “Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset.” *ICASSP 2025 - 2025 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10890101](https://doi.org/10.1109/ICASSP49660.2025.10890101). arXiv:[2412.18839](https://arxiv.org/abs/2412.18839). Same group; the target's ref. [11]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset) [wiki: arxiv-2412.18839](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.18839/article.md)
4. <a id="ref-4"></a>Lee, A., Gong, H., Duquenne, P., Schwenk, H., Chen, P., Wang, C., et al. “Textless Speech-to-Speech Translation on Real Data.” *Proceedings of the 2022 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies*, 2022, 860-872. doi:[10.18653/v1/2022.naacl-main.63](https://doi.org/10.18653/v1/2022.naacl-main.63). Speech-to-speech translation; the target's ref. [31].
5. <a id="ref-5"></a>Lian, H., Hu, Y., Yu, W., Zhou, J., Zheng, W. “Whisper to Normal Speech Conversion Using Sequence-to-Sequence Mapping Model With Auditory Attention.” *IEEE Access*, 2019, 7, 130495-130504. doi:[10.1109/ACCESS.2019.2940700](https://doi.org/10.1109/ACCESS.2019.2940700). Not cited by the target.
6. <a id="ref-6"></a>Niranjan, A., Sharma, M. C., Gutha, S. B. C., Shaik, M. A. B. “End-to-End Whisper to Natural Speech Conversion using Modified Transformer Network.” *arXiv preprint*, 2020. arXiv:[2004.09347](https://arxiv.org/abs/2004.09347). Not cited by the target. [wiki: arxiv-2004.09347](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.09347/article.md)
7. <a id="ref-7"></a>Toda, T., Shikano, K. “NAM-to-Speech Conversion with Gaussian Mixture Models.” *Proc. Interspeech 2005*, 2005, 1957-1960. doi:[10.21437/Interspeech.2005-611](https://doi.org/10.21437/Interspeech.2005-611). The target's ref. [16]. [wiki: isca-toda05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda05_interspeech/article.md)
8. <a id="ref-8"></a>Shah, N., Karande, S., Gandhi, V. “Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models.” *Proc. Interspeech 2024*, 2024, 2470-2474. doi:[10.21437/Interspeech.2024-672](https://doi.org/10.21437/Interspeech.2024-672). arXiv:[2407.18541](https://arxiv.org/abs/2407.18541). Same group; the target's ref. [10]. [wiki: arxiv-2407.18541](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.18541/article.md) [wiki: isca-shah24-namssl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah24-namssl/article.md)
9. <a id="ref-9"></a>Biadsy, F., Weiss, R. J., Moreno, P. J., Kanevsky, D., Jia, Y. “Parrotron: An End-to-End Speech-to-Speech Conversion Model and its Applications to Hearing-Impaired Speech and Speech Separation.” *Proc. Interspeech 2019*, 2019, 4115-4119. doi:[10.21437/Interspeech.2019-1789](https://doi.org/10.21437/Interspeech.2019-1789). arXiv:[1904.04169](https://arxiv.org/abs/1904.04169). Atypical-speech conversion; outside the murmur and whisper population.
10. <a id="ref-10"></a>Gao, T., Zhou, J., Wang, H., Tao, L., Kwan, H. K. “Attention-Guided Generative Adversarial Network for Whisper to Normal Speech Conversion.” *arXiv preprint*, 2021. arXiv:[2111.01342](https://arxiv.org/abs/2111.01342). [wiki: arxiv-2111.01342](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01342/article.md)
