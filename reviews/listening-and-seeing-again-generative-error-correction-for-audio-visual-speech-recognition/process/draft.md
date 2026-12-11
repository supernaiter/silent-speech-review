# Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition

Rui Liu, Hongyu Yuan, Guanglai Gao, Haizhou Li. Information Fusion, 2025 (arXiv preprint, January 2025). [doi:10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077) · [arXiv:2501.04038](https://arxiv.org/abs/2501.04038)

## Verdict

On the clean LRS3 test set the headline 1.10% WER after correction [[1]](#ref-1) was level with the best earlier audio-visual result trained on the 433 labelled LRS3 hours, Whisper-Flamingo's 1.1%, and behind the 0.76% it reached with 1,759 hours [[2]](#ref-2); today LLM rescoring of N-best lists reaches 0.75% at 433 hours [[3]](#ref-3) and the best result is 0.65% at 1,759 hours [[4]](#ref-4). The changed component is the second pass (M07): an LLM corrects an audio-visual 10-best list while reading audio and lip features, which none of the 174 earlier audio-visual studies did (Appendix); its two precedents add acoustic evidence (UADF) or lip features alone (LipGER) [[5]](#ref-5), [[6]](#ref-6). It is standard, not ahead: it is shown on one test set with no repeated runs, it beats text-only correction of the same lists by 0.21 points on clean speech<!--calc-->, and at -10 and -5 dB it loses to UADF's training-free late fusion. The abstract's 24% WER reduction holds for clean, 0 dB and 5 dB only; over the four noisy levels the cut is 7.8% relative, against 22.7% for UADF<!--calc-->. As written, the training pool merges the LRS3 training and test sets (p. 5), and the AV-HuBERT and UADF columns of Table 1 equal UADF's Table 6 cell for cell [[5]](#ref-5).

## Against the field, component by component

### M07 Second pass: LLM correction of N-best lists with audio and lip features

**Usual approach:** no LLM second pass in 172 of 174 earlier audio-visual speech recognition studies (Appendix). The other two add one stream: UADF fuses acoustic token probabilities into an LLM corrector for ASR, and in its audio-visual experiment replaces the LLM with AV-HuBERT late-fused with a lip reader [[5]](#ref-5); LipGER conditions an LLM corrector of audio-only lists on lip features [[6]](#ref-6). AVGER gives LLaMA-7B both streams, re-encoded by a segment-wise Q-Former, with the AV-HuBERT 10-best list.

**State of the art:** 0.75% clean WER at 433 hours from LLM rescoring of N-best lists with visual unit tokens (2026) [[3]](#ref-3), against 1.10% here. At publication no earlier LLM corrector reported an LRS3 audio-visual result; the best earlier fusion on the same AV-HuBERT model was MSRL, at 1.33% clean and 4.5% at 0 dB [[5]](#ref-5).

The correction wins where audio is usable and loses where it is not. Clean, at 0 dB and at 5 dB, AVGER gives 1.10%, 3.7% and 1.9% against MSRL's 1.33%, 4.5% and 2.3% (Table 1; UADF Table 6 [[5]](#ref-5)). At -10 dB it gives 29.1%, worse than UADF's 21.8% and worse than the 26.9% of the visual-only lip reader that UADF fuses, so the corrector does not recover what the lip video alone carries; at -5 dB it gives 12.3% against UADF's 10.7%. The authors blame too little training data and call their explanation a guess (p. 7). The lip stream is ablated only on clean audio, where removing it costs 0.09 points, 1.10% to 1.19% (Table 2)<!--calc-->. LipGER is cited (p. 2) but not run, so what audio adds to lip conditioning is unmeasured. The design is new at publication (Appendix), but with one test set, no repeated runs and losses at the two lowest SNRs it does not beat the field. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced TED speech (LRS3) | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts as correction targets | Text labels | – | standard |
| M03 Training and adaptation | LoRA on LLaMA-7B; Q-Former encoder; cross-entropy plus WER and CMD losses | Frozen recogniser; LoRA-tuned LLM with cross-entropy | – | standard |
| M04 Use-time action | Voiced speech; babble at test | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | Segment-wise Q-Former, 1 s windows, 20 queries per modality | Frame features passed to the decoder | – | standard |
| M07 Lexicon and LM | LLaMA-7B corrects AV-HuBERT 10-best lists with audio and lip features | No LLM correction of hypotheses; LLM correction with one extra stream in 2 of 174 prior (172) | 0.75% clean WER, 433 h [[3]](#ref-3) | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 original test set; training pool re-split from training and test sets as written | Public split | – | not reported |
| M12 Evaluation | WER and WERR, clean and babble -10 to 5 dB; comparator columns from UADF Table 6 | Babble test, comparators rerun or matched | – | standard |
| M13 Device and cost | No latency, memory or compute figures | Rarely reported | – | not reported |

## Where the claims outrun the evidence

- Training and test overlap as written (p. 5): "we combined the original training and test sets from LRS3", re-divided into 270 h of training and 1 h of validation, keeping "the original 0.9h test set". If "test" means the pretraining split, the training N-best lists probably still come from an AV-HuBERT fine-tuned on those clips, and so are cleaner than test lists; the checkpoint is not named.
- Copied comparators. The AV-HuBERT and UADF columns of Table 1 equal UADF's Table 6, down to its -4.0% WERR at 5 dB [[5]](#ref-5). The paper says its noise configuration "is consistent with UADF" (p. 6), not that the noisy files are the same.
- "Outperforms current mainstream AVSR systems" (Abstract): one recogniser is corrected, and at -10 dB the reduction is 4.0% against UADF's 28.1% (Table 1).
- Generalization. The paper says LRS3 checkpoints were tested on other datasets (p. 5); Tables 1–4 hold no such result. The authors concede that LRS3 lacks diversity (Limitations, p. 8).
- The WER loss (Eq. 11) is a Levenshtein distance with no gradient estimator given; removing it moves clean WER from 1.10% to 1.25% (Table 2), 0.15 points with no repeated runs<!--calc-->.

## What the field needs next

- M07: LipGER, UADF and AVGER on identical N-best lists and noisy files, with a no-lip ablation at -10 and -5 dB and the oracle WER of each list.
- M11: retrain on a split with no LRS3 test clip in the training pool and N-best lists from a first pass that did not see the training clips.
- M12: repeat the clean comparison with several seeds, since the 0.21-point lead over text-only correction is the central claim<!--calc-->.

## Questions for the authors

- Did the 270 h training pool contain LRS3 test clips, or does "test" in Sec. Dataset stand for the pretraining split?
- Which AV-HuBERT checkpoint produced the N-best lists, and was it fine-tuned on the clips used to train AVGER?
- Were AV-HuBERT and UADF rerun on your noisy files, or taken from UADF's Table 6?
- How is the WER loss of Eq. 11 differentiated?
- Which other datasets were used for the generalization test, and with what results?

## Appendix: literature search

- Setting, the same for every count: audio-visual speech recognition systems, LRS3 the shared benchmark. Target first public 2025-01 (arXiv v1); prior before 2024-07, [concurrent] 2024-07 to 2025-07, [later] after 2025-07.
- M07, avsr-llm-nbest-rescoring (topic table, appended). Inclusion rule: audio-visual speech recognition systems whose study record names audio-visual speech recognition, each labelled by the second pass it applies to recogniser output (none or an external language model; an LLM correcting one N-best list with acoustic features, lip features or both; decision-level fusion of separate recognisers without an LLM; an LLM composing separate audio and visual lists). End-to-end LLM decoders are not second passes; related-work mentions do not count; versions merged by title. Slot-filled for M07: 119 unique studies; pattern match 349 unique studies; the target and 27 non-decoder records excluded, 321 included: 174 prior, 32 [concurrent], 64 [later], 51 date unresolved (year-only 2024 or 2025). Prior design labels: no LLM correction of recogniser hypotheses 172 (keyword absence in the main text, including two decision-level fusions of separate recognisers); LLM correction with acoustic token fusion 1 [[5]](#ref-5); LLM correction of an audio-only list with lip features 1 [[6]](#ref-6); both streams fed to an LLM corrector 0. [Concurrent]: 0 of 32 apply an LLM to recogniser hypotheses. [Later] (64): LLM composition of separate audio and visual lists 2, LLM rescoring with visual unit tokens 1 [[3]](#ref-3), LLM named, not classified further 3. Whole-collection keyword search (generative error correction, or an LLM within one sentence of N-best): 33 records; before 2024-07 only UADF and LipGER are audio-visual or lip-conditioned correctors. Known-item recall 1.0 (2 of 2). Read: [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2) (prior); [[3]](#ref-3), [[4]](#ref-4) (state of the art).
- Standing: clean LRS3 original test set, WER, beam-1 Whisper-Flamingo at 433 and 1,759 labelled hours (Table 3) [[2]](#ref-2); later results at the same two training sizes [[3]](#ref-3), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [listening-and-seeing-again-generative-error-correction-for-audio-visual-speech-recognition.bib](listening-and-seeing-again-generative-error-correction-for-audio-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Liu, R., Yuan, H., Gao, G., Li, H. “Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition.” *Information Fusion*, 2025, 120, 103077. doi:[10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077). arXiv:[2501.04038](https://arxiv.org/abs/2501.04038). Values from arXiv v1 (3 Jan 2025), which lists three authors; the journal version adds Guanglai Gao. [wiki: arxiv-2501.04038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04038/article.md)
2. <a id="ref-2"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024. doi:[10.21437/interspeech.2024-322](https://doi.org/10.21437/interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; values from arXiv:2406.10082v3 (2024-11-19), Table 3, beam 1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md)
3. <a id="ref-3"></a>Su, F., Li, C., Liu, J., Ju, W., Suo, H., Li, M. “Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement.” *Interspeech*, 2026, 7506–7510. doi:[10.21437/Interspeech.2026-1277](https://doi.org/10.21437/Interspeech.2026-1277). arXiv:[2603.03811](https://arxiv.org/abs/2603.03811). Later; Table 1 and Sec. 3.3.1. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-llm-based-audio-visual-speech-recognition-with-sparse-modality-alignment-and-visual-unit-guid) [wiki: arxiv-2603.03811](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03811/article.md) [wiki: arxiv-2603-03811-sparseavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-03811-sparseavsr/article.md)
4. <a id="ref-4"></a>Su, F., Li, C., Li, M., Liu, J. “M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2606.05763](https://arxiv.org/abs/2606.05763). Later; values from v2, Table III. [later] [wiki: arxiv-2606.05763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.05763/article.md) [wiki: arxiv-2606-05763-m2savsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-05763-m2savsr/article.md)
5. <a id="ref-5"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Prior; Table 6 supplies the AV-HuBERT and UADF columns of the target Table 1. [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
6. <a id="ref-6"></a>Ghosh, S., Kumar, S., Seth, A., Chiniya, P., Tyagi, U., Duraiswami, R., et al. “LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition.” *Interspeech*, 2024, 1920–1924. doi:[10.21437/interspeech.2024-1918](https://doi.org/10.21437/interspeech.2024-1918). arXiv:[2406.04432](https://arxiv.org/abs/2406.04432). Prior (arXiv v1, June 2024). [wiki: isca-ghosh24b-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b-lipger/article.md) [wiki: in24-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-lipger/article.md) [wiki: isca-ghosh24b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b_interspeech/article.md)
