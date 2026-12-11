# Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models

Christopher Simic, Korbinian Riedhammer, Tobias Bocklet. ICASSP 2025. [doi:10.1109/ICASSP49660.2025.10889566](https://doi.org/10.1109/ICASSP49660.2025.10889566), [arXiv:2502.01709](https://arxiv.org/abs/2502.01709)

## Verdict

At publication the best configuration of this paper [[1]](#ref-1) reached 6.4% WER on LRS3 with babble at 0 dB, behind the best earlier 4.0% (CMA [[2]](#ref-2), MUSAN babble) and the authors' fully fine-tuned AV Fusion [[3]](#ref-3) retrained under the identical protocol (4.7%, Table I); the [later] DoubleHelix [[4]](#ref-4) reports 3.8% with its own babble mixing; the case rests on parameter savings, not accuracy. The new component is M06: keeping adapter sets per noise category or SNR range and choosing one per utterance with a noise classifier is ahead by design, since none of 173 earlier AVSR studies selects among noise-condition parameter sets (Appendix). The M03 claim of "the first approach to integrate adapters into a pre-trained ASR model" for visual input does not hold, given AVFormer [[5]](#ref-5) and Whisper-Flamingo [[6]](#ref-6); M03 is standard. The strongest confound is capacity: the selection systems store two or four times the trainable parameters of the single adapter set they beat (55M or 110M against 28M).

## Against the field, component by component

### M06 Processing: noise-scenario adapter sets chosen by a classifier

**Usual approach:** one parameter set for all noise; of 173 earlier AVSR studies, four use an estimated SNR only to weight the streams, and Dai et al. [[7]](#ref-7) switch on LoRA "for entirely missing video input" (Appendix). The paper stores two (SNR above or below 0 dB) or four (one per noise category) adapter-plus-fusion sets and a 10-layer ResNet on the noisy spectrum picks one (Sec. IV.C, p. 3).

**State of the art:** the best LRS3 value at babble 0 dB is 3.8% from DoubleHelix [[4]](#ref-4) (2026), 2.6 points below this paper<!--calc-->; the [concurrent] EVA [[8]](#ref-8) and MoHAVE [[9]](#ref-9) route per token inside one model instead.

The selector is accurate on the trained noise types, 98.1% for category and 94.7% for level (Sec. V.C, p. 4). For Whisper small the 16-cell mean WER falls from 7.2% to 6.5%, against 5.6% with full fine-tuning<!--calc-->, and at babble -10 dB from 52.0% to 44.6% (Table I, p. 4); at 0 dB and above the single set is as good or better (2.7% against 2.8% on average<!--calc-->; 6.1% against 6.4% at babble 0 dB). For Whisper base, selection raises Sidespeaker at 10 dB from 3.7% to 5.4%. Verdict: ahead by design (Appendix), but the noise-level systems stay behind full fine-tuning in every cell at 0 dB or below (Table I).

### M03 Training: LoRA on a frozen Whisper

**Usual approach:** of 12 earlier AVSR designs that reuse a model pretrained on audio alone, 7 train it further with the visual stream and 5 keep it frozen: AVFormer [[5]](#ref-5) and Whisper-Flamingo [[6]](#ref-6) with trained modules inside the recogniser, the authors' Adaptive AV [[3]](#ref-3) with a front-end fusion module; none uses low-rank adapters (Appendix). The paper adds rank-64 LoRA to the attention projections of the frozen Whisper behind that fusion module (Sec. IV.A, p. 2).

**State of the art:** DoubleHelix [[4]](#ref-4) (2026), frozen encoders with a LoRA-tuned language model, reaches 3.8% at babble 0 dB, against 6.1% for this paper's single LoRA set.

AVFormer, which the paper cites, describes "injecting visual embeddings into a frozen ASR model using lightweight trainable adaptors" (scene video, not lips). Adaptive AV already trained its 13M fusion module while "The ASR models remain frozen" [[3]](#ref-3), yet Table I has no fusion-only row, so what the 4.8M or 14.3M LoRA parameters add is unmeasured. Verdict: standard; frozen-recogniser adaptation is prior art and LoRA is not tested against other adapter types.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (LRS3, VoxCeleb2) | Voiced speech | – | standard |
| M02 Training-only supervision | Frozen-Whisper outputs on clean audio as targets | Transcript labels | – | standard |
| M03 Training and adaptation | Frozen Whisper with LoRA (rank 64) and fusion module, one set per noise scenario | Pretrained audio model trained further with video (7) | [[4]](#ref-4) 3.8% at babble 0 dB | standard |
| M04 Use-time action | Voiced speech, noisy audio with lip video | Voiced speech | – | standard |
| M05 Sensors | Microphone and lip-region video | Microphone and camera | – | standard |
| M06 Processing and decoding | Two or four noise-specific sets; a ResNet classifier picks one per utterance | One parameter set for all noise conditions (172) | [[4]](#ref-4) 3.8% at babble 0 dB | ahead |
| M07 Lexicon and LM | Whisper decoder; decoding settings not stated | Decoding settings stated | – | not reported |
| M08 Output | English text | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 test transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | WER, four noise types, -10 to 20 dB, one run per cell | Additive-noise test without run spread | – | standard |
| M13 Device and cost | Parameter counts only | Parameter count | – | standard |

## Where the claims outrun the evidence

**Capacity, not selection.** The noise-level systems store 36M or 55M trainable parameters and the noise-category systems 72M or 110M, against 18M or 28M for one set (Sec. IV.B, p. 3). A single set of equal size is the missing control for the "significant improvements" of Sec. V.C (p. 3).

**Table I labels.** For Whisper base the row labelled HighNoise gives 48.7% at babble -10 dB and LowNoise 78.4%; for Whisper small LowNoise gives 44.6% and HighNoise 75.1% (Table I, p. 4). The text says HighNoise wins at high noise for both sizes, so the small labels appear swapped.

**Threshold.** The sets split at 0 dB (Sec. IV.A, p. 2) but the selector switches at 5 dB (Sec. V.C, p. 4), unexplained.

**Like-for-like.** The 88.5% saving is stated against AV-HuBERT Large, whose rows use other noise files, as the authors note ("our splits are not identical", Sec. V.A, p. 3); against the retrained AV Fusion the small selection system is worse in 10 of 16 cells<!--calc-->.

**Untested advantages.** Expandability to new noise (Sec. V.C, p. 4) is argued, not shown: the classifier sees only the four training categories (Sec. III.C, p. 2).

## What the field needs next

- M06: selection against one adapter set of equal stored size, and soft mixing against hard selection, on the same noise protocol.
- M06: noise types and real recordings outside the training categories.
- M03: frozen fusion module alone, with LoRA and with bottleneck adapters, at equal data.

## Questions for the authors

- Are the LowNoise and HighNoise labels of the two Whisper-small rows in Table I swapped?
- Why does the selector switch at 5 dB when the sets are trained on either side of 0 dB?
- What do the frozen fusion module without LoRA, and AdaLoRA (Sec. IV.A), reach under this protocol?
- Which decoding settings (beam width, text normalisation) produce Table I?

## Appendix: literature search

**M03 avsr pretrained audio recognizer extension.** Inclusion rule: AVSR studies of one filtered population (349 unique studies naming audio-visual speech recognition in title or record text, 1,526 unique studies slot-filled for M03; the target and 33 surveys, corpora, datasets, benchmarks or perception studies excluded, leaving 315; dated against 2025-02: prior 173, [concurrent] 30, [later] 56, no resolvable month 55), labelled from every main-text passage that names a pretrained audio-only model (Whisper, wav2vec 2.0, HuBERT, BEST-RQ, OWSM, a pretrained or off-the-shelf ASR model). Keyword matches among prior studies: 35; 24 excluded (citations or related-work mentions, data transcription or filtering, audio-visual pretraining from scratch, late fusion of separate recognisers, or not a recogniser). Reuse designs: 11 in the population plus AVFormer [[5]](#ref-5) (cited by the target, outside the population) = 12; trained further with video 7; frozen 5 (inside the recogniser: AVFormer, Whisper-Flamingo [[6]](#ref-6); front-end module: Adaptive AV [[3]](#ref-3); no trained visual module: viseme lattice rescoring, prompting with object words); low-rank adapters 0. Other AVSR works the target cites: AV-HuBERT, RAVEn, Auto-AVSR and Ma et al. 2021 train on audio-visual data without an audio-only pretrained recogniser (excluded); May et al. 2023 fine-tunes an audio-only ASR model per its title and is not in the collection. Known-item recall 0.67 (AVFormer is outside the population). Read: [[5]](#ref-5), [[3]](#ref-3), [[6]](#ref-6) (prior); [[2]](#ref-2) (best earlier noisy value); [[4]](#ref-4) ([later], state of the art).

**M06 avsr noise condition specific parameter sets.** Inclusion rule: the same 315-study population (7,345 unique studies slot-filled for M06; 349 unique studies pattern match), labelled from every main-text passage on condition-specific parameter sets or condition estimation (noise-, SNR-, condition- or environment-specific models, adapters or experts; SNR estimation; noise classifiers; mixture of experts; adapters, LoRA, parameter-efficient modules). Prior keyword matches: 14; noise-condition sets chosen by a classifier 0; condition-specific set switched at test time 1 (Dai et al. [[7]](#ref-7), missing video); SNR estimate setting stream weights 4; excluded 9. Usual design: one parameter set, 172 of 173 prior. [Concurrent] designs with routed experts in one model: EVA [[8]](#ref-8), MoHAVE [[9]](#ref-9). Recall check outside the population (main text of 4,703 studies first public before 2024-08): 2 matches, a non-audible-murmur enhancement study with noise-dependent conversion models (conversion, not recognition) and an unrelated fMRI study. Known-item recall 1.0. Read: [[7]](#ref-7) (prior), [[8]](#ref-8), [[9]](#ref-9) ([concurrent]), [[4]](#ref-4) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models.bib](adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models.bib).

1. <a id="ref-1"></a>Simic, C., Riedhammer, K., Bocklet, T. “Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889566](https://doi.org/10.1109/ICASSP49660.2025.10889566). arXiv:[2502.01709](https://arxiv.org/abs/2502.01709). Target. First public as arXiv:2502.01709v1 (3 Feb 2025). [wiki: arxiv-2502.01709](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01709/article.md)
2. <a id="ref-2"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024. doi:[10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Prior; best earlier LRS3 value with MUSAN babble at 0 dB. [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
3. <a id="ref-3"></a>Simic, C., Bocklet, T. “Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 12787-12791. doi:[10.1109/ICASSP48485.2024.10448047](https://doi.org/10.1109/ICASSP48485.2024.10448047). arXiv:[2312.13873](https://arxiv.org/abs/2312.13873). Prior; same group. [wiki: arxiv-2312.13873](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.13873/article.md)
4. <a id="ref-4"></a>Cheng, Z., Tan, Z., Zhu, Z. “DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs.” *arXiv preprint*, 2026. arXiv:[2607.29112](https://arxiv.org/abs/2607.29112). Later. [later] [wiki: arxiv-2607.29112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112/article.md) [wiki: arxiv-2607-29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-29112-doublehelix/article.md) [wiki: arxiv-2607.29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112-doublehelix/article.md)
5. <a id="ref-5"></a>Seo, P. H., Nagrani, A., Schmid, C. “AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 22922-22931. doi:[10.1109/CVPR52729.2023.02195](https://doi.org/10.1109/CVPR52729.2023.02195). arXiv:[2303.16501](https://arxiv.org/abs/2303.16501). Prior. [wiki: cvf-seo23-avformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-seo23-avformer/article.md)
6. <a id="ref-6"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
7. <a id="ref-7"></a>Dai, Y., Chen, H., Du, J., Wang, R., Chen, S., Ma, J., et al. “A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024, 27445-27455. arXiv:[2403.04245](https://arxiv.org/abs/2403.04245). Prior. [wiki: arxiv-2403.04245](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.04245/article.md) [wiki: cvf-dai24-modalbias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalbias/article.md) [wiki: cvf-dai24-modalitybias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalitybias/article.md) [wiki: cvf24-dai_modality](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-dai_modality/article.md)
8. <a id="ref-8"></a>Wu, Y., Peng, Y., Lu, Y., Chang, X., Song, R., Watanabe, S. “Robust Audiovisual Speech Recognition Models with Mixture-of-Experts.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024, 43-48. doi:[10.1109/SLT61566.2024.10832196](https://doi.org/10.1109/SLT61566.2024.10832196). arXiv:[2409.12370](https://arxiv.org/abs/2409.12370). Concurrent. [concurrent] [wiki: arxiv-2409.12370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12370/article.md)
9. <a id="ref-9"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Concurrent. [concurrent] [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
