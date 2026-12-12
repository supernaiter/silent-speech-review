# LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition

Sreyan Ghosh, Sonal Kumar, Ashish Seth, Purva Chiniya, Utkarsh Tyagi, Ramani Duraiswami, Dinesh Manocha. Interspeech, 2024 (arXiv preprint, June 2024). [doi:10.21437/Interspeech.2024-1918](https://doi.org/10.21437/Interspeech.2024-1918) · [arXiv:2406.04432](https://arxiv.org/abs/2406.04432)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech (LRS2, LRS3, Facestar, EasyCom) | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Hypothesis-transcription pairs as correction targets | Text labels |  | ● Standard (As in earlier LLM correction of N-best lists.) |
| M03 Train / calibrate | Frozen first pass and LLM; lip encoder and adapters trained | End-to-end audio-visual training |  | ● Standard (Which LLM produced Table 1 is not stated (Sec. 4.1).) |
| M04 Use-time act | Voiced speech; simulated noise at random 0-40 dB | Voiced speech; noise at fixed SNRs |  | ● Standard (Noise mixture is the authors' own (Sec. 3.1.2).) |
| M05 Sensing | Mouth video plus microphone | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Lip encoder feeding adapter prompts | Lip front end inside the recogniser |  | ● Standard (Lip encoder follows lip-reading work the paper cites (Sec. 3.2.1).) |
| M07 Runtime aids | LLM rewrites the N-best list conditioned on lip features | No LLM applied to recogniser hypotheses | 187 of 187 | ▲ Ahead (Design new at publication (0 of 187 prior); label-matched gain over text-only correction under noise, none on clean speech; no blank-video control.) |
| M08 Output | Text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | Original test sets plus noisy copies; EasyCom | Public test splits |  | ● Standard (Original splits kept.) |
| M12 Evaluation | WER per test set; audio-visual baselines retrained | Shared noisy protocol |  | ✕ Not reported (Test condition and training data of the audio-visual comparison not stated; no repeated runs.) |
| M13 Hardware & limits | No latency, memory or compute figures | Rarely reported |  | ✕ Not reported (Trainable parameters given as 100M (Fig. 1) and 200M (Sec. 3.2.2).) |

</details>

## Verdict

LipGER was the first LLM corrector of speech-recognition N-best lists to read lip video (Appendix), and on its own simulated-noise LRS3 test it took the audio-only Auto-AVSR first pass from 16.9% to 12.2% WER where text-only correction of the same lists reached 16.0% [[1]](#ref-1); on the two shared clean tests it was level with the audio-visual Auto-AVSR trained on the same corpora, 1.4% against 1.5% on LRS2 and 1.1% against 0.9% on LRS3 [[2]](#ref-2), and today an LLM second pass reaches 0.68% on LRS3 with 1,759 labelled hours (0.75% at 433 h) [[3]](#ref-3). The changed component is the second pass (M07), ahead by design: none of the 187 earlier audio-visual recognition studies conditions an LLM corrector on lip features (Appendix), and none of the three earlier correctors that use an LLM or visual context reads lip video: they correct lists from text or audio [[4]](#ref-4), [[5]](#ref-5) or transcripts with scene images [[6]](#ref-6). The paper's label-matched rows support the lip stream under noise; on clean LRS3 with the strongest first pass the two tie at 1.1%. The strongest overreach is the claim to beat every audio-visual baseline: in the paper's own comparison the retrained audio-visual Auto-AVSR scores 10.3% against 12.2% on LRS3, with those baselines' training data and test condition unstated. Unsupported is that lip content, not added adapter capacity, carries the gain: no blank-video control is reported, and a [later] rerun with corrupted video found no gain over text-only correction [[7]](#ref-7).

## Against the field, component by component

### M07 Second pass: LLM correction of N-best lists conditioned on lip video

**Usual approach:** lip video enters the recogniser itself; none of the 187 earlier audio-visual recognition studies applies an LLM to recogniser hypotheses (Appendix). The one earlier visual second pass re-weighted audio-only lattices with visual-unit posteriors [[8]](#ref-8); LLM correction of N-best lists existed for audio-only recognition, from text [[4]](#ref-4) or with fused acoustic features [[5]](#ref-5), and scene images had conditioned transcript correction [[6]](#ref-6).

**State of the art:** on clean LRS3 the best LLM second pass, a rescorer reading visual unit tokens (2026), gives 0.68% WER with 1,759 labelled hours and 0.75% with 433 h [[3]](#ref-3), against 1.1% here; the [later] AVGER, adding audio features to the lip stream, is level at 1.10% [[9]](#ref-9). No noisy test is shared (random 0-40 dB mixtures, Sec. 3.1.2).

LipGER's ablation is label-matched: the text-only baseline is "LipGER without visual cues" (Sec. 4.1), so the two sides differ in the video stream. On simulated-noise LRS3, lip conditioning lowers WER from 20.2% to 16.1% with Whisper and from 16.0% to 12.2% with Auto-AVSR, relative cuts of 20% and 24%<!--calc-->, and 14.6% with WavLM where text-only correction worsens 17.7% to 18.5% (Table 1). LipGER is at or below text-only correction in every cell of Table 1, across three first passes and seven test sets from four datasets, without repeated runs; clean LRS3 with Auto-AVSR is 1.1% either way. Verdict: ahead, a design absent from the 187 earlier studies (Appendix). What carries the gain is open: no control feeds blank or mismatched video at equal trainable parameters, and a [later] rerun on LRS2 with a Whisper-large-v3 first pass, noise from -10 to 10 dB and half of each video occluded gave 24.7% against 24.6% for text-only correction, and 24.3% against 23.9% under other video corruptions [[7]](#ref-7); corrupted video tests robustness, not whether clean lip content carries the gain.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (LRS2, LRS3, Facestar, EasyCom) | Voiced speech | – | standard |
| M02 Training-only supervision | Hypothesis-transcription pairs as correction targets | Text labels | – | standard |
| M03 Training and adaptation | Frozen first pass and LLM; lip encoder and adapters trained | End-to-end audio-visual training | – | standard |
| M04 Use-time action | Voiced speech; simulated noise at random 0-40 dB | Voiced speech; noise at fixed SNRs | – | standard |
| M05 Sensors | Mouth video plus microphone | Camera plus microphone | – | standard |
| M06 Processing and decoding | Lip encoder feeding adapter prompts | Lip front end inside the recogniser | – | standard |
| M07 Lexicon and LM | LLM rewrites the N-best list conditioned on lip features | No LLM applied to recogniser hypotheses (187) | 0.68% clean LRS3 WER, 1,759 h [[3]](#ref-3) | ahead |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | Original test sets plus noisy copies; EasyCom | Public test splits | – | standard |
| M12 Evaluation | WER per test set; audio-visual baselines retrained | Shared noisy protocol | – | not reported |
| M13 Device and cost | No latency, memory or compute figures | Rarely reported | – | not reported |

## Where the claims outrun the evidence

- "LipGER outperforms all baselines by 1.9%-18.4%" (Sec. 4.2). In Table 1 (right) the retrained audio-visual Auto-AVSR scores 10.3% on LRS3 against 12.2%; 18.4% is LipGER's relative deficit there<!--calc-->. The table states no test condition (its LipGER entries equal the Auto-AVSR test-simu cells; EasyCom, test-real), and its baselines were "re-trained" (Sec. 4.1), apparently on the per-dataset full or low-resource splits, while LipGER's first pass saw four corpora (Sec. 3.1.1), so the EasyCom margin (63.9% against 82.3%) mixes training scale with method.
- "LipGER outperforms all our baselines by 6.3%-44.0%" (Sec. 4.2). On clean LRS3 with Auto-AVSR it ties LM rescoring and text-only correction at 1.1%; on clean LRS2 with WavLM it leads LM rescoring by 3.6%<!--calc-->.
- The claim to have explored "multi-modal GEC" before anyone (Sec. 2) holds only for lip video and LLM correction of N-best lists: visual-context error correction [[6]](#ref-6) and acoustic-feature LLM correction [[5]](#ref-5) came 15 and 8 months earlier.
- Trainable parameters are about 100M in Fig. 1 and about 200M in Sec. 3.2.2.
- The authors concede the need for an LLM, its biases (Sec. 5) and failure when the other hypotheses lack the right tokens (Fig. 3, case III).

## What the field needs next

- M07: the same lists corrected with true, blank and shuffled video at equal trainable parameters.
- M12: babble at fixed SNRs on the LRS3 test set, as UADF and Whisper-Flamingo use [[10]](#ref-10), [[11]](#ref-11), reported per SNR.
- M03: audio-visual baselines trained on the same labelled hours as the first pass.

## Questions for the authors

- Which LLM, TinyLlama (1.1B) or Phi-1.5 (1.3B), produced Table 1, and how many hypotheses does each list hold?
- Is the right half of Table 1 measured on the simulated-noise or the original test sets, and on what data were its baselines retrained?

## Appendix: literature search

- Setting, the same for every count: audio-visual speech recognition systems. Target first public 2024-06 (arXiv v1); prior before 2023-12, [concurrent] 2023-12 to 2024-12, [later] after 2024-12.
- M07, avsr-llm-nbest-rescoring (topic table, appended). Inclusion rule: audio-visual speech recognition systems whose study record names audio-visual speech recognition, plus the audio-visual decoders the target cites, each labelled by the second pass applied to recogniser output (none or an external language model; lattice or N-best rescoring with visual evidence; an LLM correcting one N-best list with text only, acoustic features, lip features or both; an LLM composing separate audio and visual lists). End-to-end LLM decoders are not second passes; related-work mentions do not count; versions merged by title. Slot-filled for M07: 119 unique studies; pattern match 349 unique studies; the target and 27 non-decoder records excluded; 321 included, plus 4 decoders cited by the target (AV-HuBERT and Auto-AVSR [[2]](#ref-2), in the collection; two others not in the collection): 325, of which 187 prior, 43 [concurrent], 95 [later], 0 date unresolved (year-only records dated by venue). Prior design labels: no LLM applied to recogniser hypotheses 187 of 187, including lattice rescoring with visual-unit posteriors 1 [[8]](#ref-8) and a decision-fusion network 1; LLM correction conditioned on lip features 0. [Concurrent]: LLM correction with acoustic fusion 1, whose audio-visual experiment uses no LLM [[10]](#ref-10); lip-conditioned LLM correction 0 of 43. [Later] (95): audio and lip features 1 [[9]](#ref-9); separate audio and visual lists 2 [[7]](#ref-7); visual unit tokens 1 [[3]](#ref-3); LLM named, not classified 3. Earlier correctors outside the population: audio-only LLM correctors [[4]](#ref-4), [[5]](#ref-5) and a scene-image transcript corrector [[6]](#ref-6) (prior), none with lip video. Whole-collection keyword search, main text (generative error correction; an LLM within one sentence of N-best or rescoring; lip or visual within one sentence of error correction): 25 unique records; the 3 dated before 2023-12 are a lip-reading paper whose match is a cited BERT corrector of lip-reading text, an intracortical handwriting interface with LLM rescoring, and a study of visual coding; none conditions an LLM corrector on lip features. Known-item recall of the population 1.0 (4 of 4: UADF, AVGER, DualHyp, AVUR). Read: [[8]](#ref-8), [[10]](#ref-10), [[11]](#ref-11) (prior and [concurrent]); [[9]](#ref-9), [[7]](#ref-7), [[3]](#ref-3) (later, state of the art); [[2]](#ref-2) (standing); abstracts of [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6).
- Standing: clean LRS2 and LRS3 original test sets, WER; Auto-AVSR audio-visual model on LRS2, LRS3 and automatically labelled VoxCeleb2 and AVSpeech [[2]](#ref-2); [later] [[3]](#ref-3) at 1,759 h and 433 h; the authors' simulated-noise LRS3 set for the text-only against lip-conditioned comparison (Table 1).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ghosh, S., Kumar, S., Seth, A., Chiniya, P., Tyagi, U., Duraiswami, R., et al. “LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition.” *Interspeech*, 2024, 1920–1924. doi:[10.21437/Interspeech.2024-1918](https://doi.org/10.21437/Interspeech.2024-1918). arXiv:[2406.04432](https://arxiv.org/abs/2406.04432). Target. arXiv v1 (6 June 2024) and the Interspeech version carry the same tables. [wiki: in24-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-lipger/article.md) [wiki: isca-ghosh24b-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b-lipger/article.md) [wiki: isca-ghosh24b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b_interspeech/article.md)
2. <a id="ref-2"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; Sec. 1; the target's Auto-AVSR first pass is its audio-only model (target reference 26). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
3. <a id="ref-3"></a>Su, F., Li, C., Liu, J., Ju, W., Suo, H., Li, M. “Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement.” *Interspeech*, 2026, 7506–7510. doi:[10.21437/Interspeech.2026-1277](https://doi.org/10.21437/Interspeech.2026-1277). arXiv:[2603.03811](https://arxiv.org/abs/2603.03811). Later; Sec. 3.3.1. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-llm-based-audio-visual-speech-recognition-with-sparse-modality-alignment-and-visual-unit-guid) [wiki: arxiv-2603.03811](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03811/article.md) [wiki: arxiv-2603-03811-sparseavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-03811-sparseavsr/article.md)
4. <a id="ref-4"></a>Chen, C., Hu, Y., Yang, C. H., Siniscalchi, S. M., Chen, P., Chng, E. S. “HyPoradise: An Open Baseline for Generative Speech Recognition with Large Language Models.” *Advances in Neural Information Processing Systems 36 (NeurIPS)*, 2023. doi:[10.52202/075280-1375](https://doi.org/10.52202/075280-1375). arXiv:[2309.15701](https://arxiv.org/abs/2309.15701). Prior; the text-only corrector the target extends (its reference 8).
5. <a id="ref-5"></a>Radhakrishnan, S., Yang, C. H., Khan, S. A., Kumar, R., Kiani, N. A., Gomez-Cabrero, D., et al. “Whispering LLaMA: A Cross-Modal Generative Error Correction Framework for Speech Recognition.” *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2023. doi:[10.18653/v1/2023.emnlp-main.618](https://doi.org/10.18653/v1/2023.emnlp-main.618). arXiv:[2310.06434](https://arxiv.org/abs/2310.06434). Prior; not cited by the target.
6. <a id="ref-6"></a>Kumar, V. B., Cheng, S., Peng, N., Zhang, Y. “Visual Information Matters for ASR Error Correction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10095539](https://doi.org/10.1109/ICASSP49357.2023.10095539). arXiv:[2303.10160](https://arxiv.org/abs/2303.10160). Prior; abstract; scene images, not lip video.
7. <a id="ref-7"></a>Kim, S., Jang, K., Cho, S., Chung, J. S., Kim, H., Yun, S. “Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses.” *Findings of the Association for Computational Linguistics: ACL 2026*, 2026, 544–564. doi:[10.18653/v1/2026.findings-acl.26](https://doi.org/10.18653/v1/2026.findings-acl.26). arXiv:[2510.13281](https://arxiv.org/abs/2510.13281). Later; values from arXiv v1, Table 3. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/two-heads-are-better-than-one-audio-visual-speech-error-correction-with-dual-hypotheses) [wiki: arxiv-2510-13281-twoheads](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-13281-twoheads/article.md) [wiki: arxiv-2510.13281](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.13281/article.md)
8. <a id="ref-8"></a>Sarı, L., Hasegawa-Johnson, M., S, K., Stemmer, G., Nair, K. N. “Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR.” *Interspeech*, 2018. doi:[10.21437/Interspeech.2018-2359](https://doi.org/10.21437/Interspeech.2018-2359). Prior; Sec. 2.3. [wiki: isca-sari18-avicar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sari18-avicar/article.md)
9. <a id="ref-9"></a>Liu, R., Yuan, H., Gao, G., Li, H. “Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition.” *Information Fusion*, 2025, 120, 103077. doi:[10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077). arXiv:[2501.04038](https://arxiv.org/abs/2501.04038). Later; Table 1. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/listening-and-seeing-again-generative-error-correction-for-audio-visual-speech-recognition) [wiki: arxiv-2501.04038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04038/article.md)
10. <a id="ref-10"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Concurrent; Sec. 5 and Table 6. [concurrent] [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
11. <a id="ref-11"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024. doi:[10.21437/interspeech.2024-322](https://doi.org/10.21437/interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Concurrent; Table 3, beam 1. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md)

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
- [`components/M07/avsr-llm-nbest-rescoring.csv`](../../components/M07/avsr-llm-nbest-rescoring.csv): M07 topic "avsr-llm-nbest-rescoring", every candidate paper with its decision (119 slot-filled, 349 pattern match, usual design in 32, 3 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
