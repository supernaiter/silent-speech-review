# Lip Reading Sentences Using Deep Learning With Only Visual Cues

Fenghour, Chen, Guo, Xiao. IEEE Access 8, 215516–215530, 2020. [doi:10.1109/ACCESS.2020.3040906](https://doi.org/10.1109/ACCESS.2020.3040906)

## Verdict

The paper [[1]](#ref-1) changes three components, all standard: 13 viseme classes as the unit (M08), a viseme classifier followed by a word stage (M06), and word choice from the CMU Pronouncing Dictionary by GPT perplexity (M07), an LM none of the 93 prior decoders names (Appendix), shown once without ablation. The 35.4% LRS2 WER beats the cited 50.0% [[2]](#ref-2) by 14.6 points (29% relative) (inference), but the better prior 48.3% [[3]](#ref-3) goes uncited, and front end and encoder are that baseline's weights (§III-D, §III-E), so the gain sits in the viseme head and GPT, not separated. The strongest confound is test-set selection: Table 6 heads the 1,243 test sentences "Validation Samples", and training stopped when validation loss saturated (§IV). "Lexicon-free" is contradicted by the dictionary that supplies every word (§III-F), and lighting robustness by Table 7. Today's best LRS2 visual-only WER is 12.6% [[4]](#ref-4).

## Against the field, component by component

### M08 Output: 13 viseme classes

**Usual approach:** Of 93 prior sentence-level decoders, 25 name viseme units, 15 phoneme units and 19 characters; none of the 12 prior LRS2 decoders names viseme units (pattern match, Appendix). The paper predicts 13 Lee–Yook visemes (§III-E).

**State of the art:** Auto-AVSR (2023) [[5]](#ref-5) [later] decodes 5,000 subwords to 14.6% LRS2 WER with an LM and 3,448 hours (Table 3).

On TCD-TIMIT, speaker independent, 13 visemes gave higher unit accuracy than 38 phonemes (44.60% vs 31.10%) but under half the word accuracy (19.15% vs 42.97%) in a study the target cites [[6]](#ref-6) (Tables 3–4). The target repeats the split: 4.6% viseme error rate beside 35.4% WER (Table 6), and the authors say "the viseme-to-word conversion would need to be optimised" (§IV). No phoneme or character head runs on the same encoder, so the claims of §I are untested. Verdict: standard.

### M06 Processing: viseme classifier, then a word stage

**Usual approach:** 33 of the 93 prior decoders name CTC or an attention encoder-decoder; one names a separate unit-to-word stage (Appendix): LSVSR [[7]](#ref-7), cited in §II, emits phonemes and keeps "the lexicon (phoneme to word mapping) and language model" in its decoder (Sec. 4). The target uses that layout with visemes.

**State of the art:** USR 2.0 (2026) [[4]](#ref-4) [later] reaches 12.6% LRS2 WER, no external LM, 656 labelled and 2,649 unlabelled hours (Table 8).

The same group's [concurrent] converter [[8]](#ref-8), fed the known visemes of the 1,243 test sentences, scores 18.0% WER with word boundaries given and 48.3% without (Table 4): the word stage alone costs more than today's whole-system 12.6% (inference). Verdict: standard.

### M07 Lexicon and LM: dictionary lookup scored by GPT

**Usual approach:** Of the 93 prior decoders, 15 name an n-gram LM, 14 a pronunciation lexicon and 8 a neural LM, such as the character LM of Deep Lip Reading [[2]](#ref-2) on 2M or 26M words (Sec. 3.1); none names GPT, BERT or a pre-trained LM (pattern match, Appendix). The target keeps the 50 lowest-perplexity strings of CMU dictionary words and forces unmatched clusters to the nearest entry (§III-F).

**State of the art:** USR 2.0 (2026) [[4]](#ref-4) uses no external LM; in USR (2024) [[9]](#ref-9) [later] an LM moves LRS2 WER from 16.0% to 15.4% (Table 6).

Only [[8]](#ref-8) [concurrent] repeats the pre-trained LM. LSVSR gives 53.6% without and 40.9% with its LM on its own test set, Deep Lip Reading 58.0% greedy and 50.0% with its LM on LRS2 (Table 1 of each); the target reports no run without GPT or with a beam other than the "arbitrary" 50 (§III-F). Verdict: standard.

### M12 Evaluation: the LRS2 comparison

**Usual approach:** 10 of the 12 prior LRS2 decoders name no run-spread term (pattern match, Appendix); the best prior visual-only WER is 48.3% with an external LM [[3]](#ref-3) (Table 2).

**State of the art:** 12.6% (2026) [[4]](#ref-4); with LRS2 labels only (223 h), Auto-AVSR [[5]](#ref-5) lists 32.9% (Table 3).

Against 48.3% the gain is 12.9 points (27% relative) (inference). Video data match the reused baseline weights (MV-LRS and LRS2, Sec. 3.2 of [[2]](#ref-2)); the LM does not. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Broadcast speech | Broadcast corpus | – | not applicable |
| M02 Training-only supervision | Viseme labels from transcripts | Transcript labels | – | standard |
| M03 Training and adaptation | Reused front end and encoder | Supervised training | – | standard |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | 112x112 mouth crops, 25 fps | Mouth ROI | – | standard |
| M06 Processing and decoding | Viseme classifier, then word search | CTC or encoder-decoder, 93 prior (pattern match 33) | 12.6% WER [[4]](#ref-4) | standard |
| M07 Lexicon and LM | CMU lookup, GPT perplexity, beam 50 | n-gram LM, 93 prior (pattern match 15) | LM: 16.0% to 15.4% [[9]](#ref-9) | standard |
| M08 Output | 13 visemes, 17 classes | Viseme units, 93 prior (pattern match 25) | 14.6% WER, subwords [[5]](#ref-5) | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS2 test, 1,243 sentences | LRS2 test split | – | standard |
| M12 Evaluation | One WER, 35.4% vs 50.0% | No spread term, 12 prior LRS2 (pattern match 10) | 12.6% WER [[4]](#ref-4) | standard |
| M13 Device and cost | Gamma 0.5-1.5 test | Not recorded | – | standard |

## Where the claims outrun the evidence

- Test-set selection: Table 6 calls the 1,243 test sentences "Validation Samples", the model was taken where "the validation loss started to become saturated" (§IV), and Table 7 used "the validation set" (§IV) or "the testing set" (§III-H).
- "Lexicon-free" (Abstract, §V): every output word is a CMU dictionary entry (§III-F), so "words that have not presented in the training phase" (§I) are reachable only if listed there (inference).
- Lighting: at gamma 0.5, WER rises from 35.4% to 41.5%, 6.1 points or 17% relative, against 50.8% to 53.9% for the baseline, 3.1 points or 6% (Table 7) (inference); "generally robust ... like that" of the baseline (§IV) overstates parity.
- Inconsistencies: word accuracy 64.6% (§IV) against 65.5% (§V); references 38 and 40 are misnumbered (§III-D, §III-E).

## What the field needs next

- M07: the same viseme posteriors decoded without an LM, with an n-gram over CMU words and with GPT, at several beam widths.
- M08: viseme, phoneme and character heads on one encoder at LRS2 scale, extending [[6]](#ref-6).
- M12: selection on the LRS2 validation split, with seeds.

## Questions for the authors

- Are the "Validation Samples" of Table 6 the LRS2 test set, and which sentences set the 2,000-epoch stopping point?
- How are outputs aligned to labels padded to 180 positions without CTC or previous predictions (§III-E)?
- On what text was GPT pre-trained, and what is the "largest expectation" of rule 2 (§III-F)?
- How many LRS2 test words are missing from the CMU dictionary?

## Appendix: literature search

Population for every topic: sentence-level lip-reading decoders matching the ledger pattern of M06/sentence-lipreading-sequence-objective (633 unique studies), versions merged by ledger key and real title, non-decoders removed by a checked list (108 perception or neuroscience studies, 19 enhancement, separation, synchronisation or other non-text systems, 6 dataset papers, 3 surveys, 2 keyword spotters), target excluded; dated against 2020-11: 93 prior (before 2020-05), 15 [concurrent], 378 [later], 2 date unresolved. Full-text pattern match, mentions counted, related work included.

- M06 sentence-lipreading-sequence-objective (published table, appended). Inclusion rule: the population above, classified by sequence model, output units and a separate unit-to-word stage. Ledger: 7,345 unique studies slot-filled; 633 pattern match. Prior: HMM 79, CTC 30, encoder-decoder 21, CTC or encoder-decoder 33, characters 19, unit-to-word stage 1 ([[7]](#ref-7)); [concurrent]: unit-to-word stage 2 ([[8]](#ref-8) and one other); [later]: 9. Read: [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8), [[4]](#ref-4). Known-item recall 1.0.
- M07 use-time-language-model-visual-speech (published table, appended). Inclusion rule: the population above, classified by lexicon or dictionary, n-gram, WFST, neural LM and pre-trained LM (GPT, BERT). Ledger: 119 unique studies slot-filled; 633 pattern match. Prior: n-gram 15, lexicon 14, WFST 11, neural LM 8 (6 on LRS2), pre-trained LM 0; [concurrent]: pre-trained LM 1 ([[8]](#ref-8)); [later]: 78. Read: [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[4]](#ref-4). Known-item recall 1.0.
- M08 viseme-map-recognition-units (published table, appended). Inclusion rule: the population above, classified by recognition unit and LRS2 use. Ledger: 3,268 unique studies slot-filled; 139 pattern match. Prior: viseme units 25, phoneme units 15, characters 19; LRS2 12, with viseme units 0; [concurrent]: viseme units 3, 2 on LRS2; [later]: 20. Read: [[6]](#ref-6), [[5]](#ref-5). Known-item recall 1.0.
- M12 lrs2-visual-only-sentence-evaluation (published table, appended). Inclusion rule: the published rule; for this review, the 12 prior decoders of the population that mention LRS2, read for best visual-only WER with its LM and data, and counted for run-spread terms. Ledger: 6,960 unique studies slot-filled; 127 pattern match. Prior LRS2 12: no spread term 10, neural LM 6, characters 9. Read: [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-reading-sentences-using-deep-learning-with-only-visual-cues.bib](lip-reading-sentences-using-deep-learning-with-only-visual-cues.bib).

1. <a id="ref-1"></a>Fenghour, S., Chen, D., Guo, K., Xiao, P. “Lip Reading Sentences Using Deep Learning With Only Visual Cues.” *IEEE Access*, 2020, 8, 215516-215530. doi:[10.1109/ACCESS.2020.3040906](https://doi.org/10.1109/ACCESS.2020.3040906). Target. [wiki: doi-10.1109-access.2020.3040906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.3040906/article.md) [wiki: ieee-9272286-vislrs2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieee-9272286-vislrs2/article.md)
2. <a id="ref-2"></a>Afouras, T., Chung, J. S., Zisserman, A. “Deep Lip Reading: a comparison of models and an online application.” *Proc. Interspeech 2018*, 2018, 3514-3518. doi:[10.21437/Interspeech.2018-1943](https://doi.org/10.21437/Interspeech.2018-1943). arXiv:[1806.06053](https://arxiv.org/abs/1806.06053). Prior; the 50.0% LRS2 baseline and the source of the reused front end and encoder (M03, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application) [wiki: arxiv-1806.06053](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1806.06053/article.md) [wiki: isca-afouras18b-deeplip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b-deeplip/article.md) [wiki: isca-afouras18b_deeplipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_deeplipread/article.md) [wiki: isca-afouras18b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_interspeech/article.md)
3. <a id="ref-3"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2018. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; best prior LRS2 visual-only WER, 48.3% with an external LM (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Best LRS2 visual-only WER, no external LM (M06, M07, M12). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Subword units, Transformer LM, LRS2 table with training hours (M08, M12). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
6. <a id="ref-6"></a>Thangthai, K., Bear, H. L., Harvey, R. “Comparing Phonemes and Visemes with DNN-based Lipreading.” *British Machine Vision Conference (BMVC) 2017, Workshop on Deep Learning for Machine Lip Reading*, 2017. arXiv:[1805.02924](https://arxiv.org/abs/1805.02924). Prior; 13 visemes against 38 phonemes on one decoder (M08). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading) [wiki: arxiv-1805.02924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02924/article.md)
7. <a id="ref-7"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Prior; phoneme CTC with a separate lexicon and LM, with an LM ablation (M06, M07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
8. <a id="ref-8"></a>Fenghour, S., Chen, D., Guo, K., Xiao, P. “Disentangling Homophemes in Lip Reading using Perplexity Analysis.” *arXiv preprint*, 2020. arXiv:[2012.07528](https://arxiv.org/abs/2012.07528). Same group; the GPT converter on known visemes of the LRS2 test set (M06, M07). [concurrent] [wiki: arxiv-2012.07528](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.07528/article.md)
9. <a id="ref-9"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). LRS2 visual-only WER with and without an LM (M07). [later] [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
