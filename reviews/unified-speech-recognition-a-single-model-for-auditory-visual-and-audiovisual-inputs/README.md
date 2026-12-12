# Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs

Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. · NeurIPS 2024 · 2024 · [arXiv:2411.02256](https://arxiv.org/abs/2411.02256)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS3, LRS2, VoxCeleb2 | Voiced speech corpora |  | ● Standard (Unchanged.) |
| M02 Teacher signal | EMA-teacher CTC and attention pseudo-labels, threshold 0.8 | Offline labels from an audio model, among 648 prior | 17 of 648 | ● Standard (EMA teacher for one model is AV-CPL's design [@rouditchenko2023avcpl].) |
| M03 Train / calibrate | One model for three inputs; pre-training plus pseudo-labels | Self-supervised pre-training, among 648 prior | 86 of 648 | ● Standard (Predated by [@makino2019rnnt; @hsu2022uhubert].) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Mouth video, raw audio | Mouth video and microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Hybrid CTC/attention Transformer | Hybrid CTC/attention |  | ● Standard (Auto-AVSR, BRAVEn lineage.) |
| M07 Runtime aids | Optional LM, beam 40 | Beam search, optional LM |  | ● Standard (Selected LM weight not given.) |
| M08 Output | 1,000 subword units | Subword text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Offline study |  | – Not applicable (Offline evaluation.) |
| M10 Correction | None | Offline study |  | – Not applicable (Offline evaluation.) |
| M11 Eval reference | LRS3, LRS2, WildVSR tests | Corpus test sets |  | ● Standard (Speaker overlap not stated.) |
| M12 Evaluation | Five seeds, Base only | One WER per LRS3 cell, among 124 prior | 122 of 124 | ● Standard (Spread in [@ma2022visual] and Lohrenz et al.) |
| M13 Hardware & limits | 86M to 503M parameters | Parameter count |  | ● Standard (Memory saving not measured (App. A).) |

</details>

## Verdict

USR [[1]](#ref-1) changes training (M03) and training-only supervision (M02); both are standard. One network for audio, visual and audio-visual input predates it [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), and in-training pseudo-labels from an EMA teacher of that network are AV-CPL's design, as the authors say (Sec. 2; Appendix J). Its advance: one model now beats the best separate models on LRS3 VSR at matched pre-training data and size (22.3% against 26.0% for Lip2Vec and 26.6% for BRAVEn [[5]](#ref-5), Table 4) and ties BRAVEn on ASR. That gain mixes sharing with pseudo-labelled fine-tuning, which the separate-model rows lack; Table 1a ablates sharing only without pseudo-labels. The unqualified abstract claim of state of the art is contradicted by Tables 5, 6 and 12, where separate supervised models with more, partly ASR-transcribed labelled hours lead, as the body concedes (Sec. 5.2). The [later] USR 2.0 now leads public-data LRS3 without an external LM, one model at 17.6/0.9/0.8% WER [[6]](#ref-6).

## Against the field, component by component

### M03 Training: one shared model, pre-training plus pseudo-labels

**Usual approach:** Separate models per task, often after self-supervised pre-training (named in 86 of 648 prior VSR/AVSR studies, Appendix); with unlabelled video, one offline labelling round [[7]](#ref-7), [[8]](#ref-8). One model for all three inputs exists in Makino et al. [[2]](#ref-2), u-HuBERT [[3]](#ref-3) and AV-CPL [[4]](#ref-4) (Appendix). USR sums per-modality losses instead of dropping modalities and pseudo-labels during fine-tuning.

**State of the art:** USR 2.0 [[6]](#ref-6) [later] (2026): one model, 17.6/0.9/0.8% LRS3 WER (656 labelled, 2,649 unlabelled hours, no external LM).

The authors note that u-HuBERT trails separate models (Sec. 1; 29.1% against BRAVEn's 26.6%, Table 4), against its own "on par or better" claim [[3]](#ref-3); USR reverses this (22.3%). In Table 1a unshared VSR reaches 85.5% against 36.4% shared, which the authors attribute to optimisation problems (Sec. 4.1); separate models normally avoid them with "self-supervised pre-training" or "curriculum learning", so the 57% relative gap measures a shortcut<!--calc-->. At 30 hours on Base, pseudo-labels alone give 37.8% VSR and pre-training with supervised fine-tuning 43.9% (Table 17), as the authors note (App. K). Verdict: standard.

### M02 Training-only supervision: pseudo-labels made during training

**Usual approach:** One offline labelling round by an external or fine-tuned audio model [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10); 17 of 648 prior studies match external-ASR labelling (Appendix). USR labels during training with an EMA teacher, like AV-CPL [[4]](#ref-4), and adds attention targets and a token-wise confidence filter, neither with a pattern hit among the 648 (Appendix).

**State of the art:** USR 2.0 [[6]](#ref-6) [later] (2026) makes attention targets from greedy CTC labels in one pass, halves training time and lowers VSR WER from 26.9% to 23.7% (Large, 30 labelled hours).

AV-CPL is CTC-only and argues CTC labels "do not require filtering" [[4]](#ref-4). USR's additions are ablated on Base at 30 hours only: threshold 0.8 gives 37.8% VSR against 40.7% unfiltered, CTC-attention 37.8% against 45.6% for CTC (Table 2), gaps above the 0.40-point seed SD (Table 15). Table 16 (26.9% against 56.7%) sets USR with pre-training against AV-CPL, which has none; the authors credit several choices at once (App. J). USR 2.0 finds USR's decoupled CTC and attention supervision prone to "self-reinforcing errors". Verdict: standard.

### M12 Evaluation: state-of-the-art claims and run spread

**Usual approach:** One WER per LRS3 cell: 2 of 124 prior studies naming LRS3 report run spread (Appendix), Ma et al. with ten runs [[9]](#ref-9) and Lohrenz et al. with five seeds [[11]](#ref-11); u-HuBERT reports five runs [[3]](#ref-3). USR gives five seeds for Base only (Table 15), none for Large, LRS2 or WildVSR (App. H).

**State of the art:** USR 2.0 [[6]](#ref-6) [later] (2026), 17.6% VSR without an external LM, with three-seed mean and SD in an ablation (Table 13); LP Conformer [[12]](#ref-12) reaches 12.8% VSR with 100,000 labelled hours (Table 5).

On LRS3, 21.5/1.2/1.1% with an LM trails Auto-AVSR's 19.1/1.0/0.9% [[10]](#ref-10) (Table 5); on LRS2, 15.4/1.9/1.9% trails 14.6/1.5/1.5% (Table 6); on WildVSR, 46.4% against 38.6% (Table 12). The claim that holds is best among self- and semi-supervised methods on public data. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3, LRS2, VoxCeleb2 | Voiced speech corpora | – | standard |
| M02 Training-only supervision | EMA-teacher CTC and attention pseudo-labels, threshold 0.8 | Offline labels from an audio model, among 648 prior (17) | [[6]](#ref-6) (2026): VSR 23.7% at 30 h | standard |
| M03 Training and adaptation | One model for three inputs; pre-training plus pseudo-labels | Self-supervised pre-training, among 648 prior (86) | [[6]](#ref-6) (2026): 17.6/0.9/0.8% | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Mouth video, raw audio | Mouth video and microphone | – | standard |
| M06 Processing and decoding | Hybrid CTC/attention Transformer | Hybrid CTC/attention | – | standard |
| M07 Lexicon and LM | Optional LM, beam 40 | Beam search, optional LM | – | standard |
| M08 Output | 1,000 subword units | Subword text | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | LRS3, LRS2, WildVSR tests | Corpus test sets | – | standard |
| M12 Evaluation | Five seeds, Base only | One WER per LRS3 cell, among 124 prior (122) | [[6]](#ref-6) (2026): VSR 17.6%; three seeds | standard |
| M13 Device and cost | 86M to 503M parameters | Parameter count | – | standard |

## Where the claims outrun the evidence

- App. H omits error bars "in line with previous studies", citing u-HuBERT, which reports five-run spread [[3]](#ref-3).
- Reduced memory is argued, not measured; the authors concede pseudo-label fine-tuning costs more than supervised (Appendix A).
- Sec. 5.2 credits "> 4× more labelled data (433 vs. 1,759 hours)" on LRS2, where USR has 223 labelled hours (Table 6); Sec. 5.1 calls the 1.1% AVSR figure "VSR".

## What the field needs next

- M03: the semi-supervised recipe with unshared weights, to separate sharing from pseudo-labelling.
- M02: attention targets and filter ablated on Large, against AV-CPL from the same pre-trained start.
- M12: seeds for the Large results; comparisons stated with labelled and unlabelled hours, LM and sharing.

## Questions for the authors

- Which LM weight was selected per result, and on which validation data (App. C.7)?
- What text normalisation precedes WER scoring?

## Appendix: literature search

- Population for all topics: VSR/AVSR studies whose ledger text or title names lip reading, VSR, AVSR or audio-visual speech recognition, 1,048 unique studies without the target (1,049 with it), dated against 2024-11: prior (before 2024-05) 648, [concurrent] 58, [later] 157, date unresolved 185. Design counts are full-text pattern matches, mentions included (upper bounds).
- M02, topic asr-transcribed-unlabelled-video-training. Inclusion rule: label source for unlabelled video, split into one offline round from an external or fine-tuned audio model, or labels made during training by a teacher tracking the student, with or without confidence filtering and attention targets. Ledger counts: slot-filled 31 unique studies; pattern match 1,049. Prior / [concurrent]: external-ASR labelling 17 / 16; pseudo-label 17 / 7; teacher during training 2 / 1 (one design, AV-CPL); confidence filter 0 / 0; attention pseudo-labels 0 / 0. Read: [[4]](#ref-4), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[6]](#ref-6). Known-item recall 1.0.
- M03, topic modality-dropout-training. Inclusion rule: one set of weights trained to recognise audio, video and audio-visual input, by modality dropout or summed per-modality losses; shared pre-training with separate fine-tuning does not count. Ledger counts: slot-filled 1,526 unique studies; pattern match 44 for modality dropout (38 in recognition). In the population, prior / [concurrent]: single-model wording or u-HuBERT 10 / 8 (one prior design by pattern, AV-CPL; Makino et al. and u-HuBERT read directly); modality dropout 15 / 6. Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4).
- M03, topic self-supervised-pretraining. Inclusion rule: what follows self-supervised pre-training, supervised fine-tuning or fine-tuning with pseudo-labelled video. Ledger counts: slot-filled 1,526 unique studies; pattern match 123. Prior: self-supervision named 86; combined with self-training or pseudo-labels 14. Read: [[7]](#ref-7), [[8]](#ref-8). Known-item recall 1.0.
- M12, topic lrs3-visual-only-wer. Inclusion rule: LRS3 VSR WER, with repeated-run reporting and, for the state of the art, labelled and unlabelled hours, LM use and shared parameters. Ledger counts: slot-filled 6,960 unique studies; pattern match 258. Prior studies naming LRS3 124; with run spread in the full text, appendices included, 2 ([[9]](#ref-9), [[11]](#ref-11)); [concurrent] 3 of 38; date unresolved 1 of 38. Read: [[9]](#ref-9), [[11]](#ref-11), [[3]](#ref-3), [[6]](#ref-6). Known-item recall 1.0.
- Same-group prior designs: RAVEn, BRAVEn [[5]](#ref-5), Ma et al. 2022 and Auto-AVSR, all with separate models per task.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Target. [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
2. <a id="ref-2"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior; one RNN-T for audio-only, visual-only and audio-visual input with sentence-level modality dropout (M03). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md) [wiki: doi-10.1109-asru46091.2019.9004036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru46091.2019.9004036/article.md)
3. <a id="ref-3"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022, 35, 21157-21170. doi:[10.52202/068431-1538](https://doi.org/10.52202/068431-1538). arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). Prior; one fine-tuned model for audio, visual and audio-visual input (M03); five-run spread on LRS3 (M12). arXiv title: A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer. [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
4. <a id="ref-4"></a>Rouditchenko, A., Collobert, R., Likhomanenko, T. “AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition.” *arXiv preprint*, 2023. arXiv:[2309.17395](https://arxiv.org/abs/2309.17395). Prior; EMA-teacher pseudo-labels inside training for one ASR/VSR/AVSR model, CTC only (M02, M03). [wiki: arxiv-2309.17395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.17395/article.md)
5. <a id="ref-5"></a>Haliassos, A., Zinonos, A., Mira, R., Petridis, S., Pantic, M. “BRAVEn: Improving Self-supervised Pre-training for Visual and Auditory Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 11431-11435. doi:[10.1109/ICASSP48485.2024.10448473](https://doi.org/10.1109/ICASSP48485.2024.10448473). arXiv:[2404.02098](https://arxiv.org/abs/2404.02098). Prior, same group; separate models per task; values from the target's Table 4 (M03).
6. <a id="ref-6"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). USR 2.0; state of the art for M02, M03 and M12. [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
7. <a id="ref-7"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; pre-training plus one offline pseudo-label round from a fine-tuned HuBERT (M02, M03). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
8. <a id="ref-8"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). Prior, same group (RAVEn); separate models, one offline pseudo-label round (M02, M03). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
9. <a id="ref-9"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior, same group; automatic transcriptions as labels; ten runs per experiment (M02, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
10. <a id="ref-10"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior, same group; labels from external ASR models (M02); comparison rows in the target's Tables 5, 6 and 12 (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
11. <a id="ref-11"></a>Lohrenz, T., Möller, B., Li, Z., Fingscheidt, T. “Relaxed Attention for Transformer Models.” *arXiv preprint*, 2022. arXiv:[2209.09735](https://arxiv.org/abs/2209.09735). Prior; LRS3 lip reading with significance tests over five random seeds (M12). [wiki: arxiv-2209.09735](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.09735/article.md)
12. <a id="ref-12"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformer is All You Need for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10136-10140. doi:[10.1109/ICASSP48485.2024.10446532](https://doi.org/10.1109/ICASSP48485.2024.10446532). arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). Prior; best LRS3 VSR WER with 100,000 labelled hours, as listed in the target's Table 5 (M12). arXiv title: Conformers are All You Need for Visual Speech Recognition. [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)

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
- [`components/M02/asr-transcribed-unlabelled-video-training.csv`](../../components/M02/asr-transcribed-unlabelled-video-training.csv): M02 topic "asr-transcribed-unlabelled-video-training", every candidate paper with its decision (31 slot-filled, 1049 pattern match, usual design in 45, 4 read in full)
- [`components/M03/modality-dropout-training.csv`](../../components/M03/modality-dropout-training.csv): M03 topic "modality-dropout-training", every candidate paper with its decision (1526 slot-filled, 21 pattern match, usual design in 38, 2 read in full)
- [`components/M03/self-supervised-pretraining.csv`](../../components/M03/self-supervised-pretraining.csv): M03 topic "self-supervised-pretraining", every candidate paper with its decision (1526 slot-filled, 123 pattern match, usual design in 31, 3 read in full)
- [`components/M12/lrs3-visual-only-wer.csv`](../../components/M12/lrs3-visual-only-wer.csv): M12 topic "lrs3-visual-only-wer", every candidate paper with its decision (6960 slot-filled, 258 pattern match, usual design in 18, 1 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
