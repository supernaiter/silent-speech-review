# Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization

Linzhi Wu, Xingyu Zhang, Yakun Zhang, Changyan Zheng, Tiejun Liu, Liang Xie, Ye Yan, Erwei Yin. LREC-COLING 2024, pp. 10023-10033, 2024. [doi:10.63317/28em5tq9jc2n](https://doi.org/10.63317/28em5tq9jc2n) · [arXiv:2403.16071](https://arxiv.org/abs/2403.16071)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | GRID read sentences on camera | Studio read-speech corpus |  | ● Standard (33 speakers with video (§3.1).) |
| M02 Teacher signal | Transcripts; speaker labels in training | Transcripts |  | ● Standard (–) |
| M03 Train / calibrate | Max-min mutual-information speaker penalty | Identity removed by an adversarial classifier or identity/content split | 7 of 9 | ● Standard (Speaker-content MI penalty in 0 of 9 earlier; MI maximisation cited from 2020; 0.92-point effect.) |
| M04 Use-time act | Voiced speech, read visually | Voiced speech video |  | ● Standard (Silent use untested.) |
| M05 Sensing | Frontal video; 20 lip landmarks | Single frontal camera |  | ● Standard (–) |
| M06 Decoding | Landmark-centred tubelets, no mouth crop | Mouth-crop pixel front end | 37 of 40 | ● Standard (New design (0 of 40); one dataset, no repeated runs; 10.21% trails LipFormer's 9.64%.) |
| M07 Runtime aids | Beam width 10, no language model | No language model on GRID |  | ● Standard (–) |
| M08 Output | Characters | Text |  | ● Standard (–) |
| M09 Confirmation | None | None offline |  | – Not applicable (Offline study.) |
| M10 Correction | None | None offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | GRID transcripts | Corpus transcripts |  | ● Standard (–) |
| M12 Evaluation | GRID unseen and overlapped splits; no repeated runs | Held-out-speaker GRID split |  | ● Standard (Table 4 omits LipFormer; LipNet misstated.) |
| M13 Hardware & limits | Offline; no cost figures | Offline evaluation |  | ✕ Not reported (Lower cost claimed (§2.1.1), not measured.) |

</details>

## Verdict

At publication the headline 10.21% word error rate on the four held-out GRID speakers [[1]](#ref-1) was below the best earlier result on that split, 5.059% [[2]](#ref-2), and behind LipFormer's 9.64% on a split with identical counts [[3]](#ref-3); 5.059% is still the lowest value read for this split today. The crop-free front end of landmark-centred tubelets (M06) is new among earlier GRID and CMLR decoders, and inside the paper it beats a crop input by 1.29 points<!--calc-->; because it is shown on one dataset with no repeated runs, it stays standard. The speaker penalty (M03) is standard: removing or normalising speaker identity in lip-video decoders predates it in at least 7 studies (Appendix) [[4]](#ref-4), and the new estimator adds 0.92 points<!--calc-->. The main overreach is the claim of results "on par with or exceeding" competitive methods, which rests on a table that omits LipFormer (M12).

## Against the field, component by component

### M06 Visual front end: landmark-centred tubelets instead of a mouth crop

**Usual approach:** 37 of 40 classified earlier GRID or CMLR sentence decoders feed mouth-crop pixels to a convolutional front end (Appendix) [[5]](#ref-5), [[2]](#ref-2); the two landmark decoders add landmark or shape coordinates beside mouth-region appearance, LipFormer being the recent one [[3]](#ref-3). The paper takes pixels only from 20 landmark-centred patches, adds landmark offsets and motion, and drops the crop (§2.1.1).

**State of the art:** The best landmark-using result on GRID unseen speakers is LipFormer's 9.64% (2023) [[3]](#ref-3), 0.57 points below this paper<!--calc-->; from any front end it is 5.059% with crops (2021) [[2]](#ref-2).

The design is new (0 of 40 earlier classified decoders, Appendix), and inside the paper the crop-free input beats a crop input, 10.21% against 11.50% (Table 3). It does not beat LipFormer's crop-plus-landmark model at 10.24% (Table VII of [[3]](#ref-3)), which uses a different decoder, so that comparison is not matched. The authors list the crop as future complementary input (§6) and disclaim a state-of-the-art goal (§3.4). Standard, because the gain is shown on one dataset with four pooled test speakers and no repeated runs.

### M03 Training: max-min mutual-information speaker regularization

**Usual approach:** At least 7 earlier lip-video decoders remove or normalise speaker identity (Appendix): a gradient-reversal speaker classifier on a GRID lipreader [[4]](#ref-4), two synthesis systems, and four lipreaders the paper itself cites in §4.1 (pair-based disentanglement, speaker normalization and the attribute module of CALLip). The paper keeps a training-only speaker classifier (§2.2) and swaps the adversarial loss for a vCLUB bound between speaker and content features (§2.3).

**State of the art:** SIFLip (2025) pairs a gradient-reversal speaker branch with text alignment and reports 6.23 on the same unseen speakers, under a table header that says CER [[6]](#ref-6).

A minimised speaker-content mutual-information term is new (0 of 9 earlier decoders that meet the topic rule, Appendix); mutual-information maximisation in lip reading is not, since §4.3 cites a 2020 study that used it. Its whole effect is 11.13% to 10.21% (Table 3), and no speaker-identification probe shows that identity was actually removed. Standard.

### M12 Evaluation: the comparison on GRID unseen speakers

**Usual approach:** The held-out-speaker split is named in 54 of 93 GRID lip-reading studies across all years (Appendix); the paper uses LipNet's speakers 1, 2, 20 and 22 (§3.1).

**State of the art:** 5.059% (2021) [[2]](#ref-2), below every later value read, including 6.23 [[6]](#ref-6).

Table 4 shows LCSNet (11.6%) as the best other unseen-speaker system. The 5.059% is one unreplicated report on 3,971 test videos, against 3,986 here. LipFormer, cited in §1 and §4.2, reports 9.64% and 1.45% [[3]](#ref-3) with split counts (its Table III) equal to Table 1 here; Margam et al. reported 8.6% [[7]](#ref-7). Three of four earlier results read on this split are lower than 10.21% (Appendix), so the §3.4 claim holds only against the printed table. Table 4 also gives LipNet 14.2%, where the LipNet paper reports 11.4% with a character language model and 13.6% without one [[5]](#ref-5). The protocol is standard; the comparison drawn from it is not supported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID read sentences on camera | Studio read-speech corpus | – | standard |
| M02 Training-only supervision | Transcripts; speaker labels in training | Transcripts | – | standard |
| M03 Training and adaptation | Max-min mutual-information speaker penalty | Identity removed or normalised, 7 of 9 prior (7) | 6.23, GRID unseen (2025) [[6]](#ref-6) | standard |
| M04 Use-time action | Voiced speech, read visually | Voiced speech video | – | standard |
| M05 Sensors | Frontal video; 20 lip landmarks | Single frontal camera | – | standard |
| M06 Processing and decoding | Landmark-centred tubelets, no mouth crop | Mouth-crop pixels, 37 of 40 classified prior (37) | 9.64% WER, GRID unseen (2023) [[3]](#ref-3) | standard |
| M07 Lexicon and LM | Beam width 10, no language model | No language model on GRID | – | standard |
| M08 Output | Characters | Text | – | standard |
| M09 Confirmation | None | None offline | – | not applicable |
| M10 Correction | None | None offline | – | not applicable |
| M11 Reference construction | GRID transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | GRID unseen and overlapped splits; no repeated runs | Held-out-speaker split, 54 of 93 across all years | 5.059% WER, GRID unseen (2021) [[2]](#ref-2) | standard |
| M13 Device and cost | Offline; no cost figures | Offline evaluation | – | not reported |

## Where the claims outrun the evidence

- Patch sizes are compared on the test sets (Fig. 2) with no validation split described, and it is not stated whether Tables 3 and 4 use the flexible patch size taken from that comparison.
- The claim of speaker-insensitive representations (abstract, §5) has no measurement of the speaker information left in the features; the Fig. 3 attention maps come from one test clip.

## What the field needs next

- M06: landmark-centred patches beside the full crop, against LipFormer's crop-plus-landmark stream, on GRID and an in-the-wild unseen-speaker split, with repeated runs.
- M03: a frozen-encoder speaker probe with and without the penalty, and gradient reversal on the same model.
- M12: the best published number for the split in every comparison table; patch size and loss weights chosen on held-out training speakers.

## Questions for the authors

- Why is LipFormer left out of Table 4, and where does LipNet's 14.2% come from?
- Do the 10.21% and 1.83% results use the flexible patch size, and were patch size, α1 and α2 chosen on test data?
- How many runs stand behind each ablation row?

## Appendix: literature search

**M06, topic lip-landmark-geometric-stream.** Inclusion rule: sentence-level lip-reading text decoders evaluated on GRID or CMLR, from the per-study decision list of this topic table built for LipFormer, plus LipFormer and every GRID decoder the target cites; each study is labelled by its front end: mouth-crop pixels, landmark coordinates fused with the crop, geometric features without pixels, or pixels only from landmark-centred patches; landmarks used only to crop or align do not count; GRID word classifiers are counted; LRW word-level, LRS-only and synthesis-only systems, datasets and surveys are excluded; versions merged; prior = first public before 2023-09, [concurrent] 2023-09 to 2024-09, years 2023 and 2024 without a month are date unresolved. Topic table counts: 1,116 unique lip-reading studies with keyword matches; topic usual approach, mouth-crop pixel front end, 368 (pattern match, all years). Population at the target's time: 49 prior studies, 40 classified: mouth-crop pixels 37; landmark coordinates fused with the crop 2 [[3]](#ref-3); geometric only 1; landmark-centred patches without the crop 0; 9 unclassified (cited by the target without a copy in the collection, or not stating the front end); [concurrent] 2, date unresolved 4, [later] 18 (one later landmark-patch graph decoder). Excluded: Sheng et al. (word-level LRW) and TM-seq2seq (LRS). Main-text search over all 8,995 records for landmark-centred patch terms: 3 unique matches, the target and two studies without a lip-reading decoder; a later landmark-patch decoder is not matched by these terms. Known-item recall of the topic table: 1.0. State of the art: LipFormer, 9.64% [[3]](#ref-3); any front end, 5.059% [[2]](#ref-2).

**M03, topic adversarial-speaker-removal-from-signal-encoder.** Inclusion rule: non-acoustic speech decoders whose signal encoder is trained against a speaker, subject or session classifier, by gradient reversal, confusion loss, mutual-information penalty or an identity/content split; GAN discriminators on output audio, plain multi-speaker training and evaluation-only speaker classifiers are excluded; versions count once; same dating as M06. Pair-based disentanglement and speaker normalization aimed at identity count; every speaker-independent lipreader the target cites is added. Topic table counts: 1,526 slot-filled unique studies, 18 unique studies with keyword matches. Per-study labels, target excluded: 9 prior decoders meet the rule, 5 in the collection (lip-video identity removal 3 [[4]](#ref-4); EMG session or speaking-mode adversary 2) and 4 cited by the target without a copy in the collection (Zhang et al. 2021, Lu et al. 2022, Yang et al. 2020, CALLip 2021); 7 of 9 are lip-video decoders that remove or normalise identity; speaker-content mutual-information penalty 0 of 9; 5 keyword matches without an identity adversary excluded; [concurrent] 0, [later] 4. Excluded: Zhao et al. 2020, mutual-information maximisation in word-level lip reading without speaker removal. Known-item recall of the topic table: 1.0. State of the art: [[6]](#ref-6), 6.23.

**M12, topic grid-sentence-lipreading-protocol.** Inclusion rule: GRID visual-only text decoders on the unseen-speaker split that holds out speakers 1, 2, 20 and 22, with no transcribed test-speaker data, each value from the reporting paper's own text; values quoted only in other papers' tables, and adapted results, are excluded; same dating as M06. Topic table counts: 93 unique GRID lip-reading studies with keyword matches; unseen-speaker split named in 54 (pattern match, all years, later studies and the target included). Excluded as adapted: visual i-vectors estimated from test-speaker video, 7.3% on the same speakers [[8]](#ref-8); user-dependent padding and prompt tuning with labelled test-speaker data. Prior results read on the split: 4 [[5]](#ref-5), [[7]](#ref-7), [[2]](#ref-2), [[3]](#ref-3), three below 10.21. Known-item recall of the topic table: 1.0. State of the art: 5.059% [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wu, L., Zhang, X., Zhang, Y., Zheng, C., Liu, T., Xie, L., et al. “Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization.” *Proceedings of the 2024 Joint International Conference on Computational Linguistics, Language Resources and Evaluation (LREC-COLING 2024)*, 2024, 10023-10033. doi:[10.63317/28em5tq9jc2n](https://doi.org/10.63317/28em5tq9jc2n). arXiv:[2403.16071](https://arxiv.org/abs/2403.16071). [wiki: arxiv-2403.16071](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.16071/article.md)
2. <a id="ref-2"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md)
3. <a id="ref-3"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipformer-learning-to-lipread-unseen-speakers-based-on-visual-landmark-transformers) [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md)
4. <a id="ref-4"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md)
5. <a id="ref-5"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
6. <a id="ref-6"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-speaker-invariant-visual-features-for-lipreading) [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
7. <a id="ref-7"></a>Margam, D. K., Aralikatti, R., Sharma, T., Thanda, A., A K, P., Roy, S., et al. “LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models.” *arXiv preprint*, 2019. arXiv:[1906.12170](https://arxiv.org/abs/1906.12170). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-3d-2d-cnn-blstm-hmm-and-word-ctc-models) [wiki: arxiv-1906.12170](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.12170/article.md)
8. <a id="ref-8"></a>Kandala, P. A., Thanda, A., Margam, D. K., Aralikatti, R. C., Sharma, T., Roy, S., et al. “Speaker Adaptation for Lip-reading Using Visual Identity Vectors.” *Proc. Interspeech 2019*, 2019. <https://www.isca-archive.org/interspeech_2019/kandala19_interspeech.pdf> [wiki: isca-kandala19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19_interspeech/article.md)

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
- [`components/M03/adversarial-speaker-removal-from-signal-encoder.csv`](../../components/M03/adversarial-speaker-removal-from-signal-encoder.csv): M03 topic "adversarial-speaker-removal-from-signal-encoder", every candidate paper with its decision (1526 slot-filled, 18 pattern match, usual design in 6, 3 read in full)
- [`components/M06/lip-landmark-geometric-stream.csv`](../../components/M06/lip-landmark-geometric-stream.csv): M06 topic "lip-landmark-geometric-stream", every candidate paper with its decision (7345 slot-filled, 1116 pattern match, usual design in 368, 5 read in full)
- [`components/M12/grid-sentence-lipreading-protocol.csv`](../../components/M12/grid-sentence-lipreading-protocol.csv): M12 topic "grid-sentence-lipreading-protocol", every candidate paper with its decision (6960 slot-filled, 93 pattern match, usual design in 54, 5 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
