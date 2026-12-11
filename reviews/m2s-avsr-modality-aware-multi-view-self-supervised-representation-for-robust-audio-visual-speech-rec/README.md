# M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition

Fei Su, Cancan Li, Ming Li, Juan Liu. arXiv preprint, 2026. [doi:10.48550/arXiv.2606.05763](https://doi.org/10.48550/arXiv.2606.05763) [arXiv:2606.05763](https://arxiv.org/abs/2606.05763)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3, VoxCeleb2, MISP2021; new 102-hour Mandarin corpus | Voiced read or conversational speech |  | ● Standard |
| M02 Teacher signal | Transcripts; real and synthesised views; shifted audio as negatives | Transcripts |  | ● Standard |
| M03 Train / calibrate | AV-HuBERT-initialised encoder trained on real and synthesised views; frozen encoders | Frontal training views; 2 of 559 earlier recognisers train on synthesised views |  | ● Standard (Encoder and view synthesis from the authors' 2025 paper [@su2025multiview].) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard |
| M05 Sensing | Mouth video and microphone; enhanced far-field arrays on Mandarin sets | Camera plus microphone |  | ● Standard (New corpus: three cameras.) |
| M06 Decoding | Per-frame quality and synchrony gate on Whisper-Flamingo visual cross-attention | Concatenation or Whisper-Flamingo scalar gate; 15 reliability-weighting designs |  | ▲ Ahead (Lowest 0-dB LRS3 babble WER under the Whisper-Flamingo noise protocol; no earlier per-frame synchrony gate (Appendix).) |
| M07 Runtime aids | Beam 25, no LM; ROVER with unnamed members | No external LM; ROVER in MISP2021 systems |  | ● Standard (ROVER as in [@dai2024modalbias].) |
| M08 Output | Text | Text |  | ● Standard |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | Public test sets; synthesised view tests; speaker-disjoint new split | Public split |  | ● Standard (View tests from the training pipeline.) |
| M12 Evaluation | One value per cell; no seeds or intervals | No spread reported |  | ● Standard (One-system MISP2021 lead 0.18 points.) |
| M13 Hardware & limits | 2.6B parameters; no latency | Parameters at most |  | ● Standard |

</details>

## Verdict

At publication M2S-AVSR [[1]](#ref-1) set the best MISP2021-AVSR test result, 21.95% CER for one system against 22.13% [[2]](#ref-2) and 18.82% against 21.53% with ROVER (Table IV), and it still stands (Appendix); the one-system lead is 0.18 points<!--calc-->, one run each, over a system without Whisper's pretraining. The gain is carried by M06, a per-frame gate from visual quality and audio-visual synchrony on Whisper-Flamingo's visual cross-attention: ahead by matched result under the Whisper-Flamingo noise protocol, 2.84% 0-dB LRS3-babble WER against 5.43% for the ungated encoder and 5.57% for Whisper-Flamingo on the same data (Tables III, VI); none of 241 earlier AVSR recognisers gates visual injection by a synchrony distance (Appendix). M03, the multi-view encoder from the authors' 2025 paper [[3]](#ref-3), is standard: it moves noisy WER by 0.12 points and 15-degree WER by 1.11 (Table VI)<!--calc-->. Unsupported remain most of the noisy gain credited to a gate computed from the visual representation (Sec. III-C1) and the unnamed ROVER members.

## Against the field, component by component

### M06 Processing: quality- and synchrony-gated visual cross-attention

**Usual approach:** concatenation is named in 149 of 241 earlier AVSR recognisers (mention count; Appendix); among Whisper-based systems the default is Whisper-Flamingo [[4]](#ref-4), which "applies a scalar gate per decoder layer" [[5]](#ref-5) (Sec. I). Fifteen earlier designs weight a stream per frame or token by estimated reliability, among them AV-RelScore [[6]](#ref-6) and router-gated fusion inside Whisper-Flamingo's cross-attention [[5]](#ref-5). Asynchrony was addressed before by keeping only positive audio-visual pairs [[7]](#ref-7) (Sec. 1). M2S-AVSR adds to this family a per-frame gate from a local synchrony distance, which none of the 241 sets (Appendix).

**State of the art:** on MISP2021, ModalBiasAVSR [[2]](#ref-2) (2024), 22.13% for one system and 21.53% with ROVER (Sec. 7.4), "w/o extra data" (Table 4); M2S-AVSR has 21.95% and 18.82%. Under 0-dB LRS3 babble at 433 h the best earlier value in Whisper-Flamingo's table is CMA [[8]](#ref-8) (2024), 4.4% on a different babble file (Table 3); M2S-AVSR has 3.00% (Table III). Lower values exist under other noise: MMS-Llama 2.4% with NoiseX (Table III), called "comparable" (Sec. V-A), and the authors' [concurrent] AVUR-LLM [[9]](#ref-9), 1.7% with MUSAN (Table 2).

With the encoder fixed, the gates take noisy LRS3 WER from 5.43% to 2.84%, 48% lower (Table VI)<!--calc-->, and 49% below Whisper-Flamingo on the same data (5.57%, Table III)<!--calc-->. On MISP2021 it is 16% below Whisper-Flamingo at 600 h (26.08% to 21.95%, Table IV)<!--calc-->, with the visual encoder also changed. Quality gate gives 2.93%, the synchrony gate 2.88%, both 2.84% (Table VI), though Sec. V-E describes 2.88% as both gates: the new gate adds at most 0.09 points<!--calc-->. Verdict: ahead by matched result on LRS3 under the Whisper-Flamingo noise protocol; on MISP2021 the lead is from one run.

### M03 Training: multi-view self-supervised visual encoder

**Usual approach:** training on the views a corpus provides. Two of 559 earlier lip-reading and AVSR recognisers train on synthesised poses: a 3D Morphable Model used "to augment LRW" [[10]](#ref-10) (Abstract) and GAN video conditioned on a speaker image at a pose angle [[11]](#ref-11) (Sec. 3); the real-synthetic encoder follows the authors' own paper [[3]](#ref-3) (Sec. III-B).

**State of the art:** none as of 2026; no other recogniser in the collection reports LRS3 under synthesised 5- and 15-degree offsets (Appendix).

Isolated, it moves noisy WER from 5.55% to 5.43% and 15-degree WER from 7.16% to 6.05% (Table VI), on views from the training synthesis pipeline (Sec. IV-A3). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3, VoxCeleb2, MISP2021; new 102-hour Mandarin corpus | Voiced read or conversational speech | – | standard |
| M02 Training-only supervision | Transcripts; real and synthesised views; shifted audio as negatives | Transcripts | – | standard |
| M03 Training and adaptation | AV-HuBERT-initialised encoder trained on real and synthesised views; frozen encoders | Frontal training views; 2 of 559 earlier recognisers train on synthesised views | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Mouth video and microphone; enhanced far-field arrays on Mandarin sets | Camera plus microphone | – | standard |
| M06 Processing and decoding | Per-frame quality and synchrony gate on Whisper-Flamingo visual cross-attention | Concatenation or Whisper-Flamingo scalar gate; 15 reliability-weighting designs | [[2]](#ref-2) 22.13% CER MISP2021, one system (2024); this paper 21.95% | ahead |
| M07 Lexicon and LM | Beam 25, no LM; ROVER with unnamed members | No external LM; ROVER in MISP2021 systems | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | Public test sets; synthesised view tests; speaker-disjoint new split | Public split | – | standard |
| M12 Evaluation | One value per cell; no seeds or intervals | No spread reported | – | standard |
| M13 Device and cost | 2.6B parameters; no latency | Parameters at most | – | standard |

## Where the claims outrun the evidence

- "Outperforming all previous systems" on MISP2021 (Sec. V-C) rests, for one system, on a 0.8% relative difference<!--calc--> with no run spread [[2]](#ref-2) (Table 4). ROVER, with unnamed members, lowers M2S-AVSR by 3.13 points, ModalBiasAVSR by 0.60<!--calc-->.
- The quality gate is "a frame-level quality-aware gate from the visual representation" [[1]](#ref-1), yet the ablation credits it with 5.43% to 2.93% under audio-only noise (Table VI); whether the ungated rows share the 0.5 modality dropout is not stated.
- Table III says all results were reproduced, yet its Whisper-Flamingo, CMA and AV-HuBERT cells equal Whisper-Flamingo's Table 3 [[4]](#ref-4).
- On real views, M2S-AVSR reports 31.41% for every camera and the average [[1]](#ref-1); audio-only FireRed-ASR is lowest, 31.19%.
- The no-multi-view row reads 3.00% noisy in Table III and 2.90% in Table VI; Table IV credits the 24.58% USTC system to a 2017 paper instead of [[12]](#ref-12).

## What the field needs next

- M06: each gate under video-only and audio-only corruption, with gate values.
- M12: three or more seeds for the MISP2021 single system.
- M03: view robustness on real non-frontal video with single-view training.
- M07: ROVER members named and matched in number.

## Questions for the authors

- Which systems does the 18.82% ROVER result combine?
- Do the ungated ablation rows share the full system's dropout, steps and beam?
- Were the no-multi-view rows' MVC and RDA losses trained on synthesised views?
- Why is AVUR-LLM, which also gates "the magnitude of visual injection" [[9]](#ref-9) (Sec. 2), neither cited nor compared on one noise file?
- Which gate does the 2.88% row use?

## Appendix: literature search

- Dating against 2026-06 (arXiv v2 5 Jun 2026): prior before 2025-12, [concurrent] 2025-12 to 2026-12; month from the arXiv id, else the venue month (every year-only 2025 AVSR study is from a venue before 2025-12). Versions merge by title; studies with no error-rate or accuracy result and reviews are excluded. Counts are keyword matches in the main text; design counts follow reading each match at its passage.
- M06, avsr-reliability-and-synchrony-gated-fusion. Inclusion rule: AVSR recognisers classified by fusion design: concatenation, cross-attention, per-frame or per-token reliability weighting, fusion regulated by an audio-visual synchrony estimate, gated cross-attention into a Whisper decoder. Counts: 7,345 unique studies slot-filled for M06; 349 pattern match, 326 after merging by title, 33 excluded; 241 prior, 50 [concurrent], 2 date unresolved. Prior: concatenation named 149, cross-attention named 50 (mention counts); reliability weighting 31 matches, 15 designs (6 neural, including [[6]](#ref-6) and [[5]](#ref-5); 9 with HMM or statistical stream weights); synchrony wording 29 matches, 0 per-frame gates from a synchrony distance, 1 asynchrony-motivated pair selection [[7]](#ref-7) ([concurrent] 4 and date unresolved 1, 0 gates); gated cross-attention into a Whisper decoder in 7 systems, one with an input-dependent gate [[5]](#ref-5). [Concurrent] from the same authors: [[9]](#ref-9), gating visual injection by acoustic uncertainty. MISP2021: 16 studies besides the target mention it; the best earlier test result is [[2]](#ref-2), none later. Read: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[12]](#ref-12), [[7]](#ref-7) (prior), [[2]](#ref-2) (state of the art), [[9]](#ref-9) ([concurrent]). Known-item recall 0.875 (14 of 16 cited AVSR works).
- M03, lip-video-view-synthesis-training. Inclusion rule: lip-reading and AVSR recognisers classified by pose handling in training: synthesised views, frontalisation, real multi-camera data, a consistency or contrastive loss between real and synthesised views. Counts: 1,526 unique studies slot-filled for M03; 1,049 pattern match, 979 after merging by title, 333 excluded; 559 prior, 85 [concurrent], 2 date unresolved. Prior: view-synthesis wording 37, 3D face model 12, view invariance 16, multi-view input 80 (mention count); training on synthesised views 2 designs [[10]](#ref-10), [[11]](#ref-11); real-synthetic consistency loss 0 in the collection, the authors' [[3]](#ref-3) outside it. No other recogniser in the collection reports LRS3 with synthesised view offsets. Recall sample: 30 studies outside the population with the same wording, none trains a recogniser on synthesised views. Read: [[10]](#ref-10), [[11]](#ref-11) (prior), [[4]](#ref-4) (state of the art, for [[8]](#ref-8)). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Su, F., Li, C., Li, M., Liu, J. “M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2606.05763](https://doi.org/10.48550/arXiv.2606.05763). arXiv:[2606.05763](https://arxiv.org/abs/2606.05763). Text read: v2 (5 Jun 2026). [wiki: arxiv-2606-05763-m2savsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-05763-m2savsr/article.md) [wiki: arxiv-2606.05763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.05763/article.md) [wiki: arxiv-2606.05763-m2savsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.05763-m2savsr/article.md)
2. <a id="ref-2"></a>Dai, Y., Chen, H., Du, J., Wang, R., Chen, S., Ma, J., et al. “A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024. doi:[10.1109/cvpr52733.2024.02591](https://doi.org/10.1109/cvpr52733.2024.02591). arXiv:[2403.04245](https://arxiv.org/abs/2403.04245). Prior; best earlier MISP2021 result. [wiki: arxiv-2403.04245](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.04245/article.md) [wiki: cvf-dai24-modalbias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalbias/article.md) [wiki: cvf-dai24-modalitybias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalitybias/article.md) [wiki: cvf24-dai_modality](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-dai_modality/article.md)
3. <a id="ref-3"></a>Su, F., Li, C., Liu, J. “Enhanced Self-Supervised Multi-View Representations with Modality-Missing Robustness for Audio-Visual Speech Recognition.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2025. doi:[10.1109/icme59968.2025.11209403](https://doi.org/10.1109/icme59968.2025.11209403). Prior; same group; target reference 31.
4. <a id="ref-4"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024. doi:[10.21437/interspeech.2024-322](https://doi.org/10.21437/interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; the baseline lineage. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md)
5. <a id="ref-5"></a>Lim, D., Kim, Y., Kim, D., Yang, D., Chang, J. “Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/asru65441.2025.11434748](https://doi.org/10.1109/asru65441.2025.11434748). arXiv:[2508.18734](https://arxiv.org/abs/2508.18734). Prior; deciding prior for M06. [wiki: arxiv-2508.18734](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.18734/article.md)
6. <a id="ref-6"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Prior; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md) [wiki: doi-10.1109-cvpr52729.2023.01801](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-cvpr52729.2023.01801/article.md)
7. <a id="ref-7"></a>Xue, J., Liu, X., Wu, X., Yin, X., Huang, D., Yu, F. “AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2508.07608](https://doi.org/10.48550/arXiv.2508.07608). arXiv:[2508.07608](https://arxiv.org/abs/2508.07608). Prior; asynchrony-motivated pair selection. [wiki: arxiv-2508.07608](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.07608/article.md)
8. <a id="ref-8"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024. doi:[10.1109/slt61566.2024.10832305](https://doi.org/10.1109/slt61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Prior; best earlier 0-dB LRS3-babble result at 433 h. [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
9. <a id="ref-9"></a>Su, F., Li, C., Liu, J., Ju, W., Suo, H., Li, M. “Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement.” *Interspeech*, 2026, 7506–7510. doi:[10.21437/Interspeech.2026-1277](https://doi.org/10.21437/Interspeech.2026-1277). arXiv:[2603.03811](https://arxiv.org/abs/2603.03811). [concurrent]; same authors. [concurrent] [wiki: arxiv-2603.03811](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03811/article.md) [wiki: arxiv-2603-03811-sparseavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-03811-sparseavsr/article.md)
10. <a id="ref-10"></a>Cheng, S., Ma, P., Tzimiropoulos, G., Petridis, S., Bulat, A., Shen, J., et al. “Towards Pose-Invariant Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020. doi:[10.1109/ICASSP40776.2020.9054384](https://doi.org/10.1109/ICASSP40776.2020.9054384). arXiv:[1911.06095](https://arxiv.org/abs/1911.06095). Prior; deciding prior for M03. [wiki: arxiv-1911.06095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.06095/article.md) [wiki: doi-10.1109-icassp40776.2020.9054384](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp40776.2020.9054384/article.md)
11. <a id="ref-11"></a>Kumar, Y., Sahrawat, D., Maheshwari, S., Mahata, D., Stent, A., Yin, Y., et al. “Harnessing GANs for Zero-shot Learning of New Classes in Visual Speech Recognition.” *AAAI Conference on Artificial Intelligence*, 2020. arXiv:[1901.10139](https://arxiv.org/abs/1901.10139). Prior; pose-conditioned synthetic training video. [wiki: arxiv-1901.10139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1901.10139/article.md)
12. <a id="ref-12"></a>Dai, Y., Chen, H., Du, J., Ding, X., Ding, N., Jiang, F., et al. “Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2023. doi:[10.1109/icme55011.2023.00447](https://doi.org/10.1109/icme55011.2023.00447). arXiv:[2308.08488](https://arxiv.org/abs/2308.08488). Prior; the 24.58% MISP2021 system. [wiki: arxiv-2308.08488](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.08488/article.md)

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
- [`components/M03/lip-video-view-synthesis-training.csv`](../../components/M03/lip-video-view-synthesis-training.csv): M03 topic "lip-video-view-synthesis-training", every candidate paper with its decision (1526 slot-filled, 1049 pattern match, usual design in 509, 2 read in full)
- [`components/M06/avsr-reliability-and-synchrony-gated-fusion.csv`](../../components/M06/avsr-reliability-and-synchrony-gated-fusion.csv): M06 topic "avsr-reliability-and-synchrony-gated-fusion", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 142, 5 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
