# Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition

Christopher Simic, Korbinian Riedhammer, Tobias Bocklet. Interspeech 2026. [doi:10.21437/Interspeech.2026-2081](https://doi.org/10.21437/Interspeech.2026-2081)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech (LRS3, VoxCeleb2) | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Self-supervised pre-training, then transcripts | Transcript supervision |  | ● Standard (Ground-truth labels, unlike the pseudo-labels of the authors' AV-Fusion.) |
| M03 Train / calibrate | X-vector prefixed to the Whisper encoder output | No speaker embedding fed to the recogniser | 232 of 232 | ● Standard (3 of 235 earlier AVSR decoders feed a speaker embedding [@chao2016speaker] [@miao2016opendomain] [@li2024jointspeaker]; the authors find x-vectors carry noise information (Sec. 5.3).) |
| M04 Use-time act | Voiced speech; noise added to the audio only | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Microphone and lip-region video | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Noise-predictor embedding gates the concatenated audio-visual features | No estimate of the acoustic condition fed to the recogniser | 228 of 228 | ● Standard (7 of 235 earlier AVSR decoders condition on an estimate of the recording condition (6 acoustic, 1 visual scene), 5 on estimated SNR [@yu2021largevocab], 1 by classifier-selected adapters [@simic2025adapter].) |
| M07 Runtime aids | Whisper decoder; decoding settings not stated | Decoding settings stated |  | ✕ Not reported (Sec. 4.2 gives no decoding settings.) |
| M08 Output | English text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 test transcripts | Corpus transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | LRS3 test, five noise sources, -5 to 10 dB; runs per model not stated | Additive-noise test without run spread |  | ● Standard (Noise categories at test equal those of the noise-embedding training.) |
| M13 Hardware & limits | 87M parameters; test time per batch; code promised | Parameter count |  | ● Standard (Speaker adaptation raises test time per batch from 0.58 s to 0.72 s.) |

</details>

## Verdict

On noisy LRS3 this system [[1]](#ref-1) was below the best when it appeared: 7.1% WER at 0 dB babble against 1.9% for MMS-LLaMA [[2]](#ref-2) (NOISEX babble; 2.7% under MUSAN babble as tabulated in [[3]](#ref-3)), and 3.4% with a side speaker and 2.8% with music or natural noise against 2.3% and 2.6% for MoHAVE-Large [[4]](#ref-4); the [concurrent] AVUR-LLM [[3]](#ref-3) now reaches 1.7% at 0 dB MUSAN babble. Its mixtures are harder (AV-HuBERT Base: 7.2% on its babble, 6.1% on MoHAVE's), but against that shared row it barely moves babble while MoHAVE-Large cuts it by a third<!--calc-->. Both changed components are standard: 7 of 235 earlier AVSR decoders already condition on an estimate of the recording condition (6 acoustic, 1 from the visual scene) and 3 on a speaker embedding (Appendix), and each embedding buys 0.15 to 0.16 points of mean WER (Table 1)<!--calc-->. The headline 13.4% reduction against AV-HuBERT is mostly the baseline: unadapted, the system already reaches 4.42% against 4.92% (Tables 1 and 2), a 10.2% reduction<!--calc-->. The speaker gain is best read as noise conditioning carried by x-vectors, which the authors find redundant with the noise embedding (Sec. 5.3); the noise embedding is trained and tested on the same four noise categories.

## Against the field, component by component

### M06 Processing: a learned noise-scenario embedding gating audio-visual fusion

**Usual approach:** 228 of 235 earlier AVSR decoders feed the recogniser no estimate of the acoustic condition (Appendix). Of the 7 that condition on the recording condition, 5 feed an estimated SNR into fusion, as Yu et al. do with frame-wise DeepXi estimates [[5]](#ref-5); the authors' earlier system selects noise-specific adapter sets with a classifier [[6]](#ref-6); Miao and Metze use visual scene features [[7]](#ref-7). Audio-only noise embeddings date from 2016 [[8]](#ref-8). Here the hidden state of an SNR and noise-category predictor gates the audio-visual features per channel (Sec. 4.1).

**State of the art:** the [concurrent] AVUR-LLM [[3]](#ref-3) (2026) reaches 1.7% at 0 dB MUSAN babble on LRS3 433 h with an LLM decoder. The best prior at 0 dB babble is MMS-LLaMA [[2]](#ref-2) (2025), 1.9% with NOISEX babble at 1,759 h; the best prior with per-type results on these four noise types is MoHAVE-Large [[4]](#ref-4) (2025): 2.3% speech, 2.6% music and natural at 0 dB, 0.2 points below this paper on music and natural<!--calc-->.

The gain is small and uneven: 11.44% to 10.86% at -5 dB, none on clean audio, a slight loss at 10 dB (Table 1; Sec. 5.1). No run feeds the gate a scalar SNR estimate or the oracle condition (Sec. 5.1), so the embedding is not shown to beat the signal Yu et al. used. Router-gated fusion [[9]](#ref-9), a prior not cited, already reweights audio and visual features by a learned per-token corruption score. Verdict: standard.

### M03 Training and adaptation: x-vectors as a decoder prefix

**Usual approach:** 232 of 235 earlier AVSR decoders use no speaker embedding; 3 feed one: Chao et al. [[10]](#ref-10), Miao and Metze with i-vectors [[7]](#ref-7), and Li et al. with x-vector and ECAPA-TDNN features [[11]](#ref-11), cited by the paper (Appendix). Here a projected x-vector prefixes the Whisper encoder output (Sec. 4.1).

**State of the art:** the best noisy LRS3 systems, MMS-LLaMA [[2]](#ref-2) (2025) and the [concurrent] AVUR-LLM [[3]](#ref-3) (2026), use no speaker embedding.

The group's own audio-only study of speaker adaptation in noise [[12]](#ref-12) precedes this one. The prefix lowers mean WER from 4.42% to 4.27%, gaining at -5 dB, not on clean audio (1.57% vs 1.56%) and losing at 5 and 10 dB (Table 1). The authors show that x-vectors predict the noise scenario with 90% accuracy (94% for the noise model, 64% for ECAPA) and that adding them to the noise-gated model moves no All Mix cell by more than 0.03 points (Sec. 5.3). Verdict: standard; the effect is best read as noise conditioning by another route, since no run isolates identity.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (LRS3, VoxCeleb2) | Voiced speech | – | standard |
| M02 Training-only supervision | Self-supervised pre-training, then transcripts | Transcript supervision | – | standard |
| M03 Training and adaptation | X-vector prefixed to the Whisper encoder output | No speaker embedding fed to the recogniser (232) | – | standard |
| M04 Use-time action | Voiced speech; noise added to the audio only | Voiced speech | – | standard |
| M05 Sensors | Microphone and lip-region video | Camera plus microphone | – | standard |
| M06 Processing and decoding | Noise-predictor embedding gates the concatenated audio-visual features | No estimate of the acoustic condition fed to the recogniser (228) | [[3]](#ref-3) 1.7% WER, 0 dB MUSAN babble, LRS3 433 h (2026); best prior [[2]](#ref-2) 1.9%, 0 dB NOISEX babble (2025) | standard |
| M07 Lexicon and LM | Whisper decoder; decoding settings not stated | Decoding settings stated | – | not reported |
| M08 Output | English text | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | LRS3 test transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | LRS3 test, five noise sources, -5 to 10 dB; runs per model not stated | Additive-noise test without run spread | – | standard |
| M13 Device and cost | 87M parameters; test time per batch; code promised | Parameter count | – | standard |

## Where the claims outrun the evidence

- **Source of the headline gain.** The 13.4% against AV-HuBERT (Abstract) is credited to adaptation, but the unadapted baseline already scores 4.42% against 4.92% (Tables 1 and 2). The authors attribute the 16.5% over AV-Fusion to ground-truth labels (Sec. 5.4).
- **Speaker adaptation.** Title and abstract present speaker adaptation; Sec. 5.3 concludes that the two embeddings "contain redundant information".
- **Seen noise only.** The authors built a second noise set from other corpora for stricter separation and report no significant difference, without numbers (Sec. 2.2; Sec. 5.1); the categories stay the four the noise model predicts (Sec. 4.1).
- **Unshown results.** ECAPA models (Sec. 5.2) appear in no table; Whisper Flamingo is not stated as run on the same test data (Sec. 5.4).

## What the field needs next

- M06: feed the gate a scalar estimated SNR, the oracle condition and a random embedding, and test on noise types absent from the embedding model's training (Sec. 4.1).
- M03: speaker embeddings from clean enrolment speech or video, to separate identity from noise.
- M12: repeated runs on the MoHAVE noise protocol [[4]](#ref-4), to set the 0.16-point gains against run spread<!--calc-->.

## Questions for the authors

- How many runs stand behind each Table 1 row, and over what samples is the t-test (Sec. 5.1) computed?
- Was Whisper Flamingo small run on the same test mixtures?

## Appendix: literature search

- Dating and population: target first public 2026-09 (Interspeech 2026 proceedings, 27 September 2026); window counted in calendar months: prior before 2026-03, [concurrent] 2026-03 to 2027-03. One population: AVSR decoders whose record names audio-visual speech recognition, merged by title and version, target excluded, plus the recogniser the target cites in related work [[11]](#ref-11): 270 unique studies (235 prior, 32 [concurrent], 3 date unresolved). Counts: 7,345 unique studies slot-filled for M06; 349 unique studies with an AVSR keyword match.
- M06, avsr-acoustic-condition-conditioning. Inclusion rule: does the recogniser receive at use time an estimate of the acoustic condition (noise type or level, SNR, environment) that conditions fusion or selects parameters; SNR assumed known or fixed per condition, noise labels predicted only as an output, reliability scores that do not estimate noise type or level, related-work mentions and reference entries excluded. Every keyword match (noise, environment or SNR embedding, estimation, classification, prediction) labelled at its passage. Usual design: no acoustic-condition estimate, 228 of 235 prior (keyword matches, all labelled). Estimated SNR or noise estimate feeding fusion 5 [[5]](#ref-5); noise classifier selecting a parameter set 1 [[6]](#ref-6); visual scene features 1 [[7]](#ref-7); learned noise embedding into fusion 0; [concurrent] 0 of 32. Recall check: 30 main-text matches outside the population, 2 AVSR decoders among them, neither with the design. Known-item recall 1.0 (2 of 2 seeds in the collection). Read in full: [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9), [[4]](#ref-4) (Table 5), [[2]](#ref-2) (Table 1, best prior at 0 dB babble) (prior); [[3]](#ref-3) ([concurrent], state of the art, Table 2).
- M03, avsr-speaker-embedding-conditioning. Inclusion rule: is the recogniser conditioned at use time on a speaker embedding computed from the signal (i-vector, x-vector, ECAPA, learned identity vector); transform or speaker-dependent-parameter adaptation labelled separately; diarization or verification embeddings, related-work mentions and reference entries excluded. Usual design: no speaker embedding, 232 of 235 prior (keyword matches, all labelled). Speaker embedding conditioning 3 [[10]](#ref-10), [[7]](#ref-7), [[11]](#ref-11); adaptation without embedding 9; [concurrent] 1 of 32, a visual-only recogniser. Known-item recall 1.0. Read in full: [[10]](#ref-10), [[7]](#ref-7), [[11]](#ref-11) (prior). Audio-only same-group prior cited by the target: [[12]](#ref-12).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Simic, C., Riedhammer, K., Bocklet, T. “Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition.” *Interspeech 2026*, 2026, 7496-7500. doi:[10.21437/Interspeech.2026-2081](https://doi.org/10.21437/Interspeech.2026-2081). Target; Interspeech 2026, Sydney, 27 September to 1 October 2026. [wiki: doi-10.21437-interspeech.2026-2081](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2026-2081/article.md) [wiki: isca-simic26-adaptive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-simic26-adaptive/article.md) [wiki: isca-simic26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-simic26_interspeech/article.md)
2. <a id="ref-2"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). Prior; 1.9% WER at 0 dB NOISEX babble, LRS3 + VoxCeleb2 1,759 h (Table 1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
3. <a id="ref-3"></a>Su, F., Li, C., Liu, J., Ju, W., Suo, H., Li, M. “Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement.” *Interspeech 2026*, 2026, 7506-7510. doi:[10.21437/Interspeech.2026-1277](https://doi.org/10.21437/Interspeech.2026-1277). arXiv:[2603.03811](https://arxiv.org/abs/2603.03811). LRS3 433 h with MUSAN babble (Table 2), LLM decoder. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-llm-based-audio-visual-speech-recognition-with-sparse-modality-alignment-and-visual-unit-guid) [wiki: arxiv-2603.03811](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03811/article.md) [wiki: arxiv-2603-03811-sparseavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-03811-sparseavsr/article.md) [wiki: isca-su26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-su26_interspeech/article.md)
4. <a id="ref-4"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Prior; best prior per noise type on LRS3 with MUSAN babble, music, natural and LRS3 speech noise (Table 5). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mohave-mixture-of-hierarchical-audio-visual-experts-for-robust-speech-recognition) [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
5. <a id="ref-5"></a>Yu, W., Zeiler, S., Kolossa, D. “Large-vocabulary Audio-visual Speech Recognition in Noisy Environments.” *2021 IEEE 23rd International Workshop on Multimedia Signal Processing (MMSP)*, 2021. doi:[10.1109/MMSP53017.2021.9733452](https://doi.org/10.1109/MMSP53017.2021.9733452). arXiv:[2109.04894](https://arxiv.org/abs/2109.04894). Prior; frame-wise SNR estimated by DeepXi as a reliability input to fusion. [wiki: arxiv-2109.04894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.04894/article.md)
6. <a id="ref-6"></a>Simic, C., Riedhammer, K., Bocklet, T. “Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models.” *2025 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889566](https://doi.org/10.1109/ICASSP49660.2025.10889566). arXiv:[2502.01709](https://arxiv.org/abs/2502.01709). Prior by the same group; noise classifier selects adapter sets; cited by the target as [7]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models) [wiki: arxiv-2502.01709](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01709/article.md)
7. <a id="ref-7"></a>Miao, Y., Metze, F. “Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach.” *Interspeech 2016*, 2016. doi:[10.21437/Interspeech.2016-412](https://doi.org/10.21437/Interspeech.2016-412). Prior; i-vectors and visual scene features in adaptive training. [wiki: isca-miao16-opendomain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miao16-opendomain/article.md)
8. <a id="ref-8"></a>Kim, S., Raj, B., Lane, I. “Environmental Noise Embeddings for Robust Speech Recognition.” *arXiv preprint*, 2016. arXiv:[1601.02553](https://arxiv.org/abs/1601.02553). Prior, audio-only; cited by the target as [26].
9. <a id="ref-9"></a>Lim, D., Kim, Y., Kim, D., Yang, D., Chang, J. “Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion.” *2025 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/ASRU65441.2025.11434748](https://doi.org/10.1109/ASRU65441.2025.11434748). arXiv:[2508.18734](https://arxiv.org/abs/2508.18734). Prior; token-level corruption scores reweight audio and visual features; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-noise-robust-audio-visual-speech-recognition-via-router-gated-cross-modal-feature-fusion) [wiki: arxiv-2508.18734](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.18734/article.md)
10. <a id="ref-10"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Interspeech 2016*, 2016. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). Prior; speaker identity embedding with audio and video in a DNN acoustic model. [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md)
11. <a id="ref-11"></a>Li, G., Deng, J., Chen, Y., Geng, M., Hu, S., Li, Z., et al. “Joint Speaker Features Learning for Audio-visual Multichannel Speech Separation and Recognition.” *Interspeech 2024*, 2024, 1925-1929. doi:[10.21437/Interspeech.2024-1063](https://doi.org/10.21437/Interspeech.2024-1063). Prior; cited by the target as [25]. [wiki: isca-li24v-multichannelav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24v-multichannelav/article.md)
12. <a id="ref-12"></a>Wagner, D., Baumann, I., Bayerl, S. P., Riedhammer, K., Bocklet, T. “Speaker Adaptation for End-to-End Speech Recognition Systems in Noisy Environments.” *2023 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2023, 1-6. doi:[10.1109/ASRU57964.2023.10389710](https://doi.org/10.1109/ASRU57964.2023.10389710). Prior, audio-only, same group; cited by the target as [22].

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/avsr-speaker-embedding-conditioning.csv`](../../components/M03/avsr-speaker-embedding-conditioning.csv): M03 topic "avsr-speaker-embedding-conditioning", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/avsr-acoustic-condition-conditioning.csv`](../../components/M06/avsr-acoustic-condition-conditioning.csv): M06 topic "avsr-acoustic-condition-conditioning", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition](../attention-guided-audio-visual-fusion-model-for-noise-robust-speech-recognition/) (2026). Cannot be placed on any benchmark: the test corpus is unnamed. Read as LRS2, its 6.2% clean WER trails 4.2% (2021) and 1.4% (2024). Its two-way cross-attention fusion has earlier uses.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
