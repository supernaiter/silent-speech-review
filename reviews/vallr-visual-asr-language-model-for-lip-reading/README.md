# VALLR: Visual ASR Language Model for Lip Reading

Marshall Thomas, Edward Fish, Richard Bowden. ICCV 2025. [doi:10.1109/ICCV51701.2025.00273](https://doi.org/10.1109/ICCV51701.2025.00273) [arXiv:2503.21408](https://arxiv.org/abs/2503.21408)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced BBC and TED video | Voiced speech |  | ● Standard (LRS2/LRS3 lineage.) |
| M02 Teacher signal | Phonemes from transcripts (CMU) | Text labels |  | ● Standard (As in [@shillingford2018].) |
| M03 Train / calibrate | ViT initialization not stated | Supervised training |  | ✕ Not reported (Sec. 3.2.) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Face crops, RGB | RGB face video |  | ● Standard (Unchanged.) |
| M06 Decoding | Phoneme CTC, then a separate LLM | CTC mentioned; of 375 prior | 167 of 375 | ● Standard (Priors read [@shillingford2018] [@peymanfard2021external] [@fenghour2020lipreading].) |
| M07 Runtime aids | Llama 3.2-3B, LoRA, CMU WikiText | Neural LM mentioned; of 375 prior | 64 of 375 | ● Standard (Effect on one dataset, no seeds.) |
| M08 Output | Sentence text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline.) |
| M11 Eval reference | No overlap check against LLM text | Public test splits |  | ✕ Not reported (LRS3 is TED (Sec. 4.1).) |
| M12 Evaluation | One WER per system; no spread | No spread; of 128 prior | 91 of 128 | ● Standard (Lead at 30 h unexplained.) |
| M13 Hardware & limits | No cost or latency | Mostly not reported |  | ● Standard (Unchanged.) |

</details>

## Verdict

VALLR [[1]](#ref-1) changes M06 and M07, both standard: Shillingford et al. [[2]](#ref-2) and Peymanfard et al. [[3]](#ref-3) decoded visual phonetic units to words with a separate text stage, the latter trained on CMU-converted text as VALLR's LLM is, and Fenghour et al. [[4]](#ref-4) scored viseme-derived words with a pre-trained GPT; new is a generative LLM fine-tuned to map phoneme strings to sentences, which no prior study in the Appendix does. The 18.7% LRS3 WER at 30 labelled hours would beat USR 2.0 [[5]](#ref-5) [later] by 5.0 points at equal labelled hours but with no unlabelled video (inference); more video has "a negligible effect after 30 hours" (Sec. 5.1), so the remaining lever is the language stage (inference), unchecked against the TED transcripts of the LRS3 test set. The abstract's LRS2 state-of-the-art claim fails on Table 3 (20.8% against 15.4% for USR [[6]](#ref-6) [concurrent]), and no spread is reported.

## Against the field, component by component

### M06 Processing: phoneme CTC intermediate decoded by a separate model

**Usual approach:** Of 375 sentence-level lip-reading studies before 2024-09, 167 mention CTC and 151 attention sequence-to-sequence (pattern match, mentions incl. surveys, Appendix); 13 mention a phoneme- or viseme-to-word stage, 7 of them decoders built that way. VALLR feeds CTC phonemes to an LLM.

**State of the art:** Teng et al. [[7]](#ref-7) [concurrent] (2025 preprint) reach 17.3% on LRS3 and 17.1% on LRS2 with a video-only phoneme front end and NLLB, trained on the full 438 h / 223 h sets with a front end initialized from Auto-AVSR (Table 1, Sec. 3). The best public-data LRS3 result is SynthVSR [[8]](#ref-8) (2023), 16.9% with a language model and synthetic video.

Shillingford et al. separated "phoneme prediction and word decoding" (Sec. 1); VSP-LLM [[9]](#ref-9) feeds an LLM continuous "phoneme-level representations". VALLR's Table 6 isolates the intermediate: 18.7% against 25.6% for a ViT-plus-LLM end-to-end model on the same data, 27% relative (inference), LRS3 only, no spread. Verdict: standard; the decomposition has read priors.

### M07 Language: LLM fine-tuned on text-derived phonemes

**Usual approach:** Before 2024-09, 64 of the 375 studies mention a neural language model at decoding, 29 an n-gram model and 19 a WFST (pattern match, Appendix). VALLR fine-tunes Llama 3.2-3B with LoRA on CMU-converted WikiText (Sec. 4.1), "independently" of the visual model (Sec. 3.6), so it is not trained on visual-stage errors.

**State of the art:** USR 2.0 Huge [later] (2026) reaches 17.6% on LRS3 with no external language model, from LRS2 and LRS3 labels and about 2500 hours of data in total.

Peymanfard et al. used "the CMU dictionary" on OpenSubtitles (Sec. III-B); Fenghour et al. [[10]](#ref-10) chose words "using perplexity analysis with a pre-trained autoregressive language model". Table 5: 22.8% with Llama 3.2-1B, 18.7% with 3B. The authors concede homophone and unseen-name failures (Sec. 5, Supp. 8.2). Verdict: standard; the generative-LLM stage has no prior (Appendix) but is shown on one dataset, without seeds or a non-LLM second stage on the same phonemes.

### M12 Evaluation: LRS3 at 30 labelled hours

**Usual approach:** One WER per system without spread: of 128 LRS3 studies before 2024-09, at most 37 mention a spread term (pattern match, Appendix). VALLR follows it.

**State of the art:** At 30 labelled hours, USR (2024) reports 26.9% and USR 2.0 Large (2026, Table 2) 23.7%, both with the rest of LRS3 and 1,326 h of VoxCeleb2 unlabelled (Sec. 4.2); VALLR's 18.7% would lead by 8.2 and 5.0 points (inference).

Secs. 5-5.1 isolate the intermediate (Table 6) and LLM size (Table 5), not the LLM's pre-training text against the test domain. The hours count omits that text and the ViT initialization (Sec. 3.2). LRS3 comes from TED talks (Sec. 4.1), whose transcripts are public web text (inference). VALLR trails USR on LRS2 (20.8% against 16.0% without an LM, USR Table 6) but leads its 21.5% with an LM on LRS3, the reverse of USR's ordering (inference: a prior favouring TED text would do this). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced BBC and TED video | Voiced speech | – | standard |
| M02 Training-only supervision | Phonemes from transcripts (CMU) | Text labels | – | standard |
| M03 Training and adaptation | ViT initialization not stated | Supervised training | – | not reported |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Face crops, RGB | RGB face video | – | standard |
| M06 Processing and decoding | Phoneme CTC, then a separate LLM | CTC mentioned; of 375 prior (pattern match 167) | [[7]](#ref-7) 17.3%, full LRS3 [concurrent]; [[8]](#ref-8) 16.9%, public data, LM | standard |
| M07 Lexicon and LM | Llama 3.2-3B, LoRA, CMU WikiText | Neural LM mentioned; of 375 prior (pattern match 64) | [[5]](#ref-5) 17.6%, no LM, ~2,500 h [later] | standard |
| M08 Output | Sentence text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | No overlap check against LLM text | Public test splits | – | not reported |
| M12 Evaluation | One WER per system; no spread | No spread; of 128 prior (pattern match 91) | [[5]](#ref-5) 23.7% at 30 h + unlabelled [later] | standard |
| M13 Device and cost | No cost or latency | Mostly not reported | – | standard |

## Where the claims outrun the evidence

- The Table 3 caption calls the LRS2 result "competitive"; the abstract still claims state of the art, where Table 3 lists USR 15.4% and Auto-AVSR 14.6% against 20.8%.
- "99.4%" less labelled video (Abstract): against USR's 433 labelled hours (Table 2) it is 93.1% (inference); 99.4% matches the Sub-Word row's 2,676 + 2,676 hours (Table 2, inference), a 30.7% system.
- Conflicts: the Table 2 caption gives 22.1% for the 18.7% row; GPT-2 is 33.9% in Table 5 and 23.9% in Sec. 5.1; Sec. 1 claims 38 phoneme classes, Sec. 3.4 39 plus blank. The conclusion's 6.8 points equal the Whisper row (25.5% minus 18.7%); its 3.5 match no LRS2 row (Sec. 6, inference).
- The claimed "robust speaker invariance" (Abstract) has no speaker-held-out test (Sec. 4.1).

## What the field needs next

- M11, M07: an overlap check between LRS3 test transcripts and the LLM's text.
- M06: stage-1 phoneme error rate, an oracle with true phonemes, and a WFST decoder on the same posteriors.
- M07: on VALLR's set-up, text-derived against noise-augmented [[7]](#ref-7) and predicted phonemes [[11]](#ref-11) [later].
- M12: seeds, and a USR-style baseline on the same 30 hours.

## Questions for the authors

- Which weights initialize the ViT?
- What masking rate was applied to the LLM's training phonemes?
- Which test partition, normalization and decoding settings produced 18.7% and 20.8%?
- Was overlap between LRS3 test sentences and Llama 3.2 text checked?
- How many seeds lie behind each number?

## Appendix: literature search

- M06 sentence-lipreading-sequence-objective (published table, appended). Inclusion rule: sentence-level lip reading, VSR or AVSR studies classified by sequence objective; designs added: phoneme CTC targets, a phoneme- or viseme-to-word second stage, an LLM decoder. Ledger: slot-filled 7,345 unique studies; pattern match 633 unique studies (632 without the target). Dated against 2025-03: prior 375, [concurrent] 62, [later] 101, date unresolved 94; mention counts, surveys and dataset papers included. Prior counts: CTC 167, attention sequence-to-sequence 151, HMM 136, hybrid CTC/attention 72, phoneme CTC 15, phoneme- or viseme-to-word stage 13 (7 decoders with the design, including [[2]](#ref-2), [[4]](#ref-4), [[10]](#ref-10), [[3]](#ref-3) and a same-group follow-up of [[2]](#ref-2); 6 mentions in a survey, a dataset paper and related work), WFST 19, LLM-decoder pattern 4. [Concurrent]: phoneme-to-word stage 1 ([[7]](#ref-7)), LLM-decoder pattern 14. Named by citation: El-Bialy et al. 2023, phoneme-based sentence lip reading (target reference 15). Read in full: [[2]](#ref-2), [[4]](#ref-4), [[10]](#ref-10), [[3]](#ref-3), [[9]](#ref-9), [[7]](#ref-7), [[8]](#ref-8). Known-item recall 1.0.
- LLM-on-phoneme pattern, same population: prior 2 (VSP-LLM, continuous features; a 2021 citation of [[4]](#ref-4)). All signal types, LLM on phoneme strings: 7,387 unique studies, prior 4,906, [concurrent] 171; hits prior 0, [concurrent] 4 ([[7]](#ref-7), two brain-to-text, one cued speech), [later] 9.
- M07 use-time-language-model-visual-speech (published table, appended). Inclusion rule: the same sentence-level population, classified by use-time language information. Ledger: slot-filled 119; pattern match 633 unique studies. Prior counts (pattern match, mentions): neural language model 64, n-gram 29, WFST 19, explicit no external model 13. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[11]](#ref-11). Known-item recall 1.0.
- M12 lrs3-visual-only-wer (published table, appended). Inclusion rule: visual-only WER on the LRS3 test set, any training regime. Ledger: slot-filled 6,960; pattern match 258 unique studies (257 without the target). Dated: prior 128, [concurrent] 45, [later] 59, date unresolved 25. Prior counts (pattern match, mentions): spread terms 37 (at least 91 without), low-resource or 30-hour setting 37, labelled and unlabelled hours 35, contamination or test overlap 4. Read in full: [[9]](#ref-9), [[6]](#ref-6), [[5]](#ref-5), [[2]](#ref-2). Known-item recall 1.0.
- Same-group priors: 2 (isca-lan09_avsp, isca-lan10_avsp), visual-feature comparisons with no phoneme-to-sentence stage.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Thomas, M., Fish, E., Bowden, R. “VALLR: Visual ASR Language Model for Lip Reading.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025, 2846-2856. doi:[10.1109/ICCV51701.2025.00273](https://doi.org/10.1109/ICCV51701.2025.00273). arXiv:[2503.21408](https://arxiv.org/abs/2503.21408). [wiki: arxiv-2503.21408](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21408/article.md) [wiki: iccv25-thomas_vallr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-thomas_vallr/article.md)
2. <a id="ref-2"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *Interspeech 2019*, 2019, 4135-4139. doi:[10.21437/Interspeech.2019-1669](https://doi.org/10.21437/Interspeech.2019-1669). arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Prior; phoneme CTC with lexicon and language-model FST decoding. First public as arXiv:1807.05162 (2018-07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
3. <a id="ref-3"></a>Peymanfard, J., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Lip reading using external viseme decoding.” *International Conference on Machine Vision and Image Processing (MVIP)*, 2022. doi:[10.1109/MVIP53647.2022.9738749](https://doi.org/10.1109/MVIP53647.2022.9738749). arXiv:[2104.04784](https://arxiv.org/abs/2104.04784). Prior; viseme-to-character model trained on external text converted with the CMU dictionary. [wiki: arxiv-2104.04784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.04784/article.md)
4. <a id="ref-4"></a>Fenghour, S., Chen, D., Guo, K., Xiao, P. “Lip Reading Sentences Using Deep Learning With Only Visual Cues.” *IEEE Access*, 2020, 8, 215516-215530. doi:[10.1109/ACCESS.2020.3040906](https://doi.org/10.1109/ACCESS.2020.3040906). Prior; viseme-to-word conversion scored with a pre-trained GPT. [wiki: doi-10.1109-access.2020.3040906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.3040906/article.md)
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
6. <a id="ref-6"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). LRS3 low-resource (30 labelled hours) VSR WER. [concurrent] [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
7. <a id="ref-7"></a>Teng, M. K. K., Zhang, H., Saitoh, T. “Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026. doi:[10.1109/ICASSP55912.2026.11462334](https://doi.org/10.1109/ICASSP55912.2026.11462334). arXiv:[2507.18863](https://arxiv.org/abs/2507.18863). [concurrent]; first public as arXiv:2507.18863 (2025-07), published ICASSP 2026. [concurrent] [wiki: arxiv-2507.18863](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.18863/article.md)
8. <a id="ref-8"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023. doi:[10.1109/CVPR52729.2023.01806](https://doi.org/10.1109/CVPR52729.2023.01806). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)
9. <a id="ref-9"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024. arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Prior; LLM decoder on continuous visual features. [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
10. <a id="ref-10"></a>Fenghour, S., Chen, D., Guo, K., Xiao, P. “Disentangling Homophemes in Lip Reading using Perplexity Analysis.” *arXiv preprint*, 2020. arXiv:[2012.07528](https://arxiv.org/abs/2012.07528). Prior; viseme-to-word mapping by perplexity with a pre-trained GPT. [wiki: arxiv-2012.07528](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.07528/article.md)
11. <a id="ref-11"></a>Teng, M. K. K., Zhang, H., Saitoh, T. “Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2609.20839](https://arxiv.org/abs/2609.20839). [later] [wiki: arxiv-2609.20839](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.20839/article.md)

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
- [`components/M06/sentence-lipreading-sequence-objective.csv`](../../components/M06/sentence-lipreading-sequence-objective.csv): M06 topic "sentence-lipreading-sequence-objective", every candidate paper with its decision (7345 slot-filled, 633 pattern match, usual design in 291, 6 read in full)
- [`components/M07/use-time-language-model-visual-speech.csv`](../../components/M07/use-time-language-model-visual-speech.csv): M07 topic "use-time-language-model-visual-speech", every candidate paper with its decision (119 slot-filled, 633 pattern match, usual design in 143, 4 read in full)
- [`components/M12/lrs3-visual-only-wer.csv`](../../components/M12/lrs3-visual-only-wer.csv): M12 topic "lrs3-visual-only-wer", every candidate paper with its decision (6960 slot-filled, 258 pattern match, usual design in 18, 1 read in full)


## More reviews in Lip & face video

- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (M02, new) and a NAM-video corpus (M05) are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource](../landmark-guided-visual-feature-extractor-for-visual-speech-recognition-with-limited-resource/) (2025). Lip-landmark graph plus pixel fusion is a standard design (2020 precedent); the 0.90-point low-data gain comes from one unseeded run, and LRW 91.69% stays below 95.0%.
- [Large Language Models are Strong Audio-Visual Speech Recognition Learners](../large-language-models-are-strong-audio-visual-speech-recognition-learners/) (2025). Llama-AVSR is a strong engineering result but not a new design: VSP-LLM already had a frozen-encoder LoRA LLM decoder; SOTA margins have no spread and under 0.1 WER points.
- [LipDiffuser: Lip-to-Speech Generation with Conditional Diffusion Models](../lipdiffuser-lip-to-speech-generation-with-conditional-diffusion-models/) (2025). Diffusion decoder with per-frame MP-FiLM (M06) and audio-only pretraining (M02) are standard; quality and speaker-similarity leads rest on enhanced targets and a clean-reference enrollment.
- [LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning](../lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear/) (2025). Mandarin lip-to-speech whose gain over Intelligible matches its English-initialization ablation; the tone components move CER little with no repeats reported, and pitch removal leaves TER at 40.9%.
- [MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens](../mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens/) (2025). MMS-LLaMA cuts LLM tokens; duration-scaled Q-Former tokens and token shortening had precedents, the rate-conditioned count is untested beyond one benchmark, and SOTA margins have no spread.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
