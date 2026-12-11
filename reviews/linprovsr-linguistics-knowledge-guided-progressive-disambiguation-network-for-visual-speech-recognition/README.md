# LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition

Feng Xue, Baochao Zhu, Wei Jia, Shujie Li, Yu Li, Jinrui Zhang, Shengeng Tang, Dan Guo. Proceedings of the AAAI Conference on Artificial Intelligence (AAAI-26), 2026. [doi:10.1609/aaai.v40i14.38133](https://doi.org/10.1609/aaai.v40i14.38133)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech video (CMLR, LRS2, GRID) | Voiced speech corpora |  | ● Standard (No participant action at training time.) |
| M02 Teacher signal | Negatives from viseme-group phoneme and tone swaps; two triplet losses | Audio-visual pairing; of 11 prior | 4 of 11 | ● Standard (Text-side contrast (SIFLip) and confusable-text negatives (BPO-AVSR) predate it; the viseme-group rule is new but untested.) |
| M03 Train / calibrate | Supervised training, Adam, batch 8 | Supervised training |  | ● Standard (Unchanged.) |
| M04 Use-time act | Voiced speech; video only at test | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | RGB lip crops, 64x128 | Mouth crops |  | ● Standard (Unchanged.) |
| M06 Decoding | 3D CNN with Transformer encoder-decoder; pinyin-to-character cascade for Mandarin | 3D CNN with sequence model |  | ● Standard (Architecture follows the group lineage.) |
| M07 Runtime aids | Not stated whether a language model is used | External language model in strong baselines |  | ✕ Not reported (Matters for comparison with Ma et al. and Prajwal et al., who use one.) |
| M08 Output | Words; Mandarin characters | Words or characters |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | Official CMLR test; LRS2 28 h training split; GRID speaker condition not named | Official partitions |  | ✕ Not reported (GRID speaker condition missing.) |
| M12 Evaluation | One error per system; AWER; omits SIFLip and Ma et al. | One error per system, no spread; of 10 prior CMLR decoders | 9 of 10 | ● Standard (Omissions undo the claims of beating all baselines and of a first ambiguity measure.) |
| M13 Hardware & limits | No parameter count, latency or compute | Mostly not reported |  | ✕ Not reported (No cost reported.) |

</details>

## Verdict

At publication LinProVSR was below the best comparable result: its 23.34% CMLR error is 2.79 points above the 20.55% that the same group's SIFLip reported on the same 20,418-clip test set without a stated language model, and 12.64 points above Ma et al.'s 10.7% video-only model with an external-text language model [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3)<!--calc-->; both stand today. Its 35.36% on LRS2 comes from the 28 h training split, so the 33.4% of Ma et al. (223 h plus a language model) and today's 16.0% with unlabelled data are not matched comparisons [[3]](#ref-3), [[4]](#ref-4). The changed component, training-only supervision, is standard: SIFLip already contrasted video with substituted transcripts [[2]](#ref-2), and BPO-AVSR built negatives from confusable (homophone) text for an audio-visual recognizer [[5]](#ref-5); only the viseme-group selection rule is new, and no experiment sets it against random substitution. "Outperforming all baselines" holds only in a comparison that omits SIFLip and Ma et al., and the "first" ambiguous-word measure follows Kim et al.'s homophene-pair accuracy [[6]](#ref-6).

## Against the field, component by component

### M02 Training-only supervision: viseme-confusable negative texts

**Usual approach:** Of 11 earlier lip-reading decoders that train with a contrastive, triplet or metric objective, 4 pair video with its own audio and take other clips as negatives (e.g. [[7]](#ref-7), [[8]](#ref-8)); one pulls same-viseme outputs together without negatives [[9]](#ref-9), and one aligns video with text against randomly substituted transcripts [[2]](#ref-2); none draws negatives from viseme groups (Appendix). LinProVSR writes negatives by swapping phonemes and tones within 18 English and 12 Mandarin viseme groups (Sec. ASCM).

**State of the art:** SIFLip's 20.55% CER on the same CMLR test set (2025), with audio-aligned word boundaries in training [[2]](#ref-2); the target reports 23.34% and does not cite it.

SIFLip, with five of the same authors, replaces "all characters in the labels of the positive sample with alternatives randomly selected from the lexicon" (Sec. 3.2) and contrasts video and text frame by frame [[2]](#ref-2); LinProVSR contrasts one mean-pooled vector per utterance (Eq. 10), which is coarser. Outside lip reading, BPO-AVSR wrote rejected transcripts by homophone substitution [[5]](#ref-5), and NestLipGNN's homophene hard negatives came two months after the target [[10]](#ref-10). Verdict: standard; the selection rule is new, its effect untested.

Table 5 compares with a base lacking both terms, on the same data and labels: VPD alone moves CMLR from 25.90% to 25.23% and LRS2 from 43.02% to 36.25%, and the full model reaches 23.34% and 35.36%, 9.9% and 17.8% relative<!--calc-->. With no random-negative row, the gain is that of SIFLip-style text contrast until shown otherwise; BPO-AVSR ran such a control for its homophone negatives (10.4% against 9.5% WER) [[5]](#ref-5). The base alone (25.90%) already beats every CMLR baseline in Table 3, including CFLip's 26.20%.

### M12 Evaluation: comparison coverage and the ambiguous-word measure

**Usual approach:** Nine of 10 classified earlier CMLR decoders report one error per system with no spread, and five of six comparisons after Ma et al. leave its CMLR result out (Appendix); LinProVSR does both.

**State of the art:** SIFLip's 20.55% on the same CMLR test (2025) [[2]](#ref-2); with an external-text language model, Ma et al.'s video-only 10.7% (2022, ten runs) [[3]](#ref-3).

"Outperforming all baselines" on CMLR fails against the authors' own SIFLip, against Ma et al.'s 10.7%, which uses no audio, and against CTCH's 22.0% from 2020 as reported by Ma et al. [[3]](#ref-3). On LRS2 the paper claims to beat "those leveraging larger training datasets", yet its cited Prajwal et al. reach 30.9% without and 29.8% with language-model rescoring (28.9% with test-time augmentation), using 698 h [[11]](#ref-11). LIBS, a distillation method, sits in Tables 3 and 4 despite the paper's exclusion rule [[12]](#ref-12). AWER is not the first such measure: Kim et al. scored homophene pairs found with a viseme-to-phoneme table [[6]](#ref-6); SyncVSR's pairs by spelling distance are a looser relative [[13]](#ref-13). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech video (CMLR, LRS2, GRID) | Voiced speech corpora | – | standard |
| M02 Training-only supervision | Negatives from viseme-group phoneme and tone swaps; two triplet losses | Audio-visual pairing; of 11 prior (4) | [[2]](#ref-2) 20.55% CMLR CER, same test set, no language model stated | standard |
| M03 Training and adaptation | Supervised training, Adam, batch 8 | Supervised training | – | standard |
| M04 Use-time action | Voiced speech; video only at test | Voiced speech | – | standard |
| M05 Sensors | RGB lip crops, 64x128 | Mouth crops | – | standard |
| M06 Processing and decoding | 3D CNN with Transformer encoder-decoder; pinyin-to-character cascade for Mandarin | 3D CNN with sequence model | – | standard |
| M07 Lexicon and LM | Not stated whether a language model is used | External language model in strong baselines | – | not reported |
| M08 Output | Words; Mandarin characters | Words or characters | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | Official CMLR test; LRS2 28 h training split; GRID speaker condition not named | Official partitions | – | not reported |
| M12 Evaluation | One error per system; AWER; omits SIFLip and Ma et al. | One error per system, no spread; of 10 prior CMLR decoders (9) | [[2]](#ref-2) 20.55% CMLR CER, same test set | standard |
| M13 Device and cost | No parameter count, latency or compute | Mostly not reported | – | not reported |

## Where the claims outrun the evidence

- AWER (Eq. 16) divides the errors on word i by the errors on all ambiguous words, so one model's values sum to one; the 4.41% and 5.32% top-5 reductions (Fig. 4) can reflect errors moving to rarer words.
- TSD compares argmax-decoded texts by Euclidean distance (Eq. 11); the paper does not say how gradients pass through the argmax.
- GRID: 0.99% against CFLip's 1.01% (Table 3) is a 0.02-point lead without spread, on a split whose speaker condition is not named (Table 2)<!--calc-->.
- The authors' own ranking, VPD "the primary mechanism" and TSD a "secondary system" (Sec. Ablation Studies), matches Table 5.

## What the field needs next

- M02: random-lexicon, viseme-confusable and tone-only negatives in the same model on the CMLR test set.
- M12: CMLR and LRS2 comparisons including SIFLip and Ma et al., with seeds, training hours and the language-model condition on both sides.

## Questions for the authors

- How many negative texts per sample, which margin alpha, and what is m?
- How does the TSD loss pass gradients through argmax decoding?
- Is a language model used at test time, and how many runs lie behind each number?
- Is the GRID split seen-speaker or unseen-speaker, and how was the AWER word set chosen?

## Appendix: literature search

Target first public 2026-03 (AAAI-26 proceedings, 14 March 2026); prior means first public before 2025-09, [concurrent] 2025-09 to 2026-09.

- M02, lipreading-contrastive-negative-construction (new topic). Inclusion rule: lip-reading text decoders (video only at test, including the lip-reading results of audio-visual pre-training) whose own training uses a contrastive, triplet or metric objective, classified by how negatives or targets are built; related-work mentions, audio-visual recognizers tested with audio, generation, synchronisation, surveys and perception studies excluded; versions count once. Counts: slot-filled 31; pattern match 33 unique studies; keyword matches for contrastive, triplet and InfoNCE objectives in the main text of lip-reading studies 92, each classified at its method passage. Prior designs (11 classified, confirmed): audio-visual pairing 4, memory-slot or speaker terms 3, visual instance discrimination 2, viseme-label metric learning with positives only 1, visual-text alignment with randomly substituted negatives 1 (same group), viseme-confusable negatives 0; cross-signal precedent for negatives from confusable text: BPO-AVSR [[5]](#ref-5) (audio-visual, homophone substitution), counted because novelty is judged across signals; CALLip (2021, cited by the target) has no source text and is unclassified. [concurrent]: audio-visual pairing 1, phoneme-viseme local alignment 1, homophene hard negatives 1 [[10]](#ref-10). Read in full: [[2]](#ref-2), [[9]](#ref-9), [[6]](#ref-6), [[5]](#ref-5); method passage: [[7]](#ref-7), [[8]](#ref-8). Known-item recall 0.33 (1 of 3 seeds; the two missed seeds have no contrastive objective).
- M12, cmlr-lipreading-comparison-coverage (topic table, appended; dated against 2026-03 like the table). Inclusion rule: lip-reading decoders reporting a CMLR CER, labelled by run spread, unseen-speaker test and whether the comparison lists Ma et al. Counts: slot-filled 6,960; pattern match 20 unique studies; 15 prior (10 classified, 5 with no source text). Run spread 1 of 10; after Ma et al., 1 of 6 comparisons list it; the target lists neither Ma et al. nor SIFLip; SIFLip's seen-speaker test follows the CSSMCM division (20,418 clips) like the target's. Read in full: [[3]](#ref-3), [[2]](#ref-2), [[11]](#ref-11), [[6]](#ref-6), [[13]](#ref-13); LRS2 reference point at the matching passage: [[4]](#ref-4). Known-item recall 1.0 (8 of 8).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Xue, F., Zhu, B., Jia, W., Li, S., Li, Y., Zhang, J., et al. “LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2026, 40(14), 11505-11513. doi:[10.1609/aaai.v40i14.38133](https://doi.org/10.1609/aaai.v40i14.38133). [wiki: aaai-38133-linprovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-38133-linprovsr/article.md)
2. <a id="ref-2"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2506.07572](https://doi.org/10.48550/arXiv.2506.07572). arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
3. <a id="ref-3"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems*, 2024. doi:[10.48550/arXiv.2411.02256](https://doi.org/10.48550/arXiv.2411.02256). arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
5. <a id="ref-5"></a>Wu, Y., Lu, Y., Peng, Y., Wang, X., Song, R., Watanabe, S. “Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2025, 39(24), 25516-25524. doi:[10.1609/aaai.v39i24.34741](https://doi.org/10.1609/aaai.v39i24.34741). arXiv:[2412.19005](https://arxiv.org/abs/2412.19005). [wiki: arxiv-2412.19005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.19005/article.md)
6. <a id="ref-6"></a>Kim, M., Yeo, J. H., Ro, Y. M. “Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(1), 1174-1182. doi:[10.1609/aaai.v36i1.20003](https://doi.org/10.1609/aaai.v36i1.20003). arXiv:[2204.01725](https://arxiv.org/abs/2204.01725). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading) [wiki: arxiv-2204.01725](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01725/article.md)
7. <a id="ref-7"></a>Chung, S., Kang, H., Chung, J. S. “Seeing Voices and Hearing Voices: Learning Discriminative Embeddings Using Cross-Modal Self-Supervision.” *Interspeech 2020*, 2020, 3486-3490. doi:[10.21437/Interspeech.2020-1113](https://doi.org/10.21437/Interspeech.2020-1113). arXiv:[2004.14326](https://arxiv.org/abs/2004.14326). [wiki: arxiv-2004.14326](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.14326/article.md)
8. <a id="ref-8"></a>Bai, D., Wei, X., Bo, L., Ma, Z. “CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2505.03186](https://doi.org/10.48550/arXiv.2505.03186). arXiv:[2505.03186](https://arxiv.org/abs/2505.03186). [wiki: arxiv-2505.03186](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.03186/article.md)
9. <a id="ref-9"></a>Kashiwagi, S., Tanaka, K., Feng, Q., Morishima, S. “Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning.” *Interspeech 2023*, 2023, 3397-3401. doi:[10.21437/Interspeech.2023-370](https://doi.org/10.21437/Interspeech.2023-370). arXiv:[2305.14203](https://arxiv.org/abs/2305.14203). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-the-gap-in-visual-speech-recognition-between-normal-and-silent-speech-based-on-metric-learning) [wiki: isca-kashiwagi23-silentvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kashiwagi23-silentvsr/article.md) [wiki: isca-kashiwagi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kashiwagi23_interspeech/article.md) [wiki: arxiv-2305.14203](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.14203/article.md)
10. <a id="ref-10"></a>Hoang, V. T., Dinh, N., Phuong, L. Q., Tran-Trung, K., Hong, H. D. T., Van, B. N., et al. “NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition.” *Computers, Materials & Continua*, 2026, 88(1). doi:[10.32604/cmc.2026.078089](https://doi.org/10.32604/cmc.2026.078089). [concurrent] [wiki: cmc-nestlipgnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cmc-nestlipgnn/article.md)
11. <a id="ref-11"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Sub-word Level Lip Reading With Visual Attention.” *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2022, 5152-5162. doi:[10.1109/CVPR52688.2022.00510](https://doi.org/10.1109/CVPR52688.2022.00510). arXiv:[2110.07603](https://arxiv.org/abs/2110.07603). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sub-word-level-lip-reading-with-visual-attention) [wiki: arxiv-2110.07603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2110.07603/article.md) [wiki: cvf-prajwal22-subword-vtp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal22-subword-vtp/article.md) [wiki: cvpr22-prajwal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvpr22-prajwal/article.md)
12. <a id="ref-12"></a>Zhao, Y., Xu, R., Wang, X., Hou, P., Tang, H., Song, M. “Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34(04), 6917-6924. doi:[10.1609/aaai.v34i04.6174](https://doi.org/10.1609/aaai.v34i04.6174). arXiv:[1911.11502](https://arxiv.org/abs/1911.11502). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hearing-lips-improving-lip-reading-by-distilling-speech-recognizers) [wiki: arxiv-1911.11502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11502/article.md) [wiki: doi-10.1609-aaai.v34i04.6174](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v34i04.6174/article.md)
13. <a id="ref-13"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)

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
- [`components/M02/lipreading-contrastive-negative-construction.csv`](../../components/M02/lipreading-contrastive-negative-construction.csv): M02 topic "lipreading-contrastive-negative-construction", every candidate paper with its decision (31 slot-filled, 33 pattern match, usual design in 4, 4 read in full)
- [`components/M12/cmlr-lipreading-comparison-coverage.csv`](../../components/M12/cmlr-lipreading-comparison-coverage.csv): M12 topic "cmlr-lipreading-comparison-coverage", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
