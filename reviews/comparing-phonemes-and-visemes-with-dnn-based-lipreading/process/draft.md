# Comparing Phonemes and Visemes with DNN-based Lipreading

Kwanchiva Thangthai, Helen L. Bear, Richard Harvey. BMVC 2017 Workshop on Deep Learning for Machine Lip Reading, 2017. [arXiv:1805.02924](https://arxiv.org/abs/1805.02924)

## Verdict

The paper [[1]](#ref-1) changes the recognition unit (M08, 13 Neti visemes against 38 phonemes) and the visual model (M06, Kaldi hybrid CD-DNN-HMM); both are standard. Its direction, phonemes ahead on words and visemes on units, repeats Howell et al. [[2]](#ref-2), who tested and rejected the homophone explanation this paper adopts untested. The hybrid DNN-HMM with WFST decoding had a same-group prior [[3]](#ref-3), so the architecture claim in Sec. 6 overstates. Every word score passes through a bigram whose text and scale-selection data are not given (Sec. 2.4), and the first author later showed that LM order alone moves speaker-independent word accuracy from 6.24% to 67.69% [[4]](#ref-4). The claim that the DNN narrowed the speaker-dependent/independent gap holds for phonemes and fails for visemes (Tables 3-4).

## Against the field, component by component

### M08 Output: recognition unit

**Usual approach:** before 2017-03, 38 of 162 prior lip-reading decoders name viseme units and 31 phoneme units; 9 compare the two, 7 on continuous speech (pattern match, Appendix). The paper adds a DNN-HMM and speaker-dependent (SD) and speaker-independent (SI) TCD-TIMIT splits, with one viseme map where the same group had compared 120 [[5]](#ref-5).
**State of the art:** later TCD-TIMIT systems model phoneme states, led by 53.83% SI word accuracy (2018, three-fold mean, sMBR) [[4]](#ref-4), 10.86 points above the paper's 42.97% (inference). Intermediate units beat visemes and phonemes on RMAV (2019) [[6]](#ref-6), and sentence-level VSR now decodes 1,000 SentencePiece tokens, 17.6% WER on LRS3 (2026) [[7]](#ref-7).

Howell et al. found visual word accuracy "about 23% worse" with visemes and unit accuracy "near 10% better" (one RM speaker, Sec. 4.1). The target's DNN/Eigenlips systems agree: 33.06% against 48.74% SD and 19.15% against 42.97% SI word accuracy (Tables 3-4). The target cites Howell et al. only for the WFST (Sec. 2.4); its [concurrent] companion had already fixed phonemes as the unit [[8]](#ref-8) (Sec. 6). Verdict: standard.

### M06 Processing: visual model

**Usual approach:** an HMM on hand-crafted appearance features, named in 150 and 135 of 162 prior decoders; hybrid DNN-HMM in 16 (pattern match, Appendix). The paper keeps DCT and Eigenlips and replaces GMM states with a 6 x 2048 DNN on fMLLR features (Sec. 2.3.5).
**State of the art:** on the same SI split a CNN-TDNN on mouth pixels reaches 44.86% WER (2020) [[9]](#ref-9); if word accuracy is 100 minus WER, the paper's best SI result is 57.03% WER, 12.17 points behind (inference).

The same group ran Kaldi CD-DNN-HMM lip-reading in 2015 [[3]](#ref-3) (Sec. 3.1.2), and the [concurrent] sequence-trained version reached 51.29% on the same SI split [[8]](#ref-8) (Sec. 6.3). Verdict: standard.

### M07 Use-time lexicon and language model

**Usual approach:** a pronunciation lexicon (22 of 162 prior) with an n-gram LM (15) and a tuned scale (10); none of 162 prior and 33 [concurrent] decoders reports an LM ablation with word accuracy (pattern match, Appendix). The paper matches this (Sec. 2.4).
**State of the art:** with the visual model fixed, SI word accuracy is 6.24% with a uniform prior, 10.69% with unigrams, 53.83% with bigrams and 67.69% with trigrams (2018) [[4]](#ref-4) (Table 3).

Howell et al. trained their bigrams on RM text held out from testing [[2]](#ref-2) (Sec. 4.1). The target names neither LM text nor selection split, keeps the lowest-WER scale (Sec. 2.4), and calls it "not optimised" (Sec. 5.3). Verdict: standard.

### M12 Evaluation: speaker partitions and spread

**Usual approach:** SI tests are named in 69 and SD in 54 of 162 prior decoders; 56 name a standard deviation, standard error or significance test (pattern match, Appendix). The paper reports both fixed splits with standard-error bars of unstated basis (Fig. 5).
**State of the art:** later work keeps this SI split (2020) [[9]](#ref-9); the first author reports three-fold means with standard errors (2018) [[4]](#ref-4) (Sec. 5). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read TIMIT sentences, voiced | Read speech | – | standard |
| M02 Training-only supervision | Frame targets from visual SAT alignment | Forced-alignment frame labels | – | standard |
| M03 Training and adaptation | Kaldi SAT, fMLLR, RBM pretraining | Kaldi recipe | – | standard |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | Frontal mouth ROI; DCT 44 or Eigenlips 30 | Camera mouth ROI | – | standard |
| M06 Processing and decoding | CD-DNN-HMM, 6 x 2048, WFST | HMM classifier (150 of 162 prior); hybrid DNN-HMM 16 (pattern match 150) | 44.86% WER, TCD-TIMIT SI [[9]](#ref-9) | standard |
| M07 Lexicon and LM | TCD-TIMIT lexicon, word bigram, scale 5-15 | Lexicon (22 of 162 prior) with n-gram LM (pattern match 22) | 67.69% SI word accuracy with trigrams [[4]](#ref-4) | standard |
| M08 Output | 13 Neti visemes vs 38 phonemes | Viseme units (38 of 162 prior); 9 compare units (pattern match 38) | 53.83% SI word accuracy, phoneme states [[4]](#ref-4) | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | TCD-TIMIT transcripts and dictionary | Corpus transcripts | – | standard |
| M12 Evaluation | SD and SI fixed splits, SE bars | SI named (69 of 162 prior) (pattern match 69) | 44.86% WER, same SI split [[9]](#ref-9) | standard |
| M13 Device and cost | No device or latency | Offline | – | not applicable |

## Where the claims outrun the evidence

- Sec. 6 claims "a significant improvement in word accuracy from the reduction in homophonic words", yet no test is reported (Fig. 5) and no experiment varies homophony; Howell et al. ran that test and rejected the explanation [[2]](#ref-2) (Sec. 4.1).
- With DNN/Eigenlips, phonemes lose 5.77 points (11.8%) from SD to SI against 4.22 (14.7%) with GMM+SAT, while visemes lose 13.91 points (42.1%) against 4.56 (27.3%) (inference). The authors concede viseme overfitting (Sec. 6); "reduced the effect" holds for phonemes only.
- Unit accuracy over 13 and 38 classes has unequal chance levels, none given (Sec. 5.1).
- The baseline mixes 12 against 13 visemes and context-independent HMMs against CD-DNNs (Sec. 4.1); the stated SI gain of 10.16% differs from 44.61 minus 34.77, which is 9.84 points (inference).

## What the field needs next

- M08: a sweep from viseme sets through intermediate units to phonemes and sub-word tokens, one corpus, matched LMs.
- M07: word accuracy without an LM and with LM text excluding test sentences, per unit.
- M12: repeated runs or folds, with the standard-error basis stated.

## Questions for the authors

- How many speakers are in the SD test, and do training and test utterances share sentence texts?
- Which data selected the LM scale, and which text trained the bigram?
- How are unit and word accuracy computed, and what does each standard error in Fig. 5 average over?
- How were fMLLR transforms estimated for unseen speakers?

## Appendix: literature search

Population for every topic: one filtered lip-reading decoder population dated against 2017-09: 162 prior (before 2017-03), 33 [concurrent], 659 [later], 13 date unresolved; full-text pattern match, related-work mentions included (upper bounds).

- M08 viseme-map-recognition-units. Inclusion rule: decoders classified by the recognition unit and by phoneme-versus-viseme or viseme-set comparison. Ledger counts: slot-filled 3268, pattern match 139 unique studies. Prior: viseme units 38, phoneme units 31, continuous speech 85, phoneme-versus-viseme comparison 9 (continuous 7), viseme-set comparison 6, units with a deep network 9, chance level 9. [Concurrent] comparison 3; [later] 11. Read: [[2]](#ref-2), [[5]](#ref-5), [[8]](#ref-8), [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7). Known-item recall 1.0.
- M06 lipreading-temporal-model-and-feature-learning. Inclusion rule: decoders classified by visual model. Ledger counts: slot-filled 7345, pattern match 975 unique studies. Prior: HMM 150, hand-crafted features 135, learned deep features 34, recurrent 14, hybrid DNN-HMM 16, fMLLR or SAT 7, WFST 8, end-to-end 10; [later] end-to-end 410. Read: [[3]](#ref-3), [[9]](#ref-9). Known-item recall 1.0.
- M07 use-time-language-model-visual-speech. Inclusion rule: decoders classified by use-time language information. Ledger counts: slot-filled 119, pattern match 633 unique studies. Prior: lexicon 22, n-gram 15, word bigram 6, WFST 8, tuned LM scale 10, neural LM 1, no LM 3, LM ablation 0; [concurrent] LM ablation 0; [later] 15. Read: [[2]](#ref-2), [[4]](#ref-4). Known-item recall 1.0.
- M12 lipreading-speaker-dependence-protocol. Inclusion rule: decoders classified by speaker partition, spread and chance level. Ledger counts: slot-filled 6960, pattern match 975 unique studies. Prior: speaker-independent 69, speaker-dependent 54, both 11, variability or significance 56, folds or cross-validation 60, chance level 9, TCD-TIMIT 2; [concurrent] TCD-TIMIT 8; [later] 58. Read: [[9]](#ref-9), [[4]](#ref-4). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [comparing-phonemes-and-visemes-with-dnn-based-lipreading.bib](comparing-phonemes-and-visemes-with-dnn-based-lipreading.bib).

1. <a id="ref-1"></a>Thangthai, K., Bear, H. L., Harvey, R. “Comparing Phonemes and Visemes with DNN-based Lipreading.” *British Machine Vision Conference (BMVC) 2017, Workshop on Deep Learning for Machine Lip Reading*, 2017. arXiv:[1805.02924](https://arxiv.org/abs/1805.02924). Target. [wiki: arxiv-1805.02924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02924/article.md)
2. <a id="ref-2"></a>Howell, D., Cox, S., Theobald, B. “Visual Units and Confusion Modelling for Automatic Lip-reading.” *Image and Vision Computing*, 2016, 51, 1-12. doi:[10.1016/j.imavis.2016.03.003](https://doi.org/10.1016/j.imavis.2016.03.003). Prior; deciding prior for M08 and M07. [wiki: doi-10.1016-j.imavis.2016.03.003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imavis.2016.03.003/article.md) [wiki: imavis-58310-visunits](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/imavis-58310-visunits/article.md)
3. <a id="ref-3"></a>Thangthai, K., Harvey, R., Cox, S., Theobald, B. “Improving Lip-reading Performance for Robust Audiovisual Speech Recognition using DNNs.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. <https://www.isca-archive.org/avsp_2015/thangthai15b_avsp.html> Prior; same group; deciding prior for M06. [wiki: isca-thangthai15b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai15b_avsp/article.md)
4. <a id="ref-4"></a>Thangthai, K., Harvey, R. “Building Large-vocabulary Speaker-independent Lipreading Systems.” *Interspeech 2018*, 2018, 2648-2652. doi:[10.21437/Interspeech.2018-2112](https://doi.org/10.21437/Interspeech.2018-2112). Same group; state of the art for M08 and M07. [later] [wiki: isca-thangthai18_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai18_lipread/article.md) [wiki: isca-thangthai18-largevocab](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai18-largevocab/article.md) [wiki: isca-thangthai18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai18_interspeech/article.md)
5. <a id="ref-5"></a>Bear, H. L., Harvey, R. W., Theobald, B., Lan, Y. “Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?.” *Advances in Visual Computing (ISVC 2014)*, 2014, 230-239. doi:[10.1007/978-3-319-14364-4_22](https://doi.org/10.1007/978-3-319-14364-4_22). arXiv:[1710.01093](https://arxiv.org/abs/1710.01093). Prior; same group. [wiki: arxiv-1710.01093](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01093/article.md)
6. <a id="ref-6"></a>Bear, H. L., Harvey, R. “Alternative Visual Units for an Optimized Phoneme-Based Lipreading System.” *Applied Sciences*, 2019, 9(18), 3870. doi:[10.3390/app9183870](https://doi.org/10.3390/app9183870). arXiv:[1909.07147](https://arxiv.org/abs/1909.07147). Same group; unit choice after the target. [later] [wiki: arxiv-1909.07147](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1909.07147/article.md)
7. <a id="ref-7"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Sub-word output units today. [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
8. <a id="ref-8"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Interspeech 2017*, 2017, 3657-3661. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Same group; same TCD-TIMIT splits. [concurrent] [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md) [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md) [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md)
9. <a id="ref-9"></a>Koumparoulis, A., Potamianos, G., Thomas, S., Morais, E. “Resource-adaptive Deep Learning for Visual Speech Recognition.” *Interspeech 2020*, 2020, 3510-3514. doi:[10.21437/Interspeech.2020-3003](https://doi.org/10.21437/Interspeech.2020-3003). State of the art for M06 and M12 on the TCD-TIMIT speaker-independent split. [later] [wiki: isca-koumparoulis20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20_interspeech/article.md) [wiki: isca-koumparoulis20-resource](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20-resource/article.md)
