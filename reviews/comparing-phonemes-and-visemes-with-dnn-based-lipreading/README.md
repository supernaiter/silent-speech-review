# Comparing Phonemes and Visemes with DNN-based Lipreading

Kwanchiva Thangthai, Helen L. Bear, Richard Harvey. BMVC 2017 Workshop on Deep Learning for Machine Lip Reading, 2017. [arXiv:1805.02924](https://arxiv.org/abs/1805.02924)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read TIMIT sentences, voiced | Read speech |  | ● Standard (No user training action.) |
| M02 Teacher signal | Frame targets from visual SAT alignment | Forced-alignment frame labels |  | ● Standard (Tied states of the viseme or phoneme system.) |
| M03 Train / calibrate | Kaldi SAT, fMLLR, RBM pretraining | Kaldi recipe |  | ● Standard (SI fMLLR not described.) |
| M04 Use-time act | Offline, video only | Offline |  | ● Standard (No audio at test.) |
| M05 Sensing | Frontal mouth ROI; DCT 44 or Eigenlips 30 | Camera mouth ROI |  | ● Standard (Eigenlips beat DCT in every row.) |
| M06 Decoding | CD-DNN-HMM, 6 x 2048, WFST | HMM (150 of 162 prior); hybrid DNN-HMM 16 | 150 of 8,995 | ● Standard (Same-group DNN-HMM prior in 2015 [@thangthai2015improving].) |
| M07 Runtime aids | TCD-TIMIT lexicon, word bigram, scale 5-15 | Lexicon (22 of 162 prior) with n-gram LM | 22 of 8,995 | ● Standard (LM text and scale-selection data not stated.) |
| M08 Output | 13 Neti visemes vs 38 phonemes | Viseme units (38 of 162 prior); 9 compare units | 38 of 8,995 | ● Standard (Direction as in [@howell2016visual].) |
| M09 Confirmation | None | None |  | – Not applicable (Offline corpus study.) |
| M10 Correction | None | None |  | – Not applicable (Offline corpus study.) |
| M11 Eval reference | TCD-TIMIT transcripts and dictionary | Corpus transcripts |  | ● Standard (Neti map from the corpus baseline.) |
| M12 Evaluation | SD and SI fixed splits, SE bars | SI named (69 of 162 prior) | 69 of 8,995 | ● Standard (Run basis stated only in the companion.) |
| M13 Hardware & limits | No device or latency | Offline |  | – Not applicable (Corpus benchmark only.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the recognition unit (M08, 13 Neti visemes against 38 phonemes) and the visual model (M06, Kaldi hybrid CD-DNN-HMM); both are standard. Its direction, phonemes ahead on words and visemes on units, repeats Howell et al. [[2]](#ref-2), who tested and rejected the homophone explanation this paper adopts untested. The hybrid DNN-HMM had same-group priors [[3]](#ref-3), [[4]](#ref-4), so the architecture claim in Sec. 6 overstates. Every word score passes through a bigram whose scale was picked on the reported results (Sec. 2.4), and LM order alone moves speaker-independent word accuracy from 6.24% to 68.45% [[5]](#ref-5). The claim that the DNN narrowed the speaker-dependent/independent gap holds for phonemes in relative terms and fails for visemes (Tables 3-4).

## Against the field, component by component

### M08 Output: recognition unit

**Usual approach:** before 2017-03, 38 of 162 prior lip-reading decoders name viseme units and 31 phoneme units; 9 compare the two, 7 on continuous speech (pattern match, Appendix). The paper adds a DNN-HMM and speaker-dependent (SD) and speaker-independent (SI) TCD-TIMIT splits, with one viseme map after four same-group unit studies [[6]](#ref-6), [[7]](#ref-7) (Appendix).
**State of the art:** later TCD-TIMIT systems model phoneme states, e.g. 53.83% SI word accuracy as a three-fold mean (2018, sMBR) [[5]](#ref-5). Intermediate units beat visemes and phonemes in word correctness on RMAV (2019) [[8]](#ref-8); LRS3 VSR reaches 17.6% WER with 1,000 SentencePiece tokens (2026) [[9]](#ref-9).

Howell et al. found visual word accuracy "about 23% worse" with visemes and unit accuracy "near 10% better" (one RM speaker, Sec. 4.1). The target cites them only for the WFST (Sec. 2.4). Its phoneme Eigenlips rows (28.79/24.57, 48.74/42.97, Table 4) repeat Table 3 of the [concurrent] companion [[10]](#ref-10), which reports 10-fold means, training-text bigrams and all 56 speakers seen in SD (Secs. 5-6), and fixed phonemes as the unit (Sec. 6). Verdict: standard.

### M06 Processing: visual model

**Usual approach:** an HMM on hand-crafted appearance features, named in 150 and 135 of 162 prior decoders; hybrid DNN-HMM in 16 (pattern match, Appendix). The paper keeps DCT and Eigenlips and replaces GMM states with a 6 x 2048 DNN on fMLLR features (Sec. 2.3.5).
**State of the art:** on the same SI split a CNN-TDNN reaches 44.86% WER with a training-text bigram (2020) [[11]](#ref-11); if word accuracy is 100 minus WER, the paper's best SI result is 57.03% WER, 12.17 points behind (inference).

The same group ran Kaldi CD-DNN-HMM lip-reading in 2015 [[3]](#ref-3) (Sec. 3.1.2), and the target cites earlier fMLLR lip reading [[4]](#ref-4) (Sec. 2.2). Verdict: standard.

### M07 Use-time lexicon and language model

**Usual approach:** a pronunciation lexicon (22 of 162 prior) with an n-gram LM (15) and a tuned scale (10); 0 prior or [concurrent] texts match the LM-ablation pattern (Appendix), though Howell et al. varied the scale from zero on synthetic features (Sec. 4.1.1).
**State of the art:** with the visual model fixed and LMs from training text, SI word accuracy rises from 6.24% (uniform) to 53.83% (bigram) and 68.45% (4-gram), while noise input stays near 2% (2018) [[5]](#ref-5) (Table 3).

Howell et al. trained bigrams on RM text held out from testing but also tuned the scale for best results [[2]](#ref-2) (Sec. 4.1). The target keeps the lowest-WER scale (Sec. 2.4) and calls it "not optimised" (Sec. 5.3). Verdict: standard.

### M12 Evaluation: speaker partitions and spread

**Usual approach:** SI tests are named in 69 and SD in 54 of 162 prior decoders (SD an upper bound); 56 name a standard deviation, standard error or significance test (pattern match, Appendix). The paper's standard-error bars (Fig. 5) have their basis stated only in the companion.
**State of the art:** later work keeps this SI split (2020) [[11]](#ref-11); the first author reports three-fold means with standard errors (2018) [[5]](#ref-5) (Sec. 5). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read TIMIT sentences, voiced | Read speech | – | standard |
| M02 Training-only supervision | Frame targets from visual SAT alignment | Forced-alignment frame labels | – | standard |
| M03 Training and adaptation | Kaldi SAT, fMLLR, RBM pretraining | Kaldi recipe | – | standard |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | Frontal mouth ROI; DCT 44 or Eigenlips 30 | Camera mouth ROI | – | standard |
| M06 Processing and decoding | CD-DNN-HMM, 6 x 2048, WFST | HMM (150 of 162 prior); hybrid DNN-HMM 16 (pattern match 150) | 44.86% WER, TCD-TIMIT SI [[11]](#ref-11) | standard |
| M07 Lexicon and LM | TCD-TIMIT lexicon, word bigram, scale 5-15 | Lexicon (22 of 162 prior) with n-gram LM (pattern match 22) | 68.45% SI word accuracy with 4-grams [[5]](#ref-5) | standard |
| M08 Output | 13 Neti visemes vs 38 phonemes | Viseme units (38 of 162 prior); 9 compare units (pattern match 38) | 53.83% SI word accuracy, phoneme states [[5]](#ref-5) | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | TCD-TIMIT transcripts and dictionary | Corpus transcripts | – | standard |
| M12 Evaluation | SD and SI fixed splits, SE bars | SI named (69 of 162 prior) (pattern match 69) | 3-fold means ± SE [[5]](#ref-5) | standard |
| M13 Device and cost | No device or latency | Offline | – | not applicable |

## Where the claims outrun the evidence

- Sec. 6 claims "a significant improvement in word accuracy from the reduction in homophonic words in a pronunciation dictionary"; the evidence is homophone counts (Sec. 3, Fig. 4), not a test, and Howell et al. tested and rejected it (Sec. 4.1).
- With Eigenlips the DNN widens the phoneme SD-SI gap in points (4.22 to 5.77) but narrows it relatively (14.7% to 11.8%); visemes go from 4.56 (27.3%) to 13.91 points (42.1%) (inference). The authors concede viseme overfitting (Sec. 6).
- The authors attribute lower phoneme unit accuracy to 38 against 13 classes (Sec. 5.3) but give no chance levels.
- The baseline mixes 12 against 13 visemes and context-independent HMMs against CD-GMM+SAT (Sec. 4.1); the stated SI gain of 10.16% differs from 44.61 minus 34.77, 9.84 points (inference).

## What the field needs next

- M08: a sweep from viseme sets through intermediate units to phonemes and sub-word tokens, one corpus, matched LMs.
- M07: word accuracy without an LM and with LM text excluding test sentences, per unit.
- M12: repeated runs or folds, with the standard-error basis stated.

## Questions for the authors

- Does the viseme arm use the companion's 10-fold protocol and training-text bigram?
- Do training and test utterances share sentence texts?
- How are unit and word accuracy computed?
- How were fMLLR transforms estimated for unseen speakers?

## Appendix: literature search

Population for every topic: one filtered lip-reading decoder population dated against 2017-09: 162 prior (before 2017-03), 33 [concurrent], 659 [later], 13 date unresolved; full-text pattern match, related-work mentions included (upper bounds).

- M08 viseme-map-recognition-units. Inclusion rule: decoders classified by the recognition unit and by phoneme-versus-viseme or viseme-set comparison. Ledger counts: slot-filled 3268, pattern match 139 unique studies. Prior: viseme units 38, phoneme units 31, continuous speech 85, phoneme-versus-viseme comparison 9 (continuous 7), viseme-set comparison 6, units with a deep network 9, chance level 9. Same-group prior unit studies 4 (Bear et al. 2014; Bear et al. 2015, two papers; Bear and Harvey 2016). [Concurrent] comparison 3; [later] 11. Read: [[2]](#ref-2), [[6]](#ref-6), [[10]](#ref-10), [[5]](#ref-5), [[8]](#ref-8), [[9]](#ref-9). Known-item recall 1.0.
- M06 lipreading-temporal-model-and-feature-learning. Inclusion rule: decoders classified by visual model. Ledger counts: slot-filled 7345, pattern match 975 unique studies. Prior: HMM 150, hand-crafted features 135, learned deep features 34, recurrent 14, hybrid DNN-HMM 16, fMLLR or SAT 7, WFST 8, end-to-end 10; [later] end-to-end 410. Read: [[3]](#ref-3), [[11]](#ref-11). Known-item recall 1.0.
- M07 use-time-language-model-visual-speech. Inclusion rule: decoders classified by use-time language information. Ledger counts: slot-filled 119, pattern match 633 unique studies. Prior: lexicon 22, n-gram 15, word bigram 6, WFST 8, tuned LM scale 10, neural LM 1, no LM 3, LM ablation 0; [concurrent] LM ablation 0; [later] 15. Read: [[2]](#ref-2), [[5]](#ref-5). Known-item recall 1.0.
- M12 lipreading-speaker-dependence-protocol. Inclusion rule: decoders classified by speaker partition, spread and chance level. Ledger counts: slot-filled 6960, pattern match 975 unique studies. Prior: speaker-independent 69, speaker-dependent 54 (also matches "unseen speaker"), both 11, variability or significance 56, folds or cross-validation 60, chance level 9, TCD-TIMIT 2; [concurrent] TCD-TIMIT 8; [later] 58. Read: [[11]](#ref-11), [[5]](#ref-5). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Thangthai, K., Bear, H. L., Harvey, R. “Comparing Phonemes and Visemes with DNN-based Lipreading.” *British Machine Vision Conference (BMVC) 2017, Workshop on Deep Learning for Machine Lip Reading*, 2017. arXiv:[1805.02924](https://arxiv.org/abs/1805.02924). Target. [wiki: arxiv-1805.02924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02924/article.md)
2. <a id="ref-2"></a>Howell, D., Cox, S., Theobald, B. “Visual Units and Confusion Modelling for Automatic Lip-reading.” *Image and Vision Computing*, 2016, 51, 1-12. doi:[10.1016/j.imavis.2016.03.003](https://doi.org/10.1016/j.imavis.2016.03.003). Prior; deciding prior for M08 and M07. [wiki: doi-10.1016-j.imavis.2016.03.003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imavis.2016.03.003/article.md) [wiki: imavis-58310-visunits](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/imavis-58310-visunits/article.md)
3. <a id="ref-3"></a>Thangthai, K., Harvey, R., Cox, S., Theobald, B. “Improving Lip-reading Performance for Robust Audiovisual Speech Recognition using DNNs.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. <https://www.isca-archive.org/avsp_2015/thangthai15b_avsp.html> Prior; same group; deciding prior for M06. [wiki: isca-thangthai15b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai15b_avsp/article.md)
4. <a id="ref-4"></a>Almajai, I., Cox, S., Harvey, R., Lan, Y. “Improved Speaker Independent Lip Reading using Speaker Adaptive Training and Deep Neural Networks.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2016)*, 2016, 2722-2726. doi:[10.1109/ICASSP.2016.7472172](https://doi.org/10.1109/ICASSP.2016.7472172). Prior; same group; cited by the target (Sec. 2.2).
5. <a id="ref-5"></a>Thangthai, K., Harvey, R. “Building Large-vocabulary Speaker-independent Lipreading Systems.” *Interspeech 2018*, 2018, 2648-2652. doi:[10.21437/Interspeech.2018-2112](https://doi.org/10.21437/Interspeech.2018-2112). Same group; state of the art for M08 and M07. [later] [wiki: isca-thangthai18_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai18_lipread/article.md) [wiki: isca-thangthai18-largevocab](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai18-largevocab/article.md) [wiki: isca-thangthai18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai18_interspeech/article.md)
6. <a id="ref-6"></a>Bear, H. L., Harvey, R. W., Theobald, B., Lan, Y. “Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?” *Advances in Visual Computing (ISVC 2014)*, 2014, 230-239. doi:[10.1007/978-3-319-14364-4_22](https://doi.org/10.1007/978-3-319-14364-4_22). arXiv:[1710.01093](https://arxiv.org/abs/1710.01093). Prior; same group. [wiki: arxiv-1710.01093](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01093/article.md)
7. <a id="ref-7"></a>Bear, H. L., Harvey, R. “Decoding Visemes: Improving Machine Lip-reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2016)*, 2016, 2009-2013. doi:[10.1109/ICASSP.2016.7472029](https://doi.org/10.1109/ICASSP.2016.7472029). arXiv:[1710.01169](https://arxiv.org/abs/1710.01169). Prior; same group; cited by the target. [wiki: arxiv-1710.01169](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01169/article.md)
8. <a id="ref-8"></a>Bear, H. L., Harvey, R. “Alternative Visual Units for an Optimized Phoneme-Based Lipreading System.” *Applied Sciences*, 2019, 9(18), 3870. doi:[10.3390/app9183870](https://doi.org/10.3390/app9183870). arXiv:[1909.07147](https://arxiv.org/abs/1909.07147). Same group; unit choice after the target. [later] [wiki: arxiv-1909.07147](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1909.07147/article.md)
9. <a id="ref-9"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Sub-word output units today. [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
10. <a id="ref-10"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Interspeech 2017*, 2017, 3657-3661. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Same group; same TCD-TIMIT splits. [concurrent] [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md) [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md) [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md)
11. <a id="ref-11"></a>Koumparoulis, A., Potamianos, G., Thomas, S., Morais, E. “Resource-adaptive Deep Learning for Visual Speech Recognition.” *Interspeech 2020*, 2020, 3510-3514. doi:[10.21437/Interspeech.2020-3003](https://doi.org/10.21437/Interspeech.2020-3003). State of the art for M06 and M12 on the TCD-TIMIT speaker-independent split. [later] [wiki: isca-koumparoulis20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20_interspeech/article.md) [wiki: isca-koumparoulis20-resource](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20-resource/article.md)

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
- [`components/M06/lipreading-temporal-model-and-feature-learning.csv`](../../components/M06/lipreading-temporal-model-and-feature-learning.csv): M06 topic "lipreading-temporal-model-and-feature-learning", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 113, 6 read in full)
- [`components/M07/use-time-language-model-visual-speech.csv`](../../components/M07/use-time-language-model-visual-speech.csv): M07 topic "use-time-language-model-visual-speech", every candidate paper with its decision (119 slot-filled, 633 pattern match, usual design in 143, 4 read in full)
- [`components/M08/viseme-map-recognition-units.csv`](../../components/M08/viseme-map-recognition-units.csv): M08 topic "viseme-map-recognition-units", every candidate paper with its decision (3268 slot-filled, 139 pattern match, usual design in 14, 7 read in full)
- [`components/M12/lipreading-speaker-dependence-protocol.csv`](../../components/M12/lipreading-speaker-dependence-protocol.csv): M12 topic "lipreading-speaker-dependence-protocol", every candidate paper with its decision (6960 slot-filled, 975 pattern match, usual design in 52, 1 read in full)


## More reviews in Lip & face video

- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM (M06), which became the field default, and per-step training (M03) are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Exploring ROI size in deep learning based lipreading](../exploring-roi-size-in-deep-learning-based-lipreading/) (2017). ROI coverage and resolution (M05) are standard: compared before, one corpus, no spread reported; the 27% gain mixes coverage with resolution; 5 of 7 within-row rank gaps are within test noise.
- [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/) (2017). CNN image features (M06) are standard: new to ultrasound recognition but prior in lip and audio-visual work; the gain over PCA confounds supervision, and the joint CNN's edge is within the interval.
- [Generating Intelligible Audio Speech From Visual Speech](../generating-intelligible-audio-speech-from-visual-speech/) (2017). Codebook classification (M06) and training-mean excitation (M08) are standard; the controlled gain over windowed regression is 7.2 points, untested, on two speaker-dependent GRID speakers.
- [Improved Speech Reconstruction from Silent Video](../improved-speech-reconstruction-from-silent-video/) (2017). Optical-flow tower (M05) and mel-to-linear post-net (M06) are standard: no flow gain in Table 5; trails Le Cornu on S3; no listener test (M12); Lip2Wav's re-run: 27.83% vs 14.08% WER.
- [Improving Speaker-Independent Lipreading with Domain-Adversarial Training](../improving-speaker-independent-lipreading-with-domain-adversarial-training/) (2017). Adversarial speaker removal (M03) is ahead for non-acoustic decoders and repeats over 10 speakers; the 40% headline is a development figure, multi-speaker 15-20 s gains are not significant.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
