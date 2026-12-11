# Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition

Rui Liu, Hongyu Yuan, Guanglai Gao, Haizhou Li. Information Fusion, 2025 (arXiv preprint, January 2025). [doi:10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077) · [arXiv:2501.04038](https://arxiv.org/abs/2501.04038)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced TED speech (LRS3) | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Transcripts as correction targets | Text labels |  | ● Standard (Hypotheses-to-transcription pairs, as in earlier LLM correction.) |
| M03 Train / calibrate | LoRA on LLaMA-7B; Q-Former encoder; cross-entropy plus WER and CMD losses | Frozen recogniser; LoRA-tuned LLM with cross-entropy |  | ● Standard (No gradient estimator given for the Levenshtein-based WER loss (Eq. 11).) |
| M04 Use-time act | Voiced speech; babble at test | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Mouth video plus audio | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Segment-wise Q-Former, 1 s windows, 20 queries per modality | Frame features passed to the decoder |  | ● Standard (Segment-level Q-Former follows the speech-LLM work the paper cites (Sec. Related Work).) |
| M07 Runtime aids | LLaMA-7B corrects AV-HuBERT 10-best lists with audio and lip features | No LLM correction of hypotheses; LLM correction with one extra stream in 2 of 174 prior | 172 of 174 | ● Standard (Design new at publication (0 of 174 prior feed both streams); one test set, no repeated runs, loses to UADF at -10 and -5 dB.) |
| M08 Output | Text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 original test set; training pool re-split from training and test sets as written | Public split |  | ✕ Not reported (Whether test clips entered the 270 h training pool is not stated unambiguously (Sec. Dataset).) |
| M12 Evaluation | WER and WERR, clean and babble -10 to 5 dB; comparator columns from UADF Table 6 | Babble test, comparators rerun or matched |  | ✕ Not reported (Whether the copied AV-HuBERT and UADF columns share the authors' noisy files is not stated; no repeated runs.) |
| M13 Hardware & limits | No latency, memory or compute figures | Rarely reported |  | ✕ Not reported (A 7B LLM pass per utterance is not costed.) |

</details>

## Verdict

On the clean LRS3 test set the headline 1.10% WER after correction [[1]](#ref-1) was below the best earlier result trained on the 433 labelled LRS3 hours, Whisper-Flamingo's 1.0% when trained with noise as AVGER is, and its 0.76% at 1,759 hours [[2]](#ref-2), with [concurrent] Llama-AVSR at 0.95% [[3]](#ref-3); today LLM rescoring of N-best lists reaches 0.75% at 433 hours [[4]](#ref-4), and 0.65% is reported at 1,759 hours with synthesized multi-view data (0.68% on real data) [[5]](#ref-5). The changed component is the second pass (M07): an LLM corrects an audio-visual 10-best list while reading audio and lip features, which none of the 174 earlier audio-visual studies did (Appendix); its two precedents add acoustic evidence (UADF) or lip features alone (LipGER) [[6]](#ref-6), [[7]](#ref-7). It is standard, not ahead: it is shown on one test set with no repeated runs, it beats text-only correction of the same lists by 0.21 points on clean speech<!--calc-->, and at -10 and -5 dB it loses to UADF's training-free late fusion. The abstract's 24% is measured against AV-HuBERT though the paper defines WERR against GER (16.0% clean against GER), and holds for clean, 0 dB and 5 dB only; summed over the four noisy levels the cut is 8.2%, against 22.5% for UADF<!--calc-->. The training N-best lists probably come from an AV-HuBERT fine-tuned on those clips, the data section ambiguously says training and test sets were merged (p. 5), and the AV-HuBERT and UADF columns of Table 1 equal UADF's Table 6 cell for cell [[6]](#ref-6).

## Against the field, component by component

### M07 Second pass: LLM correction of N-best lists with audio and lip features

**Usual approach:** no LLM second pass in 172 of 174 earlier audio-visual speech recognition studies (Appendix). The other two add one stream: UADF fuses acoustic token probabilities into an LLM corrector for ASR, and in its audio-visual experiment replaces the LLM with AV-HuBERT late-fused with a lip reader [[6]](#ref-6); LipGER conditions an LLM corrector of audio-only lists on lip features [[7]](#ref-7).

**State of the art:** 0.75% clean WER at 433 hours from LLM rescoring of N-best lists with visual unit tokens (2026) [[4]](#ref-4), against 1.10% here. The only earlier LLM corrector with an LRS3 result, LipGER, reached 1.1% from a 1.2% audio-only first pass [[7]](#ref-7); on the same AV-HuBERT model the best earlier fusion was MSRL, 1.33% clean and 4.5% at 0 dB [[6]](#ref-6).

The correction wins where audio is usable and loses where it is not. Clean, at 0 dB and at 5 dB, AVGER gives 1.10%, 3.7% and 1.9% against MSRL's 1.33%, 4.5% and 2.3% (Table 1; UADF Table 6 [[6]](#ref-6)). At -10 dB it gives 29.1%, worse than UADF's 21.8% and worse than the 26.9% of the visual-only lip reader that UADF fuses; at -5 dB it gives 12.3% against UADF's 10.7%. The authors blame too little training data and call their explanation a guess (p. 7). The lip stream is ablated only on clean audio, where removing it costs 0.09 points, 1.10% to 1.19% (Table 2)<!--calc-->. LipGER is cited (p. 2) but not run, so what audio adds to lip conditioning is unmeasured. The design is new at publication (Appendix), but with one test set, no repeated runs and losses at the two lowest SNRs it does not beat the field. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced TED speech (LRS3) | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts as correction targets | Text labels | – | standard |
| M03 Training and adaptation | LoRA on LLaMA-7B; Q-Former encoder; cross-entropy plus WER and CMD losses | Frozen recogniser; LoRA-tuned LLM with cross-entropy | – | standard |
| M04 Use-time action | Voiced speech; babble at test | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | Segment-wise Q-Former, 1 s windows, 20 queries per modality | Frame features passed to the decoder | – | standard |
| M07 Lexicon and LM | LLaMA-7B corrects AV-HuBERT 10-best lists with audio and lip features | No LLM correction of hypotheses; LLM correction with one extra stream in 2 of 174 prior (172) | 0.75% clean WER, 433 h [[4]](#ref-4) | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 original test set; training pool re-split from training and test sets as written | Public split | – | not reported |
| M12 Evaluation | WER and WERR, clean and babble -10 to 5 dB; comparator columns from UADF Table 6 | Babble test, comparators rerun or matched | – | not reported |
| M13 Device and cost | No latency, memory or compute figures | Rarely reported | – | not reported |

## Where the claims outrun the evidence

- Training data (p. 5): "we combined the original training and test sets from LRS3", re-divided into 270 h and 1 h while keeping "the original 0.9h test set". The hours fit the 408 h pretraining and 30 h training-validation sets, so "test" is probably a slip; either way the training N-best lists probably come from an AV-HuBERT fine-tuned on those clips and are cleaner than test lists. The checkpoint is not named.
- Copied comparators. The AV-HuBERT and UADF columns of Table 1 equal UADF's Table 6, down to its -4.0% WERR at 5 dB [[6]](#ref-6). The paper says its noise configuration "is consistent with UADF" (p. 6), not that the noisy files are the same.
- "Outperforms current mainstream AVSR systems" (Abstract): one recogniser is corrected, and at -10 dB the reduction is 4.0% against UADF's 28.1% (Table 1).
- WERR baseline. Metrics defines WERR relative to GER (p. 6), but every WERR in Tables 1–3 is relative to AV-HuBERT (1.45% to 1.10% gives 24.1%).
- Generalization. The paper says LRS3 checkpoints were tested on other datasets (p. 5); Tables 1–4 hold no such result. The authors concede that LRS3 lacks diversity (Limitations, p. 8).
- The WER loss (Eq. 11) is a Levenshtein distance with no gradient estimator given; removing it moves clean WER from 1.10% to 1.25% (Table 2), 0.15 points with no repeated runs<!--calc-->.

## What the field needs next

- M07: LipGER, UADF and AVGER on identical N-best lists and noisy files, with a no-lip ablation at -10 and -5 dB and oracle list WER.
- M11: train on N-best lists from a first pass that did not see the training clips (p. 5).
- M12: repeat the clean comparison with several seeds, since the 0.21-point lead over text-only correction is the central claim<!--calc-->.

## Questions for the authors

- Did the 270 h training pool contain LRS3 test clips, or does "test" in Sec. Dataset stand for the pretraining split?
- Which AV-HuBERT checkpoint produced the N-best lists, and was it fine-tuned on the clips used to train AVGER?
- Were AV-HuBERT and UADF rerun on your noisy files, or taken from UADF's Table 6?
- How is the WER loss of Eq. 11 differentiated?

## Appendix: literature search

- Setting, the same for every count: audio-visual speech recognition systems, LRS3 the shared benchmark. Target first public 2025-01 (arXiv v1); prior before 2024-07, [concurrent] 2024-07 to 2025-07, [later] after 2025-07.
- M07, avsr-llm-nbest-rescoring (topic table, appended). Inclusion rule: audio-visual speech recognition systems whose study record names audio-visual speech recognition, each labelled by the second pass it applies to recogniser output (none or an external language model; an LLM correcting one N-best list with acoustic features, lip features or both; decision-level fusion of separate recognisers without an LLM; an LLM composing separate audio and visual lists). End-to-end LLM decoders are not second passes; related-work mentions do not count; versions merged by title. Slot-filled for M07: 119 unique studies; pattern match 349 unique studies; the target and 27 non-decoder records excluded, 321 included: 174 prior, 32 [concurrent], 64 [later], 51 date unresolved (year-only 2024 or 2025). Prior design labels: no LLM correction of recogniser hypotheses 172 (keyword absence in the main text, including two decision-level fusions of separate recognisers); LLM correction with acoustic token fusion 1 [[6]](#ref-6); LLM correction of an audio-only list with lip features 1 [[7]](#ref-7); both streams fed to an LLM corrector 0. [Concurrent]: 0 of 32 apply an LLM to recogniser hypotheses. [Later] (64): LLM composition of separate audio and visual lists 2, LLM rescoring with visual unit tokens 1 [[4]](#ref-4), LLM named, not classified further 3. Whole-collection keyword search (generative error correction, or an LLM within one sentence of N-best): 33 records; before 2024-07 only UADF and LipGER are audio-visual or lip-conditioned correctors. Known-item recall 1.0 (2 of 2). Read: [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2) (prior); [[4]](#ref-4), [[5]](#ref-5) (state of the art).
- Standing: clean LRS3 original test set, WER, beam-1 Whisper-Flamingo trained with noise (1.0% at 433 h) and without (0.76% at 1,759 h) (Table 3) [[2]](#ref-2); [concurrent] Llama-AVSR [[3]](#ref-3); later results at the same two training sizes [[4]](#ref-4), [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, R., Yuan, H., Gao, G., Li, H. “Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition.” *Information Fusion*, 2025, 120, 103077. doi:[10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077). arXiv:[2501.04038](https://arxiv.org/abs/2501.04038). Values from arXiv v1 (3 Jan 2025), which lists three authors; the journal version adds Guanglai Gao. [wiki: arxiv-2501.04038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04038/article.md)
2. <a id="ref-2"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024. doi:[10.21437/interspeech.2024-322](https://doi.org/10.21437/interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; values from arXiv:2406.10082v3 (2024-11-19), Table 3, beam 1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md)
3. <a id="ref-3"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1–5. doi:[10.1109/icassp49660.2025.10889251](https://doi.org/10.1109/icassp49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Llama-AVSR; Table 1 and Sec. 4. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md)
4. <a id="ref-4"></a>Su, F., Li, C., Liu, J., Ju, W., Suo, H., Li, M. “Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement.” *Interspeech*, 2026, 7506–7510. doi:[10.21437/Interspeech.2026-1277](https://doi.org/10.21437/Interspeech.2026-1277). arXiv:[2603.03811](https://arxiv.org/abs/2603.03811). Later; Table 1 and Sec. 3.3.1. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-llm-based-audio-visual-speech-recognition-with-sparse-modality-alignment-and-visual-unit-guid) [wiki: arxiv-2603.03811](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03811/article.md) [wiki: arxiv-2603-03811-sparseavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-03811-sparseavsr/article.md)
5. <a id="ref-5"></a>Su, F., Li, C., Li, M., Liu, J. “M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2606.05763](https://arxiv.org/abs/2606.05763). Later; values from v2, Table III. [later] [wiki: arxiv-2606.05763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.05763/article.md) [wiki: arxiv-2606-05763-m2savsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-05763-m2savsr/article.md)
6. <a id="ref-6"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Prior; Table 6 supplies the AV-HuBERT and UADF columns of the target Table 1. [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
7. <a id="ref-7"></a>Ghosh, S., Kumar, S., Seth, A., Chiniya, P., Tyagi, U., Duraiswami, R., et al. “LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition.” *Interspeech*, 2024, 1920–1924. doi:[10.21437/interspeech.2024-1918](https://doi.org/10.21437/interspeech.2024-1918). arXiv:[2406.04432](https://arxiv.org/abs/2406.04432). Prior (arXiv v1, June 2024). [wiki: isca-ghosh24b-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b-lipger/article.md) [wiki: in24-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-lipger/article.md) [wiki: isca-ghosh24b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b_interspeech/article.md)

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

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
