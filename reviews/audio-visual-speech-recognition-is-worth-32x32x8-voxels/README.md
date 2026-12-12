# Audio-Visual Speech Recognition is Worth 32x32x8 Voxels

Dmitriy Serdyuk, Otavio Braga, Olivier Siohan. IEEE ASRU 2021. [doi:10.1109/ASRU51503.2021.9688191](https://doi.org/10.1109/ASRU51503.2021.9688191) · [arXiv:2109.09536](https://arxiv.org/abs/2109.09536)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | YouTube AV training with MTR noise | Recorded speech video |  | ● Standard (Same recipe as Makino 2019.) |
| M02 Teacher signal | 90k h mined YouTube, captions agreeing with ASR | Transcribed video |  | ● Standard (Mining from Shillingford 2018 and Makino 2019 (31k h).) |
| M03 Train / calibrate | LRS3-TED fine-tuning, 50:50 mix (AV only) | Fine-tune on target corpus |  | ● Standard (Applied to the audio-visual model only.) |
| M04 Use-time act | Overt speech | Overt speech |  | ● Standard (No change.) |
| M05 Sensing | 128x128 mouth crop; 80 log-Mel | Camera video and microphone |  | ● Standard (Same pipeline as Makino 2019.) |
| M06 Decoding | 6-layer transformer on 32x32x8 tubelets | 3D convolution front end; 581 prior studies | 84 of 581 | ● Standard (Not isolated from front-end size: 37.2 M vs 7.0 M parameters.) |
| M07 Runtime aids | No external LM stated | None |  | ● Standard (RNN-T character decoding.) |
| M08 Output | Characters (RNN-T) | Text |  | ● Standard (No change.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | YTDEV18; LRS3-TED v0.4 | Corpus references |  | ● Standard (TED videos excluded from training.) |
| M12 Evaluation | Added noise 20/10/0 dB and overlap; no interval | Stated-SNR noise, no run spread; 105 prior studies | 54 of 105 | ● Standard (Group's earlier 95% intervals dropped.) |
| M13 Hardware & limits | GFLOPS, parameters, TPU latency reported | – |  | ● Standard (Table 4 of the paper.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes one component, the visual front end (M06): a transformer over 32×32×8 tubelets replaces a VGG (2+1)D. None of the 581 prior articulator-video studies applies a transformer to pixel patches (term search, Appendix), so the transfer from video classification is new, but it is standard because the swap is not isolated from size (37.2 M against 7.0 M parameters, 5.3 times)<!--calc--> and no spread is reported. The video-only gain holds on both test sets (YTDEV18 40.5% to 38.8%; LRS3-TED 28.2% to 25.9%, no LRS3 training, a set the authors call high-variance, §4); most of the distance to the group's earlier 33.6% [[2]](#ref-2) is covered by the convolutional baseline at 90k instead of 31k hours. Audio-visual differences stay within −0.3 to +0.7 points on YTDEV18<!--calc-->. The claimed lip-reading state of the art after fine-tuning has no fine-tuned video-only row, and the matched 2.3% audio-visual result equals an audio-only system trained on 438 hours of LRS3 [[3]](#ref-3). Evaluation (M12) is standard: no interval, though the group's earlier protocol gave 95% confidence intervals.

## Against the field, component by component

### M06 Processing: visual front end

**Usual approach:** Before 2021-03, learned mouth-video front ends convolve over a frame stack: 84 of 581 prior studies in the topic table name 3D convolution (term search, unique studies; Appendix), including the group's V2P and RNN-T [[4]](#ref-4), [[2]](#ref-2) and the best public-data system [[3]](#ref-3). The paper uses a transformer over 16 non-overlapping 32×32×8 tubelets per step (§3.2.2).

**State of the art:** The same group's linear-projection front end with a Conformer encoder (2023): 12.8% LRS3 video-only WER, 100k hours of YouTube, LRS3 fine-tuning, no external LM [[5]](#ref-5) [later], against 25.9% here without LRS3 training. With public data only, 16.9% with an external LM, 18.2% without (2023) [[6]](#ref-6) [later].

The tubelet design comes from video classification: the target cites prior TimeSformer and VTN (its refs. 13 and 21) and models its front end on ViViT [[7]](#ref-7) [concurrent] (§1, §2). The gain need not come from the design. The authors' Table 4 gives the transformer 520.7 GFLOPS and 37.2 M parameters against 299.3 GFLOPS and 7.0 M, and its caption notes it fits "significantly more parameters"; a 4% (YTDEV18) and 8% (LRS3-TED) relative gain over a front end one fifth the size, with no spread reported, does not separate architecture from capacity. The same group later reached 13.2% with a longer-trained ViT front end against 12.8% for a 1.6 M-parameter linear projection, and called such front ends "not necessary" [[5]](#ref-5). Verdict: standard.

### M12 Evaluation: noise tests and run spread

**Usual approach:** Prior AVSR studies name additive noise at stated SNRs (54 of 105; babble 40) and rarely an interval or run spread (4 AVSR systems; term search, perception studies included, Appendix). The paper follows this: added noise at 20/10/0 dB and an overlap test on YTDEV18, with no noise source, interval or run count (§4.2).

**State of the art:** The group's later VGG-front-end Conformer (2022) reports 1.9% ± 0.36 (95% CI) audio-visual WER on LRS3 with babble at 0 dB, trained on 100k hours, then on LRS3 [[8]](#ref-8) [later]; the best clean LRS3 audio-visual WER is 0.76% (2024) [[9]](#ref-9) [later].

Standard, not behind: of the four AVSR systems with a spread, two are large-vocabulary, below the three the rule needs: the group's predecessor, with 95% confidence intervals [[2]](#ref-2), and [[10]](#ref-10), with five runs. The paper drops intervals while its YTDEV18 front-end differences range from −0.3 to +0.7 points<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | YouTube AV training with MTR noise | Recorded speech video | – | standard |
| M02 Training-only supervision | 90k h mined YouTube, captions agreeing with ASR | Transcribed video | – | standard |
| M03 Training and adaptation | LRS3-TED fine-tuning, 50:50 mix (AV only) | Fine-tune on target corpus | – | standard |
| M04 Use-time action | Overt speech | Overt speech | – | standard |
| M05 Sensors | 128x128 mouth crop; 80 log-Mel | Camera video and microphone | – | standard |
| M06 Processing and decoding | 6-layer transformer on 32x32x8 tubelets | 3D convolution front end; 581 prior studies (84) | [[5]](#ref-5) (2023): 12.8% LRS3 VSR WER, linear projection, 100k h, LRS3 fine-tuned | standard |
| M07 Lexicon and LM | No external LM stated | None | – | standard |
| M08 Output | Characters (RNN-T) | Text | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | YTDEV18; LRS3-TED v0.4 | Corpus references | – | standard |
| M12 Evaluation | Added noise 20/10/0 dB and overlap; no interval | Stated-SNR noise, no run spread; 105 prior studies (54) | [[8]](#ref-8) (2022): 1.9% ± 0.36 LRS3 AVSR WER at 0 dB babble | standard |
| M13 Device and cost | GFLOPS, parameters, TPU latency reported | – | – | standard |

## Where the claims outrun the evidence

- §5 claims "a new state-of-the-art word error rate on the lip-reading scenario" after fine-tuning, but only the audio-visual model is fine-tuned (§4.2; Tables 1, 3). The unfine-tuned 25.9% beat every prior LRS3-TED figure (Appendix), at 90k hours against 31k [[2]](#ref-2) and 595 [[3]](#ref-3).
- The "23%" and "40%" gains over [[2]](#ref-2) and [[3]](#ref-3) (§4.1) mix training data, encoder, LM and front end; the authors note the data differ (§4.1). The VGG baseline already gives 28.2% against 33.6%, so 5.4 of the 7.7 points precede the front-end swap<!--calc-->.
- The 2.3% fine-tuned audio-visual result "matching the state of the art" (Table 3) equals the audio-only 2.3% of [[3]](#ref-3) trained on 438 hours of LRS3 alone; with no audio-only row on LRS3-TED, it shows nothing about video. The ViT-over-VGG gap on LRS3-TED (3.6% vs 3.9%, Table 3), a set the authors call high-variance (§4.2), is gone in the authors' [concurrent] extended version, where both rows read 3.3% [[11]](#ref-11).
- "Fully-transformer" (§5) overstates the design: the audio front end stacks log-mel frames and the decoder is a two-layer LSTM (§3.1).

## What the field needs next

- M06: front ends matched in parameters, FLOPs and training time (tubelet transformer, (2+1)D convolution, linear projection) under one encoder, on public data, with seeds.
- M12: intervals or repeated runs for front-end differences below one point, and a named noise source.
- M06: a causal tubelet transformer for streaming use, which the authors name as needed (§5).

## Questions for the authors

- What is the fine-tuned video-only WER on LRS3-TED behind the lip-reading claim of §5?
- What noise source and mixing level did the 20/10/0 dB and overlap tests use?
- Was an external language model used?
- Do speakers overlap between the YouTube training set and YTDEV18?
- How does a 7 M-parameter transformer front end compare with the VGG (2+1)D?

## Appendix: literature search

- M06, articulator-video-spatiotemporal-front-end. Inclusion rule: studies that decode text, speech or acoustic features from articulator video (lip or face camera, ultrasound) with a trained network, classified by how temporal context enters the image front end; transformers on CNN features or used only for fusion are not pixel-patch front ends; reviews and hand-crafted pipelines count as term-search matches (upper bound). Counts: 7,345 slot-filled, 1,342 term-search matches (unique studies). Before 2021-03: 581 unique studies; 3D convolution 84, (2+1)D 3 (one a mouth front end, Xu et al. 2020, the target's ref. 32), transformer front-end wording 5 (none a pixel-patch transformer), tubelet or patch embedding 1 (a masking visualisation); 492 of the 581 match no counted design. Concurrent (2021-03 to 2022-03): 52. Whole-collection term search for video transformers, tubelets or patch embeddings in lip-reading or audio-visual texts dated before 2021-03: 2,079 texts scanned, 6 matches, none a transformer over pixel patches (two audio-visual transformers on CNN features, one ViT-style fusion module, one 3D-convolution front end with a Conformer back end, two false matches). Read in full: [[2]](#ref-2), [[3]](#ref-3) (prior); [[11]](#ref-11) ([concurrent], same group); [[5]](#ref-5) (state of the art). Same-group work: [[2]](#ref-2), [[4]](#ref-4); Braga et al. 2020 and Braga and Siohan 2021 (multi-person AV-ASR, the target's refs. 33 and 34). Video transformers cited by the target: TimeSformer and VTN (2021-02, prior; refs. 13 and 21), ViViT [[7]](#ref-7) [concurrent]. Known-item recall 1.0.
- M12, avsr-noise-and-run-variability-protocol. Inclusion rule: audio-visual speech recognition studies, classified by the noise test and run-variability reporting their text names; perception studies are not AVSR systems. Counts: 6,960 slot-filled, 349 term-search matches (unique studies). Before 2021-03: 105, perception studies included (upper bound); additive noise at stated SNR 54, babble 40, interval or run spread 5 (4 AVSR systems, 2 of them large-vocabulary; 1 perception study). Read in full: [[2]](#ref-2), [[10]](#ref-10) (prior), [[8]](#ref-8) (state of the art). Known-item recall 1.0.
- M12, lrs3-visual-only-wer. Inclusion rule: studies reporting visual-only WER on the LRS3 test set, any training regime. Counts: 6,960 slot-filled, 258 term-search matches (unique studies); used for the state of the art. Best prior values read: 33.6% at 31k hours [[2]](#ref-2), 43.3% at 595 hours [[3]](#ref-3), 55.1% at 3,886 hours [[4]](#ref-4). Read in full: [[5]](#ref-5), [[6]](#ref-6) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Serdyuk, D., Braga, O., Siohan, O. “Audio-Visual Speech Recognition is Worth 32x32x8 Voxels.” *2021 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2021, 796-802. doi:[10.1109/ASRU51503.2021.9688191](https://doi.org/10.1109/ASRU51503.2021.9688191). arXiv:[2109.09536](https://arxiv.org/abs/2109.09536). Target. [wiki: arxiv-2109.09536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.09536/article.md)
2. <a id="ref-2"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *2019 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019, 905-912. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md) [wiki: doi-10.1109-asru46091.2019.9004036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru46091.2019.9004036/article.md)
3. <a id="ref-3"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *ICASSP 2021 - 2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
4. <a id="ref-4"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *Interspeech 2019*, 2018, 4135-4139. doi:[10.21437/Interspeech.2019-1669](https://doi.org/10.21437/Interspeech.2019-1669). arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Prior; same group lineage. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
5. <a id="ref-5"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformers are All You Need for Visual Speech Recognition.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 10136-10140. doi:[10.1109/ICASSP48485.2024.10446532](https://doi.org/10.1109/ICASSP48485.2024.10446532). arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). Later; same group. Published as "Conformer is All You Need for Visual Speech Recognition". [later] [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
6. <a id="ref-6"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18806-18815. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md)
7. <a id="ref-7"></a>Arnab, A., Dehghani, M., Heigold, G., Sun, C., Lučić, M., Schmid, C. “ViViT: A Video Vision Transformer.” *2021 IEEE/CVF International Conference on Computer Vision (ICCV)*, 2021, 6816-6826. doi:[10.1109/ICCV48922.2021.00676](https://doi.org/10.1109/ICCV48922.2021.00676). arXiv:[2103.15691](https://arxiv.org/abs/2103.15691). Concurrent; cited by the target as [12], video classification. [concurrent]
8. <a id="ref-8"></a>Chang, O., Braga, O., Liao, H., Serdyuk, D., Siohan, O. “On Robustness to Missing Video for Audiovisual Speech Recognition.” *Transactions on Machine Learning Research*, 2022. arXiv:[2312.10088](https://arxiv.org/abs/2312.10088). Later; same group. [later] [wiki: arxiv-2312.10088](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10088/article.md)
9. <a id="ref-9"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md)
10. <a id="ref-10"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition) [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
11. <a id="ref-11"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video.” *Interspeech 2022*, 2022, 2833-2837. doi:[10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920). arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). Concurrent; same group, extended version of the target. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video) [wiki: isca-serdyuk22-videofrontend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22-videofrontend/article.md) [wiki: isca-serdyuk22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22_interspeech/article.md) [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md)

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

- [An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech](../an-attention-self-supervised-contrastive-learning-based-three-stage-model-for-hand-shape-feature-rep/) (2021). No shared measure: 20.37% French phoneme error vs 29.12% before, both on undocumented random splits; contrastive hand-encoder pretraining helps single frames, barely whole sentences.
- [Analysis of Visual Features for Continuous Lipreading in Spanish](../analysis-of-visual-features-for-continuous-lipreading-in-spanish/) (2021). No shared measure: 23.7% WER on Spanish TV video, but with a language model built from the 120 test sentences; open decoding exceeded 90%. The feature ranking is within the error bars.
- [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/) (2021). No shared benchmark: 95.73% frame accuracy on a private car test set, 0.99 points over its own audio-only detector. Bilinear fusion and teacher-student training each add under a point.
- [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/) (2021). With a same-conference rival, first to transcribe two overlapping talkers from every face in one encoder: 9.10% WER, half its audio-only baseline. No matched earlier result or face-order control.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.
- [Correlating Subword Articulation with Lip Shapes for Embedding Aware Audio-Visual Speech Enhancement](../correlating-subword-articulation-with-lip-shapes-for-embedding-aware-audio-visual-speech-enhancement/) (2021). No shared test exists; over its own word-level lip-reading baseline the audio-visual embedding adds 0.13 PESQ at -5 dB. Its place labels and fusion had precursors; the early-fusion test is confounded.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
