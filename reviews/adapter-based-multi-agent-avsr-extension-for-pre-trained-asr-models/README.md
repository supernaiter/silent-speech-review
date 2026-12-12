# Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models

Christopher Simic, Korbinian Riedhammer, Tobias Bocklet. ICASSP 2025. [doi:10.1109/ICASSP49660.2025.10889566](https://doi.org/10.1109/ICASSP49660.2025.10889566), [arXiv:2502.01709](https://arxiv.org/abs/2502.01709)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech (LRS3, VoxCeleb2) | Voiced speech |  | ● Standard |
| M02 Teacher signal | Frozen-Whisper outputs on clean audio as targets | Transcript labels |  | ● Standard |
| M03 Train / calibrate | Frozen Whisper with LoRA (rank 64) and fusion module, one set per noise scenario | Pretrained audio model trained further with video | 7 of 12 | ● Standard |
| M04 Use-time act | Voiced speech, noisy audio with lip video | Voiced speech |  | ● Standard |
| M05 Sensing | Microphone and lip-region video | Microphone and camera |  | ● Standard |
| M06 Decoding | Two or four noise-specific sets; a ResNet classifier picks one per utterance | One parameter set for all noise conditions | 172 of 173 | ▲ Ahead |
| M07 Runtime aids | Whisper decoder; decoding settings not stated | Decoding settings stated |  | ✕ Not reported |
| M08 Output | English text | Text |  | ● Standard |
| M09 Confirmation | None | None |  | – Not applicable |
| M10 Correction | None | None |  | – Not applicable |
| M11 Eval reference | LRS3 test transcripts | Corpus transcripts |  | ● Standard |
| M12 Evaluation | WER, four noise types, -10 to 20 dB, one run per cell | Additive-noise test without run spread |  | ● Standard |
| M13 Hardware & limits | Parameter counts only | Parameter count |  | ● Standard |

</details>

## Verdict

At publication the noise-level selection system of this paper [[1]](#ref-1), its best on the 16-cell mean, reached 6.4% WER on LRS3 with babble at 0 dB (one shared adapter set gets 6.1%), behind the best earlier 4.0% (CMA [[2]](#ref-2), MUSAN babble) and the authors' fully fine-tuned AV Fusion [[3]](#ref-3) retrained under the identical protocol (4.7%, Table I); the [concurrent] AVGER [[4]](#ref-4) and MMS-LLaMA [[5]](#ref-5) reach 3.7% and 1.9% on other babble sets, so the case rests on parameter savings. The new component is M06: choosing one of several noise-specific adapter sets per utterance with a noise classifier is ahead as a first demonstration in AVSR, since none of 173 earlier AVSR studies selects among noise-condition parameter sets (Appendix). The M03 claim of "the first approach to integrate adapters into a pre-trained ASR model" for visual input does not hold, given AVFormer [[6]](#ref-6) and Whisper-Flamingo [[7]](#ref-7); M03 is standard. The strongest confound is capacity: one set runs at inference, but the selection systems store and train two or four times the parameters of the single set they beat.

## Against the field, component by component

### M06 Processing: noise-scenario adapter sets chosen by a classifier

**Usual approach:** one parameter set for all noise; of 173 earlier AVSR studies, four use an estimated SNR only to weight the streams, and Dai et al. [[8]](#ref-8) switch on LoRA "for entirely missing video input" (Appendix). The paper stores two (SNR range) or four (noise category) adapter-plus-fusion sets and a ResNet picks one (Sec. IV.C, p. 3).

**State of the art:** in 2025 at babble 0 dB, 3.7% with MUSAN babble (AVGER [[4]](#ref-4)) and 1.9% with NOISEX babble (MMS-LLaMA [[5]](#ref-5)), 2.7 and 4.5 points below this paper<!--calc-->; EVA [[9]](#ref-9) and MoHAVE [[10]](#ref-10) ([concurrent]) route per token inside one model.

Input-dependent experts existed outside AVSR in works the paper cites [[11]](#ref-11), [[12]](#ref-12); the step here is selection by noise condition. The selector reaches 98.1% (category) and 94.7% (level) on the trained noise types (Sec. V.C, p. 4). For Whisper small the 16-cell mean WER falls from 7.2% to 6.5%, against 5.6% with full fine-tuning<!--calc-->; at 0 dB and above the single set is as good or better (2.7% against 2.8% on average<!--calc-->). Verdict: ahead (first demonstration, Appendix), but the noise-level systems stay behind full fine-tuning in every cell at 0 dB or below (Table I).

### M03 Training: LoRA on a frozen Whisper

**Usual approach:** of 12 earlier AVSR designs that reuse a model pretrained on audio alone, 7 train it further with the visual stream and 5 keep it frozen: AVFormer [[6]](#ref-6) and Whisper-Flamingo [[7]](#ref-7) with trained modules inside the recogniser, the authors' Adaptive AV [[3]](#ref-3) with a front-end fusion module; none adds low-rank adapters to the recogniser (Appendix), though Dai et al. [[8]](#ref-8) and the [concurrent] Llama-AVSR [[13]](#ref-13) use LoRA in AVSR. The paper adds rank-64 LoRA to the frozen Whisper (Sec. IV.A, p. 2).

**State of the art:** MMS-LLaMA [[5]](#ref-5) (2025), Whisper and AV-HuBERT encoders with a LLaMA decoder, reaches 1.9% at NOISEX babble 0 dB, against 6.1% for this paper's single LoRA set.

AVFormer "injecting visual embeddings into a frozen ASR model using lightweight trainable adaptors" (scene video). Sec. IV.A calls Whisper-Flamingo full fine-tuning, but its layers "can therefore be seen as a (large) set of adaptors" on a frozen Whisper [[7]](#ref-7). Adaptive AV already trained its fusion module while "The ASR models remain frozen" [[3]](#ref-3), yet Table I has no fusion-only row, so what LoRA adds is unmeasured. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (LRS3, VoxCeleb2) | Voiced speech | – | standard |
| M02 Training-only supervision | Frozen-Whisper outputs on clean audio as targets | Transcript labels | – | standard |
| M03 Training and adaptation | Frozen Whisper with LoRA (rank 64) and fusion module, one set per noise scenario | Pretrained audio model trained further with video (7) | [[5]](#ref-5) 1.9% at NOISEX babble 0 dB | standard |
| M04 Use-time action | Voiced speech, noisy audio with lip video | Voiced speech | – | standard |
| M05 Sensors | Microphone and lip-region video | Microphone and camera | – | standard |
| M06 Processing and decoding | Two or four noise-specific sets; a ResNet classifier picks one per utterance | One parameter set for all noise conditions (172) | [[4]](#ref-4) 3.7% (MUSAN babble), [[5]](#ref-5) 1.9% (NOISEX babble), 0 dB | ahead |
| M07 Lexicon and LM | Whisper decoder; decoding settings not stated | Decoding settings stated | – | not reported |
| M08 Output | English text | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 test transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | WER, four noise types, -10 to 20 dB, one run per cell | Additive-noise test without run spread | – | standard |
| M13 Device and cost | Parameter counts only | Parameter count | – | standard |

## Where the claims outrun the evidence

**Capacity.** Only one set is used at inference (Table I caption), but the noise-level systems store 36M or 55M trainable parameters and the noise-category systems 72M or 110M, against 18M or 28M for one set, each set trained on the full schedule (Sec. IV.B, p. 3). One set trained for the same total updates is the missing control for the "significant improvements" of Sec. V.C (p. 3).

**Table I labels.** For Whisper small the row labelled LowNoise gives 44.6% at babble -10 dB and HighNoise 75.1% (Table I, p. 4), the reverse of the base rows; the classifier row matches the LowNoise row at -10 dB and the HighNoise row at 20 dB, so the two small labels are swapped.

**Threshold.** Sets split at 0 dB (Sec. IV.A, p. 2); the selector switches at 5 dB (Sec. V.C, p. 4).

**Like-for-like.** The 88.5% saving is set against AV-HuBERT Large on other noise files, as the authors note (Sec. V.A, p. 3); the retrained AV Fusion is better in 10 of 16 cells<!--calc-->.

**Untested advantages.** Expandability to new noise (Sec. V.C, p. 4) is argued, not shown; the classifier knows only the four training categories (Sec. IV.C, p. 3).

## What the field needs next

- M06: hard selection against one set of equal stored size and training updates, and against soft conditioning on noise embeddings as in the authors' [later] Adaptive AVSR [[14]](#ref-14), on one noise protocol.
- M06: noise types and real recordings outside the training categories.
- M03: frozen fusion module alone, with LoRA and with bottleneck adapters, at equal data.

## Questions for the authors

- Are the LowNoise and HighNoise labels of the two Whisper-small rows in Table I swapped?
- Why does the selector switch at 5 dB when the sets are trained on either side of 0 dB?
- What do the frozen fusion module without LoRA, and AdaLoRA (Sec. IV.A), reach under this protocol?
- Which beam width and text normalisation produce Table I?

## Appendix: literature search

**M03 avsr pretrained audio recognizer extension.** Inclusion rule: AVSR studies of one filtered population (349 unique studies naming audio-visual speech recognition in title or record text, 1,526 unique studies slot-filled for M03; the target and 34 surveys, corpora, datasets, benchmarks or perception studies excluded, leaving 314; dated against 2025-02: prior 173, [concurrent] 30, [later] 56, no resolvable month 55), labelled from every main-text passage that names a pretrained audio-only model (Whisper, wav2vec 2.0, HuBERT, BEST-RQ, OWSM, a pretrained or off-the-shelf ASR model). Keyword matches among prior studies: 35; 24 excluded (citations or related-work mentions, data transcription or filtering, audio-visual pretraining from scratch, late fusion of separate recognisers, or not a recogniser). Reuse designs: 11 in the population plus AVFormer [[6]](#ref-6) (cited by the target, outside the population) = 12; trained further with video 7; frozen 5 (inside the recogniser: AVFormer, Whisper-Flamingo [[7]](#ref-7); front-end module: Adaptive AV [[3]](#ref-3); no trained visual module: viseme lattice rescoring, prompting with object words); low-rank adapters 0. Other AVSR works the target cites: AV-HuBERT, RAVEn, Auto-AVSR and Ma et al. 2021 train on audio-visual data without an audio-only pretrained recogniser (excluded); May et al. 2023 fine-tunes an audio-only ASR model per its title and is not in the collection. Known-item recall 0.67 (AVFormer is outside the population). [Concurrent] LoRA with frozen Whisper and AV-HuBERT encoders: Llama-AVSR [[13]](#ref-13). Read: [[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7) (prior); [[2]](#ref-2) (best earlier noisy value); [[5]](#ref-5), [[13]](#ref-13) ([concurrent]).

**M06 avsr noise condition specific parameter sets.** Inclusion rule: the same 314-study population (7,345 unique studies slot-filled for M06; 349 unique studies pattern match), labelled from every main-text passage on condition-specific parameter sets or condition estimation (noise-, SNR-, condition- or environment-specific models, adapters or experts; SNR estimation; noise classifiers; mixture of experts; adapters, LoRA, parameter-efficient modules). Prior keyword matches: 14; noise-condition sets chosen by a classifier 0; condition-specific set switched at test time 1 (Dai et al. [[8]](#ref-8), missing video); SNR estimate setting stream weights 4; excluded 9. Usual design: one parameter set, 172 of 173 prior. [Concurrent] designs with routed experts in one model: EVA [[9]](#ref-9), MoHAVE [[10]](#ref-10). Boundary: input-dependent expert selection outside AVSR, cited by the target (language-specific experts in Whisper [[11]](#ref-11), LoRA experts in multimodal language models [[12]](#ref-12)), is counted as an antecedent; the topic is selection by acoustic noise condition, so the verdict rests on first demonstration in AVSR. Recall check outside the population (main text of 4,703 studies first public before 2024-08): 2 matches, a non-audible-murmur enhancement study with noise-dependent conversion models (conversion, not recognition) and an unrelated fMRI study. Known-item recall 1.0. Read: [[8]](#ref-8) (prior), [[9]](#ref-9), [[10]](#ref-10), [[4]](#ref-4), [[5]](#ref-5) ([concurrent]), [[14]](#ref-14) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Simic, C., Riedhammer, K., Bocklet, T. “Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889566](https://doi.org/10.1109/ICASSP49660.2025.10889566). arXiv:[2502.01709](https://arxiv.org/abs/2502.01709). Target. First public as arXiv:2502.01709v1 (3 Feb 2025). [wiki: arxiv-2502.01709](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01709/article.md)
2. <a id="ref-2"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024. doi:[10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Prior; best earlier LRS3 value with MUSAN babble at 0 dB. [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
3. <a id="ref-3"></a>Simic, C., Bocklet, T. “Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 12787-12791. doi:[10.1109/ICASSP48485.2024.10448047](https://doi.org/10.1109/ICASSP48485.2024.10448047). arXiv:[2312.13873](https://arxiv.org/abs/2312.13873). Prior; same group. [wiki: arxiv-2312.13873](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.13873/article.md)
4. <a id="ref-4"></a>Liu, R., Yuan, H., Gao, G., Li, H. “Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition.” *Information Fusion*, 2025, 120, 103077. doi:[10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077). arXiv:[2501.04038](https://arxiv.org/abs/2501.04038). Concurrent. [concurrent] [wiki: arxiv-2501.04038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04038/article.md)
5. <a id="ref-5"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). Concurrent. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
6. <a id="ref-6"></a>Seo, P. H., Nagrani, A., Schmid, C. “AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 22922-22931. doi:[10.1109/CVPR52729.2023.02195](https://doi.org/10.1109/CVPR52729.2023.02195). arXiv:[2303.16501](https://arxiv.org/abs/2303.16501). Prior. [wiki: cvf-seo23-avformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-seo23-avformer/article.md)
7. <a id="ref-7"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
8. <a id="ref-8"></a>Dai, Y., Chen, H., Du, J., Wang, R., Chen, S., Ma, J., et al. “A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024, 27445-27455. arXiv:[2403.04245](https://arxiv.org/abs/2403.04245). Prior. [wiki: arxiv-2403.04245](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.04245/article.md) [wiki: cvf-dai24-modalbias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalbias/article.md) [wiki: cvf-dai24-modalitybias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalitybias/article.md) [wiki: cvf24-dai_modality](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-dai_modality/article.md)
9. <a id="ref-9"></a>Wu, Y., Peng, Y., Lu, Y., Chang, X., Song, R., Watanabe, S. “Robust Audiovisual Speech Recognition Models with Mixture-of-Experts.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024, 43-48. doi:[10.1109/SLT61566.2024.10832196](https://doi.org/10.1109/SLT61566.2024.10832196). arXiv:[2409.12370](https://arxiv.org/abs/2409.12370). Concurrent. [concurrent] [wiki: arxiv-2409.12370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12370/article.md)
10. <a id="ref-10"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Concurrent. [concurrent] [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
11. <a id="ref-11"></a>Ferraz, T. P., Boito, M. Z., Brun, C., Nikoulina, V. “Multilingual DistilWhisper: Efficient Distillation of Multi-task Speech Models via Language-Specific Experts.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024. arXiv:[2311.01070](https://arxiv.org/abs/2311.01070). Prior; cited by the target as [7].
12. <a id="ref-12"></a>Chen, Z., Wang, Z., Wang, Z., Liu, H., Yin, Z., Liu, S., et al. “Octavius: Mitigating Task Interference in MLLMs via LoRA-MoE.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2311.02684](https://arxiv.org/abs/2311.02684). Prior; cited by the target as [4].
13. <a id="ref-13"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Concurrent. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
14. <a id="ref-14"></a>Simic, C., Riedhammer, K., Bocklet, T. “Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2081](https://doi.org/10.21437/Interspeech.2026-2081). Later; same group. [later] [wiki: isca-simic26-adaptive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-simic26-adaptive/article.md)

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
- [`components/M03/avsr-pretrained-audio-recognizer-extension.csv`](../../components/M03/avsr-pretrained-audio-recognizer-extension.csv): M03 topic "avsr-pretrained-audio-recognizer-extension", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/avsr-noise-condition-specific-parameter-sets.csv`](../../components/M06/avsr-noise-condition-specific-parameter-sets.csv): M06 topic "avsr-noise-condition-specific-parameter-sets", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition](../alignvsr-audio-visual-cross-modal-alignment-for-visual-speech-recognition/) (2025). New best LRS2 lip reading without extra video (30.2% vs 33.6% WER), level with concurrent SyncVSR; its alignment loss repeats a 2021 design, and its 0.5-point edge over SyncVSR is within run spread.
- [Analysis of Lip Reading of Assamese Digits using Deep Learning](../analysis-of-lip-reading-of-assamese-digits-using-deep-learning/) (2025). Its 83% on self-recorded Assamese digits shares no measure with earlier work (closest: 88.2% on English digits); augmentation before the data split leaves generalization untested.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
