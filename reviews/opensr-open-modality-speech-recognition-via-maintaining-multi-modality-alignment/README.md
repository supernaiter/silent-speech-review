# OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment

Xize Cheng, Tao Jin, Linjun Li, Wang Lin, Xinyu Duan, Zhou Zhao. ACL 2023 (Volume 1: Long Papers), pp. 6592-6607, 2023. [doi:10.18653/v1/2023.acl-long.363](https://doi.org/10.18653/v1/2023.acl-long.363) · [arXiv:2306.06410](https://arxiv.org/abs/2306.06410)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS2 broadcast sentences, 224 h; common-word subsets | Recorded or broadcast corpus |  | ● Standard (Benchmark corpus; LRS3 left out because its video was in pre-training.) |
| M02 Teacher signal | Audio as pre-training target (AV-HuBERT checkpoint) | Audio-visual self-supervised pre-training |  | ● Standard (Pre-trained AV-HuBERT checkpoint taken over unchanged [@shi2022learning].) |
| M03 Train / calibrate | Decoder trained on labelled audio over a frozen encoder; zero-shot, prompt-tuned or fine-tuned on video | Recognizer trained or fine-tuned on labelled video | 212 of 213 | ● Standard (Zero-shot transfer from audio-only fine-tuning with frozen encoder layers already in u-HuBERT [@hsu2022uhubert]; prompts in a frozen lip reader follow user-dependent padding [@kim2022speaker]; no later zero-shot LRS2 result without labelled video.) |
| M04 Use-time act | Voiced speech, offline | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Mouth crop video plus microphone audio | Mouth-region video |  | ● Standard (AV-HuBERT preprocessing.) |
| M06 Decoding | AV-HuBERT encoder with Transformer decoder | Pre-trained Transformer encoder-decoder |  | ● Standard (Same decoder configuration as AV-HuBERT.) |
| M07 Runtime aids | Not stated | External language model or none |  | ✕ Not reported (No language model, beam or lexicon setting given.) |
| M08 Output | Text transcript | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRS2 transcripts | Corpus transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | LRS2 test WER, one run per system | One WER per system on the benchmark test set |  | ● Standard (The lip-reading lead over Ma et al. [@ma2022visual] is barely beyond their run spread, and the [concurrent] RAVEn is better at the same label budget [@haliassos2023jointly]; audio-visual trails Pan et al. [@pan2022leveraging].) |
| M13 Hardware & limits | Tunable parameters reported; one GPU for decoder training | Parameter count |  | ● Standard (Parameter saving is the supported benefit of Cluster Prompt.) |

</details>

## Verdict

On LRS2 lip reading, OpenSR's 25.0% word error rate (WER) with 224 labelled hours of video and of audio (Table 2) [[1]](#ref-1) was level with the best earlier public-data result, 25.5% from Ma et al. (best of ten runs, mean 25.8 ± 0.4) [[2]](#ref-2), and its 2.7% audio-visual WER trailed the 2.6% that Pan et al. reported in 2022 [[3]](#ref-3); the [concurrent] RAVEn already reached 23.2% with the same 223 labelled and 1,759 unlabelled hours and no language model [[4]](#ref-4), and the best today are the [later] 12.6% and 1.3% of USR 2.0 [[5]](#ref-5). It changes one component, training, and both parts are standard. Zero-shot lip reading from an audio-trained decoder over a frozen encoder was shown eleven months earlier by u-HuBERT, at 30.60% visual WER on LRS3 with every encoder layer frozen, and 39.4% with LibriSpeech labels under its default schedule [[6]](#ref-6), so the claim of the first zero-shot lip reader in Section 1 does not hold. OpenSR adds an unseen domain: 36.0% zero-shot on LRS2 beats 433 hours of labelled LRS3 video (38.8%, Table 3). Cluster Prompt follows user-dependent padding [[7]](#ref-7) and saves parameters rather than errors. The largest overreach is the 19.1 to 36.1 point gain credited to common-word tuning, which compares rows with and without a decoder trained on labelled LRS2 audio (Table 4).

## Against the field, component by component

### M03 Training: audio-only decoder training and cluster prompts

**Usual approach:** lip readers are trained on labelled or ASR-labelled video, AV-HuBERT fine-tuning included [[8]](#ref-8); of 213 earlier decoders whose methods were checked (336 in the population), only u-HuBERT trains the decoder on audio alone (Appendix), as OpenSR does over the frozen AV-HuBERT encoder.

**State of the art:** no later study reports zero-shot LRS2 lip reading without labelled video (Appendix); the [later] same-group AudioVSR reaches 37.6% (2024) only with 433 hours of labelled LRS3 video plus video synthesised from LRS2 audio [[9]](#ref-9), and u-HuBERT gives 30.60% zero-shot on LRS3 [[6]](#ref-6).

The zero-shot design is the u-HuBERT recipe moved off the pre-training domain: u-HuBERT decoded LRS3 video after LRS3 or LibriSpeech audio [[6]](#ref-6), OpenSR decodes LRS2 video, absent from pre-training (Appendix A, Sec. 4.1). That shift is the contribution: in-domain labelled audio beats out-of-domain labelled video by 2.8 to 8.9 points (Sec. 4.4). u-HuBERT is not cited (Sec. 2.2). Afouras et al. trained an LRS2 lip reader on ASR-labelled video, without ground-truth transcriptions (58.2%) [[10]](#ref-10). Verdict: standard.

The claim that freezing is what makes transfer possible (Sec. 4.5) rests on unfrozen controls at 97.4 to 98.5% WER (Table 3). u-HuBERT, pre-trained on the same LRS3 and VoxCeleb2 video, reaches 35.68% with no layer frozen throughout and 39.90% with no initial freeze, and collapses (96.8%) only without modality dropout in pre-training [[6]](#ref-6); freezing is worth 5 to 9 points there, not sixty<!--calc-->.

Cluster Prompt adds cluster-weighted embeddings to every layer of a frozen model. None of the same 213 decoders names adapters or prompt tuning, and 6 freeze a pre-trained front end or encoder layers (Appendix); the closest earlier design, user-dependent padding, learns only speaker-specific inputs to a frozen lip reader [[7]](#ref-7), and the same group's [concurrent] prompt tuning for speaker-adaptive lip reading followed [[11]](#ref-11). Its supported benefit is size, 9.84 M against 477.33 M tunable parameters (Table 4); against full fine-tuning of the same model it gains 1.1 to 1.8 points at three word-frequency cut-offs and loses 0.2 at the fourth, one run each<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2 broadcast sentences, 224 h; common-word subsets | Recorded or broadcast corpus | – | standard |
| M02 Training-only supervision | Audio as pre-training target (AV-HuBERT checkpoint) | Audio-visual self-supervised pre-training | – | standard |
| M03 Training and adaptation | Decoder trained on labelled audio over a frozen encoder; zero-shot, prompt-tuned or fine-tuned on video | Recognizer trained or fine-tuned on labelled video (212) | – | standard |
| M04 Use-time action | Voiced speech, offline | Voiced speech | – | standard |
| M05 Sensors | Mouth crop video plus microphone audio | Mouth-region video | – | standard |
| M06 Processing and decoding | AV-HuBERT encoder with Transformer decoder | Pre-trained Transformer encoder-decoder | – | standard |
| M07 Lexicon and LM | Not stated | External language model or none | – | not reported |
| M08 Output | Text transcript | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | LRS2 transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | LRS2 test WER, one run per system | One WER per system on the benchmark test set | [[5]](#ref-5) LRS2 12.6% lip reading, 1.3% audio-visual (2026, 656 labelled h); 15.4% for USR at 223 labelled + 1,759 unlabelled h | standard |
| M13 Device and cost | Tunable parameters reported; one GPU for decoder training | Parameter count | – | standard |

## Where the claims outrun the evidence

- "State-of-the-art" (Abstract): Table 2 omits Ma et al.'s 25.5% [[2]](#ref-2), although it is in the reference list; the 0.5-point lead is barely beyond their ten-run spread of ± 0.4 against one OpenSR run, and Ma et al. use 818 labelled and 641 ASR-transcribed hours and a language model<!--calc-->. At OpenSR's own 223 labelled and 1,759 unlabelled hours the [concurrent] RAVEn reports 23.2% without a language model [[4]](#ref-4): parity with prior work, not a new best.
- Audio-visual (Table 6): Pan et al.'s 2.6% without a language model [[3]](#ref-3) precedes the 2.7%; the 0.4-point lead over AV-HuBERT has no spread.
- Common-word tuning (Table 4): the 19.1 to 36.1 point gain sets AV-HuBERT tuned on common-word video alone (68.8 to 49.6%) against OpenSR rows whose decoder was first trained on LRS2 audio, hours not stated (32.7 to 30.5%); against label-matched full fine-tuning Cluster Prompt gains at most 1.8 points.
- Sec. 4.3 gives the full-shot gain over AV-HuBERT as 2.1%, Table 2 as 28.6% against 25.0%, a 3.6-point difference<!--calc-->.
- To their credit, the authors exclude LRS3, seen in pre-training, and tune the zero-shot stage on audio only (Sec. 4.1, Appendix A).

## What the field needs next

- M03: frozen versus partially frozen fine-tuning, with learning-rate sweeps, on LRS2.
- M03: zero-shot transfer to an unseen language, and a common-word baseline with the same audio-trained decoder.
- M12: repeated runs, since the margins over Ma et al. and Pan et al. are within known run spread.

## Questions for the authors

- How many hours of LRS2 audio trained the decoder behind the Table 4 rows?
- Why are Ma et al. and Pan et al. absent from Tables 2 and 6?
- Is a language model used, and how many runs stand behind each number?

## Appendix: literature search

Population for both topics: the 739-study lip-reading, VSR and AVSR keyword population of the second topic table below, with 18 surveys, reviews and neuroscience or perception studies removed by title, giving 721 unique studies; dated against 2023-06 (arXiv v1): prior 334 (211 with source text, 123 without), [concurrent] 55, [later] 274, date unresolved 58. Two prior decoders outside the keyword population were added (u-HuBERT, found by a search of all source texts; Zhang et al. 2019, cited by the target): prior population 336. Known-item recall of the keyword population on the 17 decoders in the target's reference list: 16 of 17 (0.94); the topic table's earlier seed check gave 1.0. Every decoder the target cites received a decision (all labelled or ASR-labelled video; MixSpeech [concurrent]; the LRS3 dataset paper excluded).

- M03, audio-only-speech-corpus-in-non-acoustic-recognizer-training. Inclusion rule: decoders classified by whether the recognizer that reads video is trained on labelled video or on transcribed audio alone and applied zero-shot to video; audio used only as pre-training target, teacher, labeller or auxiliary loss counts as labelled-video training; zero-shot keyword spotting of unseen words is excluded. Topic table counts: slot-filled 1526 unique studies, pattern match 23 unique studies. This review: keyword matches in prior main text 2, both decided as labelled-video designs ([concurrent] 7, [later] 22); decoders checked at the method level 213 (the 211 with source text plus the two added); usual design labelled or ASR-labelled video in 212 of 213 (pattern match), zero-shot audio-to-visual transfer 1 (u-HuBERT); 123 prior studies without source text unclassified. Read: [[6]](#ref-6) (prior), [[10]](#ref-10) (prior), [[9]](#ref-9) ([later]).
- M03, frozen-encoder-parameter-efficient-training-vsr. Inclusion rule: the same population classified by training regime, adding training of small added parameters inside an otherwise frozen lip reader; a frozen front end feeding a trained recognizer is a frozen-encoder regime; staged freezing counts as full fine-tuning. Topic table counts: pattern match 740 unique studies. This review, prior: adapters or prompt tuning 0 keyword matches; frozen encoder 7 keyword matches (5 frozen front end or encoder, 1 staged freezing, 1 other) plus the u-HuBERT freezing sweep, 6 of 213 checked; added parameters in a frozen lip reader 1, outside the keywords; [concurrent] prompt tuning for speaker adaptation [[11]](#ref-11); [concurrent] 5 and 8, [later] 46 and 50. Read: [[7]](#ref-7) (prior).
- Standing: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5) and the [concurrent] [[4]](#ref-4) read at the LRS2 results tables; [concurrent] Auto-AVSR reported 14.6% LRS2 lip reading with 3,448 hours [[12]](#ref-12).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cheng, X., Jin, T., Li, L., Lin, W., Duan, X., Zhao, Z. “OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 6592-6607. doi:[10.18653/v1/2023.acl-long.363](https://doi.org/10.18653/v1/2023.acl-long.363). arXiv:[2306.06410](https://arxiv.org/abs/2306.06410). Target. [wiki: arxiv-2306.06410](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.06410/article.md)
2. <a id="ref-2"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; best earlier public-data LRS2 lip-reading WER. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
3. <a id="ref-3"></a>Pan, X., Chen, P., Gong, Y., Zhou, H., Wang, X., Lin, Z. “Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2022, 4491-4503. doi:[10.18653/v1/2022.acl-long.308](https://doi.org/10.18653/v1/2022.acl-long.308). arXiv:[2203.07996](https://arxiv.org/abs/2203.07996). Prior; LRS2 audio-visual WER 2.6%. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition) [wiki: arxiv-2203.07996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.07996/article.md) [wiki: doi-10.18653-v1-2022.acl-long.308](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2022.acl-long.308/article.md)
4. <a id="ref-4"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). Concurrent; RAVEn, 23.2% LRS2 lip reading at OpenSR's label budget. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Later; USR 2.0, best LRS2 results today. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
6. <a id="ref-6"></a>Hsu, W., Shi, B. “A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer.” *Advances in Neural Information Processing Systems 35 (NeurIPS 2022)*, 2022, 21157-21170. arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). Prior; u-HuBERT, zero-shot modality transfer from audio-only fine-tuning. [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
7. <a id="ref-7"></a>Kim, M., Kim, H., Ro, Y. M. “Speaker-adaptive Lip Reading with User-dependent Padding.” *Computer Vision - ECCV 2022, Lecture Notes in Computer Science*, 2022, 576-593. doi:[10.1007/978-3-031-20059-5_33](https://doi.org/10.1007/978-3-031-20059-5_33). arXiv:[2208.04498](https://arxiv.org/abs/2208.04498). Prior; added parameters learned into a frozen lip reader. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-adaptive-lip-reading-with-user-dependent-padding) [wiki: arxiv-2208.04498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.04498/article.md) [wiki: ecva-kim22-udp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ecva-kim22-udp/article.md)
8. <a id="ref-8"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; AV-HuBERT, the encoder OpenSR reuses. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
9. <a id="ref-9"></a>Yang, X., Cheng, X., Duan, J., Qiu, H., Hong, M., Fang, M., et al. “AudioVSR: Enhancing Video Speech Recognition with Audio Data.” *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing*, 2024, 15352-15361. doi:[10.18653/v1/2024.emnlp-main.858](https://doi.org/10.18653/v1/2024.emnlp-main.858). Later; same group; zero-shot LRS2 with synthesised video. [later] [wiki: acl-2024emnlp858-audiovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2024emnlp858-audiovsr/article.md)
10. <a id="ref-10"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *ICASSP 2020 - 2020 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). Prior; lip reader without ground-truth transcriptions. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
11. <a id="ref-11"></a>Kim, M., Kim, H., Ro, Y. M. “Prompt Tuning of Deep Neural Networks for Speaker-Adaptive Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2025, 47, 1042-1055. doi:[10.1109/TPAMI.2024.3484658](https://doi.org/10.1109/TPAMI.2024.3484658). arXiv:[2302.08102](https://arxiv.org/abs/2302.08102). Concurrent; same group as user-dependent padding. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/prompt-tuning-of-deep-neural-networks-for-speaker-adaptive-visual-speech-recognition) [wiki: arxiv-2302.08102](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08102/article.md)
12. <a id="ref-12"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Concurrent; LRS2 14.6% lip reading with 3,448 h. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)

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
- [`components/M03/audio-only-speech-corpus-in-non-acoustic-recognizer-training.csv`](../../components/M03/audio-only-speech-corpus-in-non-acoustic-recognizer-training.csv): M03 topic "audio-only-speech-corpus-in-non-acoustic-recognizer-training", every candidate paper with its decision (1526 slot-filled, 23 pattern match, usual design in 1254, 2 read in full)
- [`components/M03/frozen-encoder-parameter-efficient-training-vsr.csv`](../../components/M03/frozen-encoder-parameter-efficient-training-vsr.csv): M03 topic "frozen-encoder-parameter-efficient-training-vsr", every candidate paper with its decision (1526 slot-filled, 740 pattern match, usual design in 193, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A high-performance neuroprosthesis for speech decoding and avatar control](../a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/) (2023). Text, voice and avatar from ECoG in one participant hold as a demonstration; sensor and decoder are standard, and an LM trained on the test pool inflates the text result.
- [A high-performance speech neuroprosthesis](../a-high-performance-speech-neuroprosthesis/) (2023). First online large-vocabulary decoder of attempted speech: 23.8% WER on 125,000 words, one participant; the same design now reaches 2.5%. Its credit to spiking resolution is untested.
- [BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0](../braintalker-low-resource-brain-to-speech-synthesis-with-transfer-learning-using-wav2vec-2-0/) (2023). No shared benchmark: 0.90 correlation on 13 mel bins from one patient, not comparable to earlier 0.69; first frozen speech-pretrained front end on raw ECoG, but its benefit is within error bars.
- [Cross-Modal Mutual Learning for Cued Speech Recognition](../cross-modal-mutual-learning-for-cued-speech-recognition/) (2023). First recogniser for Mandarin cued speech (9.7% character error, one cuer); on French (24.9% vs 20.37% earlier) and British English it trails earlier results the paper leaves out.
- [Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation](../cuing-without-sharing-a-federated-cued-speech-recognition-framework-via-mutual-knowledge-distillatio/) (2023). Lowest error on the Mandarin four-cuer cued speech set when published (14.8% vs 24.5%), since superseded; first federated cued speech recogniser, but plain federated averaging already reached 17.8%.
- [Decoding and synthesizing tonal language speech from brain activity](../decoding-and-synthesizing-tonal-language-speech-from-brain-activity/) (2023). Separate tone and syllable streams are standard: tone sub-networks and recognize-then-synthesize exist in earlier interfaces. Synthesis evaluation is behind: no decoder-level null.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
