# Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction

Matthew Kit Khinn Teng, Haibo Zhang, Takeshi Saitoh. ICASSP 2026, pp. 10477-10481. [doi:10.1109/ICASSP55912.2026.11462334](https://doi.org/10.1109/ICASSP55912.2026.11462334) [arXiv:2507.18863](https://arxiv.org/abs/2507.18863)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced BBC and TED video | Voiced speech |  | ● Standard (LRS2/LRS3 lineage.) |
| M02 Teacher signal | Phonemes from transcripts (G2P) | Character or sub-word labels |  | ● Standard (Phoneme targets in 78 of 429 prior.) |
| M03 Train / calibrate | 10-20% random phoneme errors in text-stage training | Clean phoneme strings; of 13 prior | 6 of 13 | ● Standard (Little or no gain free-running [@teng2026pect].) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | RGB mouth crops; 117 landmarks | Single RGB camera |  | ● Standard (Landmarks from the same frames.) |
| M06 Decoding | ST-GCN over 117 landmarks fused with video | Pixel-only front end; of 429 prior | 178 of 429 | ● Standard (Prior fusion [@sheng2022asstgcn].) |
| M07 Runtime aids | NLLB-1.3B on phoneme strings | Neural LM in beam search; of 429 prior | 61 of 429 | ● Standard (Priors [@peymanfard2021external] [@li2024braintotext].) |
| M08 Output | Sentence text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline.) |
| M11 Eval reference | Official LRS2/LRS3 test transcripts | Public test splits |  | ● Standard (Unchanged.) |
| M12 Evaluation | One WER per setting; decoding unstated | No spread; of 79 prior LRS2 | 55 of 79 | ▼ Behind (Yardstick [@ma2022visual].) |
| M13 Hardware & limits | Offline GPU evaluation | Mostly not reported |  | ● Standard (No cost.) |

</details>

## Verdict

At first release (July 2025) the 17.4% LRS2 word error rate [[1]](#ref-1) stood below the best earlier visual-only result, 14.6% from Auto-AVSR [[2]](#ref-2); USR 2.0 now reaches 12.6% [[3]](#ref-3) [later]. Per the authors' later paper the camera-ready 16.0% (LRS2) and 20.3% (LRS3) are teacher-forced figures; free-running they are 26.9% and 38.7%, against 33.0% and 29.8% for Auto-AVSR fine-tuned from the same weights on the same data [[4]](#ref-4) (Sec. 4.7, Table 3) [later]. M06 and M07 are standard: landmark-video fusion [[5]](#ref-5) [[6]](#ref-6) and text-trained unit-to-word stages [[7]](#ref-7) came earlier. M03 is standard because its gain is not shown once Stage 1 runs free. Evaluation is behind: test-time decoding unstated, noise level chosen after test results. The strongest overreach is "using only LRS3 data" for a front end initialized from Auto-AVSR weights.

## Against the field, component by component

### M06 Processing: dense landmark graph fused with video

**Usual approach:** a pixel front end (3D convolution or ResNet-18) is named in 178 of 429 earlier sentence-level lip-reading studies, a landmark stream in 30 and a landmark graph in 5 (Appendix).

**State of the art:** USR 2.0 (2026) holds the best LRS2 result, 12.6%, video-only with added unlabelled video [[3]](#ref-3); no later landmark-fusion system reports LRS2 or LRS3.

Sheng et al. fused a graph over 38 lip landmarks with video on LRS2 and LRS3 (55.7% and 62.7%, target Table 1) [[5]](#ref-5); LipFormer fused landmark and visual streams on GRID and CMLR [[6]](#ref-6); Liu et al. did so for word-level, audio-visual LRW [[8]](#ref-8). Here the stream takes LRS2 from 17.1% to 16.0% and LRS3 from 17.3% to 20.3% (Table 1), 6.4% fewer and 17.3% more errors<!--calc-->. Free-running it helps on both: 35.2% to 26.9% and 41.2% to 38.7% [[4]](#ref-4). Verdict: standard.

### M07 Language: NLLB maps phoneme strings to sentences

**Usual approach:** CTC (190 of 429) or attention (170) to characters or sub-words, a neural language model named in 61, a separate unit-to-word stage in 13 (Appendix) [[9]](#ref-9).

**State of the art:** USR 2.0 (2026) reaches 12.6% on LRS2 with no external language model [[3]](#ref-3).

Peymanfard et al. trained a viseme-to-character model on converted text [[7]](#ref-7); Li et al. fine-tuned GPT-3.5 on decoded phonemes [[10]](#ref-10). New is a pretrained translation model (Sec. 3). LRS2 error is 25.59% with Flan-T5 and 18.21% with BART; within NLLB, 600M to 1.3B gives 17.29% to 16.03% (Table 2). Verdict: standard.

### M03 Training: synthetic phoneme errors for the text stage

**Usual approach:** text stages trained on clean strings converted from text [[7]](#ref-7). Fenghour et al. corrupted viseme strings at random only at test time, to probe a trained converter [[11]](#ref-11); no earlier study among 5,787 in all signal types trains on such errors (Appendix).

**State of the art:** the authors' pseudo-label curriculum (2026) [[12]](#ref-12) [later] reaches 22.2% on LRS2 with greedy decoding on a head-pose Stage 1; on this paper's Stage 1 its best is 24.35%.

Table 2 shows 24.93% without and 16.03% with 20% errors (LRS2, landmarks, NLLB-1.3B), 36% fewer errors<!--calc-->. With free-running Stage 1 the authors' later Table 2 shows little or no gain: 26.67% clean against 26.55% on LRS2, 35.45% against 36.68% on LRS3 [[12]](#ref-12). Verdict: standard; the training variant is new, its benefit is not shown.

### M12 Evaluation: decoding, selection and spread

**Usual approach:** one error rate per system; a run spread is named in up to 24 of 79 earlier LRS2 studies, a validation set for selection in 3 (Appendix).

**State of the art:** Ma et al. (2022) [[13]](#ref-13) report 27.6 ± 0.2% on LRS2 at 818 hours over ten runs.

The paper does not state how Stage 1 is decoded at test time (Sec. 2 to Sec. 4); its authors later re-score it "rather than the teacher-forced decoding protocol reported in the original work" [[4]](#ref-4) (Sec. 4.7). The noise level was chosen "after observing the percentages that can achieve better WER" (v1 Sec. 5.3.2), and the only WERs reported are test-set WERs<!--calc-->. These gaps undo the headline 16.0% and 20.3% and the choice of 20% noise. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced BBC and TED video | Voiced speech | – | standard |
| M02 Training-only supervision | Phonemes from transcripts (G2P) | Character or sub-word labels | – | standard |
| M03 Training and adaptation | 10-20% random phoneme errors in text-stage training | Clean phoneme strings; of 13 prior (6) | [[12]](#ref-12) 22.2% LRS2, head-pose Stage 1, greedy [later] | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | RGB mouth crops; 117 landmarks | Single RGB camera | – | standard |
| M06 Processing and decoding | ST-GCN over 117 landmarks fused with video | Pixel-only front end; of 429 prior (178) | [[3]](#ref-3) 12.6% LRS2, 656+2,649 h [later] | standard |
| M07 Lexicon and LM | NLLB-1.3B on phoneme strings | Neural LM in beam search; of 429 prior (61) | [[3]](#ref-3) 12.6% LRS2, no LM, 656+2,649 h [later] | standard |
| M08 Output | Sentence text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | Official LRS2/LRS3 test transcripts | Public test splits | – | standard |
| M12 Evaluation | One WER per setting; decoding unstated | No spread; of 79 prior LRS2 (55) | [[13]](#ref-13) 27.6 ± 0.2% LRS2, ten runs, 818 h | behind |
| M13 Device and cost | Offline GPU evaluation | Mostly not reported | – | standard |

## Where the claims outrun the evidence

- "using only LRS3 data" (Sec. 4) and no extra data in Table 1, yet the front end, CTC projector and decoder come from Auto-AVSR weights trained on LRW, LRS2 and LRS3 (Sec. 3); the checkpoint is not named, and the authors' later systems start from the 3,448-hour model [[4]](#ref-4).
- On LRS3 the method "surpasses the majority of recent works" (Sec. 4), true of 20.3% (6 of 9 other rows, Table 1), though the authors concede landmarks may hurt there (Sec. 4, Sec. 6); free-running, 38.7% [[4]](#ref-4) beats 3<!--calc-->.
- Sec. 6 credits landmarks with handling lighting and speaker variation; no such test exists.

## What the field needs next

- M12: free-running Stage 1 results over several seeds, decoding mode stated.
- M03: noise level chosen on validation data; synthetic against recognizer-output errors.
- M06: landmark gain per head-pose bin.
- M07: Stage 2 text checked for overlap with test sentences.

## Questions for the authors

- Were the Stage 1 phonemes behind Tables 1 and 2 decoded with teacher forcing, in v1 as well?
- Which Auto-AVSR checkpoint initializes the front end?
- On which data were 20% noise and NLLB-1.3B chosen?
- Which free-running LRS3 value is final: 38.7% or 35.96% (Tables 3 and 4 of the later paper)?
- Do LRS2 or LRS3 test sentences occur in the Stage 2 training text?

## Appendix: literature search

Population: sentence-level lip-reading, VSR and AVSR studies (study record names lip reading, VSR, AVSR or LRS2/LRS3 together with sentence-level, continuous or open-vocabulary recognition), 624 unique studies without the target, versions merged by title and by ISCA archive id. Dated against the first public version (2025-07): prior before 2025-01: 429; [concurrent] 2025-01 to 2026-01: 109 (studies dated 2025 without a month included); [later]: 52; date unresolved: 34 (32 dated 2026 without a month, 2 with no year), all kept in the population. Counts are pattern match over main text, related work included (upper bounds). Of the 22 works the target cites, 14 are in the population (13 prior, 1 [concurrent]); 7 are excluded (the word-level LRW benchmark; NLLB, MediaPipe, text normalization, grapheme-to-phoneme conversion, an audio hybrid CTC/attention method and a 1975 decoding paper); Sheng et al. [[5]](#ref-5) (target reference 15) is not in the collection and is described from the target's Table 1.

- M06 lip-landmark-geometric-stream (topic table, appended). Inclusion rule: the population above; landmarks entering the recognizer as a feature stream next to pixels, and graph convolution over landmarks; landmarks used only for cropping do not count. Slot-filled 7,345; pattern match 1,116 unique studies for the table (usual design there: pixel-only CNN front end, 368), 624 for this review. Prior counts: pixel front end 178, landmark stream 30, landmark graph 5 (designs: [[8]](#ref-8) and a point-cloud graph, both word-level LRW; the rest citations and a survey); [concurrent] landmark stream 5 (designs: landmark coordinates added to a 3D CNN on GRID, a keypoint multistream network for lip reading and sign language). Sentence-level landmark-video fusion read: [[6]](#ref-6). Known-item recall 1.0.
- M06 sentence-lipreading-sequence-objective (topic table, appended). Inclusion rule: the population above, classified by sequence objective and by phoneme targets or a separate unit-to-word stage. Pattern match 633 unique studies for the table, 624 for this review. Prior counts: CTC 190, attention or sequence-to-sequence 170, character or sub-word output 109, phoneme targets 78, phoneme CTC 15, unit-to-word stage 13 (6 decoders: [[9]](#ref-9), [[7]](#ref-7), [[11]](#ref-11), two other Fenghour et al. papers, a viseme-to-text model for silent speech). Read: [[9]](#ref-9), [[7]](#ref-7), [[11]](#ref-11). Known-item recall 1.0.
- M07 use-time-language-model-visual-speech (topic table, appended). Inclusion rule: the population above, plus the whole collection (7,274 unique studies; prior 5,787) for a language model fed decoded phoneme or viseme strings. Prior counts: neural language model 61; language model on phoneme strings 1 in the population (continuous features, not strings) and 3 matches in the whole collection (2 studies: [[10]](#ref-10), and [[11]](#ref-11), whose GPT ranks word candidates); [concurrent] 3 ([[14]](#ref-14), a cued-speech agent, a sign-language system). Read: [[10]](#ref-10), [[7]](#ref-7), [[3]](#ref-3). Known-item recall 1.0.
- M03 phoneme-error-augmentation-for-text-reconstruction. Inclusion rule: any decoder in the whole collection whose phoneme- or viseme-to-text model is trained on synthetically corrupted unit strings (insertion, deletion, substitution, swapping, masking) or on recognizer outputs; perception studies and audio or image augmentation excluded. Full-text keyword search over 7,274 unique studies (phoneme or viseme terms with corruption, masking or language-model terms): 47 matches; before 2025-01: corruption terms 8, masking terms 21 (none trains on corrupted strings; [[11]](#ref-11) corrupts visemes only at test time, the rest are perception, enhancement or neural-decoding studies); [concurrent] masking design [[14]](#ref-14); recognizer-output training: [[10]](#ref-10). Recall sample: 30 of the 44 full-text matches outside the record search, each read at the matching passage, none with the design. Read: [[7]](#ref-7), [[11]](#ref-11), [[10]](#ref-10), [[12]](#ref-12). Known-item recall 1.0 (3 of 3: [[14]](#ref-14), [[12]](#ref-12), [[10]](#ref-10)); corruption terms alone find 1 of 3.
- M12 lrs2-visual-only-sentence-evaluation (topic table, appended). Inclusion rule: the LRS2 subset of the population (visual-only WER or CER on LRS2), 125 unique studies; prior 79, [concurrent] 24, [later] 15, date unresolved 7. Prior counts: run spread up to 24, validation-set selection 3, labelled or total hours 8. Read: [[13]](#ref-13), [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4). Known-item recall 0.86 for this review's seeds (6 of 7 LRS2 decoders the target cites; missed: Zhang et al. 2019); 1.0 for the topic table's own seeds.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Teng, M. K. K., Zhang, H., Saitoh, T. “Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026, 10477-10481. doi:[10.1109/ICASSP55912.2026.11462334](https://doi.org/10.1109/ICASSP55912.2026.11462334). arXiv:[2507.18863](https://arxiv.org/abs/2507.18863). First public as arXiv:2507.18863v1 (2025-07); camera-ready v2 (2026-05). [wiki: arxiv-2507.18863](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.18863/article.md)
2. <a id="ref-2"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; LRS2 visual-only WER 27.9% at 818 h, 14.6% at 3,448 h. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
3. <a id="ref-3"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later]; LRS2 visual-only WER 12.6% with 656 labelled and 2,649 unlabelled hours, no language model. [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
4. <a id="ref-4"></a>Teng, M. K. K., Zhang, H., Saitoh, T. “Head-Pose-Aware Visual Speech Recognition with FiLM Modulation.” *arXiv preprint*, 2026. arXiv:[2606.00751](https://arxiv.org/abs/2606.00751). [later], same authors; re-evaluates the target with greedy decoding. [later] [wiki: arxiv-2606.00751](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.00751/article.md) [wiki: arxiv-2606-00751-hpvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-00751-hpvsr/article.md) [wiki: arxiv-2606-00751-filmhp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-00751-filmhp/article.md)
5. <a id="ref-5"></a>Sheng, C., Zhu, X., Xu, H., Pietikainen, M., Liu, L. “Adaptive Semantic-Spatio-Temporal Graph Convolutional Network for Lip Reading.” *IEEE Transactions on Multimedia*, 2022, 24, 3545-3557. doi:[10.1109/TMM.2021.3102433](https://doi.org/10.1109/TMM.2021.3102433). Prior; graph convolution over 38 lip landmarks fused with video, LRS2 and LRS3 WER as listed in the target's Table 1.
6. <a id="ref-6"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33, 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). Prior; visual and landmark streams fused for sentence lip reading (GRID, CMLR). [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
7. <a id="ref-7"></a>Peymanfard, J., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Lip reading using external viseme decoding.” *International Conference on Machine Vision and Image Processing (MVIP)*, 2022. doi:[10.1109/MVIP53647.2022.9738749](https://doi.org/10.1109/MVIP53647.2022.9738749). arXiv:[2104.04784](https://arxiv.org/abs/2104.04784). Prior; viseme-to-character model trained on external text converted with the CMU dictionary. [wiki: arxiv-2104.04784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.04784/article.md)
8. <a id="ref-8"></a>Liu, H., Chen, Z., Yang, B. “Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion.” *Interspeech 2020*, 2020, 3520-3524. doi:[10.21437/Interspeech.2020-3146](https://doi.org/10.21437/Interspeech.2020-3146). Prior; graph over lip key points fused with an image branch. [wiki: isca-liu20r-lipgraph](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r-lipgraph/article.md) [wiki: isca-liu20r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r_interspeech/article.md)
9. <a id="ref-9"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *Interspeech 2019*, 2019, 4135-4139. doi:[10.21437/Interspeech.2019-1669](https://doi.org/10.21437/Interspeech.2019-1669). arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Prior; phoneme CTC with lexicon and language-model FST decoding. First public as arXiv:1807.05162 (2018-07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
10. <a id="ref-10"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models.” *arXiv preprint*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). Prior; GPT-3.5 fine-tuned on decoded phoneme sequences and candidate transcriptions (intracortical brain-to-text). [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
11. <a id="ref-11"></a>Fenghour, S., Chen, D., Guo, K., Li, B., Xiao, P. “An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading.” *Sensors*, 2021, 21(23), 7890. doi:[10.3390/s21237890](https://doi.org/10.3390/s21237890). Prior; random viseme deletion, insertion, substitution and swapping applied at evaluation to test an LRS2 viseme-to-word converter. [wiki: doi-10.3390-s21237890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21237890/article.md)
12. <a id="ref-12"></a>Teng, M. K. K., Zhang, H., Saitoh, T. “Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2609.20839](https://arxiv.org/abs/2609.20839). [later], same authors; reruns the target's Stage 2 recipes with greedy Stage 1 decoding. [later] [wiki: arxiv-2609.20839](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.20839/article.md) [wiki: arxiv-2609-20839-currnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-20839-currnoise/article.md) [wiki: arxiv-2609-20839-currvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-20839-currvsr/article.md) [wiki: arxiv-2609.20839-pect](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.20839-pect/article.md)
13. <a id="ref-13"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; ten runs per setting, mean and standard deviation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md)
14. <a id="ref-14"></a>Thomas, M., Fish, E., Bowden, R. “VALLR: Visual ASR Language Model for Lip Reading.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025, 2846-2856. doi:[10.1109/ICCV51701.2025.00273](https://doi.org/10.1109/ICCV51701.2025.00273). arXiv:[2503.21408](https://arxiv.org/abs/2503.21408). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-visual-asr-language-model-for-lip-reading) [wiki: arxiv-2503.21408](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21408/article.md) [wiki: iccv25-thomas_vallr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-thomas_vallr/article.md)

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
- [`components/M03/phoneme-error-augmentation-for-text-reconstruction.csv`](../../components/M03/phoneme-error-augmentation-for-text-reconstruction.csv): M03 topic "phoneme-error-augmentation-for-text-reconstruction", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/lip-landmark-geometric-stream.csv`](../../components/M06/lip-landmark-geometric-stream.csv): M06 topic "lip-landmark-geometric-stream", every candidate paper with its decision (7345 slot-filled, 1116 pattern match, usual design in 368, 5 read in full)
- [`components/M06/sentence-lipreading-sequence-objective.csv`](../../components/M06/sentence-lipreading-sequence-objective.csv): M06 topic "sentence-lipreading-sequence-objective", every candidate paper with its decision (7345 slot-filled, 633 pattern match, usual design in 291, 6 read in full)
- [`components/M07/use-time-language-model-visual-speech.csv`](../../components/M07/use-time-language-model-visual-speech.csv): M07 topic "use-time-language-model-visual-speech", every candidate paper with its decision (119 slot-filled, 633 pattern match, usual design in 143, 4 read in full)
- [`components/M12/lrs2-visual-only-sentence-evaluation.csv`](../../components/M12/lrs2-visual-only-sentence-evaluation.csv): M12 topic "lrs2-visual-only-sentence-evaluation", every candidate paper with its decision (6960 slot-filled, 127 pattern match, usual design in 4, 7 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
