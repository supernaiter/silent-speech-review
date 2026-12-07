# SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision

Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., Doulaty, M., Moritz, N., Kolář, J., Petridis, S., Pantic, M., Fuegen, C. · CVPR 2023 · 2023 · [doi:10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803) · [arXiv:2303.17200](https://arxiv.org/abs/2303.17200)

## Verdict

SynthVSR [[1]](#ref-1) changes the training data (M03), adding lip video generated from transcribed audio-only corpora, and its LRS3 results (M12) carry a state-of-the-art claim. Training a lip reader on generated visual input is standard: 5 of 460 prior VSR/AVSR studies do it (pattern match, Appendix), including the authors' own group [[2]](#ref-2), none cited (Sec. 2). The paper adds scale: 3,652 synthetic hours lower LRS3 WER from 36.7% to 28.4% at 438 labelled hours without an LM (Table 2). The 30-hour claim is the weakest: its generator was trained on all LRS3 training video plus 933 h of AVSpeech (Sec. 4.1), and AV-HuBERT-LARGE reaches 32.5% at 30 labelled hours [[3]](#ref-3) against 44.7% here, both without an external LM. The 16.9% headline needs an LM and 2,630 pseudo-labelled hours [[4]](#ref-4) [concurrent]; without an LM it is 18.2%, behind USR 2.0's 17.6% [[5]](#ref-5) [later].

## Against the field, component by component

### M03 Training data: lip video generated from transcribed speech

**Usual approach:** Recorded video only, in 455 of 460 prior VSR/AVSR studies (pattern match, Appendix), e.g. AV-HuBERT [[3]](#ref-3). The other 5 generate lip video from text [[6]](#ref-6) or TTS speech [[7]](#ref-7), visual features from audio [[8]](#ref-8), [[9]](#ref-9), or re-render real clips in new poses [[2]](#ref-2). SynthVSR departs in scale (3,652 h, Sec. 4.1) and in tuning the generator with a frozen VSR model's perceptual loss.

**State of the art:** USR 2.0 [[5]](#ref-5) [later] (2026), with no synthetic video: 17.6% LRS3 WER without an external LM on 656 labelled and 2,649 unlabelled hours, against SynthVSR-LARGE's 18.2% without an LM; at 30 labelled hours, 23.7% against SynthVSR's 44.7%.

DualLip pairs text-generated lip video with its text and lowers GRID WER from 24.8% to 6.25% at 10% paired data, speaker-dependent [[6]](#ref-6); Cheng et al., three of them SynthVSR authors, trained lip readers "on synthetic data" in 2019 [[2]](#ref-2). The contribution is sentence-level scale, with gains at 30, 438 and 3,068 labelled hours and from each speech corpus (Tables 1, 2, 5). Real video buys more per hour: 2,630 pseudo-labelled hours lower BASE WER from 36.7% to 21.2% (42% relative), 3,652 synthetic hours to 28.4% (23%), and on top of the pseudo-labels synthetic video adds 1.8 points (8.5%), all without an LM (Table 2) (inference). Verdict: standard; the design has read priors, and no cell reports spread on its single test set.

### M12 Evaluation: LRS3 state-of-the-art claim

**Usual approach:** One WER per system without training-run spread, in 29 of 33 prior LRS3 studies (pattern match, Appendix); the same group's Ma et al. reported 32.1 ± 0.3% over ten runs [[10]](#ref-10). SynthVSR reports single values and lists pseudo-labelled hours as labelled (3,068 h, Table 2).

**State of the art:** Public data: USR 2.0 [[5]](#ref-5) [later] (2026), 17.6% without an external LM. Non-public: LP Conformer [[11]](#ref-11) [concurrent], 12.8% on 100k hours.

The abstract sets 16.9% with an LM against Serdyuk et al.'s 17.0% without one (Table 2); like for like, 18.2% is 1.2 points behind, and 0.6 behind USR 2.0, which trains on 3,305 hours against SynthVSR's 6,720 as USR 2.0 counts them (inference). Spread reporting is rare, 2 of 33 prior studies (Appendix), short of the three the behind rule needs. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech: LRS3, AVSpeech, VoxCeleb2 video; LibriSpeech, TED-LIUM 3, Common Voice audio | Voiced speech corpora | – | standard |
| M02 Training-only supervision | Corpus transcripts label synthetic video; ASR pseudo-labels for 2,630 h | Transcripts or ASR pseudo-labels | – | standard |
| M03 Training and adaptation | 3,652 h lip video generated from transcribed speech, plus real LRS3 | Recorded video only, among 460 prior (pattern match 455) | [[5]](#ref-5) (2026): 17.6% without LM, no synthetic video | standard |
| M04 Use-time action | Voiced speech, offline | Voiced speech | – | standard |
| M05 Sensors | 96x96 grayscale mouth crops | Mouth-region video | – | standard |
| M06 Processing and decoding | 3D conv + ResNet-18, Conformer, Transformer decoder, CTC + attention | Hybrid CTC/attention | – | standard |
| M07 Lexicon and LM | Pretrained Transformer LM for marked rows | Beam search, optional LM | – | standard |
| M08 Output | 5,000 SentencePiece subword units | Subword text | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | LRS3 test, 0.9 h of TED talks | LRS3 test | – | standard |
| M12 Evaluation | Single WER per cell; 16.9% with LM, 18.2% without | One WER, no run spread, among 33 prior (pattern match 29) | [[5]](#ref-5) (2026): 17.6% public; [[11]](#ref-11): 12.8% non-public | standard |
| M13 Device and cost | 64 A100 GPUs for VSR training | Training hardware | – | standard |

## Where the claims outrun the evidence

- "For the first time" (Abstract) and "a new multimodal problem" (Sec. 2): generated visual training data for lip reading predates the paper [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2) (Appendix).
- "Only 30 hours of real video" (Sec. 4.4): LAM-Baseline was trained on the LRS3 pre-training and training-validation splits plus 933 h of AVSpeech (Sec. 4.1), about 1,371 h of real video (inference). Table 1 omits AV-HuBERT-LARGE at 30 hours: 32.5%, and 28.6% with self-training [[3]](#ref-3).
- At 438 hours the margin over AV-HuBERT-LARGE (28.6%) is 0.2 points without an LM (inference). The authors set aside its self-training result (26.9%, Table 2) because they "do not use the pseudo-labeled 933 hours" of AVSpeech (Sec. 4.5), yet their generator trains on that AVSpeech video (Sec. 4.1).
- Table 2 has no Conformer-LARGE row without synthetic data, so the synthetic share of 16.9% is unmeasured; "29 times less data" (Abstract) counts only the 3,068 real hours.
- TED-LIUM 3 and the LRS3 test set are both TED talks, and Sec. 4.1 reports only length filtering; 465 TED-derived hours give 30.9%, near the 30.1% from 2,243 Common Voice hours (Table 5).
- Tables 3-6 omit LM use and no table gives spread. The authors concede high training compute and a 0.9 h TED-only test set (Sec. 5).

## What the field needs next

- M03: synthetic video against the same hours of real unlabelled or pseudo-labelled video, with the generator's training video counted.
- M11: speech corpora de-duplicated against LRS3 test talks.
- M12: a Conformer-LARGE baseline without synthetic video, LM-free numbers throughout, and several seeds per cell [[10]](#ref-10).
- M03: synthetic video on top of current pseudo-labelling [[5]](#ref-5).

## Questions for the authors

- Were TED-LIUM 3 talks that also occur in the LRS3 test set removed before synthesis?
- What WER does Conformer-LARGE reach on 3,068 h without synthetic video?
- Which language model, weight and beam were used, and were Tables 3-6 decoded with it?
- How many runs and seeds stand behind each cell, and which data selected the checkpoints?

## Appendix: literature search

- Population for both topics: VSR/AVSR studies whose title or component record names lip reading, visual speech recognition, VSR, AVSR or audio-visual speech recognition, 1,038 unique studies without the target, dated against 2023-03: prior (before 2022-09) 460, [concurrent] 57, [later] 362, date unresolved 89, undated 70. Versions merged by record key and title. Design counts are pattern matches over each paper's text, every match decided.
- M03, topic synthetic-biosignal-training-data. Inclusion rule: recognisers (VSR or AVSR) trained on visual input generated by a model, namely speech- or text-driven lip or face video, visual features inverted from audio, or real clips re-rendered in new poses; human perception or human-training studies and related-work mentions excluded. Counts: slot-filled 1,526 unique studies; pattern match 13. Prior matches 9, of which 5 included: generated lip video 2 [[6]](#ref-6), [[7]](#ref-7), generated visual features 2 [[8]](#ref-8), [[9]](#ref-9), re-rendered clips 1 [[2]](#ref-2); 4 excluded as human perception or human training. [concurrent]: 0 included of 2 matches. [later]: 3 included [[12]](#ref-12). Read: [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2), [[5]](#ref-5). Known-item recall 1.0.
- M12, topic lrs3-visual-only-wer. Inclusion rule: LRS3 WER studies classified by training-run spread; for the state of the art, labelled, pseudo-labelled, unlabelled and synthetic hours and LM use. Counts: slot-filled 6,960 unique studies; pattern match 258. Prior studies naming LRS3 and WER 35, 33 after removing 2 surveys: training-run spread 2 [[10]](#ref-10), test-set intervals only 2, none 29. Read: [[10]](#ref-10), [[3]](#ref-3), [[5]](#ref-5), [[11]](#ref-11). Known-item recall 1.0.
- Same-group prior designs: Cheng et al. (synthetic training faces, 2019) [[2]](#ref-2) and Ma et al. (ten-run spread, 2022) [[10]](#ref-10). Pseudo-labelled data in the high-resource setting follow [[4]](#ref-4) [concurrent].

## References

Numbered by first citation. BibTeX in the same order and keys: [synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision.bib](synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision.bib).

1. <a id="ref-1"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18806-18815. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md)
2. <a id="ref-2"></a>Cheng, S., Ma, P., Tzimiropoulos, G., Petridis, S., Bulat, A., Shen, J., et al. “Towards Pose-Invariant Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 4357-4361. doi:[10.1109/ICASSP40776.2020.9054384](https://doi.org/10.1109/ICASSP40776.2020.9054384). arXiv:[1911.06095](https://arxiv.org/abs/1911.06095). [wiki: arxiv-1911.06095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.06095/article.md) [wiki: doi-10.1109-icassp40776.2020.9054384](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp40776.2020.9054384/article.md)
3. <a id="ref-3"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
4. <a id="ref-4"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
6. <a id="ref-6"></a>Chen, W., Tan, X., Xia, Y., Qin, T., Wang, Y., Liu, T. “DualLip: A System for Joint Lip Reading and Generation.” *Proceedings of the 28th ACM International Conference on Multimedia (MM)*, 2020, 1985-1993. doi:[10.1145/3394171.3413623](https://doi.org/10.1145/3394171.3413623). arXiv:[2009.05784](https://arxiv.org/abs/2009.05784). [wiki: arxiv-2009.05784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.05784/article.md)
7. <a id="ref-7"></a>Sen, B., Agarwal, A., Mukhopadhyay, R., Namboodiri, V., Jawahar, C. V. “Personalized One-Shot Lipreading for an ALS Patient.” *arXiv preprint*, 2021. arXiv:[2111.01740](https://arxiv.org/abs/2111.01740). [wiki: arxiv-2111.01740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01740/article.md)
8. <a id="ref-8"></a>Su, R., Liu, X., Wang, L. “Semi-supervised Cross-domain Visual Feature Learning for Audio-Visual Broadcast Speech Transcription.” *Interspeech*, 2018, 3509-3513. doi:[10.21437/Interspeech.2018-1063](https://doi.org/10.21437/Interspeech.2018-1063). [wiki: isca-su18b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-su18b_interspeech/article.md) [wiki: isca-su18b-crossdomain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-su18b-crossdomain/article.md)
9. <a id="ref-9"></a>Liu, S., Xie, X., Yu, J., Hu, S., Geng, M., Su, R., et al. “Exploiting Cross-Domain Visual Feature Generation for Disordered Speech Recognition.” *Interspeech*, 2020, 711-715. doi:[10.21437/Interspeech.2020-2282](https://doi.org/10.21437/Interspeech.2020-2282). [wiki: isca-liu20d_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20d_interspeech/article.md)
10. <a id="ref-10"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
11. <a id="ref-11"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformers are All You Need for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10136-10140. arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). [concurrent] [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
12. <a id="ref-12"></a>Hao, B., Zhou, D., Li, X., Zhang, X., Xie, L., Wu, J., et al. “LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2501.04204](https://arxiv.org/abs/2501.04204). [later] [wiki: arxiv-2501.04204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04204/article.md)
