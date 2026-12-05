# Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video

Dmitriy Serdyuk, Otavio Braga, Olivier Siohan. Interspeech 2022. [doi:10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920) · [arXiv:2201.10439](https://arxiv.org/abs/2201.10439)

## Verdict

The paper [[1]](#ref-1) changes one component, the visual front end (M06), replacing a VGG (2+1)D with a transformer over 32×32×8 tubelets; the change is standard, because the authors' workshop paper introduced it [[2]](#ref-2) and neither paper separates front-end type from front-end size. The video-only gain (31.4% vs 34.9% WER on YTDEV18, 17.0% vs 20.0% on LRS3-TED) was the best LRS3 lip-reading figure of its time, but it is a capacity and data result: the same group later reached 12.8% with a linear-projection front end and 13.2% with a longer-trained ViT Conformer [[3]](#ref-3). The audio-visual results do not favour the transformer: clean LRS3-TED is 1.6% with or without video, and on YTDEV18 ViT minus VGG ranges from −0.3 to +0.7 points (inference). Evaluation (M12) is behind its own lineage, which gave 95% confidence intervals in 2019 [[4]](#ref-4). The proceedings abstract states video-only numbers (34.9%, 19.3%) found in no ViT row of Table 1, and its 1.6% "state of the art" trails the 1.3% of [concurrent] AV-HuBERT in its own Table 3 [[5]](#ref-5).

## Against the field, component by component

### M06 Processing: visual front end

**Usual approach:** Before 2021-07, learned front ends for mouth video used spatiotemporal convolution: 94 of 600 prior studies in the topic table match 3D convolution and 6 a factorized (2+1)D front end (pattern match, unique studies; Appendix), including the Google lineage [[6]](#ref-6), [[4]](#ref-4) and the best public-data system of the period [[7]](#ref-7).

**State of the art:** The like-for-like best (2023) is the same group's linear-projection front end: 12.8% LRS3 video-only WER with 100k h of YouTube and no external LM, 25% relative below this paper's 17.0% [[3]](#ref-3); with public data only, 16.9% [[8]](#ref-8) [later].

None of the 600 prior studies (pattern match, Appendix) applies a transformer to pixel patches of mouth video; the 5 prior transformer matches are transformers on CNN features, a ViT-style fusion module or false matches. The workshop paper [[2]](#ref-2) is the first such front end and the target extends it (§1); [concurrent] [[9]](#ref-9) keeps a CNN under transformer pooling. The video-only gain repeats over two test sets and two encoders but is confounded: the workshop paper's Table 4 gives the ViT front end 37.2 M parameters and 520.7 GFLOPS against 7.0 M and 299.3 GFLOPS for VGG (2+1)D, a 5.3-fold parameter gap (inference) this paper never reports. Later evidence assigns the gain to capacity and training time: a 1.6 M-parameter linear projection with a larger encoder does better, and the group concludes that vision-transformer front ends "are not necessary" [[3]](#ref-3).

### M12 Evaluation: noise tests and run spread

**Usual approach:** Prior AVSR studies add noise at stated SNRs (55 of 106; babble 40) and rarely report run spread (5 of 106; pattern match, Appendix). The paper follows this: babble at 20/10/0 dB plus overlap, a lone run per cell.

**State of the art:** On LRS3 with NoiseX babble at 0 dB, the group's later Conformer system (2023) gives 0.9% clean and 1.9% noisy audio-visual WER (100k h) against 1.6% and 2.9% here (90k h), as tabulated by [[10]](#ref-10) (2024); its 0.76% clean best uses other noise files when noisy (Table 3 caption).

Behind, against the best comparable work: four earlier AVSR systems in the table report run spread, among them the group's YouTube-scale RNN-T [[4]](#ref-4) and [[11]](#ref-11). Front-end differences here are tenths of a point (LRS3-TED 0 dB: 2.9% vs 3.1%), and the workshop paper warned that the LRS3-TED eval set is small and gives higher variance [[2]](#ref-2). Only the audio-only to audio-visual gap under noise (6.1% to 2.9% at 0 dB) stands without a spread.

### M13 Device and cost: front-end size

**Usual approach:** In this lineage front-end comparisons report size: the workshop version gave GFLOPS, parameters and latency [[2]](#ref-2); this paper drops them.

**State of the art:** A 1.6 M-parameter linear projection (2023) replaces the 37.3 M-parameter ViT with lower WER [[3]](#ref-3). Not reported, since the claim is a front-end comparison.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | YouTube AV training with multi-style noise | Recorded speech video | – | standard |
| M02 Training-only supervision | About 90k h YouTube, captions agreeing with ASR | Transcribed video | – | standard |
| M03 Training and adaptation | LRS3-TED fine-tuning, 50:50 mix | Fine-tune on target corpus | – | standard |
| M04 Use-time action | Overt speech; attention speaker selection | Overt speech | – | standard |
| M05 Sensors | Mouth crop 128x128; 80 log-Mel | Camera video and microphone | – | standard |
| M06 Processing and decoding | 6-layer transformer on 32x32x8 tubelets | 3D convolution front end (pattern match 94) | [[3]](#ref-3) (2023): LRS3 video-only 12.8% WER, linear projection, 100k h | standard |
| M07 Lexicon and LM | No external LM stated | None | – | standard |
| M08 Output | Characters (RNN-T) | Text | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | YTDEV18 (professional transcripts); LRS3-TED | Corpus references | – | standard |
| M12 Evaluation | Babble 20/10/0 dB and overlap; no spread | Stated-SNR noise, no run spread (pattern match 55) | [[10]](#ref-10) (2024): 0.9% clean, 1.9% at 0 dB babble (LP Conformer) | behind |
| M13 Device and cost | Size and FLOPs not reported | Size and latency reported | – | not reported |

## Where the claims outrun the evidence

- Abstract: 34.9% and 19.3% with "10% and 9%" gains match no ViT row; Table 1 gives 31.4% and 17.0%, and 34.9% is the VGG row. arXiv v3 corrects the abstract to 31.4%, 17.0%, 10% and 15%.
- The 1.6% claim credits video for an audio result: audio-only also scores 1.6% (Table 3), which the authors concede makes TED "nearly saturated" (§4.4).
- Tables 1 and 2 repeat the workshop paper's transformer-encoder rows, while its LRS3-TED audio-visual rows (VGG 3.9%, ViT 3.6%) became 3.3% and 3.3% here (Table 3), unexplained.
- The 2% multi-person reduction rests on Fig. 3 alone; §4.3 names 2, 4 or 8 distractors, the plot 2, 4, 6 and 8 speakers.
- The authors note their training set differs from prior work (§4.1) but, unlike the workshop paper, omit its overlap with LRS3-TED.

## What the field needs next

- M06: parameter- and FLOP-matched ViT, (2+1)D and linear-projection front ends at a fixed encoder and training time, on public data.
- M12: seeds or confidence intervals for front-end differences under one point.
- M12: tabulated multi-person WER on real multi-face video.

## Questions for the authors

- Are the transformer-encoder rows of Tables 1 and 2 the workshop runs, and why did the LRS3-TED audio-visual rows change?
- Do speakers or videos overlap between the YouTube training set and YTDEV18 or LRS3-TED?
- What are the parameters and FLOPs of both front ends?
- How many runs, which beam and which text normalization lie behind each WER?

## Appendix: literature search

- M06, articulator-video-spatiotemporal-front-end. Inclusion rule: studies that decode text, speech or acoustic features from articulator video (lip or face camera, ultrasound) with a trained network, classified by how temporal context enters the image front end; reviews and hand-crafted pipelines count as pattern matches (upper bound). Ledger counts: 7,345 slot-filled, 1,342 pattern match (unique studies). Before 2021-07: 600 unique studies; 3D convolution 94, factorized (2+1)D 6, transformer front-end wording 5 (none a pixel-patch transformer), tubelet or patch embedding 1. Concurrent: 55. Read in full: [[2]](#ref-2) (same group, the version the target extends), [[3]](#ref-3) (state of the art). Known-item recall 1.0.
- M12, avsr-noise-and-run-variability-protocol. Inclusion rule: audio-visual speech recognition studies, classified by the noise test and run-variability reporting their full text names. Ledger counts: 6,960 slot-filled, 349 pattern match (unique studies). Before 2021-07: 106; additive noise at stated SNR 55, babble 40, run spread 5 (4 AVSR systems). Read in full: [[4]](#ref-4) (prior), [[10]](#ref-10) (state of the art). Known-item recall 1.0.
- M12, lrs3-visual-only-wer. Inclusion rule: studies reporting visual-only WER on the LRS3 test set, any training regime. Ledger counts: 6,960 slot-filled, 258 pattern match (unique studies); usual design 18 slot-filled of 141. Read in full: [[3]](#ref-3), [[8]](#ref-8) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video.bib](transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video.bib).

1. <a id="ref-1"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video.” *Interspeech 2022*, 2022, 2833-2837. doi:[10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920). arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). Target. [wiki: isca-serdyuk22-videofrontend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22-videofrontend/article.md) [wiki: isca-serdyuk22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22_interspeech/article.md) [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md)
2. <a id="ref-2"></a>Serdyuk, D., Braga, O., Siohan, O. “Audio-Visual Speech Recognition is Worth 32x32x8 Voxels.” *arXiv preprint*, 2021. arXiv:[2109.09536](https://arxiv.org/abs/2109.09536). Same-group workshop paper that the target extends (target ref. [14]). [concurrent] [wiki: arxiv-2109.09536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.09536/article.md)
3. <a id="ref-3"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformers are All You Need for Visual Speech Recognition.” *arXiv preprint*, 2023. arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). Later; same group. [later] [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
4. <a id="ref-4"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *2019 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md) [wiki: doi-10.1109-asru46091.2019.9004036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru46091.2019.9004036/article.md)
5. <a id="ref-5"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *arXiv preprint*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Concurrent. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
6. <a id="ref-6"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
7. <a id="ref-7"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *arXiv preprint*, 2021. arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
8. <a id="ref-8"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *arXiv preprint*, 2023. arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Later. [later] [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md)
9. <a id="ref-9"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Sub-word Level Lip Reading With Visual Attention.” *arXiv preprint*, 2021. arXiv:[2110.07603](https://arxiv.org/abs/2110.07603). Concurrent. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sub-word-level-lip-reading-with-visual-attention) [wiki: arxiv-2110.07603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2110.07603/article.md) [wiki: cvf-prajwal22-subword-vtp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal22-subword-vtp/article.md) [wiki: cvpr22-prajwal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvpr22-prajwal/article.md)
10. <a id="ref-10"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *arXiv preprint*, 2024. arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md)
11. <a id="ref-11"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Prior. [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
