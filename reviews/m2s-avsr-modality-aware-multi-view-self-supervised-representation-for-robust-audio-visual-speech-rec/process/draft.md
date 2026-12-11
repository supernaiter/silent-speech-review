# M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition

Fei Su, Cancan Li, Ming Li, Juan Liu. arXiv preprint, 2026. [doi:10.48550/arXiv.2606.05763](https://doi.org/10.48550/arXiv.2606.05763) [arXiv:2606.05763](https://arxiv.org/abs/2606.05763)

## Verdict

At publication M2S-AVSR [[1]](#ref-1) set the best MISP2021-AVSR test result, 21.95% CER for one system against 22.13% for the best earlier system [[2]](#ref-2) and 18.82% against 21.53% with ROVER (Table IV), and it still stands (Appendix); the one-system lead is 0.18 points<!--calc-->, unrepeated, over a system trained without Whisper's pretraining. The gain is carried by M06, a per-frame gate from visual quality and audio-visual synchrony on Whisper-Flamingo's visual cross-attention: ahead by matched result, 3.00% against Whisper-Flamingo's 5.6% 0-dB LRS3-babble WER from the same encoders and 433 h of labels, and none of 224 earlier AVSR recognisers gates fusion by synchrony (Appendix). M03, the multi-view visual encoder, is standard: it comes from the authors' 2025 paper [[3]](#ref-3) and moves noisy LRS3 WER by 0.12 points (Table VI)<!--calc-->. Unsupported remain the credit of nearly all the noisy gain to a gate computed from video alone (Sec. III-C1) and the unnamed ROVER members.

## Against the field, component by component

### M06 Processing: quality- and synchrony-gated visual cross-attention

**Usual approach:** 142 of 224 earlier AVSR recognisers name feature concatenation (mention count, Appendix); among Whisper-based systems the default is Whisper-Flamingo [[4]](#ref-4), which "applies a scalar gate per decoder layer" [[5]](#ref-5) (Sec. I). Eleven earlier designs weight a stream per frame or token by estimated reliability, among them AV-RelScore [[6]](#ref-6) and router-gated fusion inside Whisper-Flamingo's cross-attention [[5]](#ref-5). M2S-AVSR keeps that family for its quality gate and adds a synchrony gate, which none of the 224 has (Appendix).

**State of the art:** on MISP2021, ModalBiasAVSR [[2]](#ref-2) (2024), 22.13% for one system and 21.53% with ROVER (Sec. 7.4), "w/o extra data" (Table 4); M2S-AVSR has 21.95% and 18.82%. Under 0-dB LRS3 babble with 433 h of labels the best earlier value is CMA [[7]](#ref-7) (2024), 4.4% (Whisper-Flamingo Table 3); M2S-AVSR has 3.00%, and 2.12% with 1,759 h (Table III).

Against the label-matched Whisper-Flamingo the full system is 46% lower on noisy LRS3 (5.60% to 3.00%)<!--calc-->, 16% lower on MISP2021 with the same 600 h (26.08% to 21.95%, Table IV)<!--calc-->, and lower on the new corpus's outdoor scenes (41.64% to 37.47%, Table V). Quality gate alone gives 2.93%, synchrony gate alone 2.88%, both 2.84% (Table VI): the new gate adds at most 0.09 points over the older family<!--calc-->. Verdict: ahead by matched result on three datasets; the synchrony gate's own share is under 0.1 point.

### M03 Training: multi-view self-supervised visual encoder

**Usual approach:** training on the views a corpus provides. One of 510 earlier lip-reading and AVSR recognisers trains on synthesised poses, a 3D Morphable Model used "to augment LRW" [[8]](#ref-8) (Abstract); the real-synthetic encoder follows the authors' own paper [[3]](#ref-3) (Sec. III-B).

**State of the art:** none as of 2026; LRS3 under synthesised 5- and 15-degree offsets is reported by this paper alone (Appendix).

Isolated, it moves noisy WER from 5.55% to 5.43% and 15-degree WER from 7.16% to 6.05% (Table VI), on test views from the training synthesis pipeline (Sec. IV-A3, V-A). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3, VoxCeleb2, MISP2021; new 102-hour Mandarin corpus | Voiced read or conversational speech | – | standard |
| M02 Training-only supervision | Transcripts; real and synthesised views; shifted audio as negatives | Transcripts | – | standard |
| M03 Training and adaptation | AV-HuBERT-initialised encoder trained on real and synthesised views; frozen encoders | Frontal training views; 1 of 510 earlier recognisers trains on synthesised views | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Mouth video and microphone; enhanced far-field arrays on Mandarin sets | Camera plus microphone | – | standard |
| M06 Processing and decoding | Per-frame quality and synchrony gate on Whisper-Flamingo visual cross-attention | Concatenation named; Whisper-Flamingo scalar gate (142) | [[2]](#ref-2) 22.13% CER MISP2021, one system (2024); this paper 21.95% | ahead |
| M07 Lexicon and LM | Beam 25, no LM; ROVER with unnamed members | No external LM; ROVER in MISP2021 systems | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | Public test sets; synthesised view tests; speaker-disjoint new split | Public split | – | standard |
| M12 Evaluation | One value per cell; no seeds or intervals | No spread reported | – | standard |
| M13 Device and cost | 2.6B parameters; no latency | Parameters at most | – | standard |

## Where the claims outrun the evidence

- "Outperforming all previous systems" on MISP2021 (Sec. V-C) rests, for one system, on a 0.8% relative difference<!--calc--> with no run spread, against 1,000 hours and no extra data [[2]](#ref-2) (Table 4). The ROVER members are not named; ROVER lowers M2S-AVSR by 3.13 points, ModalBiasAVSR by 0.60<!--calc-->.
- The quality gate is "a frame-level quality-aware gate from the visual representation" [[1]](#ref-1), yet the ablation credits it with 5.43% to 2.93% under audio-only noise (Table VI); whether the ungated rows share the 0.5 modality dropout is not stated.
- Table III says all results were reproduced, yet its Whisper-Flamingo, CMA and AV-HuBERT clean and noisy cells equal Whisper-Flamingo's Table 3 [[4]](#ref-4); the authors concede noisy results "may not be strictly comparable".
- On real views, M2S-AVSR trained on all cameras reports 31.41% for every camera and the average [[1]](#ref-1); the audio-only FireRed-ASR has the lowest overall CER, 31.19%, as the authors state.
- The no-multi-view row reads 3.00% noisy in Table III and 2.90% in Table VI; Table IV credits the 24.58% USTC system to a 2017 paper instead of [[9]](#ref-9).

## What the field needs next

- M06: each gate under video-only corruption and audio-only noise separately, with gate values.
- M12: three or more seeds for the MISP2021 single system.
- M03: view robustness on real non-frontal video with single-view training.
- M07: ROVER members named and matched in number with the systems compared.

## Questions for the authors

- Which systems does the 18.82% ROVER result combine?
- Do the ungated ablation rows share the modality dropout, steps and beam of the full system?
- In the no-multi-view rows, were the MVC and RDA losses trained on synthesised views?
- Were the clean and noisy cells of Table III rerun or copied?
- Why are the per-camera results in Table VII identical to two decimals?

## Appendix: literature search

- Dating against 2026-06 (arXiv v2 5 Jun 2026): prior before 2025-12, [concurrent] 2025-12 to 2026-12; month from the arXiv id, else the year (2025 counted prior). Versions merge by title; studies with no error-rate or accuracy result and reviews are excluded. Counts are keyword matches in the main text; design counts follow reading each match at its passage.
- M06, avsr-reliability-and-synchrony-gated-fusion. Inclusion rule: AVSR recognisers classified by fusion design: concatenation, cross-attention, per-frame or per-token reliability weighting, fusion regulated by an audio-visual synchrony estimate, gated cross-attention into a Whisper decoder. Counts: 7,345 unique studies slot-filled for M06; 349 pattern match, 326 after merging by title, 37 excluded; 224 prior, 49 [concurrent], 16 date unresolved. Prior: concatenation named 142, cross-attention named 50 (mention counts); reliability weighting 30 matches, 11 designs (5 neural, including [[6]](#ref-6) and [[5]](#ref-5); 6 with HMM stream weights); synchrony-regulated fusion 26 matches, 0 designs ([concurrent] 4 and date unresolved 3, 0 designs); gated cross-attention into a Whisper decoder in 7 systems, one with an input-dependent gate [[5]](#ref-5). MISP2021: 16 studies besides the target mention it; the best earlier test result is [[2]](#ref-2), none later. Read: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9) (prior), [[2]](#ref-2) (state of the art). Known-item recall 0.875 (14 of 16 cited AVSR works).
- M03, lip-video-view-synthesis-training. Inclusion rule: lip-reading and AVSR recognisers classified by pose handling in training: synthesised views, frontalisation, real multi-camera data, a consistency or contrastive loss between real and synthesised views. Counts: 1,526 unique studies slot-filled for M03; 1,049 pattern match, 979 after merging by title, 356 excluded; 510 prior. Prior: view-synthesis wording 35, 3D face model 9, view invariance 14, multi-view input 72 (mention count); training on synthesised views 1 design [[8]](#ref-8); real-synthetic consistency loss 0 in the collection, the authors' [[3]](#ref-3) outside it. No other recogniser reports LRS3 with synthesised view offsets. Recall sample: 30 studies outside the population with the same wording, none trains a recogniser on synthesised views. Read: [[8]](#ref-8) (prior), [[4]](#ref-4) (state of the art, for [[7]](#ref-7)). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [m2s-avsr-modality-aware-multi-view-self-supervised-representation-for-robust-audio-visual-speech-rec.bib](m2s-avsr-modality-aware-multi-view-self-supervised-representation-for-robust-audio-visual-speech-rec.bib).

1. <a id="ref-1"></a>Su, F., Li, C., Li, M., Liu, J. “M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2606.05763](https://doi.org/10.48550/arXiv.2606.05763). arXiv:[2606.05763](https://arxiv.org/abs/2606.05763). Text read: v2 (5 Jun 2026). [wiki: arxiv-2606-05763-m2savsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-05763-m2savsr/article.md) [wiki: arxiv-2606.05763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.05763/article.md) [wiki: arxiv-2606.05763-m2savsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.05763-m2savsr/article.md)
2. <a id="ref-2"></a>Dai, Y., Chen, H., Du, J., Wang, R., Chen, S., Ma, J., et al. “A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024. doi:[10.1109/cvpr52733.2024.02591](https://doi.org/10.1109/cvpr52733.2024.02591). arXiv:[2403.04245](https://arxiv.org/abs/2403.04245). Prior; best earlier MISP2021 result. [wiki: arxiv-2403.04245](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.04245/article.md) [wiki: cvf-dai24-modalbias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalbias/article.md) [wiki: cvf-dai24-modalitybias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalitybias/article.md) [wiki: cvf24-dai_modality](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-dai_modality/article.md)
3. <a id="ref-3"></a>Su, F., Li, C., Liu, J. “Enhanced Self-Supervised Multi-View Representations with Modality-Missing Robustness for Audio-Visual Speech Recognition.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2025. doi:[10.1109/icme59968.2025.11209403](https://doi.org/10.1109/icme59968.2025.11209403). Prior; same group; target reference 31.
4. <a id="ref-4"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024. doi:[10.21437/interspeech.2024-322](https://doi.org/10.21437/interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; the baseline lineage. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md)
5. <a id="ref-5"></a>Lim, D., Kim, Y., Kim, D., Yang, D., Chang, J. “Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/asru65441.2025.11434748](https://doi.org/10.1109/asru65441.2025.11434748). arXiv:[2508.18734](https://arxiv.org/abs/2508.18734). Prior; deciding prior for M06. [wiki: arxiv-2508.18734](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.18734/article.md)
6. <a id="ref-6"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Prior; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md) [wiki: doi-10.1109-cvpr52729.2023.01801](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-cvpr52729.2023.01801/article.md)
7. <a id="ref-7"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024. doi:[10.1109/slt61566.2024.10832305](https://doi.org/10.1109/slt61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Prior; best earlier 0-dB LRS3-babble result at 433 h. [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
8. <a id="ref-8"></a>Cheng, S., Ma, P., Tzimiropoulos, G., Petridis, S., Bulat, A., Shen, J., et al. “Towards Pose-Invariant Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020. doi:[10.1109/ICASSP40776.2020.9054384](https://doi.org/10.1109/ICASSP40776.2020.9054384). arXiv:[1911.06095](https://arxiv.org/abs/1911.06095). Prior; deciding prior for M03. [wiki: arxiv-1911.06095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.06095/article.md) [wiki: doi-10.1109-icassp40776.2020.9054384](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp40776.2020.9054384/article.md)
9. <a id="ref-9"></a>Dai, Y., Chen, H., Du, J., Ding, X., Ding, N., Jiang, F., et al. “Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2023. doi:[10.1109/icme55011.2023.00447](https://doi.org/10.1109/icme55011.2023.00447). arXiv:[2308.08488](https://arxiv.org/abs/2308.08488). Prior; the 24.58% MISP2021 system. [wiki: arxiv-2308.08488](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.08488/article.md)
