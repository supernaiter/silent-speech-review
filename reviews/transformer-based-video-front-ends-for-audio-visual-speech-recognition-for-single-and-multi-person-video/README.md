# Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video

Dmitriy Serdyuk, Otavio Braga, Olivier Siohan. Interspeech 2022. [doi:10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920) · [arXiv:2201.10439](https://arxiv.org/abs/2201.10439)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | YouTube AV training with multi-style noise | Recorded speech video |  | ● Standard (Same recipe as the workshop paper.) |
| M02 Teacher signal | 90k h mined YouTube | Transcribed video |  | ● Standard (Mining from Makino 2019 and Shillingford 2019.) |
| M03 Train / calibrate | LRS3-TED fine-tuning, 50:50 mix | Fine-tune on target corpus |  | ● Standard (Recipe differs from the workshop paper.) |
| M04 Use-time act | Overt speech; attention speaker selection | Overt speech |  | ● Standard (Multi-person selection from earlier work of the same group.) |
| M05 Sensing | Mouth crop; 80 log-Mel | Camera video and microphone |  | ● Standard (Same pipeline as the workshop paper.) |
| M06 Decoding | 6-layer transformer on 32x32x8 tubelets | 3D convolution front end | 94 of 600 | ● Standard (Departs from 3D convolution; size not matched.) |
| M07 Runtime aids | No external LM stated | None |  | ● Standard (Comparators differ in LM use.) |
| M08 Output | Characters (RNN-T) | Text |  | ● Standard (Character set not given.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | YTDEV18; LRS3-TED | Corpus references |  | ● Standard (LRS2 not used (licence).) |
| M12 Evaluation | Babble 20/10/0 dB and overlap; no interval | Stated-SNR noise, no run spread | 55 of 106 | ● Standard (Protocol source reported 95% CIs.) |
| M13 Hardware & limits | Size and FLOPs not reported | – |  | ✕ Not reported (The workshop version reported them.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes one component, the visual front end (M06), replacing a VGG (2+1)D with a transformer over 32×32×8 tubelets, first reported in the authors' [concurrent] workshop paper [[2]](#ref-2); it departs from the prior 3D-convolution default but is standard, because neither paper separates front-end type from front-end size. The video-only gain (31.4% vs 34.9% WER on YTDEV18, 17.0% vs 20.0% on LRS3-TED) was the best LRS3 lip-reading figure of its time, but the ViT carries 5.3 times the VGG's parameters (inference), and the same group later reached 12.8% with a linear-projection front end and 13.2% with a longer-trained ViT Conformer [[3]](#ref-3). Audio-visual results do not favour the transformer: clean LRS3-TED is 1.6% with or without video, and on YTDEV18 ViT minus VGG ranges from −0.3 to +0.7 points (inference). Evaluation (M12) is standard for the field but drops the 95% confidence intervals of the protocol it follows [[4]](#ref-4). The abstract's unqualified 1.6% "state of the art" trails the 1.3% of self-supervised [concurrent] AV-HuBERT listed in its own Table 3 [[5]](#ref-5).

## Against the field, component by component

### M06 Processing: visual front end

**Usual approach:** Before 2021-07, learned front ends for mouth video used spatiotemporal convolution: 94 of 600 prior studies in the topic table mention 3D convolution and 3 a (2+1)D mouth or ultrasound front end (pattern match, unique studies; Appendix), including the Google lineage [[6]](#ref-6), [[4]](#ref-4) and the best public-data system of the period [[7]](#ref-7).

**State of the art:** The best in this lineage (2023, 100k h) is the same group's linear-projection front end: 12.8% LRS3 video-only WER with no external LM, 25% relative below this paper's 17.0% [[3]](#ref-3); with public data only, 16.9% [[8]](#ref-8) [later].

None of the 600 prior studies (pattern match, Appendix) applies a transformer to pixel patches of mouth video; the 5 prior transformer matches are transformers on CNN features, a ViT-style fusion module or false matches. The [concurrent] workshop paper [[2]](#ref-2), which the target extends (§1), is the earliest such front end (Appendix). The video-only gain repeats over two test sets and two encoders but is confounded: the workshop paper's Table 4 gives the ViT front end 37.2 M parameters and 520.7 GFLOPS against 7.0 M and 299.3 GFLOPS for VGG (2+1)D, a 5.3-fold parameter gap (inference) this paper never reports. The same group later found sophisticated front ends, 3D convolution and vision transformers alike, "not necessary", crediting its 12.8% to training efficiency with a larger encoder [[3]](#ref-3).

### M12 Evaluation: noise tests and run spread

**Usual approach:** Prior AVSR studies add noise at stated SNRs (55 of 106; babble 40) and rarely report an interval or run spread (4 of 106; pattern match, Appendix). The paper follows this: babble at 20/10/0 dB plus overlap, with no interval or run count.

**State of the art:** On LRS3 with NoiseX babble at 0 dB, the group's later VGG-front-end Conformer (2022, 100k h) gives 0.92% clean and 1.9% ± 0.36 (95% CI) noisy audio-visual WER [[9]](#ref-9) [later], against 1.6% and 2.9% here (90k h); the best clean value is 0.76% [[10]](#ref-10), with other noise files (its Table 3 caption).

Standard: of the four prior AVSR studies with an interval or spread, two are small-vocabulary systems; the large-vocabulary ones are the protocol source, with test-set 95% confidence intervals [[4]](#ref-4), and [[11]](#ref-11), with five repeated runs. Only the audio-only to audio-visual gap under noise (6.1% to 2.9% at 0 dB) stands without an interval.

### M13 Device and cost: front-end size

**Usual approach:** No field count; the authors' [concurrent] workshop paper gave GFLOPS, parameters and latency for both front ends [[2]](#ref-2), and this paper drops them.

**State of the art:** A 1.6 M-parameter linear projection with a larger encoder (2023) beats the 37.3 M ViT [[3]](#ref-3). Not reported, since the claim is a front-end comparison.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | YouTube AV training with multi-style noise | Recorded speech video | – | standard |
| M02 Training-only supervision | 90k h mined YouTube | Transcribed video | – | standard |
| M03 Training and adaptation | LRS3-TED fine-tuning, 50:50 mix | Fine-tune on target corpus | – | standard |
| M04 Use-time action | Overt speech; attention speaker selection | Overt speech | – | standard |
| M05 Sensors | Mouth crop; 80 log-Mel | Camera video and microphone | – | standard |
| M06 Processing and decoding | 6-layer transformer on 32x32x8 tubelets | 3D convolution front end (pattern match 94) | [[3]](#ref-3) (2023): 12.8% LRS3 VSR WER, linear projection | standard |
| M07 Lexicon and LM | No external LM stated | None | – | standard |
| M08 Output | Characters (RNN-T) | Text | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | YTDEV18; LRS3-TED | Corpus references | – | standard |
| M12 Evaluation | Babble 20/10/0 dB and overlap; no interval | Stated-SNR noise, no run spread (pattern match 55) | [[9]](#ref-9) (2022): 1.9% ± 0.36 at 0 dB babble | standard |
| M13 Device and cost | Size and FLOPs not reported | – | – | not reported |

## Where the claims outrun the evidence

- Abstract: 34.9% and 19.3% with "10% and 9%" gains match no ViT row; Table 1 gives 31.4% and 17.0%, and 34.9% is the VGG row. The authors corrected the abstract in arXiv v3 (31.4%, 17.0%, 10%, 15%); §4.1 still gives 9% for LRS3-TED where Table 1 implies 15% (inference).
- The 1.6% claim credits video for an audio result: audio-only also scores 1.6% (Table 3), which the authors concede makes TED "nearly saturated" (§4.4).
- Tables 1 and 2 repeat the workshop paper's transformer-encoder rows, while its LRS3-TED audio-visual rows (VGG 3.9%, ViT 3.6%) became 3.3% and 3.3% here (Table 3), unexplained.
- The 2% multi-person reduction rests on Fig. 3 alone, whose axis counts speakers while §4.3 counts 2, 4 or 8 distractors.
- The authors note their training set differs from prior work (§4.1) but, unlike the workshop paper, do not state that TED videos were excluded from training.
- §5 calls the ViT better on noisy LRS3-TED from 2.9% vs 3.1% (Table 3), inside the ±0.36 interval the lineage reports at 1.9% [[9]](#ref-9), a set the workshop paper called high-variance [[2]](#ref-2) (inference).

## What the field needs next

- M06: parameter- and FLOP-matched ViT, (2+1)D and linear-projection front ends at a fixed encoder and training time, on public data.
- M12: seeds or confidence intervals for front-end differences under one point.
- M12: tabulated multi-person WER on real multi-face video.

## Questions for the authors

- Are the transformer-encoder rows of Tables 1 and 2 the workshop runs, and why did the LRS3-TED audio-visual rows change?
- Do speakers or videos overlap between the YouTube training set and YTDEV18 or LRS3-TED?

## Appendix: literature search

- M06, articulator-video-spatiotemporal-front-end. Inclusion rule: studies that decode text, speech or acoustic features from articulator video (lip or face camera, ultrasound) with a trained network, classified by how temporal context enters the image front end; reviews and hand-crafted pipelines count as pattern matches (upper bound). Ledger counts: 7,345 slot-filled, 1,342 pattern match (unique studies). Before 2021-07: 600 unique studies; mentions of 3D convolution 94, (2+1)D 6 (3 of them mouth or ultrasound front ends), transformer front-end wording 5 (none a pixel-patch transformer), tubelet or patch embedding 1; 501 match no pattern. Concurrent: 55. Read in full: [[2]](#ref-2) (same group, [concurrent], the workshop paper the target extends), [[3]](#ref-3) (state of the art). Known-item recall 1.0.
- M12, avsr-noise-and-run-variability-protocol. Inclusion rule: audio-visual speech recognition studies, classified by the noise test and run-variability reporting their full text names. Ledger counts: 6,960 slot-filled, 349 pattern match (unique studies). Before 2021-07: 106; additive noise at stated SNR 55, babble 40, interval or run spread 5 (4 AVSR systems, 2 of them small-vocabulary; 1 perception study). Read in full: [[4]](#ref-4) (prior), [[9]](#ref-9) (state of the art). Known-item recall 1.0.
- M12, lrs3-visual-only-wer. Inclusion rule: studies reporting visual-only WER on the LRS3 test set, any training regime. Ledger counts: 6,960 slot-filled, 258 pattern match (unique studies); used for the state of the art only. Read in full: [[3]](#ref-3), [[8]](#ref-8) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video.” *Interspeech 2022*, 2022, 2833-2837. doi:[10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920). arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). Target. [wiki: isca-serdyuk22-videofrontend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22-videofrontend/article.md) [wiki: isca-serdyuk22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22_interspeech/article.md) [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md)
2. <a id="ref-2"></a>Serdyuk, D., Braga, O., Siohan, O. “Audio-Visual Speech Recognition is Worth 32x32x8 Voxels.” *2021 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2021, 796-802. doi:[10.1109/ASRU51503.2021.9688191](https://doi.org/10.1109/ASRU51503.2021.9688191). arXiv:[2109.09536](https://arxiv.org/abs/2109.09536). Same-group workshop paper that the target extends (target ref. [14]). [concurrent] [wiki: arxiv-2109.09536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.09536/article.md)
3. <a id="ref-3"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformers are All You Need for Visual Speech Recognition.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 10136-10140. doi:[10.1109/ICASSP48485.2024.10446532](https://doi.org/10.1109/ICASSP48485.2024.10446532). arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). Later; same group. Published as "Conformer is All You Need for Visual Speech Recognition". [later] [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
4. <a id="ref-4"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *2019 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019, 905-912. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md) [wiki: doi-10.1109-asru46091.2019.9004036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru46091.2019.9004036/article.md)
5. <a id="ref-5"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *arXiv preprint*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Concurrent. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
6. <a id="ref-6"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *Interspeech 2019*, 2018, 4135-4139. doi:[10.21437/Interspeech.2019-1669](https://doi.org/10.21437/Interspeech.2019-1669). arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
7. <a id="ref-7"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *ICASSP 2021 - 2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
8. <a id="ref-8"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18806-18815. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Later. [later] [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md)
9. <a id="ref-9"></a>Chang, O., Braga, O., Liao, H., Serdyuk, D., Siohan, O. “On Robustness to Missing Video for Audiovisual Speech Recognition.” *Transactions on Machine Learning Research*, 2022. arXiv:[2312.10088](https://arxiv.org/abs/2312.10088). Later; same group. [later] [wiki: arxiv-2312.10088](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10088/article.md)
10. <a id="ref-10"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md)
11. <a id="ref-11"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Prior. [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)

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
- [`components/M06/articulator-video-spatiotemporal-front-end.csv`](../../components/M06/articulator-video-spatiotemporal-front-end.csv): M06 topic "articulator-video-spatiotemporal-front-end", every candidate paper with its decision (7345 slot-filled, 1342 pattern match, usual design in 380, 5 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)
- [`components/M12/lrs3-visual-only-wer.csv`](../../components/M12/lrs3-visual-only-wer.csv): M12 topic "lrs3-visual-only-wer", every candidate paper with its decision (6960 slot-filled, 258 pattern match, usual design in 18, 1 read in full)


## More reviews in Lip & face video

- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory (M02) and multi-head, multi-depth addressing (M06) are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/) (2022). Parallel decoder, learned-feature GAN generator and transformer front end (M06) are standard; 9.14x mel speedup is real, but evaluation (M12) drops the STOI/ESTOI its Lip2Wav baseline reported.
- [Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction](../learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction/) (2022). AV-HuBERT's masked audio-visual cluster pre-training (M03) was a large step past distillation, but its LRS3 gains lack repeated runs and later work beats it at matched budgets.
- [Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition](../leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition/) (2022). Unimodal self-supervised front ends (M03) were new to AVSR but stay standard: one test set, no spread. The AVSR gain is the audio pipeline's; the visual side lacks an ImageNet control.
- [Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild](../lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild/) (2022). VAE-GAN lip-to-speech with a reference-audio voice: a standard design whose gains are in distribution and sync metrics; no WER is reported, behind its own lineage on evaluation.
- [Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition](../lipreading-architecture-based-on-multiple-convolutional-neural-networks/) (2022). Stacked 3D CNN, 3D DenseNet and fused head on GRID: standard, as D3D (2018) and branch fusion (2019) came first; no spread, dropout and capacity confounds leave the gain unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
