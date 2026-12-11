# MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning

Shad Torrie, Kimi Wright, Dah-Jye Lee. Electronics 14(12):2310, 2025. [doi:10.3390/electronics14122310](https://doi.org/10.3390/electronics14122310) (preprint [doi:10.20944/preprints202505.0540.v1](https://doi.org/10.20944/preprints202505.0540.v1), May 2025)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | TED, BBC and VoxCeleb2 speech | Voiced audio-visual corpora |  | ● Standard (Up to 1,968 hours.) |
| M02 Teacher signal | Human transcripts; Whisper for VoxCeleb2 | Human or automatic transcripts |  | ● Standard (As Auto-AVSR.) |
| M03 Train / calibrate | One supervised model, summed losses over three tasks | Separate models per task, of 442 earlier studies | 437 of 442 | ▲ Ahead (Ahead on matched results at 438 and 661 h; standard as a design (supervised form of USR).) |
| M04 Use-time act | Voiced; babble added in training | Voiced speech |  | ● Standard (–) |
| M05 Sensing | Lip crops; raw waveform | Camera plus microphone |  | ● Standard (–) |
| M06 Decoding | Shared Conformer encoder; MLP fusion | Separate encoders |  | ● Standard (Sharing carries the Table 1 gain.) |
| M07 Runtime aids | External LM, weight 0.2 | External LM |  | ● Standard (Weight chosen on test data.) |
| M08 Output | Open-vocabulary English | Open vocabulary |  | ● Standard (–) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (–) |
| M10 Correction | Offline | Offline |  | – Not applicable (–) |
| M11 Eval reference | LRS3 test; WildVSR | LRS3 test |  | ● Standard (–) |
| M12 Evaluation | One run per cell | One WER per system |  | ● Standard (LM lead rests on a test-selected weight.) |
| M13 Hardware & limits | 274M parameters | Large Conformers |  | ● Standard (–) |

</details>

## Verdict

On LRS3 lip reading with public data under 3,000 hours and no external language model, the paper's 21.6% word error rate (WER) at 1,968 hours [[1]](#ref-1) is level with the best earlier result, USR's 22.3% at 1,759 hours [[2]](#ref-2), 0.7 points ahead with more hours and labels and no repeated runs; at 438 hours the lead is clear, 31.1% against USR's 34.3% and SyncVSR's 33.3% [[3]](#ref-3). The 21.0% headline with a language model ties USR and SyncVSR at 21.5%; today the [later] USR 2.0 reaches 21.5% at 1,759 hours and 17.6% at 3,305 [[4]](#ref-4), and the [concurrent] UASR-LLM 20.9% with a 7B language-model decoder [[5]](#ref-5). The one changed component, training (M03), is ahead by result at 438 and 661 hours, not by design: five of 442 earlier studies train one model for the three inputs (Appendix), two fully supervised [[6]](#ref-6), [[7]](#ref-7), and USR already sums the task losses. The authors' ablation puts the gain in sharing the encoder between audio and video (41.2% separate, 32.2% shared, Table 1). The language-model weight was chosen on the LRS3 test set (Table 3), and the noise gains compare with Auto-AVSR on 3,448 hours, not a single-task model on the same data (Sec. 5.4).

## Against the field, component by component

### M03 Training: one supervised model with summed losses over three tasks

**Usual approach:** Separate models per task: 437 of 442 earlier lip-reading and audio-visual studies train no single network for the three inputs (Appendix). Four of the five others withhold a modality at random: Makino et al., supervised on 31,000 hours [[6]](#ref-6); u-HuBERT, after self-supervised pre-training [[8]](#ref-8); AV-CPL, with pseudo-labels [[9]](#ref-9); Fast Conformer, supervised [[7]](#ref-7). USR sums per-modality losses after self-supervised pre-training and with pseudo-labels [[2]](#ref-2); MultiAVSR sums the CTC and attention losses of all three tasks with labels only (Sec. 3.3).

**State of the art:** The [later] USR 2.0 (2026), one model, 21.5% at 1,759 hours and 17.6% at 3,305 public hours without a language model [[4]](#ref-4); the [concurrent] UASR-LLM 20.9% with 1,759 labelled hours and a Qwen 2.5-7B decoder [[5]](#ref-5). MultiAVSR's 21.6% is level with USR 2.0 at its scale, 0.7 points behind UASR-LLM and 4.0 behind the larger USR 2.0 <!--calc-->.

Without a language model the lead repeats at three scales: 31.1% against SyncVSR's 33.3% and USR's 34.3% at 438 hours, 28.1% against SyncVSR's 30.4% at 661 hours, and 21.6% against USR's 22.3% and SyncVSR's 23.4% at the top scale (Table 2) [[3]](#ref-3). SyncVSR states a seed deviation below 0.5 points and MultiAVSR reports no repeated runs; the 438- and 661-hour gaps are more than four times that deviation, the 0.7-point top-scale gap over USR is not <!--calc-->. Labels are near-matched with SyncVSR (1,307 versus 1,323 automatically transcribed hours), not with USR (433 labelled hours); sizes differ (SyncVSR base-size, Table 3 caption; 274 million parameters here). Fast Conformer, trained on LRS3 with modality dropout, reads 44.0% from video alone (Table 6) [[7]](#ref-7). The 26% relative gain over the single-task model (42.0% to 31.1%, Table 1) starts below the Auto-AVSR recipe it adapts (36.3% at 438 hours with a language model); with one on both sides it is 18% (36.3% to 29.9%) <!--calc-->. WildVSR: 44.7% against USR's 46.4%, measured by the authors (Table 2). Verdict: ahead on matched results at 438 and 661 hours; standard as a design.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | TED, BBC and VoxCeleb2 speech | Voiced audio-visual corpora | – | standard |
| M02 Training-only supervision | Human transcripts; Whisper for VoxCeleb2 | Human or automatic transcripts | – | standard |
| M03 Training and adaptation | One supervised model, summed losses over three tasks | Separate models per task, of 442 earlier studies (437) | [[4]](#ref-4) 21.5% at 1,759 h | ahead |
| M04 Use-time action | Voiced; babble added in training | Voiced speech | – | standard |
| M05 Sensors | Lip crops; raw waveform | Camera plus microphone | – | standard |
| M06 Processing and decoding | Shared Conformer encoder; MLP fusion | Separate encoders | – | standard |
| M07 Lexicon and LM | External LM, weight 0.2 | External LM | – | standard |
| M08 Output | Open-vocabulary English | Open vocabulary | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | LRS3 test; WildVSR | LRS3 test | – | standard |
| M12 Evaluation | One run per cell | One WER per system | – | standard |
| M13 Device and cost | 274M parameters | Large Conformers | – | standard |

## Where the claims outrun the evidence

- **"Unlike prior works which use separate models or complex semi-supervision" (abstract).** Makino et al. and Fast Conformer trained one supervised model for the three inputs [[6]](#ref-6), [[7]](#ref-7); the paper cites Makino et al. as a large-data supervised system (Sec. 2.2, Table 2) without noting this, and omits Fast Conformer. Sec. 2.3 concedes that "multi-task training itself is not new" and claims the first supervised framework "that surpasses all prior approaches on VSR"; against USR that rests on 0.7 points without a language model and a tie with one.
- **Language-model weight chosen on test data.** Of five weights tried on LRS3 test, 0.2 gives the reported 21.0%, 0.4 gives 22.4% (Table 3); the 0.5-point lead over SyncVSR and USR rests on this choice.
- **"Reduced reliance" on the language model.** The 2.8% relative gain (Sec. 1) uses that tuned weight; USR gains 3.6% (Table 4). Table 4 lists SyncVSR at 23.1% and 21.4%, where SyncVSR reports 23.4% and 21.5% [[3]](#ref-3), 8.1% relative <!--calc-->. Worse WildVSR WER with it (46.0% against 44.7%) fits a weight tuned on TED test text as well as "linguistic generalization" <!--calc-->.
- **Noise robustness credited to multi-task training.** Auto-AVSR used the same test noises [[10]](#ref-10) but 3,448 hours of other data; no single-task model on the paper's data is tested in noise. The average gains read 16% and 31% (abstract), 16% and 30% (Sec. 1), 17% and 31% (Sec. 7); clean WER is 1.2% against 1.0% (audio) and 0.9% (audio-visual) (Table 5).
- **Compute.** 47 against 253 exaFLOPs (Sec. 5.5) is the authors' estimate for USR and omits transcription.

The authors concede that systems with far more data remain ahead (Sec. 5.1).

## What the field needs next

- M03: single-task and multi-task models on the same 1,968 hours, both tested in noise.
- M03: summed per-task losses against modality dropout in one architecture and dataset.
- M07: the language-model weight selected on validation data, with repeated runs.

## Questions for the authors

- On which data were the language-model weight and the checkpoints selected?
- What does a single-task 1,968-hour model reach in noise?
- Why does Table 4 list SyncVSR at 23.1% and 21.4%?
- Does the 47 exaFLOPs include transcribing VoxCeleb2?

## Appendix: literature search

- Population for both topics: VSR and AVSR systems with a WER, CER or accuracy result, the population of the M03 topic table modality-dropout-training as decided for an earlier review (versions merged by real title, one include or exclude decision each), re-dated against 8 May 2025 (prior before 8 November 2024, [concurrent] to 8 November 2025, [later] after; the day checked for November 2024 and November 2025 identifiers), plus three decoders the target cites that the collection lacks (BRAVEn, Lip-Interact, Whispering wearables); 746 studies including the target: prior 442, [concurrent] 56, [later] 97, date unresolved 150; excluded 2 cited works with no lip video or no text output.
- M03, topic modality-dropout-training. Inclusion rule: one set of weights trained for audio-only, video-only and audio-visual input, labelled by method (modality dropout or summed per-task losses) and supervision (supervised only, self-supervised pre-training, pseudo-labels during training); shared pre-training with separate fine-tuning does not count. Counts: slot-filled 1,526 unique studies; keyword matches for modality dropout 21 unique studies. Prior one-model designs 5 of 442 (modality dropout 4, of them supervised only 2; summed per-modality losses 1, USR, semi-supervised); none among the 150 date-unresolved studies; [concurrent] 2 (UASR-LLM, one sign, lip and audio model); [later] 2 (Omni-AVSR, USR 2.0). Usual design: separate models, 437 of 442. Read: [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9), [[7]](#ref-7), [[2]](#ref-2), [[3]](#ref-3) (prior); [[5]](#ref-5) ([concurrent]); [[4]](#ref-4) ([later]). Also read for this topic table, none with one model for the three inputs: AV-HuBERT [[11]](#ref-11), Whisper-Flamingo [[12]](#ref-12), Llama-AVSR [[13]](#ref-13), AVFormer [[14]](#ref-14) (prior); DistillAV [[15]](#ref-15), MMS-LLaMA [[16]](#ref-16) ([concurrent]). Known-item recall 0.958 (23 of 24 cited lip-reading and audio-visual decoders the collection holds; u-HuBERT entered as a cited addition).
- M12, topic lrs3-visual-only-wer. Inclusion rule: LRS3 visual-only WER, dated against 8 May 2025; standing class public audio-visual data under 3,000 hours, human and automatic transcripts counted; proprietary data, LLM decoders, synthetic video and LRS3 subsets excluded. Counts: slot-filled 6,960 unique studies; keyword matches 258 unique studies. Prior values in the class without a language model: USR 22.3%, SyncVSR 23.4%, RAVEn-Large 24.4%, Auto-AVSR 24.6%, VATLM-Large 26.2%, AV-HuBERT-Large 26.9%; with one: USR 21.5%, SyncVSR 21.5%, RAVEn-Large 23.1%, Auto-AVSR 23.5%. Excluded: Lip2Text 17.38% (LRS3 subset), Llama-AVSR 24.0% (LLM decoder), Auto-AVSR 19.1% (3,448 hours). Read: [[2]](#ref-2), [[3]](#ref-3), [[10]](#ref-10) (prior); [[5]](#ref-5) ([concurrent]); [[4]](#ref-4) ([later]). Known-item recall 1.0 (15 of 15 cited LRS3 lip-reading systems).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Torrie, S., Wright, K., Lee, D. “MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning.” *Electronics*, 2025, 14(12), 2310. doi:[10.3390/electronics14122310](https://doi.org/10.3390/electronics14122310). Target. Preprint: doi:10.20944/preprints202505.0540.v1 (8 May 2025). [wiki: doi-10.20944-preprints202505.0540.v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.20944-preprints202505.0540.v1/article.md) [wiki: doi-10.3390-electronics14122310](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-electronics14122310/article.md) [wiki: mdpi-e14122310_multiavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-e14122310_multiavsr/article.md)
2. <a id="ref-2"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Prior; one model for three inputs with summed per-modality losses, self-supervised pre-training and pseudo-labels; best earlier LRS3 lip-reading result under 3,000 public hours (M03, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Prior; best earlier single-task LRS3 lip-reading result at near-matched hours (M03, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). USR 2.0; state of the art for one-model LRS3 lip reading (M03, M12). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Zhang, J., Wan, G., Li, J., Gao, J., Zhao, D., Ling, Z. “Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2510.22961](https://doi.org/10.48550/arXiv.2510.22961). arXiv:[2510.22961](https://arxiv.org/abs/2510.22961). UASR-LLM; one model with an LLM decoder, 20.9% LRS3 VSR at 1,759 labelled hours (M03). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod) [wiki: arxiv-2510-22961-sfmavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22961-sfmavsr/article.md) [wiki: arxiv-2510.22961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22961/article.md)
6. <a id="ref-6"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior; one supervised RNN-T for audio, video and audio-visual input with modality dropout (M03). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md) [wiki: doi-10.1109-asru46091.2019.9004036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru46091.2019.9004036/article.md)
7. <a id="ref-7"></a>Burchi, M., Puvvada, K. C., Balam, J., Ginsburg, B., Timofte, R. “Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10211-10215. doi:[10.1109/ICASSP48485.2024.10445891](https://doi.org/10.1109/ICASSP48485.2024.10445891). arXiv:[2405.12983](https://arxiv.org/abs/2405.12983). Prior; Fast Conformer, one supervised model for the three inputs with modality masking before fusion (M03). [wiki: arxiv-2405.12983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.12983/article.md)
8. <a id="ref-8"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022, 35, 21157-21170. doi:[10.52202/068431-1538](https://doi.org/10.52202/068431-1538). arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). Prior; one fine-tuned model after mixed-modal pre-training with modality dropout (M03). [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
9. <a id="ref-9"></a>Rouditchenko, A., Collobert, R., Likhomanenko, T. “AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition.” *arXiv preprint*, 2023. arXiv:[2309.17395](https://arxiv.org/abs/2309.17395). Prior; one model with modality dropout and pseudo-labels during training (M03). [wiki: arxiv-2309.17395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.17395/article.md)
10. <a id="ref-10"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; baseline recipe and noise protocol (M03, M04, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
11. <a id="ref-11"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; modality dropout in pre-training, separate fine-tuning (M03). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
12. <a id="ref-12"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; Whisper decoder with visual cross-attention, no video-only model (M03). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
13. <a id="ref-13"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior; LLM-based recognizer with a Whisper encoder, separate models per task (M03, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
14. <a id="ref-14"></a>Seo, P. H., Nagrani, A., Schmid, C. “AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 22922-22931. doi:[10.1109/CVPR52729.2023.02195](https://doi.org/10.1109/CVPR52729.2023.02195). arXiv:[2303.16501](https://arxiv.org/abs/2303.16501). Prior; frozen ASR model with visual adaptors (M03). [wiki: cvf-seo23-avformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-seo23-avformer/article.md)
15. <a id="ref-15"></a>Zhang, J., Wan, G., Gao, J., Ling, Z. “Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models.” *Pattern Recognition*, 2025, 162, 111432. doi:[10.1016/j.patcog.2025.111432](https://doi.org/10.1016/j.patcog.2025.111432). arXiv:[2502.05766](https://arxiv.org/abs/2502.05766). Distillation from speech foundation models, separate models per task (M03). [concurrent] [wiki: arxiv-2502.05766](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.05766/article.md)
16. <a id="ref-16"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). LLM-based audio-visual recognizer (M03). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)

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
- [`components/M03/modality-dropout-training.csv`](../../components/M03/modality-dropout-training.csv): M03 topic "modality-dropout-training", every candidate paper with its decision (1526 slot-filled, 21 pattern match, usual design in 38, 2 read in full)
- [`components/M12/lrs3-visual-only-wer.csv`](../../components/M12/lrs3-visual-only-wer.csv): M12 topic "lrs3-visual-only-wer", every candidate paper with its decision (6960 slot-filled, 258 pattern match, usual design in 18, 1 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Automatic lipreading using convolutional neural networks and orthogonal moments](../automatic-lipreading-using-convolutional-neural-networks-and-orthogonal-moments/) (2025). Its 98.65% AVLetters2 letter accuracy has no stated test split; the baselines it beats by 39 points are AVLetters results from a different corpus.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
