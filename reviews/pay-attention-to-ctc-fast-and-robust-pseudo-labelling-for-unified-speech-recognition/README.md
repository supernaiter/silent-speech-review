# Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition

Haliassos, A., Mira, R., Petridis, S. · ICLR 2026 · 2026 · [arXiv:2602.19316](https://arxiv.org/abs/2602.19316)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS3, LRS2, VoxCeleb2, AVSpeech | Voiced speech corpora |  | ● Standard (Unchanged from USR.) |
| M02 Teacher signal | Attention targets from teacher CTC output, mixed with autoregressive labels | In-training labels, CTC only or separate CTC and attention, of 740 prior | 2 of 740 | ▲ Ahead (No prior lip-reading study builds attention targets from teacher CTC output (Appendix); matched Large VSR 23.7% against 26.9%.) |
| M03 Train / calibrate | One model for three inputs (from USR) | One model for audio, visual and audio-visual input |  | ● Standard (Taken from USR.) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Mouth video, raw audio | Mouth video and microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Hybrid CTC/attention Transformer, beam 40 | Hybrid CTC/attention |  | ● Standard (Inference unchanged; Auto-AVSR and USR lineage.) |
| M07 Runtime aids | No external LM in headline results | Beam search, optional LM |  | ● Standard (Comparison rows mix LM use.) |
| M08 Output | 1,000 subword units | Subword text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Offline study |  | – Not applicable (Offline study.) |
| M10 Correction | None | Offline study |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3, LRS2, WildVSR, LibriSpeech; Whisper-labelled VoxCeleb2, AVSpeech | Corpus test sets |  | ● Standard (Two robustness tests use Whisper references.) |
| M12 Evaluation | Three seeds for Base only; one run elsewhere | One WER per LRS3 cell |  | ● Standard (WildVSR lead of 0.1 point is a tie.) |
| M13 Hardware & limits | 86M to 953M parameters; about 2x faster training | Parameter count |  | ● Standard (Speed-up partly from 50 rather than 75 epochs.) |

</details>

## Verdict

On LRS3 lip reading with public data and no external language model, the one Huge USR 2.0 model set a new best at 17.6% WER [[1]](#ref-1) (Table 7), below SynthVSR's 18.2% [[2]](#ref-2), and no concurrent or later study in that class reports lower (Appendix); SynthVSR reaches 16.9% with a language model, LP Conformer 12.8% on 100,000 non-public hours [[3]](#ref-3). Its one changed component, pseudo-label construction during training (M02), is ahead: neither of the two prior lip-reading studies that pseudo-label during training derives attention targets from teacher CTC output (Appendix), and at matched data, size and initialisation it lowers Large VSR WER from 26.9% to 23.7% (Table 2). The matched gain, not the headline, is the evidence: the Huge run adds LRS2 labels (656 against 433 labelled hours) and has no USR counterpart. With in-domain unlabelled data the VSR gain is a speed gain: USR 2.0 at 50 epochs (36.2%) matches USR at 75 (36.0%) (Table 13), as the authors state (App. C.5). The WildVSR state-of-the-art claim rests on 38.5% against Auto-AVSR's 38.6% [[4]](#ref-4), a lead under the 0.5-point seed standard deviation the paper reports for Base on LRS3 (Table 13)<!--calc-->.

## Against the field, component by component

### M02 Training-only supervision: attention pseudo-labels from teacher CTC output

**Usual approach:** The usual way to use unlabelled video is offline labelling by an audio model, as in [[4]](#ref-4); 2 of 740 prior lip-reading and audio-visual recognition studies make text pseudo-labels during training (Appendix). AV-CPL keeps CTC targets only, to avoid looping and over- or under-generation [[5]](#ref-5) (Sec. 3); USR decodes CTC and attention targets greedily and supervises each branch on its own [[6]](#ref-6) (Sec. 2). USR 2.0 feeds the teacher's greedy CTC output to its decoder for one-pass attention targets and trains the student decoder on both (Sec. 4.2).

**State of the art:** This paper (2026), 23.7/2.3/2.2% LRS3 VSR/ASR/AVSR WER (Large, 30 labelled hours, VoxCeleb2 unlabelled) against 26.9/2.4/2.4% for USR (Table 2); the [later] DLLM-VSR (2026) puts a diffusion language-model decoder on its Huge encoder for 19.5% after LRS3 fine-tuning, a different condition [[7]](#ref-7).

The authors cite audio-ASR work that feeds CTC output to the decoder for non-autoregressive decoding [[8]](#ref-8) and self-training with CTC-only targets [[9]](#ref-9) (Sec. 2). Among lip-reading and audio-visual studies (Appendix), the new step is using CTC-conditioned decoder outputs as training targets, harmless because teacher and student see the same prefix; as an inference decoder it gives 47.1% VSR against 36.2% with beam search (Table 12), as the authors state (App. D). The matched gains are 3.2 points on Large and 2.0 on Base+<!--calc-->, above the 0.5 to 0.7-point spread of three Base seeds (Table 13). Out of distribution and under greedy decoding the gap is larger, 15.4% against 25.3% on LibriSpeech and 25.0% against 34.7% on AVSpeech (Table 3), though larger beams narrow it (Sec. 5.1); without CTC targets on the decoder AVSpeech WER rises from 24.2% to 35.1% (Table 4). Verdict: ahead, by design (Appendix) and by matched result.

### M12 Evaluation: the scale and WildVSR claims

**Usual approach:** One WER per LRS3 cell, compared across systems with different labelled hours, synthetic video and language models [[2]](#ref-2), [[3]](#ref-3). Here three seeds exist only for Base (Table 13); other runs use seed 42 (App. A.5).

**State of the art:** This paper (2026), 17.6% for public data without an external language model (Appendix); with one, SynthVSR (2023) at 16.9% [[2]](#ref-2).

The abstract claims state of the art on LRS3, LRS2 and WildVSR; on LRS3 it holds for this class. On WildVSR, 38.5% against Auto-AVSR's 38.6% with 3,448 labelled hours (Table 9) is a 0.1-point lead from one run each, under the Base seed deviation (Table 13)<!--calc-->, so "surpassing prior heavily supervised systems" (App. C.1) is a tie. At 433 labelled hours on Large (Table 2) it gets 21.5% against USR's 22.3% on VSR but 1.3% against 1.2% on ASR, within the 0.1-point seed deviation (Table 13), so for ASR the Sec. 6 claim holds only as "matches". Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3, LRS2, VoxCeleb2, AVSpeech | Voiced speech corpora | – | standard |
| M02 Training-only supervision | Attention targets from teacher CTC output, mixed with autoregressive labels | In-training labels, CTC only or separate CTC and attention, of 740 prior (2) | [[1]](#ref-1) (2026): VSR 23.7% at 30 h, Large | ahead |
| M03 Training and adaptation | One model for three inputs (from USR) | One model for audio, visual and audio-visual input | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Mouth video, raw audio | Mouth video and microphone | – | standard |
| M06 Processing and decoding | Hybrid CTC/attention Transformer, beam 40 | Hybrid CTC/attention | – | standard |
| M07 Lexicon and LM | No external LM in headline results | Beam search, optional LM | – | standard |
| M08 Output | 1,000 subword units | Subword text | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | LRS3, LRS2, WildVSR, LibriSpeech; Whisper-labelled VoxCeleb2, AVSpeech | Corpus test sets | – | standard |
| M12 Evaluation | Three seeds for Base only; one run elsewhere | One WER per LRS3 cell | [[1]](#ref-1) (2026): 17.6%, public data, no LM | standard |
| M13 Device and cost | 86M to 953M parameters; about 2x faster training | Parameter count | – | standard |

## Where the claims outrun the evidence

- The 17.6% headline against USR's 21.5% (Table 7) mixes the labelling change with 223 more labelled and 1,323 more unlabelled hours<!--calc--> and the Huge size, while giving up USR's language model works against it.
- "These robustness gains also translate to improved in-distribution performance, since unlabelled data often comes from out-of-distribution sources" (Sec. 8): the authors scope it themselves, and Table 13 bears this out, with both at 36.0 to 36.1% after 75 epochs on LRS3 alone.
- The long-utterance and AVSpeech tests score agreement with Whisper transcriptions (Sec. 5.1, Sec. 5.3).

## What the field needs next

- M02: USR and USR 2.0 trained at Huge scale on the same 656 labelled and 2,649 unlabelled hours, to credit the headline to the labelling change.
- M02: CTC-driven targets in hybrid CTC/attention EMG or neural sentence decoders that self-train on long unlabelled recordings.
- M12: run spread for the Huge and WildVSR results; a human-transcribed long-form test.

## Questions for the authors

- How many runs stand behind Tables 7 to 9?
- Was USR's wall-clock time in Fig. 5 measured on the same hardware and batch sizes?
- Why does high-resource Large ASR rise from 1.2% to 1.3% (Table 2)?

## Appendix: literature search

- Population for both topics: lip-reading and audio-visual recognition studies whose index text or title names lip reading, VSR, AVSR or audio-visual speech recognition, 1,048 unique studies without the target, dated against 2025-10 (first public as an ICLR 2026 OpenReview submission; arXiv v1 2026-02): prior (before 2025-04) 740, [concurrent] 66, [later] 34, date unresolved 208.
- M02, topic in-training-pseudo-label-targets. Inclusion rule: studies that make text pseudo-labels for unlabelled video during training with a teacher that tracks the student, labelled by how targets are built (CTC only; CTC and autoregressive attention supervised separately; attention targets from teacher CTC output); feature-regression teachers and citations without the design are excluded. Counts: slot-filled 31 unique studies with a training-label value; population 1,048. Keyword matches among the 740 prior studies: in-training teacher 4, CTC with teacher forcing 1, attention pseudo-labels 1. Design labels: CTC only 1 [[5]](#ref-5); separate CTC and autoregressive attention 1 [[6]](#ref-6); attention targets from teacher CTC output 0; excluded: feature-regression teacher 1 [[10]](#ref-10), citation only 1. [Concurrent]: 1 match, citation only. Whole collection, 7,387 studies: CTC with teacher forcing 1 prior match (USR, decoder accuracy on validation data), 0 [concurrent]; all 7 matched passages labelled. Known-item recall 1.0 (AV-CPL, USR). Read: [[6]](#ref-6), [[5]](#ref-5), [[10]](#ref-10).
- M12, topic lrs3-visual-only-wer. Inclusion rule: LRS3 visual-only WER, any training regime; for the standing, public data without an external language model, with labelled and unlabelled hours, synthetic video and shared parameters stated per value. Counts: slot-filled 6,960 unique studies; keyword matches 258. Studies naming LRS3: prior 172, [concurrent] 44, [later] 25, date unresolved 38; the [concurrent] and [later] ones checked for visual-only WER below 17.6%: none with public data and no external language model. Known-item recall 1.0 (USR, SynthVSR, Auto-AVSR). Read: [[2]](#ref-2), [[7]](#ref-7).
- Same-group prior designs: RAVEn [[11]](#ref-11), BRAVEn [[12]](#ref-12), Auto-AVSR [[4]](#ref-4) and USR [[6]](#ref-6), all with offline labels or separately supervised CTC and attention targets.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Target. [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
2. <a id="ref-2"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18806-18815. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Prior; best public-data LRS3 VSR WER without an LM before the target, 18.2% (16.9% with LM) (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md)
3. <a id="ref-3"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformer is All You Need for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10136-10140. doi:[10.1109/ICASSP48485.2024.10446532](https://doi.org/10.1109/ICASSP48485.2024.10446532). arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). Prior; LRS3 VSR 12.8% with 100,000 non-public labelled hours, as listed in the target Table 7 (M12). [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
4. <a id="ref-4"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior, same group; offline labels from external ASR models (M02); WildVSR 38.6% with 3,448 labelled hours in the target Table 9 (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
5. <a id="ref-5"></a>Rouditchenko, A., Collobert, R., Likhomanenko, T. “AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition.” *arXiv preprint*, 2023. arXiv:[2309.17395](https://arxiv.org/abs/2309.17395). Prior; in-training EMA-teacher pseudo-labels, CTC targets only (M02). [wiki: arxiv-2309.17395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.17395/article.md)
6. <a id="ref-6"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Prior, same group; in-training CTC and autoregressive attention pseudo-labels supervised separately (M02); comparison rows in Tables 2 and 7. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
7. <a id="ref-7"></a>Yeo, J. H., Kim, C. W., Rha, H., Ro, Y. M. “Diffusion Large Language Models for Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2605.28456](https://arxiv.org/abs/2605.28456). Later; builds on the USR 2.0 encoder, 19.5% LRS3 VSR with LRS3-only labels (M02, M12). [later] [wiki: arxiv-2605.28456-dllmvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456-dllmvsr/article.md) [wiki: arxiv-2605.28456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456/article.md) [wiki: arxiv-2605-28456-dllmvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-28456-dllmvsr/article.md)
8. <a id="ref-8"></a>Song, X., Wu, Z., Huang, Y., Weng, C., Su, D., Meng, H. “Non-Autoregressive Transformer ASR with CTC-Enhanced Decoder Input.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021. doi:[10.1109/ICASSP39728.2021.9414694](https://doi.org/10.1109/ICASSP39728.2021.9414694). arXiv:[2010.15025](https://arxiv.org/abs/2010.15025). Prior (audio ASR), cited by the target (Sec. 2); CTC output as decoder input for non-autoregressive decoding (M02).
9. <a id="ref-9"></a>Higuchi, Y., Moritz, N., Le Roux, J., Hori, T. “Momentum Pseudo-Labeling for Semi-Supervised Speech Recognition.” *Interspeech*, 2021. doi:[10.21437/Interspeech.2021-571](https://doi.org/10.21437/Interspeech.2021-571). arXiv:[2106.08922](https://arxiv.org/abs/2106.08922). Prior (audio ASR), cited by the target; momentum-teacher pseudo-labels with CTC targets (M02).
10. <a id="ref-10"></a>Zhang, J., Wan, G., Ling, Z., Pan, J., Gao, J., Liu, C. “Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10095029](https://doi.org/10.1109/ICASSP49357.2023.10095029). arXiv:[2212.02782](https://arxiv.org/abs/2212.02782). Prior; momentum teacher for feature regression, no text pseudo-labels; excluded from the M02 design count (Appendix). [wiki: arxiv-2212.02782](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.02782/article.md)
11. <a id="ref-11"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). Prior, same group (RAVEn); separate models, offline pseudo-label round. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
12. <a id="ref-12"></a>Haliassos, A., Zinonos, A., Mira, R., Petridis, S., Pantic, M. “BRAVEn: Improving Self-supervised Pre-training for Visual and Auditory Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 11431-11435. doi:[10.1109/ICASSP48485.2024.10448473](https://doi.org/10.1109/ICASSP48485.2024.10448473). arXiv:[2404.02098](https://arxiv.org/abs/2404.02098). Prior, same group; separate models per task; values from the target Tables 2 and 7.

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
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M02/in-training-pseudo-label-targets.csv`](../../components/M02/in-training-pseudo-label-targets.csv): M02 topic "in-training-pseudo-label-targets", every candidate paper with its decision (31 slot-filled, 1048 pattern match, usual design in 2, 4 read in full)
- [`components/M12/lrs3-visual-only-wer.csv`](../../components/M12/lrs3-visual-only-wer.csv): M12 topic "lrs3-visual-only-wer", every candidate paper with its decision (6960 slot-filled, 258 pattern match, usual design in 18, 1 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.
- [Confidence-Ordering Reversal under Contextual Priors in Neural Decoding](../confidence-ordering-reversal-under-contextual-priors-in-neural-decoding/) (2026). Best matched top-1 with a contextual prior on MEG speech retrieval (58.8% vs 52.1%); its confidence-gated set output is new, though most of its gain comes from richer fused scores.
- [Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding](../do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding/) (2026). Benchmark confirms earlier reports that LaBraM gains nothing on speech EEG; decoders sit far below same-corpus results; test-subject early stopping.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
