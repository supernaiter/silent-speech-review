# An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading

Fenghour, Chen, Guo, Li, Xiao. Sensors 21(23), 7890, 2021. [doi:10.3390/s21237890](https://doi.org/10.3390/s21237890)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS2 and LRS3 video | Broadcast corpus |  | – Not applicable |
| M02 Teacher signal | Viseme labels from subtitles | Transcript labels |  | ● Standard |
| M03 Train / calibrate | Converter trained on LRS2 text, curriculum | Supervised training |  | ● Standard |
| M04 Use-time act | Offline, video only | Offline |  | ● Standard |
| M05 Sensing | 112x112 lip crops, 25 fps | Mouth crops |  | ● Standard |
| M06 Decoding | Attention GRU, visemes to words | Lexicon with HMM/WFST/FST search, 31 prior unit-based | 24 of 24 | ● Standard (Gain not label-matched.) |
| M07 Runtime aids | LRS2+LRS3 word vocabulary, no external LM | Lexicon and n-gram LM |  | ● Standard |
| M08 Output | 13 visemes, 17 tokens | Phonetic units |  | ● Standard |
| M09 Confirmation | None | None |  | – Not applicable |
| M10 Correction | None | None |  | – Not applicable |
| M11 Eval reference | LRS2 and LRS3 subtitles; five-fold sentence split (see M12) | Corpus subtitles |  | ● Standard |
| M12 Evaluation | Headline from fold one | Official 1,243-sentence test split, 24 prior LRS2 | 10 of 10 | ▼ Behind (Test sentences likely in training.) |
| M13 Hardware & limits | About 16M parameters | Not recorded |  | ● Standard |

</details>

## Verdict

Taken at face value, the headline 20.4% LRS2 WER (79.6% word accuracy) [[1]](#ref-1) would have beaten the best prior visual-only result, 37.9% on the official 1,243-sentence test set [[2]](#ref-2), by 17.5 points and would trail today's 12.6% [[3]](#ref-3) by 7.8 points<!--calc-->, but it is not a shared measure: by our arithmetic the converter's folds total 37,666 + 9,416 = 47,082 sentences, exactly the 45,839 LRS2 training plus 1,243 test sentences, so most test sentences were probably in its training data<!--calc-->. The changed component, a learned viseme-to-word encoder-decoder (M06), is standard: the group's 2019 LSTM [[4]](#ref-4) and a text-trained viseme-to-character model [[5]](#ref-5) precede it. Its clean-input gain, 9.9% against 19.1% WER for the group's GPT perplexity search on the same folds (Table 4), sets a converter trained on 37,666 in-domain sentences against a search that sees no LRS2 text. Evaluation (M12) is behind: the "improvement of 15.0%" (Abstract) is the margin over the authors' own earlier system [[6]](#ref-6), on a split unlike the held-out test split of the best earlier LRS2 work (Appendix).

## Against the field, component by component

### M06 Processing: a learned viseme-to-word converter

**Usual approach:** Of 31 earlier sentence-level visual or audio-visual decoders that decode through viseme or phoneme units, 24 turn units into words by lexicon and HMM, WFST or FST search [[7]](#ref-7), [[8]](#ref-8); 2, both from this group, rescore dictionary words by GPT perplexity [[9]](#ref-9), [[6]](#ref-6); 2 learn the mapping [[4]](#ref-4), [[5]](#ref-5) (Appendix). The paper learns it with a 1024-unit attention GRU over 17 viseme tokens, word boundaries included (§3.1, §3.3.4).

**State of the art:** On known visemes of the LRS2 test sentences with word boundaries given, the earlier value is 18.0% WER [[9]](#ref-9) (Table 4), against the paper's 9.9% on its own folds; for the whole task USR 2.0 (2026) reaches 12.6% end to end, with no unit stage [[3]](#ref-3) (Table 8) [later].

Peymanfard et al. (arXiv v1, April 2021, prior) already paired video-to-viseme with a text-trained viseme-to-character model: 37% WER on known LRS2 visemes from LRS2 text, 16% from 6 million OpenSubtitles sentences (Table II); the target calls it "a attention-transformer to predict words" (§2.2).

On the same five folds the GRU gives 9.9% ±0.7 against 19.1% ±0.9 WER on LRS2 and 15.8% against 32.2% on LRS3 (Tables 4, 5), 48% and 51% lower<!--calc-->. The label-matched feed-forward (43.5%) and bigram HMM (46.9%) rows are the authors' own fixed-window builds; the GPT search sees no LRS2 text, and text alone moved Peymanfard et al. from 37% to 16%. Table 4 does not separate recurrence from in-domain text. Verdict: standard.

### M12 Evaluation: the test sentences behind the 79.6%

**Usual approach:** 10 of the 24 earlier decoders that name LRS2 name its 1,243-sentence test split (Appendix), which LRS2 separates from development data by broadcast date [[10]](#ref-10) (Sec. 5.1); the best prior result [[2]](#ref-2), [[11]](#ref-11) and the group's 2020 system [[6]](#ref-6) report on it.

**State of the art:** 12.6% WER on that test set (2026) [[3]](#ref-3) [later]; 37.9% at the target's publication [[2]](#ref-2) (Table 3), with 22.6% from 2,676 hours [[12]](#ref-12) [concurrent].

The converter folds hold 37,666 training and 9,416 test sentences (§4), without saying how they were drawn; their sum equals the 45,839 training plus 1,243 test sentences, which the classifier used as training and "validation" (§3.2) and on which the earlier system was scored [[6]](#ref-6) (Sec. IV)<!--calc-->. Situation 2 is the system of [[6]](#ref-6) with the fold-one converter swapped in (§4); if it is scored on those 1,243 test sentences, they were in that converter's training portion unless all sat in fold one's test fifth, which §4 does not say, and under a random assignment about 994 would be<!--calc-->. A sentence-level model can restore a seen sentence from imperfect visemes. This undoes the claimed 15.0-point gain over "the state-of-the-art approaches" (Abstract), in any case a margin over the authors' own 64.6%. Verdict: behind, against the best comparable work: the four earlier LRS2 systems read train on development data and report on the 1,243 test sentences; the target does not show this for its converter.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2 and LRS3 video | Broadcast corpus | – | not applicable |
| M02 Training-only supervision | Viseme labels from subtitles | Transcript labels | – | standard |
| M03 Training and adaptation | Converter trained on LRS2 text, curriculum | Supervised training | – | standard |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | 112x112 lip crops, 25 fps | Mouth crops | – | standard |
| M06 Processing and decoding | Attention GRU, visemes to words | Lexicon with HMM/WFST/FST search, 31 prior unit-based (24) | 18.0% WER, known visemes [[9]](#ref-9) | standard |
| M07 Lexicon and LM | LRS2+LRS3 word vocabulary, no external LM | Lexicon and n-gram LM | – | standard |
| M08 Output | 13 visemes, 17 tokens | Phonetic units | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS2 and LRS3 subtitles; five-fold sentence split (see M12) | Corpus subtitles | – | standard |
| M12 Evaluation | Headline from fold one | Official 1,243-sentence test split, 24 prior LRS2 (10) | 12.6% WER [[3]](#ref-3) | behind |
| M13 Device and cost | About 16M parameters | Not recorded | – | standard |

## Where the claims outrun the evidence

- Unseen words: §1 says viseme systems can classify words absent from training, yet the converter has one class per LRS2 and LRS3 word plus an unknown-word token (§3.1, §3.3.4).
- Robustness: at 3.7% synthetic viseme error the GRU gives 20.9% WER against 37.0% for the GPT search (Table 7), but the noise follows the LRS2 viseme distribution, not the classifier's confusions (§3.4); the authors name training-time augmentation as future work (§5).
- Inconsistencies: the GPT "Fold 1" row (10.7, 18.0, 56.8; Table 4) repeats the group's earlier 1,243-sentence result [[9]](#ref-9) (Table 4); the GRU's zero-noise row in Table 7 (5.8, 8.6) differs from its fold-1 row in Table 4 (6.2, 8.8), though both use fold one (§4); Table 1 puts the 2019 LSTM on LRS2 at 72.20%, while §2.2 says it was trained only on TIMIT.

## What the field needs next

- M12: the converter retrained on the 45,839 LRS2 training sentences only and run on the classifier output for the 1,243 test sentences, beside 37.9% [[2]](#ref-2).
- M06: GRU and GPT search with equal training text, for instance the GRU trained on external text as in [[5]](#ref-5).
- M06: conversion without the space token, since word boundaries alone move the earlier GPT search from 48.3% to 18.0% WER [[9]](#ref-9) (Table 4).

## Questions for the authors

- How were the folds drawn, and were the 1,243 LRS2 test sentences used in Situation 2 excluded from the fold-one converter's training sentences?
- Why does the GPT search's fold-1 row equal the earlier 1,243-sentence result?

## Appendix: literature search

Target first public 2021-11 (Sensors, 26 November 2021; no preprint). Window by month: prior before 2021-05; [concurrent] 2021-05 to 2022-05; [later] after; month from the arXiv id, ISCA venues September, else year (2021 and 2022 without a month: date unresolved). Peymanfard et al. count as prior from arXiv v1 (10 April 2021). Versions merged by record key and real title.

- M06, topic sentence-lipreading-sequence-objective (topic table, appended). Inclusion rule: sentence-level lip-reading decoders from the topic's keyword population (7,345 slot-filled unique studies; 633 keyword matches; 626 after merging versions and removing the target; 137 non-decoders removed by a checked list), dated against 2021-11: 109 prior, 28 [concurrent], 341 [later], 11 date unresolved; plus five decoders the target cites that the keyword population misses (two in the collection, three having no source text). For this topic, the prior visual or audio-visual decoders that decode through viseme or phoneme units, each labelled by how units become words: 31 in all; lexicon with HMM, WFST or FST search 24; dictionary words rescored by GPT perplexity 2; learned unit-to-text model 2; unit recognition only 3. Ten further prior decoders with a unit keyword decode characters or words directly and are excluded. [concurrent]: two unit-based decoders, one with lexicon search and one with unit recognition only; no learned converter. Read: [[5]](#ref-5), [[9]](#ref-9), [[6]](#ref-6), [[3]](#ref-3). Known-item recall for decoders the target cites that are in the collection: 0.83 (10 of 12; both misses added above); the topic's original five seeds: 1.0.
- M12, topic lrs2-visual-only-sentence-evaluation (topic table, appended). Inclusion rule: the 24 prior decoders of the population above whose main text names LRS2 (6,960 slot-filled unique studies; 127 keyword matches for the topic's own pattern), labelled by the test split they name: the official 1,243-sentence split 10; no split size given 14. Read: [[2]](#ref-2), [[10]](#ref-10), [[11]](#ref-11), [[6]](#ref-6), [[3]](#ref-3), [[12]](#ref-12) [concurrent]. Known-item recall for LRS2 decoders the target cites: 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fenghour, S., Chen, D., Guo, K., Li, B., Xiao, P. “An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading.” *Sensors*, 2021, 21(23), 7890. doi:[10.3390/s21237890](https://doi.org/10.3390/s21237890). Target. [wiki: doi-10.3390-s21237890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21237890/article.md) [wiki: pmc-8659639-vis2word](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8659639-vis2word/article.md) [wiki: pmc-8659639-viseme2word](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8659639-viseme2word/article.md) [wiki: pmc-8659639-visemeword](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8659639-visemeword/article.md)
2. <a id="ref-2"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; best LRS2 visual-only WER at the target date, 37.9% on the official test set (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
3. <a id="ref-3"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Best LRS2 visual-only WER today, 12.6%, end to end, no external LM (M06, M12). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
4. <a id="ref-4"></a>Fenghour, S., Chen, D., Xiao, P. “Decoder-Encoder LSTM for Lip Reading.” *Proceedings of the 2019 8th International Conference on Software and Information Engineering (ICSIE)*, 2019, 162-166. doi:[10.1145/3328833.3328845](https://doi.org/10.1145/3328833.3328845). Prior, same group; encoder-decoder LSTM from known visemes to words, cited by the target as [20] (M06).
5. <a id="ref-5"></a>Peymanfard, J., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Lip reading using external viseme decoding.” *arXiv preprint*, 2021. arXiv:[2104.04784](https://arxiv.org/abs/2104.04784). Prior (v1 10 Apr 2021); separate viseme-to-character model trained on text, 37% WER from LRS2 text and 16% from 6 million OpenSubtitles sentences on known visemes (M06). [wiki: arxiv-2104.04784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.04784/article.md)
6. <a id="ref-6"></a>Fenghour, S., Chen, D., Guo, K., Xiao, P. “Lip Reading Sentences Using Deep Learning With Only Visual Cues.” *IEEE Access*, 2020, 8, 215516-215530. doi:[10.1109/ACCESS.2020.3040906](https://doi.org/10.1109/ACCESS.2020.3040906). Prior, same group; the earlier system whose viseme classifier the target reuses, 64.6% word accuracy on the LRS2 test set (M06, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-using-deep-learning-with-only-visual-cues) [wiki: doi-10.1109-access.2020.3040906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.3040906/article.md) [wiki: ieee-9272286-vislrs2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieee-9272286-vislrs2/article.md)
7. <a id="ref-7"></a>Thangthai, K., Bear, H. L., Harvey, R. “Comparing Phonemes and Visemes with DNN-based Lipreading.” *British Machine Vision Conference (BMVC) 2017, Workshop on Deep Learning for Machine Lip Reading*, 2017. arXiv:[1805.02924](https://arxiv.org/abs/1805.02924). Prior; DNN-HMM viseme and phoneme decoders with WFST word search, cited by the target as [3] (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading) [wiki: arxiv-1805.02924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02924/article.md)
8. <a id="ref-8"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Prior; phoneme CTC with lexicon and n-gram search in an FST decoder (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
9. <a id="ref-9"></a>Fenghour, S., Chen, D., Xiao, P., Guo, K. “Disentangling Homophemes in Lip Reading using Perplexity Analysis.” *arXiv preprint*, 2020. arXiv:[2012.07528](https://arxiv.org/abs/2012.07528). Prior, same group (2020-11); GPT perplexity search over dictionary words, 18.0% WER on known visemes of the 1,243 LRS2 test sentences with word boundaries (M06). [wiki: arxiv-2012.07528](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.07528/article.md)
10. <a id="ref-10"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2018. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; LRS2 development and test split by broadcast date, evaluation on the test set (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
11. <a id="ref-11"></a>Afouras, T., Chung, J. S., Zisserman, A. “Deep Lip Reading: a comparison of models and an online application.” *Proc. Interspeech 2018*, 2018, 3514-3518. doi:[10.21437/Interspeech.2018-1943](https://doi.org/10.21437/Interspeech.2018-1943). arXiv:[1806.06053](https://arxiv.org/abs/1806.06053). Prior; evaluation on the 1,243-utterance LRS2 test set (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application) [wiki: arxiv-1806.06053](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1806.06053/article.md) [wiki: isca-afouras18b-deeplip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b-deeplip/article.md) [wiki: isca-afouras18b_deeplipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_deeplipread/article.md) [wiki: isca-afouras18b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_interspeech/article.md)
12. <a id="ref-12"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Sub-word Level Lip Reading With Visual Attention.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2022. doi:[10.1109/CVPR52688.2022.00510](https://doi.org/10.1109/CVPR52688.2022.00510). arXiv:[2110.07603](https://arxiv.org/abs/2110.07603). [concurrent]; 22.6% LRS2 visual-only WER with 2,676 training hours (M12). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sub-word-level-lip-reading-with-visual-attention) [wiki: arxiv-2110.07603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2110.07603/article.md)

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
- [`components/M12/lrs2-visual-only-sentence-evaluation.csv`](../../components/M12/lrs2-visual-only-sentence-evaluation.csv): M12 topic "lrs2-visual-only-sentence-evaluation", every candidate paper with its decision (6960 slot-filled, 127 pattern match, usual design in 4, 7 read in full)


## More reviews in Lip & face video

- [Analysis of Visual Features for Continuous Lipreading in Spanish](../analysis-of-visual-features-for-continuous-lipreading-in-spanish/) (2021). No shared measure: 23.7% WER on Spanish TV video, but with a language model built from the 120 test sentences; open decoding exceeded 90%. The feature ranking is within the error bars.
- [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/) (2021). No shared benchmark: 95.73% frame accuracy on a private car test set, 0.99 points over its own audio-only detector. Bilinear fusion and teacher-student training each add under a point.
- [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/) (2021). With a same-conference rival, first to transcribe two overlapping talkers from every face in one encoder: 9.10% WER, half its audio-only baseline. No matched earlier result or face-order control.
- [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../audio-visual-speech-recognition-is-worth-32x32x8-voxels/) (2021). Tubelet-transformer lip-reading front end with no prior match (decoding, Appendix), but standard: 5.3x baseline parameters, no spread; video-only gain on two test sets, AV gain absent.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.
- [Correlating Subword Articulation with Lip Shapes for Embedding Aware Audio-Visual Speech Enhancement](../correlating-subword-articulation-with-lip-shapes-for-embedding-aware-audio-visual-speech-enhancement/) (2021). No shared test exists; over its own word-level lip-reading baseline the audio-visual embedding adds 0.13 PESQ at -5 dB. Its place labels and fusion had precursors; the early-fusion test is confounded.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
