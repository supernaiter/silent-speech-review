# VALLR: Visual ASR Language Model for Lip Reading

Marshall Thomas, Edward Fish, Richard Bowden. ICCV 2025. [doi:10.1109/ICCV51701.2025.00273](https://doi.org/10.1109/ICCV51701.2025.00273) [arXiv:2503.21408](https://arxiv.org/abs/2503.21408)

## Verdict

VALLR [[1]](#ref-1) changes M06 and M07, both standard: Shillingford et al. [[2]](#ref-2) and Peymanfard et al. [[3]](#ref-3) decoded visual phonetic units to words with a separate text stage, the latter trained on CMU-converted text as VALLR's LLM is. New is a LoRA-tuned Llama 3.2 in that role, which none of 4,906 prior ledger studies applies to phoneme strings (Appendix). The 18.7% LRS3 WER at 30 labelled hours would beat USR 2.0 [[4]](#ref-4) [later] by 5.0 points at equal labelled hours (inference), yet more video has "a negligible effect after 30 hours" (Sec. 5.1): the gain sits in the language stage, unchecked against the TED transcripts of the LRS3 test set (Sec. 4.1). The LRS2 state-of-the-art claim fails on Table 3 (20.8% against 15.4% for USR [[5]](#ref-5)), and no spread is reported.

## Against the field, component by component

### M06 Processing: phoneme CTC intermediate decoded by a separate model

**Usual approach:** Of 375 sentence-level lip-reading studies before 2024-09, 167 name CTC and 151 an attention sequence-to-sequence decoder from video to text (mentions, pattern match, Appendix); 13 name a phoneme- or viseme-to-word stage, 7 of them decoders built that way. VALLR passes CTC phonemes (39 plus blank, Sec. 3.4) to an LLM.

**State of the art:** Teng et al. [[6]](#ref-6) [concurrent] (2025), a phoneme recognizer with an NLLB reconstruction model, report 20.3% on LRS3 and 16.0% on LRS2; the best public-data LRS3 visual-only WER is 17.6% for USR 2.0 Huge (2026, Table 2), with no phoneme stage.

Shillingford et al. separated "phoneme prediction and word decoding" (Sec. 1); Fenghour et al. [[7]](#ref-7) scored viseme-to-word candidates with a pre-trained GPT (Sec. III); VSP-LLM [[8]](#ref-8) feeds an LLM continuous "phoneme-level representations". VALLR's control is Table 6: 18.7% against 25.6% for a ViT-plus-LLM end-to-end model on the same data, 27% relative (inference), LRS3 only, no spread. Stage 1 has no reported phoneme error rate (Fig. 5). Verdict: standard; the decomposition has read priors and the LLM swap is shown once.

### M07 Language: LLM fine-tuned on text-derived phonemes

**Usual approach:** Before 2024-09, 64 of the 375 studies name a neural language model at decoding, 29 an n-gram model and 19 a WFST (pattern match, Appendix), scoring words jointly with the visual model. VALLR fine-tunes Llama 3.2-3B with LoRA on WikiText converted with the CMU dictionary (Sec. 4.1), "independently" of the visual model (Sec. 3.6), so it is not trained on visual-stage errors.

**State of the art:** USR 2.0 Huge [[4]](#ref-4) [later] (2026) reaches 17.6% on LRS3 with no external language model, 1.1 points below VALLR (inference).

Peymanfard et al. built the second stage the same way, "the CMU dictionary" on OpenSubtitles (Sec. III-B). Across all signal types, 4 [concurrent] studies and no prior one apply an LLM to phoneme strings (Appendix). Table 5: 22.8% with Llama 3.2-1B, 18.7% with 3B. The authors concede failures on homophones (Sec. 5) and unseen names (Supplementary Sec. 8.2). Verdict: standard; the text-trained second stage has a read prior.

### M12 Evaluation: LRS3 at 30 labelled hours

**Usual approach:** Of 128 LRS3 studies before 2024-09, 37 name a low-resource or 30-hour labelled setting and 35 tabulate labelled and unlabelled hours (pattern match, Appendix); VSP-LLM reports 29.8% with 30 labelled and 1,759 unlabelled hours (Table 1). VALLR gives one number per system.

**State of the art:** At 30 labelled hours, USR [concurrent] (2024) reports 26.9% and USR 2.0 Large [later] (2026) 23.7%, both adding 1,326 unlabelled VoxCeleb2 hours; VALLR's 18.7% without unlabelled video would lead by 8.2 and 5.0 points (inference).

No ablation in Secs. 5-5.1 explains this lead. The hours count omits the LLM's pre-training text and the ViT initialization (not stated, Sec. 3.2). LRS3 comes from TED talks (Sec. 4.1), whose transcripts are public web text (inference). VALLR trails USR on BBC-sourced LRS2 (20.8% against 15.4%, Table 3) but leads USR's 21.5% on LRS3 (Table 2), the reverse of USR's ordering, consistent with a language prior favouring TED text (inference). Verdict: standard as a protocol.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced BBC and TED video | Voiced speech | – | standard |
| M02 Training-only supervision | Phonemes from transcripts (CMU) | Text labels | – | standard |
| M03 Training and adaptation | 28 h / 30 h; LLM LoRA on WikiText | Supervised training | – | not reported |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Face crops, RGB | RGB face video | – | standard |
| M06 Processing and decoding | Phoneme CTC, then a separate LLM | CTC; of 375 prior (pattern match 167) | [[6]](#ref-6) 20.3% [concurrent]; [[4]](#ref-4) 17.6% [later] | standard |
| M07 Lexicon and LM | Llama 3.2-3B, LoRA, CMU WikiText | Neural LM; of 375 prior (pattern match 64) | [[4]](#ref-4) 17.6%, no LM [later] | standard |
| M08 Output | Sentence text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS2/LRS3 test | Public test splits | – | not reported |
| M12 Evaluation | One WER per system; no spread | 30-hour setting; of 128 prior (pattern match 37) | [[4]](#ref-4) 23.7% at 30 h [later] | standard |
| M13 Device and cost | No cost or latency | Mostly not reported | – | standard |

## Where the claims outrun the evidence

- The abstract claims state of the art on LRS2; Table 3 lists USR 15.4% and Auto-AVSR 14.6% against 20.8%.
- "99.4%" less labelled video (Abstract): against USR's 433 labelled hours (Table 2) the reduction is 93.1% (inference); 99.4% matches the Sub-Word row's 2,676 + 2,676 hours (Table 2, inference), a 30.7% system.
- Conflicts: the Table 2 caption gives 22.1% for the 18.7% row; GPT-2 is 33.9% in Table 5 and 23.9% in Sec. 5.1; Sec. 1 claims 38 phoneme classes, Sec. 3.4 39 plus blank. The conclusion's 6.8 points equal the Whisper row (25.5% minus 18.7%), and its 3.5 points match no LRS2 row (Sec. 6, inference).
- "No self-supervised pre-training" (Fig. 1) concerns video only; "robust speaker invariance" (Abstract) has no speaker-held-out test (Sec. 4.1).

## What the field needs next

- M11, M07: an overlap check between LRS3 test transcripts and the LLM's text.
- M06: stage-1 phoneme error rate, an oracle with true phonemes, and a WFST decoder on the same posteriors.
- M07: the LLM trained on the visual model's predicted phonemes against text-derived ones.
- M12: seeds, and a USR-style baseline on the same 30 hours.

## Questions for the authors

- Which weights initialize the ViT?
- What masking rate was applied to the LLM's training phonemes?
- Which test partition, normalization and decoding settings produced 18.7% and 20.8%?
- Was overlap between LRS3 test sentences and Llama 3.2 text checked?
- How many seeds lie behind each number?

## Appendix: literature search

- M06 sentence-lipreading-sequence-objective (published table, appended). Inclusion rule: sentence-level lip reading, VSR or AVSR studies classified by sequence objective; designs added: phoneme CTC targets, a phoneme- or viseme-to-word second stage, an LLM decoder. Ledger: slot-filled 7,345 unique studies; pattern match 633 unique studies (632 without the target). Dated against 2025-03: prior 375, [concurrent] 62, [later] 101, date unresolved 94. Prior counts (pattern match, mentions): CTC 167, attention sequence-to-sequence 151, HMM 136, hybrid CTC/attention 72, phoneme CTC 15, phoneme- or viseme-to-word stage 13 (7 decoders with the design, among them [[2]](#ref-2), [[7]](#ref-7) and [[3]](#ref-3)), WFST 19, LLM-decoder pattern 4. [Concurrent]: phoneme-to-word stage 1 ([[6]](#ref-6)), LLM-decoder pattern 14. Read in full: [[2]](#ref-2), [[7]](#ref-7), [[3]](#ref-3), [[8]](#ref-8), [[6]](#ref-6). Known-item recall 1.0.
- Counterexample search for an LLM applied to phoneme strings, all signal types: 7,387 unique studies, prior 4,906, [concurrent] 171; hits prior 0, [concurrent] 4, [later] 9.
- M07 use-time-language-model-visual-speech (published table, appended). Inclusion rule: the same sentence-level population, classified by use-time language information. Ledger: slot-filled 119; pattern match 633 unique studies. Prior counts (pattern match, mentions): neural language model 64, n-gram 29, WFST 19, explicit no external model 13. Read in full: [[3]](#ref-3), [[7]](#ref-7), [[4]](#ref-4). Known-item recall 1.0.
- M12 lrs3-visual-only-wer (published table, appended). Inclusion rule: visual-only WER on the LRS3 test set, any training regime. Ledger: slot-filled 6,960; pattern match 258 unique studies (257 without the target). Dated: prior 128, [concurrent] 45, [later] 59, date unresolved 25. Prior counts (pattern match, mentions): low-resource or 30-hour labelled setting 37, spread terms 37, labelled and unlabelled hours 35, contamination or test overlap 4. Read in full: [[8]](#ref-8), [[5]](#ref-5), [[4]](#ref-4), [[2]](#ref-2). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [vallr-visual-asr-language-model-for-lip-reading.bib](vallr-visual-asr-language-model-for-lip-reading.bib).

1. <a id="ref-1"></a>Thomas, M., Fish, E., Bowden, R. “VALLR: Visual ASR Language Model for Lip Reading.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025, 2846-2856. doi:[10.1109/ICCV51701.2025.00273](https://doi.org/10.1109/ICCV51701.2025.00273). arXiv:[2503.21408](https://arxiv.org/abs/2503.21408). [wiki: arxiv-2503.21408](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21408/article.md) [wiki: iccv25-thomas_vallr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-thomas_vallr/article.md)
2. <a id="ref-2"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Prior; phoneme CTC with lexicon and language-model FST decoding. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
3. <a id="ref-3"></a>Peymanfard, J., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Lip reading using external viseme decoding.” *International Conference on Machine Vision and Image Processing (MVIP)*, 2022. doi:[10.1109/MVIP53647.2022.9738749](https://doi.org/10.1109/MVIP53647.2022.9738749). arXiv:[2104.04784](https://arxiv.org/abs/2104.04784). Prior; viseme-to-character model trained on external text converted with the CMU dictionary. [wiki: arxiv-2104.04784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.04784/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). LRS3 low-resource (30 labelled hours) VSR WER. [concurrent] [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
6. <a id="ref-6"></a>Teng, M. K. K., Zhang, H., Saitoh, T. “Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026. doi:[10.1109/ICASSP55912.2026.11462334](https://doi.org/10.1109/ICASSP55912.2026.11462334). arXiv:[2507.18863](https://arxiv.org/abs/2507.18863). [concurrent] [wiki: arxiv-2507.18863](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.18863/article.md)
7. <a id="ref-7"></a>Fenghour, S., Chen, D., Guo, K., Xiao, P. “Lip Reading Sentences Using Deep Learning With Only Visual Cues.” *IEEE Access*, 2020, 8, 215516-215530. doi:[10.1109/ACCESS.2020.3040906](https://doi.org/10.1109/ACCESS.2020.3040906). Prior; viseme-to-word conversion scored with a pre-trained GPT. [wiki: doi-10.1109-access.2020.3040906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.3040906/article.md)
8. <a id="ref-8"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024. arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Prior; LLM decoder on continuous visual features. [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
