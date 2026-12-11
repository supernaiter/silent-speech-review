# Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition

Christopher Simic, Korbinian Riedhammer, Tobias Bocklet. Interspeech 2026. [doi:10.21437/Interspeech.2026-2081](https://doi.org/10.21437/Interspeech.2026-2081)

## Verdict

On noisy LRS3 this system [[1]](#ref-1) was below the best when it appeared: 7.1% WER at 0 dB babble, 3.4% with a side speaker and 2.8% with music or natural noise, against 4.1%, 2.3% and 2.6% for MoHAVE-Large [[2]](#ref-2) under the same four noise types, and the [concurrent] AVUR-LLM [[3]](#ref-3) now reaches 1.7% at 0 dB babble. Both changed components are standard: 7 of 235 earlier AVSR decoders already condition on an acoustic-condition estimate and 3 on a speaker embedding (Appendix), and each embedding buys 0.15 to 0.16 points of mean WER (Table 1)<!--calc-->. The headline 13.4% reduction against AV-HuBERT is mostly the baseline: unadapted, the system already reaches 4.42% against 4.92% (Tables 1 and 2), a 10.2% reduction<!--calc-->. By the authors' own analysis the "speaker adaptation" is noise conditioning carried by x-vectors (Sec. 5.3), and the noise embedding is trained and tested on the same four noise categories.

## Against the field, component by component

### M06 Processing: a learned noise-scenario embedding gating audio-visual fusion

**Usual approach:** 228 of 235 earlier AVSR decoders feed the recogniser no estimate of the acoustic condition (Appendix). Of the 7 that do, 5 feed an estimated SNR into fusion, as Yu et al. do with frame-wise DeepXi estimates [[4]](#ref-4); the authors' earlier system selects noise-specific adapter sets with a classifier [[5]](#ref-5); Miao and Metze use visual scene features [[6]](#ref-6). Audio-only noise embeddings date from 2016 [[7]](#ref-7). Here the hidden state of a model trained to predict SNR and noise category gates the concatenated audio-visual features channel by channel (Sec. 4.1).

**State of the art:** the [concurrent] AVUR-LLM [[3]](#ref-3) (2026) reaches 1.7% at 0 dB MUSAN babble on LRS3 433 h with an LLM decoder; the best prior with per-type results on these four noise types is MoHAVE-Large [[2]](#ref-2) (2025): 4.1% babble, 2.3% speech, 2.6% music and natural at 0 dB. This paper trails it by 3.0 points on babble and 0.2 on music and natural<!--calc-->.

The gain is small and uneven: 11.44% to 10.86% at -5 dB, none on clean audio, a slight loss at 10 dB (Table 1; Sec. 5.1). No run feeds the gate the scalar SNR estimate of the earlier designs or the oracle condition (Sec. 5.1), so the learned embedding is not shown to beat the signal Yu et al. used. Router-gated fusion [[8]](#ref-8), a prior not cited, already reweights audio and visual features by a learned per-token corruption score. Verdict: standard.

### M03 Training and adaptation: x-vectors as a decoder prefix

**Usual approach:** 232 of 235 earlier AVSR decoders use no speaker embedding; 3 feed one: Chao et al. [[9]](#ref-9), Miao and Metze with i-vectors [[6]](#ref-6), and Li et al. with x-vector and ECAPA-TDNN features [[10]](#ref-10), cited by the paper (Appendix). Here a projected x-vector prefixes the Whisper encoder output (Sec. 4.1).

**State of the art:** the best noisy LRS3 systems, MoHAVE [[2]](#ref-2) (2025) and the [concurrent] AVUR-LLM [[3]](#ref-3) (2026), use no speaker embedding; none of the 3 earlier speaker-conditioned AVSR decoders reports this noise protocol (Appendix).

The prefix lowers mean WER from 4.42% to 4.27%, gaining at -5 dB and not on clean audio (1.57% vs 1.56%, Table 1), where only speaker information could help. The authors show that x-vectors predict the noise scenario with 90% accuracy (94% for the noise model, 64% for ECAPA) and that adding them to the noise-gated model moves no cell by more than 0.03 points (Sec. 5.3). Verdict: standard; the effect is noise conditioning by another route.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (LRS3, VoxCeleb2) | Voiced speech | – | standard |
| M02 Training-only supervision | Self-supervised pre-training, then transcripts | Transcript supervision | – | standard |
| M03 Training and adaptation | X-vector prefixed to the Whisper encoder output | No speaker embedding fed to the recogniser (232) | – | standard |
| M04 Use-time action | Voiced speech; noise added to the audio only | Voiced speech | – | standard |
| M05 Sensors | Microphone and lip-region video | Camera plus microphone | – | standard |
| M06 Processing and decoding | Noise-predictor embedding gates the concatenated audio-visual features | No estimate of the acoustic condition fed to the recogniser (228) | [[3]](#ref-3) 1.7% WER, 0 dB MUSAN babble, LRS3 433 h (2026); best prior [[2]](#ref-2) 4.1% | standard |
| M07 Lexicon and LM | Whisper decoder; decoding settings not stated | Decoding settings stated | – | not reported |
| M08 Output | English text | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | LRS3 test transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | LRS3 test, five noise sources, -5 to 10 dB; runs per model not stated | Additive-noise test without run spread | – | standard |
| M13 Device and cost | 87M parameters; test time per batch; code promised | Parameter count | – | standard |

## Where the claims outrun the evidence

- **Source of the headline gain.** The 13.4% against AV-HuBERT (Abstract) is credited to adaptation, but the unadapted baseline already scores 4.42% against 4.92% (Tables 1 and 2). The authors themselves attribute the 16.5% over AV-Fusion to ground-truth labels (Sec. 5.4); the baseline alone gives 4.42% against 5.29%.
- **Speaker adaptation.** Title and abstract present speaker adaptation; Sec. 5.3 concludes that the two embeddings "contain redundant information". No experiment isolates speaker identity.
- **Seen noise only.** The noise model predicts exactly the four test categories (Sec. 4.1); test noise is held-out files of the same corpora (Sec. 2.2).
- **Significance.** The t-tests (Sec. 5.1) do not say what the samples are, and runs per model are not stated.
- **Unshown results.** ECAPA models are said to be 0.8% worse (Sec. 5.2) but appear in no table; Whisper Flamingo is not stated as run on the same test data (Sec. 5.4).

## What the field needs next

- M06: feed the gate a scalar estimated SNR, the oracle condition and a random embedding, and test on noise types absent from the embedding model's training (Sec. 4.1).
- M03: speaker embeddings from clean enrolment speech or from video, to separate identity from the noise the x-vector carries.
- M12: per-type results at -10 dB and repeated training runs on the MoHAVE noise protocol [[2]](#ref-2), so the 0.16-point gains can be set against run spread<!--calc-->.

## Questions for the authors

- How many training runs stand behind each Table 1 row, and over what samples is the t-test computed?
- Was Whisper Flamingo small run on the same test mixtures?
- What do ECAPA-based models score per noise level?

## Appendix: literature search

- Dating and population: target first public 2026-09 (Interspeech 2026 proceedings); prior before 2026-03, [concurrent] 2026-03 to 2027-03. One population: AVSR decoders whose record names audio-visual speech recognition, merged by title and version, target excluded, plus the recogniser the target cites in related work [[10]](#ref-10): 270 unique studies (235 prior, 32 [concurrent], 3 date unresolved). Counts: 7,345 unique studies slot-filled for M06; 349 unique studies with an AVSR keyword match.
- M06, avsr-acoustic-condition-conditioning. Inclusion rule: does the recogniser receive at use time an estimate of the acoustic condition (noise type or level, SNR, environment) that conditions fusion or selects parameters; SNR assumed known or fixed per condition, noise labels predicted only as an output, reliability scores that do not estimate noise type or level, related-work mentions and reference entries excluded. Every keyword match (noise, environment or SNR embedding, estimation, classification, prediction) labelled at its passage. Usual design: no acoustic-condition estimate, 228 of 235 prior (keyword matches, all labelled). Estimated SNR or noise estimate feeding fusion 5 [[4]](#ref-4); noise classifier selecting a parameter set 1 [[5]](#ref-5); visual scene features 1 [[6]](#ref-6); learned noise embedding into fusion 0; [concurrent] 0 of 32. Recall check: 30 main-text matches outside the population, 2 AVSR decoders among them, neither with the design. Known-item recall 1.0 (2 of 2 seeds in the collection). Read in full: [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8), [[2]](#ref-2) (Table 5) (prior); [[3]](#ref-3) ([concurrent], state of the art, Table 2).
- M03, avsr-speaker-embedding-conditioning. Inclusion rule: is the recogniser conditioned at use time on a speaker embedding computed from the signal (i-vector, x-vector, ECAPA, learned identity vector); transform or speaker-dependent-parameter adaptation labelled separately; diarization or verification embeddings, related-work mentions and reference entries excluded. Usual design: no speaker embedding, 232 of 235 prior (keyword matches, all labelled). Speaker embedding conditioning 3 [[9]](#ref-9), [[6]](#ref-6), [[10]](#ref-10); adaptation without embedding 9; [concurrent] 1 of 32, a visual-only recogniser. Known-item recall 1.0. Read in full: [[9]](#ref-9), [[6]](#ref-6), [[10]](#ref-10) (prior).

## References

Numbered by first citation. BibTeX in the same order and keys: [adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn.bib](adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn.bib).

1. <a id="ref-1"></a>Simic, C., Riedhammer, K., Bocklet, T. “Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition.” *Interspeech 2026*, 2026, 7496-7500. doi:[10.21437/Interspeech.2026-2081](https://doi.org/10.21437/Interspeech.2026-2081). Target; Interspeech 2026, Sydney, 27 September to 1 October 2026. [wiki: doi-10.21437-interspeech.2026-2081](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2026-2081/article.md) [wiki: isca-simic26-adaptive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-simic26-adaptive/article.md) [wiki: isca-simic26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-simic26_interspeech/article.md)
2. <a id="ref-2"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Prior; best prior per noise type on LRS3 with MUSAN babble, music, natural and LRS3 speech noise (Table 5). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mohave-mixture-of-hierarchical-audio-visual-experts-for-robust-speech-recognition) [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
3. <a id="ref-3"></a>Su, F., Li, C., Liu, J., Ju, W., Suo, H., Li, M. “Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement.” *Interspeech 2026*, 2026, 7506-7510. doi:[10.21437/Interspeech.2026-1277](https://doi.org/10.21437/Interspeech.2026-1277). arXiv:[2603.03811](https://arxiv.org/abs/2603.03811). LRS3 433 h with MUSAN babble (Table 2), LLM decoder. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-llm-based-audio-visual-speech-recognition-with-sparse-modality-alignment-and-visual-unit-guid) [wiki: arxiv-2603.03811](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03811/article.md) [wiki: arxiv-2603-03811-sparseavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-03811-sparseavsr/article.md) [wiki: isca-su26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-su26_interspeech/article.md)
4. <a id="ref-4"></a>Yu, W., Zeiler, S., Kolossa, D. “Large-vocabulary Audio-visual Speech Recognition in Noisy Environments.” *2021 IEEE 23rd International Workshop on Multimedia Signal Processing (MMSP)*, 2021. doi:[10.1109/MMSP53017.2021.9733452](https://doi.org/10.1109/MMSP53017.2021.9733452). arXiv:[2109.04894](https://arxiv.org/abs/2109.04894). Prior; frame-wise SNR estimated by DeepXi as a reliability input to fusion. [wiki: arxiv-2109.04894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.04894/article.md)
5. <a id="ref-5"></a>Simic, C., Riedhammer, K., Bocklet, T. “Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models.” *2025 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889566](https://doi.org/10.1109/ICASSP49660.2025.10889566). arXiv:[2502.01709](https://arxiv.org/abs/2502.01709). Prior by the same group; noise classifier selects adapter sets; cited by the target as [7]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models) [wiki: arxiv-2502.01709](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01709/article.md)
6. <a id="ref-6"></a>Miao, Y., Metze, F. “Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach.” *Interspeech 2016*, 2016. doi:[10.21437/Interspeech.2016-412](https://doi.org/10.21437/Interspeech.2016-412). Prior; i-vectors and visual scene features in adaptive training. [wiki: isca-miao16-opendomain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miao16-opendomain/article.md)
7. <a id="ref-7"></a>Kim, S., Raj, B., Lane, I. “Environmental Noise Embeddings for Robust Speech Recognition.” *arXiv preprint*, 2016. arXiv:[1601.02553](https://arxiv.org/abs/1601.02553). Prior, audio-only; cited by the target as [26].
8. <a id="ref-8"></a>Lim, D., Kim, Y., Kim, D., Yang, D., Chang, J. “Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion.” *2025 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/ASRU65441.2025.11434748](https://doi.org/10.1109/ASRU65441.2025.11434748). arXiv:[2508.18734](https://arxiv.org/abs/2508.18734). Prior; token-level corruption scores reweight audio and visual features; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-noise-robust-audio-visual-speech-recognition-via-router-gated-cross-modal-feature-fusion) [wiki: arxiv-2508.18734](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.18734/article.md)
9. <a id="ref-9"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Interspeech 2016*, 2016. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). Prior; speaker identity embedding with audio and video in a DNN acoustic model. [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md)
10. <a id="ref-10"></a>Li, G., Deng, J., Chen, Y., Geng, M., Hu, S., Li, Z., et al. “Joint Speaker Features Learning for Audio-visual Multichannel Speech Separation and Recognition.” *Interspeech 2024*, 2024, 1925-1929. doi:[10.21437/Interspeech.2024-1063](https://doi.org/10.21437/Interspeech.2024-1063). Prior; cited by the target as [25]. [wiki: isca-li24v-multichannelav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24v-multichannelav/article.md)
