# MA-LipNet: Multi-Dimensional Attention Networks for Robust Lipreading

Matteo Rossi. arXiv preprint, 2026. [doi:10.48550/arXiv.2601.20881](https://doi.org/10.48550/arXiv.2601.20881) [arXiv:2601.20881](https://arxiv.org/abs/2601.20881)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read GRID commands, CMLR news sentences | Read or broadcast sentences |  | ● Standard |
| M02 Teacher signal | Corpus transcripts (Mandarin characters, English words) | Human transcripts |  | ● Standard |
| M03 Train / calibrate | Supervised training from scratch with scheduled sampling | Supervised training on the benchmark's training set |  | ● Standard |
| M04 Use-time act | Voiced speech, video only at test | Voiced speech video |  | ● Standard |
| M05 Sensing | RGB mouth crop 80x160 resized to 64x128 (Dlib landmarks) | Mouth-region crop video |  | ● Standard |
| M06 Decoding | LipNet 3D-CNN with channel, joint and separate spatio-temporal attention; GRU sequence-to-sequence back end | No attention module in the visual front-end | 36 of 38 | ● Standard (Front-end attention of both kinds precedes it on the same corpora.) |
| M07 Runtime aids | Beam search, width 6; no language model stated | Beam search, often with a language model |  | ● Standard (Beam search supplies 3.41 of the 10.02-point CMLR reduction.) |
| M08 Output | Characters (CMLR) and words (GRID) | Text |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Partition and speaker condition not stated | Official partition named, seen or unseen speakers stated |  | ✕ Not reported (Unseen speakers deferred to future work (Sec. 5).) |
| M12 Evaluation | CER and WER, no run spread | One error rate per system |  | ● Standard |
| M13 Hardware & limits | One RTX 3070 GPU | Single-GPU training |  | ● Standard |

</details>

## Verdict

MA-LipNet [[1]](#ref-1) was below the best earlier results when it appeared: 21.49% CMLR character error rate against 9.1% for Ma et al. with CMLR as the only audio-visual training data [[2]](#ref-2), and 1.09% GRID word error rate against 0.79% on seen speakers [[3]](#ref-3); 7.89% with pinyin-guided LLM refinement had appeared four weeks earlier [[4]](#ref-4) and is still the best CMLR figure today. The "new state-of-the-art results on both datasets" claim (Sec. 4.3) holds only against the ten systems Table 2 lists, whose best entry is LipFormer at 27.79% and 1.45% [[5]](#ref-5). The changed component, attention inside the visual front-end (M06), is standard: front-end channel attention of the same pooled shared-MLP form was already used on CMLR and GRID by LipFormer [[5]](#ref-5), and a spatio-temporal attention mask on LipNet's front-end by 3D-FPA [[6]](#ref-6); 36 of 38 earlier GRID or CMLR decoders use no front-end attention (Appendix). The ablation gain, 31.51% to 24.90% on CMLR (Table 3), is never compared with them. No baseline value can be traced through the paper's own citations, because the numbered references do not correspond to the in-text citations (References), and the test split is not stated (Sec. 4.1).

## Against the field, component by component

### M06 Visual front-end: channel, joint and separate spatio-temporal attention

**Usual approach:** 36 of 38 earlier GRID or CMLR lip-reading decoders with source text pass 3D-CNN or ResNet features to the sequence model with no attention module in the front-end (Appendix). Two place one there: LipFormer combines its 3D-CNN with channel attention built from average and max pooling fed to a shared MLP (Sec. III-A) [[5]](#ref-5), as in MA-LipNet's CA module (Sec. 3.2.1), and 3D-FPA multiplies LipNet's front-end features by a pixel-level spatio-temporal soft attention mask (Abstract) [[6]](#ref-6). LCSNet, in Table 2, also uses channel attention, as LipFormer describes it (Sec. IV-D) [[5]](#ref-5). The authors credit SE and CBAM for channel and spatial attention (Sec. 2.2).

**State of the art:** on CMLR, 9.1% CER with CMLR-only audio-visual training, mean of ten runs (standard deviation 0.05), and 8.1% mean (8.0% best) with 1,520 h of extra pre-training, both decoded with a Mandarin language model trained on CMLR and news2016zh text [[2]](#ref-2) (2022); 7.89% with pinyin-guided LLM refinement on that model [[4]](#ref-4) ([concurrent], 2025); on GRID seen speakers, 0.79% for SIFLip, a 3D-CNN front-end without attention [[3]](#ref-3) (2025). MA-LipNet trailed by 12.39 points on CMLR<!--calc-->.

Before beam search the attention stack cuts CMLR error from 31.51% to 24.90% and GRID error from 2.69% to 1.56% (Table 3), relative reductions of 21% and 42%<!--calc-->. 3D-FPA reported 17.74% to 14.18% GRID word error on held-out speakers with its best mask placement (Table II) [[6]](#ref-6), a 20% relative reduction<!--calc-->; starting points and speaker conditions differ, so the gains are not comparable. JSTA computes its map with a 1 × 1 × 1 convolution (Sec. 3.2.2), so each weight sees only its own position and frame, not the "coarse-grained filtering" the paper describes. Verdict: standard: both kinds of front-end attention precede it on the same corpora, and it beats the best prior result on neither.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID commands, CMLR news sentences | Read or broadcast sentences | – | standard |
| M02 Training-only supervision | Corpus transcripts (Mandarin characters, English words) | Human transcripts | – | standard |
| M03 Training and adaptation | Supervised training from scratch with scheduled sampling | Supervised training on the benchmark's training set | – | standard |
| M04 Use-time action | Voiced speech, video only at test | Voiced speech video | – | standard |
| M05 Sensors | RGB mouth crop 80x160 resized to 64x128 (Dlib landmarks) | Mouth-region crop video | – | standard |
| M06 Processing and decoding | LipNet 3D-CNN with channel, joint and separate spatio-temporal attention; GRU sequence-to-sequence back end | No attention module in the visual front-end (36) | CMLR 9.1% CER, CMLR-only training [[2]](#ref-2); 7.89% with LLM refinement [[4]](#ref-4) | standard |
| M07 Lexicon and LM | Beam search, width 6; no language model stated | Beam search, often with a language model | – | standard |
| M08 Output | Characters (CMLR) and words (GRID) | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Partition and speaker condition not stated | Official partition named, seen or unseen speakers stated | – | not reported |
| M12 Evaluation | CER and WER, no run spread | One error rate per system | – | standard |
| M13 Device and cost | One RTX 3070 GPU | Single-GPU training | – | standard |

## Where the claims outrun the evidence

- **State of the art.** Table 2 omits earlier CMLR results below its best baseline (27.79%): Ma et al. at 9.1% [[2]](#ref-2); CT-MIR-Net at 21.45%, CTCH at 22.01% and the JEP-KD base model at 19.92%, all CMLR-only as JEP-KD reports them [[7]](#ref-7) and 14.26% with its distillation from an ASR model; SIFLip at 20.55%, and 0.79% on GRID in a column labelled CER though its text names WER (Sec. 4.1.1) [[3]](#ref-3). Ma et al. add a text-trained language model [[2]](#ref-2) and SIFLip audio-derived word boundaries in training (Sec. 4.1.3); MA-LipNet states neither. On GRID, LinProVSR also reports 0.99% ([concurrent]) [[8]](#ref-8).
- **Citations.** The reference list does not match the text: LipNet is reference 1 in Sec. 2.1 and 14 in Table 2, and list entry 1 is a retrieval-augmented generation paper; GRID and WLAS share number 13 (Sec. 4.1, Table 2); LipFormer's number 22 is OCRBench v2 in the list; the CA module's inspiration, entry 11 (Sec. 3.2.1), is a text-centric instruction-tuning paper; entry 59 is Pride and Prejudice.
- **Beam search.** Of the 10.02-point CMLR reduction from the no-attention baseline to the full model, 3.41 points come from beam search (Table 3)<!--calc-->. The ablation rows appear to be greedy (Sec. 4.4); whether the Table 2 baselines use beam search is not stated.
- **Robustness.** Despite the title, every test is on clean CMLR and GRID video, and the authors defer unseen speakers to future work (Sec. 5).

## What the field needs next

- M06: a matched comparison of the three modules against LipFormer's channel attention and the 3D-FPA mask on one split, with run spread; 0.20 points separate CA from JSTA on CMLR (Table 3)<!--calc-->.
- M11: a CMLR test with held-out speakers and a named partition.
- M07: greedy and beam results for every row of Tables 2 and 3.

## Questions for the authors

- Which CMLR and GRID partitions were used, and were the test speakers seen in training?
- Were the Table 2 baseline values rerun or copied, and from which sources?
- How was N in SSTA (3 for CMLR, 4 for GRID, Table 1) chosen, and on which data?

## Appendix: literature search

- Dating against 2026-01 (arXiv v1, 27 Jan 2026): prior before 2025-07-27, [concurrent] 2025-07-27 to 2026-07-27. The target has three records, merged.
- M06, grid-cmlr-lipreading-front-end-attention. Inclusion rule: text-output lip-reading decoders that report a result on GRID or CMLR sentences, classified by whether an attention module re-weights channels, pixels or frames inside the visual front-end before the sequence model; decoder-side alignment attention, audio-visual fusion and attention tested only on word-level benchmarks do not count; synthesis, enhancement, perception studies, surveys and dataset descriptions are excluded; studies the target cites are included without source text. Counts: 7,345 unique studies slot-filled for M06; 104 unique keyword matches on GRID or CMLR lip reading, 45 records added from main-text keywords and 3 cited studies without source text; 181 candidate records (139 unique), each with an include or exclude decision; 69 included unique studies: 49 prior, 5 [concurrent], 4 [later], 11 date unresolved (3 dated 2025 and 8 dated 2026 without a month). Prior design labels: no front-end attention 36 of the 38 with source text (confirmed); front-end channel attention 2 (LipFormer; LCSNet, which has no source text in the collection, as LipFormer describes it); front-end spatio-temporal mask 1 (3D-FPA); 10 more without source text, design unknown. Recall sample: 30 attention keyword matches outside the included population (perception studies, word-level or other-corpus decoders, enhancement, reviews); none is a GRID or CMLR decoder with front-end attention. Known-item recall 0.875 (7 of 8 cited decoders in the collection; LipCH-Net added from the target's citations). Read: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7) (prior), [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[8]](#ref-8) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Rossi, M. “MA-LipNet: Multi-Dimensional Attention Networks for Robust Lipreading.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2601.20881](https://doi.org/10.48550/arXiv.2601.20881). arXiv:[2601.20881](https://arxiv.org/abs/2601.20881). Text read: v1 (27 Jan 2026). [wiki: arxiv-2601-20881-malipnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601-20881-malipnet/article.md) [wiki: arxiv-2601.20881](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.20881/article.md) [wiki: arxiv-2601.20881-malipnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.20881-malipnet/article.md)
2. <a id="ref-2"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; CMLR CER 9.1% with CMLR-only training, ten runs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md)
3. <a id="ref-3"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). Prior; CMLR and GRID seen- and unseen-speaker results. [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
4. <a id="ref-4"></a>Sun, C., Xie, D., Xie, W., Qin, B., Yang, H. “VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance.” *arXiv preprint*, 2025. arXiv:[2512.20032](https://arxiv.org/abs/2512.20032). Pinyin-guided LLM refinement on CMLR. [concurrent] [wiki: arxiv-2512.20032](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.20032/article.md) [wiki: arxiv-2512-20032-vallrpin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-20032-vallrpin/article.md)
5. <a id="ref-5"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). Prior; channel attention after a 3D-CNN on CMLR and GRID. [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
6. <a id="ref-6"></a>Xiao, J. “3D Feature Pyramid Attention Module for Robust Visual Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1810.06178](https://arxiv.org/abs/1810.06178). Prior; pixel-level spatio-temporal attention mask in LipNet's front-end on GRID. [wiki: arxiv-1810.06178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06178/article.md)
7. <a id="ref-7"></a>Sun, C., Yang, H., Qin, B. “JEP-KD: Joint-Embedding Predictive Architecture Based Knowledge Distillation for Visual Speech Recognition.” *IEEE Open Journal of Signal Processing*, 2024. doi:[10.1109/OJSP.2024.3496819](https://doi.org/10.1109/OJSP.2024.3496819). arXiv:[2403.18843](https://arxiv.org/abs/2403.18843). Prior; CMLR comparison table including CTCH and CT-MIR-Net. [wiki: arxiv-2403.18843](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.18843/article.md)
8. <a id="ref-8"></a>Xue, F., Zhu, B., Jia, W., Li, S., Li, Y., Zhang, J., et al. “LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition.” *AAAI Conference on Artificial Intelligence*, 2026. doi:[10.1609/aaai.v40i14.38133](https://doi.org/10.1609/aaai.v40i14.38133). GRID 0.99% WER, split type not named. [concurrent] [wiki: aaai-38133-linprovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-38133-linprovsr/article.md)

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
- [`components/M06/grid-cmlr-lipreading-front-end-attention.csv`](../../components/M06/grid-cmlr-lipreading-front-end-attention.csv): M06 topic "grid-cmlr-lipreading-front-end-attention", every candidate paper with its decision (7345 slot-filled, 104 pattern match, usual design in 36, 7 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
