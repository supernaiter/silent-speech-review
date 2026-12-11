# Dual-Stream Former: A Dual-Branch Transformer Architecture for Visual Speech Recognition

Sanghun Jeon, Jieun Lee, Yong-Ju Lee. AI 6(9), 222, 2025. [doi:10.3390/ai6090222](https://doi.org/10.3390/ai6090222)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt English letters, digits and words; 40 speakers, 185 classes | Benchmark or self-recorded speech video |  | ● Standard |
| M02 Teacher signal | Character labels; CTC/attention loss | Word or character labels |  | ● Standard |
| M03 Train / calibrate | Supervised from scratch, no pretraining | Supervised training |  | ● Standard |
| M04 Use-time act | Pre-cut 3 s word clips, offline | Pre-cut clips, offline |  | ● Standard |
| M05 Sensing | Head-mounted webcam; 88x88 grayscale crops | Grayscale mouth crops |  | ● Standard |
| M06 Decoding | Swin-B + Conformer + decoder, CTC/attention | 3D convolution + ResNet trunk | 46 of 59 | ● Standard (Swin with Conformer already in SwinLip; Conformer untested.) |
| M07 Runtime aids | CTC/attention beam search; lexicon not stated | Closed word set or language model |  | ● Standard |
| M08 Output | Character string for one word | Word class |  | ● Standard |
| M09 Confirmation | None | None |  | – Not applicable |
| M10 Correction | None | None |  | – Not applicable |
| M11 Eval reference | Prompted word labels | Prompted or benchmark labels |  | ● Standard |
| M12 Evaluation | Headline on tuning split; ten-speaker test | No test kept apart from tuning, or not stated | 7 of 10 | ● Standard (p-values do not fit ten participants.) |
| M13 Hardware & limits | 168.6 M parameters; no inference timing | Parameters, offline |  | ● Standard |

</details>

## Verdict

The headline 3.46% character error rate [[1]](#ref-1) has no comparator outside the paper: it comes from the authors' unreleased 185-class corpus of letters, digits and words, on the split that also tuned the model, while a Swin encoder with Conformer blocks had already reached 59.41% on LRW-1000 [[2]](#ref-2) and the best result there is now 60.72% [[3]](#ref-3) [concurrent]. The visual encoder (M06) is standard: SwinLip [[2]](#ref-2), cited but not discussed, joined Swin attention and Conformer modelling nine months earlier, and the paper's own evidence is a 0.59-point lead over ViT, one run each<!--calc-->. Nothing measures the Conformer or a second branch: all rows of Table 3 share one Conformer, and Table 1 is one stream. Evaluation (M12) is standard: a separate test on ten new speakers is better practice than most self-recorded word studies (Appendix), but its p-values, down to 1.1129 × 10−70, do not fit the participant-wise test claimed in Sec. 1<!--calc-->. Phoneme-group rates differ between Sec. 5.3 and Table 5.

## Against the field, component by component

### M06 Processing: Swin front end with Conformer back end

**Usual approach:** A 3D-convolution stem with a ResNet trunk, named in 46 of 59 earlier word-level lip readers with source text (Appendix), as in the CNN rows of Table 3. Video transformer front ends date from 2021 [[4]](#ref-4), one earlier decoder uses Swin attention [[2]](#ref-2), and the Conformer CTC/attention back end follows Ma et al. [[5]](#ref-5) (Sec. 4.3). The departure is size: Swin-B in a 168.6 M-parameter model (Tables 1 and 3).

**State of the art:** In 2025, InfoSyncNet [[3]](#ref-3) [concurrent] reaches 60.72% on LRW-1000 and 91.98% on LRW with word boundaries and a ResNet front end; Swin front ends reach 59.41% [[2]](#ref-2) and 56.1% [[6]](#ref-6) [concurrent]. The paper reports neither benchmark.

SwinLip integrates "Convolution-augmented Transformer (Conformer) temporal embeddings" into Swin (Abstract) and beat its same-back-end ResNet-18 baseline on LRW-1000, 59.41% against 55.16% (Table 3): the matched public test this paper lacks. In Table 3 only the front end changes; Swin leads ViT by 0.59 points, 15% relative, on the tuning split with no run spread<!--calc-->. Word-level decoders classify the word (Sec. 4.3 of [[2]](#ref-2)); this one spells it, with no word accuracy (Sec. 4.4). Verdict: standard; the design was in prior work and the pairing that names the model is never isolated (Table 3).

### M12 Evaluation: tuning split and held-out speakers

**Usual approach:** Of 10 earlier self-recorded word lip-reading studies, 7 keep no test set apart from training and tuning data or do not state the division (Appendix), e.g. a random 80/20 split [[7]](#ref-7). Two are the first author's uncited 2022 studies with 40 speakers and 100 repetitions, one with the same split [[8]](#ref-8) [[9]](#ref-9). The paper adds a ten-speaker test (Sec. 5.4), but its headline comes from the split that tuned and selected the model (Sec. 4.3, 4.5).

**State of the art:** Nothing else is scored on this corpus; the nearest held-out result, 95.42% on ten Indonesian words in 2024 [[10]](#ref-10), shares no words or metric.

Validation takes repetitions 21-30, 51-60 and 81-90 of every word and speaker (Sec. 4.3), leaving same-speaker neighbours in training. The held-out test gives 4.06% (SD 1.79%) over ten new speakers (Sec. 5.4), 0.60 points above the headline<!--calc-->. Its statistics fail: a paired t test over ten participants has nine degrees of freedom, so whatever the correlation, p = 1.1129 × 10−70 needs t above 10^8<!--calc-->. The smallest p goes with the smallest effect (ViT), and the 3.70-4.41% bootstrap interval is a third as wide as ten participants allow<!--calc-->. The unit cannot be ten participants and is not stated<!--calc-->, so "participant-wise statistical significance" (Sec. 1) and the Swin-over-ViT gap on new speakers are not shown. The authors plan leave-one-speaker-out tests (Sec. 4.5). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt English letters, digits and words; 40 speakers, 185 classes | Benchmark or self-recorded speech video | – | standard |
| M02 Training-only supervision | Character labels; CTC/attention loss | Word or character labels | – | standard |
| M03 Training and adaptation | Supervised from scratch, no pretraining | Supervised training | – | standard |
| M04 Use-time action | Pre-cut 3 s word clips, offline | Pre-cut clips, offline | – | standard |
| M05 Sensors | Head-mounted webcam; 88x88 grayscale crops | Grayscale mouth crops | – | standard |
| M06 Processing and decoding | Swin-B + Conformer + decoder, CTC/attention | 3D convolution + ResNet trunk (46) | – | standard |
| M07 Lexicon and LM | CTC/attention beam search; lexicon not stated | Closed word set or language model | – | standard |
| M08 Output | Character string for one word | Word class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word labels | Prompted or benchmark labels | – | standard |
| M12 Evaluation | Headline on tuning split; ten-speaker test | No test kept apart from tuning, or not stated (7) | – | standard |
| M13 Device and cost | 168.6 M parameters; no inference timing | Parameters, offline | – | standard |

## Where the claims outrun the evidence

- "Dual-branch": the Swin features "are processed by the Conformer", then the decoder (Sec. 3; Table 1).
- Sec. 6 credits Swin-Conformer "synergy", but the Conformer is fixed in Table 3 and the only evidence is unnumbered "preliminary internal experiments" (Sec. 5.3), as the authors concede (Sec. 6).
- Phoneme groups: the opening paragraph of Sec. 5.3 gives bilabials 9.49% to 6.28%, alveolars 10.64% to 6.82% and labiodentals 14.08% to 8.55%; Table 5, the later paragraphs and Sec. 6 give 9.44% to 5.26%, 11.24% to 6.39% and 15.70% to 9.25%, and the bilabial 5.26% is called a "marginally lower accuracy". The source of the 30 word pairs is not stated (Sec. 5.3).
- "A new high-resolution dataset" (Sec. 1): the 2022 corpus of the same first author already had 40 speakers, 20 female, 1920 × 1080 video, 100 repetitions and this split [[8]](#ref-8), uncited; the model sees 88 × 88 crops (Sec. 4.2).
- Sec. 3 claims robustness "for both the Korean and English language tasks"; only English is tested.

## What the field needs next

- M06: score the encoder on LRW and LRW-1000 against SwinLip [[2]](#ref-2) and InfoSyncNet [[3]](#ref-3).
- M06: an ablation with seeds that swaps the back end with Swin fixed.
- M12: speaker-held-out folds, separate tuning data, statistics over speakers, a released corpus.

## Questions for the authors

- Which unit entered the paired t tests and the bootstrap: participants, words or utterances?
- Which phoneme-group values are correct, and where do the 30 word pairs come from?
- Were baselines tuned per front end?
- Is decoding constrained to the 185 classes, and what is the word accuracy?
- Are speakers or recordings of the 2022 Sensors corpora reused?

## Appendix: literature search

Target first public 2025-09-09 (AI 6(9):222; received 2025-07-28; no preprint found). Prior: before 2025-03-09; [concurrent]: 2025-03-09 to 2026-03-09; [later]: after. SwinLip (SSRN, 2024-12-14) is prior; ST3D (2025-04-08) and InfoSyncNet (2025-06-30) are [concurrent].

- M06, topic word-lipreading-window-attention-visual-encoder (topic table). Inclusion rule: word-level lip-reading decoders (visual-only or audio-visual) reporting top-1 accuracy on LRW or LRW-1000, merged by real title, plus every word-level decoder the target cites; sentence-level systems that use LRW only for pre-training, keyword spotting, synthesis, enhancement, datasets and surveys excluded; the target, which reports neither benchmark, is classified by its front end only. Counts: slot-filled 7,345 unique studies; keyword matches 249 unique studies, every one decided. Prior: 69 decoders, 59 with source text; 3D convolution and a ResNet trunk named in 46 of 59 (keyword matches); windowed (Swin-type) attention 1 of 69 [[2]](#ref-2), with Conformer blocks; transformer front end 3 of 69. Whole-collection search for swin or shifted window: before 2025-03-09 one lip-reading decoder [[2]](#ref-2) and one synthesis encoder. [concurrent]: 9 decoders, one with a Swin front end [[6]](#ref-6). Read: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[3]](#ref-3). Known-item recall 1.0 (8 of 8 cited word-level decoders with a record; two cited decoders without a record decided on the target's description).
- M12, topic self-recorded-word-lipreading-test-separation (topic table). Inclusion rule: deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors, first public 2016-01 to 2025-03-09, labelled from the passage on data division (test set kept apart from training and tuning data / training and validation, or train and test only / not stated); sentence transcription, letters, few-shot enrolment, non-camera sensors and dataset papers excluded. Counts: slot-filled 6,960 unique studies; keyword matches 407 unique studies; the topic table's 9 studies to 2024-10 plus 1 from its candidates first public 2024-10 to 2025-03-09 (Assamese digits, January 2025); design labels per study: test kept apart 3, training/validation or train/test only 2, not stated 5. The 10 come from 7 groups, 3 from one group and 2 from the target's first author [[8]](#ref-8) [[9]](#ref-9). Read: [[7]](#ref-7), [[10]](#ref-10), [[8]](#ref-8), [[9]](#ref-9). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jeon, S., Lee, J., Lee, Y. “Dual-Stream Former: A Dual-Branch Transformer Architecture for Visual Speech Recognition.” *AI*, 2025, 6(9), 222. doi:[10.3390/ai6090222](https://doi.org/10.3390/ai6090222). Target. Published 9 September 2025. [wiki: doi-10.3390-ai6090222](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-ai6090222/article.md)
2. <a id="ref-2"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Prior (SSRN preprint 14 December 2024); Swin windowed attention with Conformer temporal blocks for word-level lip reading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer) [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
3. <a id="ref-3"></a>Xue, J., Liu, X., Wu, X., Yu, F., Wang, J. “InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition.” *International Joint Conference on Neural Networks (IJCNN)*, 2025, 1-8. doi:[10.1109/IJCNN64981.2025.11228396](https://doi.org/10.1109/IJCNN64981.2025.11228396). arXiv:[2508.02460](https://arxiv.org/abs/2508.02460). Concurrent; best LRW-1000 result with word boundaries. [concurrent] [wiki: arxiv-2508.02460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.02460/article.md)
4. <a id="ref-4"></a>Serdyuk, D., Braga, O., Siohan, O. “Audio-Visual Speech Recognition is Worth 32x32x8 Voxels.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2021, 796-802. doi:[10.1109/ASRU51503.2021.9688191](https://doi.org/10.1109/ASRU51503.2021.9688191). arXiv:[2109.09536](https://arxiv.org/abs/2109.09536). Prior; video transformer front end in place of 3D convolution. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-is-worth-32x32x8-voxels) [wiki: arxiv-2109.09536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.09536/article.md)
5. <a id="ref-5"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; ResNet-18 + Conformer with hybrid CTC/attention; the recipe the target follows. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
6. <a id="ref-6"></a>Zhang, X., Hu, Y., Liu, X., Gu, Y., Li, T., Yin, J., et al. “A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model.” *Sensors*, 2025, 25(8), 2366. doi:[10.3390/s25082366](https://doi.org/10.3390/s25082366). Concurrent; Swin Transformer with 3D convolution for word-level lip reading. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model) [wiki: doi-10.3390-s25082366](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25082366/article.md) [wiki: mdpi-s25082366_ptm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-s25082366_ptm/article.md) [wiki: pmc-12031098-ptmst3d](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031098-ptmst3d/article.md) [wiki: pmc-12031098-st3d-ptm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031098-st3d-ptm/article.md)
7. <a id="ref-7"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Prior; self-recorded digits; random 80/20 split. [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
8. <a id="ref-8"></a>Jeon, S., Kim, M. S. “Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications.” *Sensors*, 2022, 22(20), 7738. doi:[10.3390/s22207738](https://doi.org/10.3390/s22207738). Prior, same first author; 40 speakers, 100 repetitions per keyword, 1920 x 1080, validation on repetitions 21-30, 51-60 and 81-90; not cited by the target. [wiki: doi-10.3390-s22207738](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22207738/article.md) [wiki: pmc-9609693-mavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9609693-mavsr/article.md)
9. <a id="ref-9"></a>Jeon, S., Kim, M. S. “End-to-End Lip-Reading Open Cloud-Based Speech Architecture.” *Sensors*, 2022, 22(8), 2938. doi:[10.3390/s22082938](https://doi.org/10.3390/s22082938). Prior, same first author; 40 speakers repeating 20 keywords 100 times; not cited by the target. [wiki: doi-10.3390-s22082938](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22082938/article.md) [wiki: pmc-9029225-cloudlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9029225-cloudlip/article.md)
10. <a id="ref-10"></a>Aripin, Setiawan, A. “Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network.” *Applied Computational Intelligence and Soft Computing*, 2024, 6479124. doi:[10.1155/2024/6479124](https://doi.org/10.1155/2024/6479124). Prior; self-recorded Indonesian words; separate 10% test set. [wiki: acisc-6479124-inlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acisc-6479124-inlip/article.md)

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
- [`components/M06/word-lipreading-window-attention-visual-encoder.csv`](../../components/M06/word-lipreading-window-attention-visual-encoder.csv): M06 topic "word-lipreading-window-attention-visual-encoder", every candidate paper with its decision (7345 slot-filled, 249 pattern match, usual design in 41, 6 read in full)
- [`components/M12/self-recorded-word-lipreading-test-separation.csv`](../../components/M12/self-recorded-word-lipreading-test-separation.csv): M12 topic "self-recorded-word-lipreading-test-separation", every candidate paper with its decision (6960 slot-filled, 407 pattern match, usual design in 7, 4 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Automatic lipreading using convolutional neural networks and orthogonal moments](../automatic-lipreading-using-convolutional-neural-networks-and-orthogonal-moments/) (2025). Its 98.65% AVLetters2 letter accuracy has no stated test split; the baselines it beats by 39 points are AVLetters results from a different corpus.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
