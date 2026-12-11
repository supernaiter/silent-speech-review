# Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation

Sungnyun Kim, Sungwoo Cho, Sangmin Bae, Kangwook Jang, Se-Young Yun. ICLR 2025. [arXiv:2504.18539](https://arxiv.org/abs/2504.18539) · [OpenReview](https://openreview.net/forum?id=WEQL5ksDnB)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech (LRS3 TED talks; LRS2) | Voiced speech |  | ● Standard (–) |
| M02 Teacher signal | Transcripts; clean-input teacher targets during uptraining | Text labels |  | ● Standard (–) |
| M03 Train / calibrate | Self-supervised uptraining: corrupted video and audio, clean cross-modal unimodal targets | No video corruption in self-supervised pre-training; 2 corrupt video in supervised training | 171 of 171 | ▲ Ahead (Table 14: beats AV-HuBERT and AV-data2vec uptrained on the same corrupted data in all 12 cells; unimodal inputs add at most 0.2 over multimodal inputs.) |
| M04 Use-time act | Voiced speech with synthetic audio and video corruption at test | Voiced speech with added noise |  | ● Standard (–) |
| M05 Sensing | Mouth-crop video, log filterbank audio | Camera plus microphone |  | ● Standard (–) |
| M06 Decoding | AV-HuBERT-Large encoder, concatenation fusion, 9-layer decoder, no CTC | Pretrained audio-visual Transformer |  | ● Standard (AV-HuBERT lineage.) |
| M07 Runtime aids | No language model | No external LM |  | ● Standard (–) |
| M08 Output | Text | Text |  | ● Standard (–) |
| M09 Confirmation | None (offline transcription) | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | LRS3 and LRS2 test transcripts | Corpus references |  | ● Standard (–) |
| M12 Evaluation | Seen and unseen joint corruption (hands, pixelation, DEMAND); no run count | Acoustic noise at stated SNRs, clean video |  | ● Standard (Unseen DEMAND noise and finger occlusion were tested earlier [@chen2023msrl], [@pachoud2009spacetime].) |
| M13 Hardware & limits | 4 RTX A6000 GPUs, 8-10 h uptraining; no inference cost | Offline GPU training |  | ● Standard (–) |

</details>

## Verdict

On LRS3 with lip occlusion plus visual noise and four acoustic noises from −10 to 10 dB (no language model), CAV2vec [[1]](#ref-1) set a new best of 5.1% N-WER against 5.9% for AV-RelScore [[2]](#ref-2) rebuilt by the authors on the same backbone and 5.8% for AV-HuBERT and AV-data2vec uptrained on the same corrupted data; today the first author's thesis reaches 4.9% by adding a 681M expert decoder [[3]](#ref-3) [later]. The paper changes one component, the self-supervised training stage (M03), and it is ahead: none of the 171 earlier audio-visual recognisers corrupts the video inside self-supervised pre-training (Appendix), and the gain survives data- and step-matched controls in all six test conditions (Table 14). The idea is the clean-target noise training that AV-HuBERT [[4]](#ref-4) and AV2vec [[5]](#ref-5) applied to audio, carried over to video; in Table 4 this corrupted prediction alone moves N-WER from 6.2% to 5.3% on the seen corruption. The titled unimodal multi-task design adds 0.2 to 0.6 points over that, but its unimodal inputs beat multimodal inputs carrying the same targets by at most 0.2 points, with one cell reversed<!--calc-->. The claim of state-of-the-art results also at high SNR (Sec. 5.2) fails at 10 dB babble (1.7% for AV-RelScore against 1.8%, Table 1(a)).

## Against the field, component by component

### M03 Training: corrupted prediction in self-supervised uptraining

**Usual approach:** Of the 171 earlier audio-visual recognisers (Appendix), 2 corrupt the video in training, both supervised [[2]](#ref-2), [[6]](#ref-6); 4 pair a corrupted input with clean-input targets, all on audio, among them noise-augmented AV-HuBERT, which keeps "the cluster assignment inferred from clean audio-visual speech" [[4]](#ref-4), and AV2vec, whose teacher "always accepts full clean audio and visual input" [[5]](#ref-5). Cross-modal unimodal targets come from RAVEn, with separate encoders and no corruption [[7]](#ref-7). CAV2vec corrupts 10% to 50% of every video sequence with occlusion, Gaussian noise or blur inside the self-supervised stage (Sec. 5.1) and predicts the other modality's clean target from each corrupted stream.

**State of the art:** CAV2vec itself (2025): 5.1% N-WER with object occlusion and visual noise, 5.2% and 5.1% with hand occlusion and pixelation unseen in training (Table 1) [[1]](#ref-1); the best earlier result is the authors' AV-RelScore at 5.9% (6.1% with hands). The first author's [later] thesis reports 4.9% for CAV2vec with a 681M expert decoder and 5.0% for that decoder alone on this protocol (Table 6.1) [[3]](#ref-3); the [concurrent] MoHAVE figure of 4.5% N-WER [[8]](#ref-8) has noise in the audio only.

Table 14 decides it: AV-HuBERT and AV-data2vec [[9]](#ref-9) uptrained with the same corruptions and steps trail CAV2vec by 0.5 to 0.8 points, 11% to 16% relative, in all twelve cells, while corrupted data moves these baselines by at most 0.5 points<!--calc-->; the objective, not the augmentation, carries the gain at fixed decoder size, though with the larger decoder it adds only 0.1 point (Table 6.1 of [[3]](#ref-3))<!--calc-->. The lead repeats on LRS2 (babble N-WER 8.9% against 11.1% for AV-RelScore, Table 3) and from random initialisation (8.8% against 10.5% for AV-data2vec, Table 13). Verdict: ahead, by design (Appendix) and by matched result.

The unimodal part gains 0.2 to 0.6 points over audio-visual targets in all six conditions, most on unseen corruption; over multimodal inputs with the same unimodal targets it gains 0.1 to 0.2 in four conditions, ties in one and loses 0.1 in one (Table 4)<!--calc-->. The authors say the unimodal-input tasks "generally" win (Sec. 5.3.1); what the table supports is that unimodal targets help.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (LRS3 TED talks; LRS2) | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; clean-input teacher targets during uptraining | Text labels | – | standard |
| M03 Training and adaptation | Self-supervised uptraining: corrupted video and audio, clean cross-modal unimodal targets | No video corruption in self-supervised pre-training; 2 corrupt video in supervised training (171) | [[3]](#ref-3) 4.9% N-WER, same protocol, larger decoder | ahead |
| M04 Use-time action | Voiced speech with synthetic audio and video corruption at test | Voiced speech with added noise | – | standard |
| M05 Sensors | Mouth-crop video, log filterbank audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | AV-HuBERT-Large encoder, concatenation fusion, 9-layer decoder, no CTC | Pretrained audio-visual Transformer | – | standard |
| M07 Lexicon and LM | No language model | No external LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline transcription) | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 and LRS2 test transcripts | Corpus references | – | standard |
| M12 Evaluation | Seen and unseen joint corruption (hands, pixelation, DEMAND); no run count | Acoustic noise at stated SNRs, clean video | – | standard |
| M13 Device and cost | 4 RTX A6000 GPUs, 8-10 h uptraining; no inference cost | Offline GPU training | – | standard |

## Where the claims outrun the evidence

- "Consistently ... superior performance across all visual and audio corruption levels" (Sec. 5.2): at 10 dB babble AV-RelScore leads (1.7% against 1.8%, Table 1(a)), at 5 dB speech noise with pixelation AV-HuBERT leads (2.1% against 2.3%, Table 1(c)), and clean WER ties AV-data2vec at 1.5%; no table gives a run count.
- "Outperforms the baselines across all audio-visual corruption" on LRS2 (App. C.3): Table 10 has eight cells where a baseline is lower, e.g. AV-RelScore 4.7% against 5.1% for park noise<!--calc-->.
- The baselines are the authors' builds: AV-RelScore moved to AV-HuBERT because the original "performs poorly" (Sec. 5.1), and the authors call their RAVEn and BRAVEn fusions "suboptimal" (App. A.1); the published AV-RelScore system [[2]](#ref-2) is not run.
- The generalisation tests existed separately: unseen DEMAND noise for LRS3 audio-visual recognition [[10]](#ref-10) and finger occlusion of the mouth at test [[11]](#ref-11); the benchmark's contribution is combining them.

## What the field needs next

- M03: corrupted prediction trained from scratch on LRS3 plus VoxCeleb2 with several seeds, beyond the authors' resources (App. C.6), to test whether the random-initialisation lead (Table 13) holds at scale.
- M03: unimodal targets fixed, only the input varied, over repeated runs.
- M12: released corrupted test sets with run spreads, and corruption families outside the training family.

## Questions for the authors

- How many runs stand behind each cell of Tables 1, 4 and 14, and are the random test corruptions (App. A.3) identical across models?
- Did the uptrained baselines of Table 14 get the same per-task predictors and loss weights as CAV2vec?
- Does "multimodal strategy (M)" in Fig. 1(c) denote AVCP or mACP + mVCP?

## Appendix: literature search

- Population. Inclusion rule: audio-visual speech recognisers named in the title or study record (systems that output a transcript from audio and video; surveys, datasets without a decoder, perception, voice-activity, visual-only, separation-only and synthesis studies removed; versions merged by title), every audio-visual recogniser the target cites added (AV-HuBERT, u-HuBERT, RAVEn and AVFormer on that basis), target excluded. Dated by first public month against 2024-10 (the OpenReview submission; arXiv:2504.18539 v1 2025-01, v2 2025-04): prior before 2024-04, [concurrent] 2024-04 to 2025-04. 275 unique studies: prior 171, [concurrent] 34, [later] 70, date unresolved 0 (seven 2024-2025 studies dated by venue month). Counts are main-text keyword matches with reference lists removed, each match decided.
- M03, avsr-corrupted-input-self-supervised-pretraining (new). Inclusion rule: the population above, each study labelled for (a) corruption of the video input in training (occlusion patches, blur, pixel or Gaussian noise, pixelation), separately for supervised training and self-supervised pre-training; (b) self-supervised pre-training whose student sees a corrupted input while its targets come from the clean input; (c) cross-modal unimodal targets in self-supervised pre-training. Boundary: frame masking (zeroed, learned, noise-filled or substituted masked frames), crop, flip, modality dropout and test-only corruption do not count; visual-only lip-reading pre-training lies outside the population and is covered by the whole-collection search below. Slot-filled 1,526 unique studies for M03; pattern match 349 unique studies. Prior (171): (a) 14 keyword matches plus 27 matches of a broader recall wording (occlusion, blur, pixelation, visual noise or corruption), 2 designs, both supervised [[2]](#ref-2), [[6]](#ref-6), 0 in self-supervised pre-training, 0 unclassified; (b) 4 designs, all on audio: [[4]](#ref-4), u-HuBERT, [[5]](#ref-5) and a denoising autoencoder for audio features; (c) 1 design [[7]](#ref-7); self-supervised wording 41 (mentions, not decided). [Concurrent] (34): (a) 2 keyword matches and 10 recall matches, 0 designs; the same group's two [concurrent] recognisers add audio noise only. Whole collection (texts on lips or audio-visual speech, first public before 2024-04), corruption wording within a sentence of self-supervised or pre-training: 3 keyword matches, all decided, 0 designs. Read: [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7), [[2]](#ref-2), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11) (prior). State of the art: [[3]](#ref-3) [later], Table 6.1, on the target's protocol; [[12]](#ref-12) [later] uses fixed 50% occlusion with overall WER. Known-item recall 0.84 (21 of 25 audio-visual recognisers cited by the target; the 4 missed were added).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, S., Cho, S., Bae, S., Jang, K., Yun, S. “Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation.” *International Conference on Learning Representations (ICLR)*, 2025. arXiv:[2504.18539](https://arxiv.org/abs/2504.18539). Target. First public as the ICLR 2025 OpenReview submission (2024-10); arXiv:2504.18539 v1 2025-01-23, v2 (camera-ready) 2025-04-30. [wiki: arxiv-2504.18539](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.18539/article.md)
2. <a id="ref-2"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18783-18794. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Prior; deciding prior for M03 (visual corruption in supervised AVSR training); re-implemented by the target as AV-RelScore. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md) [wiki: doi-10.1109-cvpr52729.2023.01801](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-cvpr52729.2023.01801/article.md)
3. <a id="ref-3"></a>Kim, S. “Scalable Frameworks for Real-World Audio-Visual Speech Recognition.” *Ph.D. dissertation, Korea Advanced Institute of Science and Technology (KAIST)*, 2025. arXiv:[2512.14083](https://arxiv.org/abs/2512.14083). Later, first author's dissertation; Table 6.1 adds CAV-MoHAVE (4.9% N-WER) on the target's protocol. [later] [wiki: arxiv-2512.14083](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.14083/article.md) [wiki: arxiv-2512.14083-scalableavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.14083-scalableavsr/article.md)
4. <a id="ref-4"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; deciding prior for M03 (noisy audio input, clean-derived targets in pre-training); source of the target's initial checkpoint. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md)
5. <a id="ref-5"></a>Zhang, J., Wan, G., Ling, Z., Pan, J., Gao, J., Liu, C. “Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095029](https://doi.org/10.1109/ICASSP49357.2023.10095029). arXiv:[2212.02782](https://arxiv.org/abs/2212.02782). Prior; deciding prior for M03 (noise-corrupted student audio, clean teacher input). [wiki: arxiv-2212.02782](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.02782/article.md)
6. <a id="ref-6"></a>Wang, J., Pan, Z., Zhang, M., Tan, R. T., Li, H. “Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition.” *AAAI Conference on Artificial Intelligence*, 2024, 38(17), 19144-19152. doi:[10.1609/aaai.v38i17.29882](https://doi.org/10.1609/aaai.v38i17.29882). Prior; occluded lips restored before recognition (supervised; M03 count). [wiki: aaai-29882-lips-occlusion-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-29882-lips-occlusion-avsr/article.md)
7. <a id="ref-7"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). Prior; deciding prior for M03 (cross-modal audio targets for a video student, no corruption). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
8. <a id="ref-8"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Concurrent, same group; N-WER with audio noise only, a different condition. [concurrent] [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
9. <a id="ref-9"></a>Lian, J., Baevski, A., Hsu, W., Auli, M. “AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2023, 1-8. doi:[10.1109/ASRU57964.2023.10389642](https://doi.org/10.1109/ASRU57964.2023.10389642). arXiv:[2302.06419](https://arxiv.org/abs/2302.06419). Prior; masked self-distillation baseline of the target (M03). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ) [wiki: arxiv-2302.06419](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.06419/article.md)
10. <a id="ref-10"></a>Chen, C., Hu, Y., Zhang, Q., Zou, H., Zhu, B., Chng, E. S. “Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning.” *AAAI Conference on Artificial Intelligence*, 2023, 37(11), 12607-12615. doi:[10.1609/aaai.v37i11.26484](https://doi.org/10.1609/aaai.v37i11.26484). arXiv:[2212.05301](https://arxiv.org/abs/2212.05301). Prior; unseen DEMAND noise at LRS3 AVSR test (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/leveraging-modality-specific-representations-for-audio-visual-speech-recognition-via-reinforcement-l) [wiki: arxiv-2212.05301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.05301/article.md)
11. <a id="ref-11"></a>Pachoud, S., Gong, S., Cavallaro, A. “Space-Time Audio-Visual Speech Recognition with Multiple Multi-Class Probabilistic Support Vector Machines.” *Auditory-Visual Speech Processing (AVSP) 2009*, 2009. <https://www.isca-archive.org/avsp_2009/pachoud09_avsp.html> Prior; finger occlusion of the mouth region and salt-and-pepper noise at test (M12). [wiki: isca-pachoud09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-pachoud09_avsp/article.md)
12. <a id="ref-12"></a>Kim, S., Jang, K., Cho, S., Chung, J. S., Kim, H., Yun, S. “Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses.” *arXiv preprint*, 2025. arXiv:[2510.13281](https://arxiv.org/abs/2510.13281). Later, same group; follows the target's corruption types with fixed 50% occlusion and overall WER (Table 14). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/two-heads-are-better-than-one-audio-visual-speech-error-correction-with-dual-hypotheses) [wiki: arxiv-2510.13281](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.13281/article.md) [wiki: arxiv-2510-13281-twoheads](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-13281-twoheads/article.md)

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
- [`components/M03/avsr-corrupted-input-self-supervised-pretraining.csv`](../../components/M03/avsr-corrupted-input-self-supervised-pretraining.csv): M03 topic "avsr-corrupted-input-self-supervised-pretraining", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
