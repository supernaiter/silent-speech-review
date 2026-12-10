# Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction

Matthew Kit Khinn Teng, Haibo Zhang, Takeshi Saitoh. ICASSP 2026, pp. 10477-10481. [doi:10.1109/ICASSP55912.2026.11462334](https://doi.org/10.1109/ICASSP55912.2026.11462334) [arXiv:2507.18863](https://arxiv.org/abs/2507.18863)

## Verdict

At first release (July 2025) the headline 17.4% LRS2 word error rate [[1]](#ref-1) stood below the best earlier visual-only result, 14.6% from Auto-AVSR [[2]](#ref-2), and today USR 2.0 reaches 12.6% [[3]](#ref-3) [later]; the camera-ready 16.0% does not hold, because the authors' later paper states it came from teacher-forced decoding and re-scores the system at 26.9% [[4]](#ref-4) [later], 1.0 point better than Auto-AVSR on the same LRW, LRS2 and LRS3 labels<!--calc-->. The three changed components are standard: landmark-video fusion for sentence lip reading [[5]](#ref-5), text-trained unit-to-word stages [[6]](#ref-6) and a language model fine-tuned on erroneous decoded phonemes [[7]](#ref-7) all came earlier. Evaluation is behind: no spread, test-time decoding unstated, noise level picked on test results. The strongest overreach is "using only LRS3 data" for a front end initialized from Auto-AVSR weights trained on LRW, LRS2 and LRS3.

## Against the field, component by component

### M06 Processing: dense landmark graph fused with video

**Usual approach:** a pixel front end (3D convolution or ResNet-18) is named in 176 of 414 earlier sentence-level lip-reading studies, a landmark stream in 28 and a landmark graph in 5 (Appendix).

**State of the art:** USR 2.0 (2026) holds the best LRS2 result, 12.6%, from video alone [[3]](#ref-3); no later landmark-fusion system reports LRS2 or LRS3.

LipFormer fused visual and landmark streams for sentence lip reading [[5]](#ref-5); Liu et al. fused a lip-point graph with an image branch [[8]](#ref-8). Here the stream takes LRS2 from 17.1% to 16.0% and LRS3 from 17.3% to 20.3% (Table 1), 6.4% fewer and 17.3% more errors<!--calc-->; the authors blame MediaPipe failures (Sec. 4, Sec. 5). In v1 the LRS2 gain was 0.3 points (17.7% to 17.4%). Free-running, the stream helps on both sets: 35.2% to 26.9% and 41.2% to 38.7% [[4]](#ref-4). Verdict: standard.

### M07 Language: NLLB maps phoneme strings to sentences

**Usual approach:** CTC (188 of 414) or attention (168) to characters or sub-words, a neural language model named in 61, a separate unit-to-word stage in 13 (Appendix) [[9]](#ref-9).

**State of the art:** USR 2.0 (2026) reaches 12.6% on LRS2 with no external language model [[3]](#ref-3).

Peymanfard et al. trained a viseme-to-character model on CMU-converted text [[6]](#ref-6); Li et al. fine-tuned GPT-3.5 on decoded phonemes [[7]](#ref-7). New is a pretrained translation model fine-tuned on LRS2 and LRS3 transcripts (Sec. 3). Size matters: LRS2 error falls from 25.59% (Flan-T5) to 18.21% (BART), 17.29% (NLLB-600M) and 16.03% (NLLB-1.3B) (Table 2). Verdict: standard.

### M03 Training: synthetic phoneme errors for the text stage

**Usual approach:** text stages trained on clean strings converted from text [[6]](#ref-6); no earlier study among 5,462 in all signal types trains on random phoneme insertions, deletions and substitutions (Appendix).

**State of the art:** the authors' curriculum with recognizer pseudo-labels (2026) [[10]](#ref-10) [later] reaches 22.2% on LRS2 with greedy decoding.

Table 2 shows 24.93% without and 16.03% with 20% errors (LRS2, landmarks, NLLB-1.3B), 36% fewer errors<!--calc-->. With free-running Stage 1 decoding the authors find no gain: 26.67% clean against 26.55% on LRS2, 35.45% against 36.68% on LRS3 [[10]](#ref-10). Verdict: standard; the variant is new, its benefit is not shown.

### M12 Evaluation: decoding, selection and spread

**Usual approach:** one error rate per system; a run spread is named in 22 of 78 earlier LRS2 studies, a validation set for selection in 3 (Appendix).

**State of the art:** Ma et al. (2022) [[11]](#ref-11) report 27.6 ± 0.2% on LRS2 at 818 hours over ten runs.

The paper does not state how Stage 1 is decoded at test time (Sec. 2 to Sec. 4); its authors later re-score it "rather than the teacher-forced decoding protocol reported in the original work" [[4]](#ref-4). The noise level was chosen "after observing the percentages that can achieve better WER" (v1 Sec. 5.3.2). One named configuration moved from 17.4% (v1) to 16.03% (v2, Table 2), more than the 1.05-point landmark gain, with no spread to tell recipe from noise<!--calc-->. Verdict: behind; the yardstick is the best comparable work [[11]](#ref-11), and 22 earlier LRS2 studies name a spread.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced BBC and TED video | Voiced speech | – | standard |
| M02 Training-only supervision | Phonemes from transcripts (G2P) | Character or sub-word labels | – | standard |
| M03 Training and adaptation | 10-20% random phoneme errors in text-stage training | Clean phoneme strings; of 13 prior (6) | [[10]](#ref-10) 22.2% LRS2, greedy [later] | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | RGB mouth crops; 117 landmarks | Single RGB camera | – | standard |
| M06 Processing and decoding | ST-GCN over 117 landmarks fused with video | Pixel-only front end; of 414 prior (176) | [[3]](#ref-3) 12.6% LRS2, video only [later] | standard |
| M07 Lexicon and LM | NLLB-1.3B on phoneme strings | Neural LM in beam search; of 414 prior (61) | [[3]](#ref-3) 12.6% LRS2, no LM [later] | standard |
| M08 Output | Sentence text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | Official LRS2/LRS3 test transcripts | Public test splits | – | standard |
| M12 Evaluation | One WER per setting; decoding unstated | No spread; of 78 prior LRS2 (56) | [[3]](#ref-3) 12.6% LRS2 [later] | behind |
| M13 Device and cost | Offline GPU evaluation | Mostly not reported | – | standard |

## Where the claims outrun the evidence

- "using only LRS3 data" (Sec. 4) and no extra data in Table 1, yet the front end, CTC projector and decoder come from Auto-AVSR weights trained on LRW, LRS2 and LRS3 (Sec. 3), the 818 hours behind its 27.9% [[2]](#ref-2).
- On LRS3 the landmark-free variant beats the proposed one (17.3% against 20.3%, Table 1), yet Sec. 4 claims the method "surpasses the majority of recent works".
- Sec. 6 credits landmarks with handling lighting and speaker variation; no such test exists.

## What the field needs next

- M12: free-running Stage 1 results over several seeds, decoding mode stated.
- M03: noise level chosen on validation data; synthetic against recognizer-output errors on the same free-running phonemes.
- M06: landmark gain per head-pose bin, missing frames counted.
- M07: Stage 2 text from outside LRS2 and LRS3, with a test-sentence overlap check.

## Questions for the authors

- Were the Stage 1 phonemes behind Tables 1 and 2 decoded with teacher forcing?
- Which Auto-AVSR checkpoint initializes the front end?
- On which data were 20% noise and NLLB-1.3B chosen?
- Do LRS2 or LRS3 test sentences occur in the Stage 2 training text?

## Appendix: literature search

Population: sentence-level lip-reading, VSR and AVSR studies (study record names lip reading, VSR, AVSR or LRS2/LRS3 together with sentence-level, continuous or open-vocabulary recognition), 632 unique studies without the target, versions merged by title. Dated against the first public version (2025-07): prior before 2025-01: 414; [concurrent] 2025-01 to 2026-01: 65; [later]: 52; date unresolved (2025 without month, or no year): 101, all kept in the population. Counts are pattern match over main text, related work included (upper bounds). Of the 22 works the target cites, 14 are in the population (13 prior, 1 [concurrent]); 7 are excluded (the word-level LRW benchmark; NLLB, MediaPipe, text normalization, grapheme-to-phoneme conversion, an audio hybrid CTC/attention method and a 1975 decoding paper); the 38-point graph model (target reference 15) is not in the collection and is described from the target's Table 1.

- M06 lip-landmark-geometric-stream (topic table, appended). Inclusion rule: the population above; landmarks entering the recognizer as a feature stream next to pixels, and graph convolution over landmarks; landmarks used only for cropping do not count. Slot-filled 7,345; pattern match 1,116 unique studies for the table (usual design there: pixel-only CNN front end, 368), 632 for this review. Prior counts: pixel front end 176, landmark stream 28, landmark graph 5 (designs: Liu et al. 2020, a point-cloud graph; the rest citations and a survey); [concurrent] 0. Sentence-level landmark-video fusion read: [[5]](#ref-5), [[8]](#ref-8). Known-item recall 1.0.
- M06 sentence-lipreading-sequence-objective (topic table, appended). Inclusion rule: the population above, classified by sequence objective and by phoneme targets or a separate unit-to-word stage. Pattern match 633 unique studies (632 without the target). Prior counts: CTC 188, attention or sequence-to-sequence 168, character or sub-word output 108, phoneme targets 77, phoneme CTC 15, unit-to-word stage 13 (decoders: [[9]](#ref-9), [[6]](#ref-6), two Fenghour et al. papers, a viseme-to-text model for silent speech). Read: [[9]](#ref-9), [[6]](#ref-6). Known-item recall 1.0.
- M07 use-time-language-model-visual-speech (topic table, appended). Inclusion rule: the population above, plus the whole collection (7,387 unique studies; prior 5,462) for a language model fed decoded phoneme strings. Pattern match 633 unique studies. Prior counts: neural language model 61; language model on phoneme strings 1 in the population (continuous features, not strings) and 1 in the whole collection ([[7]](#ref-7)); [concurrent] 3 ([[12]](#ref-12), a cued-speech agent, a sign-language system). Read: [[7]](#ref-7), [[6]](#ref-6), [[3]](#ref-3). Known-item recall 1.0.
- M03 phoneme-error-augmentation-for-text-reconstruction. Inclusion rule: any decoder in the whole collection whose phoneme-to-text model is trained on synthetically corrupted phoneme strings (insertion, deletion, substitution, masking) or on recognizer outputs; perception studies and audio or image augmentation excluded. Slot-filled 1,526; pattern match 43 unique studies of 7,387 (the three keyword searches combined). Whole-collection keyword matches before 2025-01: corruption terms 6, masking terms 19, all perception or enhancement studies (0 designs); [concurrent] 1 masking design ([[12]](#ref-12)); recognizer-output training: [[7]](#ref-7). Read: [[6]](#ref-6), [[7]](#ref-7), [[10]](#ref-10). Known-item recall 1.0 over the three keyword searches combined (3 of 3: [[12]](#ref-12), [[10]](#ref-10), [[7]](#ref-7)); corruption terms alone find 1 of 3.
- M12 lrs2-visual-only-sentence-evaluation (topic table, appended). Inclusion rule: the LRS2 subset of the population (visual-only WER or CER on LRS2), 126 unique studies; prior 78, [concurrent] 20, [later] 15, date unresolved 13. Prior counts: run spread 22, validation-set selection 3, labelled or total hours 8. Read: [[11]](#ref-11), [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4). Known-item recall 0.86 for this review's seeds (6 of 7 LRS2 decoders the target cites; missed: Zhang et al. 2019, whose index record names no LRS2 WER); 1.0 for the topic table's own seeds.

## References

Numbered by first citation. BibTeX in the same order and keys: [phoneme-level-visual-speech-recognition-via-point-visual-fusion-and-language-model-reconstruction.bib](phoneme-level-visual-speech-recognition-via-point-visual-fusion-and-language-model-reconstruction.bib).

1. <a id="ref-1"></a>Teng, M. K. K., Zhang, H., Saitoh, T. “Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026, 10477-10481. doi:[10.1109/ICASSP55912.2026.11462334](https://doi.org/10.1109/ICASSP55912.2026.11462334). arXiv:[2507.18863](https://arxiv.org/abs/2507.18863). First public as arXiv:2507.18863v1 (2025-07); camera-ready v2 (2026-05). [wiki: arxiv-2507.18863](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.18863/article.md)
2. <a id="ref-2"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; LRS2 visual-only WER 27.9% at 818 h, 14.6% at 3,448 h. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
3. <a id="ref-3"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later]; LRS2 visual-only WER 12.6% with 656 labelled and 2,649 unlabelled hours, no language model. [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
4. <a id="ref-4"></a>Teng, M. K. K., Zhang, H., Saitoh, T. “Head-Pose-Aware Visual Speech Recognition with FiLM Modulation.” *arXiv preprint*, 2026. arXiv:[2606.00751](https://arxiv.org/abs/2606.00751). [later], same authors; re-evaluates the target with greedy decoding. [later] [wiki: arxiv-2606.00751](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.00751/article.md) [wiki: arxiv-2606-00751-hpvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-00751-hpvsr/article.md) [wiki: arxiv-2606-00751-filmhp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-00751-filmhp/article.md)
5. <a id="ref-5"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33, 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). Prior; visual and landmark streams fused for sentence lip reading (GRID, CMLR). [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
6. <a id="ref-6"></a>Peymanfard, J., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Lip reading using external viseme decoding.” *International Conference on Machine Vision and Image Processing (MVIP)*, 2022. doi:[10.1109/MVIP53647.2022.9738749](https://doi.org/10.1109/MVIP53647.2022.9738749). arXiv:[2104.04784](https://arxiv.org/abs/2104.04784). Prior; viseme-to-character model trained on external text converted with the CMU dictionary. [wiki: arxiv-2104.04784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.04784/article.md)
7. <a id="ref-7"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models.” *arXiv preprint*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). Prior; GPT-3.5 fine-tuned on decoded phoneme sequences and candidate transcriptions (intracortical brain-to-text). [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
8. <a id="ref-8"></a>Liu, H., Chen, Z., Yang, B. “Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion.” *Interspeech 2020*, 2020, 3520-3524. doi:[10.21437/Interspeech.2020-3146](https://doi.org/10.21437/Interspeech.2020-3146). Prior; graph over lip key points fused with an image branch. [wiki: isca-liu20r-lipgraph](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r-lipgraph/article.md) [wiki: isca-liu20r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r_interspeech/article.md)
9. <a id="ref-9"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *Interspeech 2019*, 2019, 4135-4139. doi:[10.21437/Interspeech.2019-1669](https://doi.org/10.21437/Interspeech.2019-1669). arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Prior; phoneme CTC with lexicon and language-model FST decoding. First public as arXiv:1807.05162 (2018-07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
10. <a id="ref-10"></a>Teng, M. K. K., Zhang, H., Saitoh, T. “Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2609.20839](https://arxiv.org/abs/2609.20839). [later], same authors; reruns the target's Stage 2 recipes with greedy Stage 1 decoding. [later] [wiki: arxiv-2609.20839](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.20839/article.md) [wiki: arxiv-2609-20839-currnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-20839-currnoise/article.md) [wiki: arxiv-2609-20839-currvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-20839-currvsr/article.md) [wiki: arxiv-2609.20839-pect](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.20839-pect/article.md)
11. <a id="ref-11"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; ten runs per setting, mean and standard deviation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md)
12. <a id="ref-12"></a>Thomas, M., Fish, E., Bowden, R. “VALLR: Visual ASR Language Model for Lip Reading.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025, 2846-2856. doi:[10.1109/ICCV51701.2025.00273](https://doi.org/10.1109/ICCV51701.2025.00273). arXiv:[2503.21408](https://arxiv.org/abs/2503.21408). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-visual-asr-language-model-for-lip-reading) [wiki: arxiv-2503.21408](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21408/article.md) [wiki: iccv25-thomas_vallr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-thomas_vallr/article.md)
