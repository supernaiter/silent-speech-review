# Lip Reading Sentences Using Deep Learning With Only Visual Cues

Fenghour, Chen, Guo, Xiao. IEEE Access 8, 215516–215530, 2020. [doi:10.1109/ACCESS.2020.3040906](https://doi.org/10.1109/ACCESS.2020.3040906)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Broadcast speech | Broadcast corpus |  | – Not applicable (No user training action.) |
| M02 Teacher signal | Viseme labels from transcripts | Transcript labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Reused front end and encoder | Supervised training |  | ● Standard (Weights of Deep Lip Reading.) |
| M04 Use-time act | Offline, video only | Offline |  | ● Standard (No audio at test.) |
| M05 Sensing | 112x112 mouth crops, 25 fps | Mouth ROI |  | ● Standard (LRS2 crops.) |
| M06 Decoding | Viseme classifier, then word search | HMM (79) or CTC/encoder-decoder (33), 93 prior | 79 of 8,995 | ● Standard (Two-stage priors: LSVSR and a same-group 2019 LSTM.) |
| M07 Runtime aids | CMU lookup, GPT perplexity, beam 50 | n-gram LM, 93 prior | 15 of 8,995 | ● Standard (No GPT ablation.) |
| M08 Output | 13 visemes, 17 classes | Viseme units, 93 prior | 25 of 8,995 | ● Standard (No unit comparison.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline corpus study.) |
| M10 Correction | None | None |  | – Not applicable (Offline corpus study.) |
| M11 Eval reference | LRS2 test, 1,243 sentences | LRS2 test split |  | ● Standard (Labelled validation in Table 6.) |
| M12 Evaluation | One WER, 35.4% vs 50.0% | No spread term, 12 prior LRS2 | 10 of 8,995 | ● Standard (Best prior 48.3% (LRS3 pre-training) uncited.) |
| M13 Hardware & limits | Gamma 0.5-1.5 test | Not recorded |  | ● Standard (WER +6.1 points vs +3.1 for the baseline; absolute WER lower.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes three components, all standard: 13 viseme classes as the unit (M08), a viseme classifier followed by a word stage (M06), and word choice from the CMU Pronouncing Dictionary by GPT perplexity (M07), shown once without ablation. The 35.4% LRS2 WER beats the cited 50.0% [[2]](#ref-2) by 14.6 points (inference), but the better prior 48.3% [[3]](#ref-3) goes uncited, and front end and encoder are that baseline's weights (§III-D, §III-E), so the gain sits in the viseme head and GPT, unseparated. The strongest confound is test-set selection: Table 6 heads the 1,243 test sentences "Validation Samples", and training stopped when validation loss saturated (§IV). "Lexicon-free" is contradicted by the dictionary that supplies every word (§III-F), and parity in lighting robustness by Table 7. Today's best LRS2 visual-only WER is 12.6% [[4]](#ref-4).

## Against the field, component by component

### M08 Output: 13 viseme classes

**Usual approach:** Of 93 prior sentence-level decoders, 25 name viseme units, 15 phoneme units and 19 characters; none of the 12 prior LRS2 decoders names viseme units (pattern match, Appendix). The paper predicts 13 Lee–Yook visemes (§III-E).

**State of the art:** USR 2.0 (2026) [[4]](#ref-4) [later] decodes 1,000 subword units to 12.6% LRS2 WER, no external LM (Table 8).

On TCD-TIMIT, speaker independent, 13 Neti visemes gave higher unit accuracy than 38 phonemes (44.60% vs 31.10%) but under half the word accuracy (19.15% vs 42.97%) in a study the target cites [[5]](#ref-5) (Tables 3–4). The target repeats the split: 4.6% viseme error rate beside 35.4% WER (Table 6), and the authors say "the viseme-to-word conversion would need to be optimised" (§IV). Verdict: standard.

### M06 Processing: viseme classifier, then a word stage

**Usual approach:** Of the 93 prior decoders, 79 name HMMs and 33 CTC or an attention encoder-decoder; one, LSVSR [[6]](#ref-6), has a separate unit-to-word stage (pattern match, Appendix); the authors' own 2019 LSTM [[7]](#ref-7) (prior, same group) mapped known visemes to words (§II). The target adds a viseme classifier.

**State of the art:** USR 2.0 (2026) [[4]](#ref-4) reaches 12.6% LRS2 WER with 656 labelled and 2,649 unlabelled hours (Table 8).

The same group's [concurrent] converter [[8]](#ref-8), fed the known visemes of the 1,243 test sentences, scores 18.0% WER with word boundaries given and 48.3% without (Table 4) (inference: the word stage alone exceeds today's 12.6%). Verdict: standard; the two-stage layout has priors and no one-stage control on the same encoder.

### M07 Lexicon and LM: dictionary lookup scored by GPT

**Usual approach:** Of the 93 prior decoders, 15 name an n-gram LM, 14 a pronunciation lexicon and 8 a neural LM; none names GPT, BERT or a pre-trained LM (pattern match, Appendix). The target keeps the 50 lowest-perplexity strings of CMU dictionary words and forces unmatched clusters to the nearest entry (§III-F).

**State of the art:** USR 2.0 (2026) [[4]](#ref-4) uses no external LM; in USR (2024) [[9]](#ref-9) [later] an LM moves LRS2 WER from 16.0% to 15.4% (Table 6).

Of 15 [concurrent] decoders, only the same group's [[8]](#ref-8) names a pre-trained LM (pattern match, Appendix). LSVSR gives 53.6% without and 40.9% with its LM on its own test set (Table 1); the target reports no run without GPT or with a beam other than the "arbitrary" 50 (§III-F). Verdict: standard; no prior lip-reading decoder names a pre-trained LM, but one LRS2 result without ablation is not repetition.

### M12 Evaluation: the LRS2 comparison

**Usual approach:** 10 of the 12 prior LRS2 decoders name no run-spread term (pattern match, Appendix); the best prior visual-only WER is 48.3%, with an external LM and LRS3 pre-training [[3]](#ref-3) (Table 2).

**State of the art:** 12.6% (2026) [[4]](#ref-4); with no data beyond LRS2 (223 h), CM-aux reaches 32.9% (Table 3 of [[10]](#ref-10) [later]).

Against 48.3% the gain is 12.9 points (27% relative) (inference); the authors' rerun of [[2]](#ref-2) gives 50.8% (Table 7). Verdict: standard; only [[3]](#ref-3) among the read priors selects on held-out LRS2 data (Sec. 5.4), short of the three that "behind" needs.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Broadcast speech | Broadcast corpus | – | not applicable |
| M02 Training-only supervision | Viseme labels from transcripts | Transcript labels | – | standard |
| M03 Training and adaptation | Reused front end and encoder | Supervised training | – | standard |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | 112x112 mouth crops, 25 fps | Mouth ROI | – | standard |
| M06 Processing and decoding | Viseme classifier, then word search | HMM (79) or CTC/encoder-decoder (33), 93 prior (pattern match 79) | 12.6% WER [[4]](#ref-4) | standard |
| M07 Lexicon and LM | CMU lookup, GPT perplexity, beam 50 | n-gram LM, 93 prior (pattern match 15) | LM: 16.0% to 15.4% [[9]](#ref-9) | standard |
| M08 Output | 13 visemes, 17 classes | Viseme units, 93 prior (pattern match 25) | 12.6% WER, subwords [[4]](#ref-4) | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS2 test, 1,243 sentences | LRS2 test split | – | standard |
| M12 Evaluation | One WER, 35.4% vs 50.0% | No spread term, 12 prior LRS2 (pattern match 10) | 12.6% WER [[4]](#ref-4) | standard |
| M13 Device and cost | Gamma 0.5-1.5 test | Not recorded | – | standard |

## Where the claims outrun the evidence

- Test-set selection: Table 6 calls the 1,243 test sentences "Validation Samples", the model was taken where "the validation loss started to become saturated" (§IV).
- §II says no sentence system had decoded "entire sequences of visemes", yet [[5]](#ref-5), filed there as segmented-viseme work, decodes TCD-TIMIT sentences with 13 viseme units (Table 3); 25 of 93 prior decoders name viseme units (pattern match, Appendix).
- "Lexicon-free" (Abstract, §V): every output word is a CMU dictionary entry (§III-F), so unseen words are reachable only if listed there (inference).
- Lighting: at gamma 0.5, WER rises from 35.4% to 41.5% against 50.8% to 53.9% for the baseline (Table 7); "generally robust ... like that" of the baseline (§IV) overstates parity, though absolute WER stays lower at every gamma.
- Inconsistencies: word accuracy 64.6% (§IV) against 65.5% (§V); references 27, 30, 37, 38 and 40 point to unrelated works, and Levenshtein is dated 1996 (§II–§III-F).

## What the field needs next

- M07: the same viseme posteriors decoded without an LM, with an n-gram over CMU words and with GPT, at several beam widths, as the authors propose (§IV, §V).
- M08: viseme, phoneme and character heads on one encoder at LRS2 scale, extending [[5]](#ref-5).
- M12: selection on the LRS2 validation split, with seeds.

## Questions for the authors

- Are Table 6's "Validation Samples" the LRS2 test set, and which sentences set the stopping point?
- On what text was GPT pre-trained, and what is the "largest expectation" of rule 2 (§III-F)?

## Appendix: literature search

Population for every topic: sentence-level lip-reading decoders matching the ledger pattern of M06/sentence-lipreading-sequence-objective (633 unique studies), 626 after merging versions by real title and removing the target, minus 138 non-decoders on a checked list (108 perception or neuroscience studies, 19 enhancement, separation, synchronisation or other non-text systems, 6 dataset papers, 3 surveys, 2 keyword spotters) = 488, dated against 2020-11: 93 prior (before 2020-05), 15 [concurrent], 378 [later], 2 date unresolved. Full-text pattern match, mentions counted, related work included. Novelty is judged within lip-reading decoders; other signal types are not counted.

- M06 sentence-lipreading-sequence-objective (published table, appended). Inclusion rule: the population above, classified by sequence model, output units and a separate unit-to-word stage. Ledger: 7,345 unique studies slot-filled; 633 pattern match. Prior: HMM 79, CTC 30, encoder-decoder 21, CTC or encoder-decoder 33, characters 19, unit-to-word stage 1 ([[6]](#ref-6)), plus the same group's 2019 LSTM [[7]](#ref-7) cited in the target's §II (prior; 2 in all); [concurrent]: unit-to-word stage 2 ([[8]](#ref-8) and Peymanfard et al., arXiv 2104.04784); [later]: 9. Read: [[6]](#ref-6), [[2]](#ref-2), [[8]](#ref-8), [[4]](#ref-4). Known-item recall 1.0.
- M07 use-time-language-model-visual-speech (published table, appended). Inclusion rule: the population above, classified by lexicon or dictionary, n-gram, WFST, neural LM and pre-trained LM (GPT, BERT). Ledger: 119 unique studies slot-filled; 633 pattern match. Prior: n-gram 15, lexicon 14, WFST 11, neural LM 8 (6 on LRS2), pre-trained LM 0; [concurrent]: pre-trained LM 1 ([[8]](#ref-8)); [later]: 78. Read: [[2]](#ref-2), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9), [[4]](#ref-4). Known-item recall 1.0.
- M08 viseme-map-recognition-units (published table, appended). Inclusion rule: the population above, classified by recognition unit and LRS2 use. Ledger: 3,268 unique studies slot-filled; 139 pattern match (published topic pattern; this review classifies the population above). Prior: viseme units 25, phoneme units 15, characters 19; LRS2 12, with viseme units 0; [concurrent]: viseme units 3, 2 on LRS2; [later]: 20. Read: [[5]](#ref-5), [[4]](#ref-4), [[10]](#ref-10). Known-item recall 1.0.
- M12 lrs2-visual-only-sentence-evaluation (published table, appended). Inclusion rule: the published rule; for this review, the 12 prior decoders of the population that mention LRS2, read for best visual-only WER with its LM and data, and counted for run-spread terms. Ledger: 6,960 unique studies slot-filled; 127 pattern match (published topic pattern; this review classifies the population above). Prior LRS2 12: no spread term 10, neural LM 6, characters 9. Read: [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4), [[10]](#ref-10). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fenghour, S., Chen, D., Guo, K., Xiao, P. “Lip Reading Sentences Using Deep Learning With Only Visual Cues.” *IEEE Access*, 2020, 8, 215516-215530. doi:[10.1109/ACCESS.2020.3040906](https://doi.org/10.1109/ACCESS.2020.3040906). Target. [wiki: doi-10.1109-access.2020.3040906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.3040906/article.md) [wiki: ieee-9272286-vislrs2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieee-9272286-vislrs2/article.md)
2. <a id="ref-2"></a>Afouras, T., Chung, J. S., Zisserman, A. “Deep Lip Reading: a comparison of models and an online application.” *Proc. Interspeech 2018*, 2018, 3514-3518. doi:[10.21437/Interspeech.2018-1943](https://doi.org/10.21437/Interspeech.2018-1943). arXiv:[1806.06053](https://arxiv.org/abs/1806.06053). Prior; the 50.0% LRS2 baseline and the source of the reused front end and encoder (M03, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application) [wiki: arxiv-1806.06053](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1806.06053/article.md) [wiki: isca-afouras18b-deeplip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b-deeplip/article.md) [wiki: isca-afouras18b_deeplipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_deeplipread/article.md) [wiki: isca-afouras18b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_interspeech/article.md)
3. <a id="ref-3"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2018. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; best prior LRS2 visual-only WER, 48.3% with an external LM (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Best LRS2 visual-only WER, no external LM (M06, M07, M12). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Thangthai, K., Bear, H. L., Harvey, R. “Comparing Phonemes and Visemes with DNN-based Lipreading.” *British Machine Vision Conference (BMVC) 2017, Workshop on Deep Learning for Machine Lip Reading*, 2017. arXiv:[1805.02924](https://arxiv.org/abs/1805.02924). Prior; 13 visemes against 38 phonemes on one decoder (M08). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading) [wiki: arxiv-1805.02924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02924/article.md)
6. <a id="ref-6"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Prior; phoneme CTC with a separate lexicon and LM, with an LM ablation (M06, M07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
7. <a id="ref-7"></a>Fenghour, S., Chen, D., Xiao, P. “Decoder-Encoder LSTM for Lip Reading.” *Proceedings of the 2019 8th International Conference on Software and Information Engineering (ICSIE)*, 2019, 162-166. doi:[10.1145/3328833.3328845](https://doi.org/10.1145/3328833.3328845). Prior, same group; LSTM mapping known visemes to words, cited in the target's Sec. II (M06).
8. <a id="ref-8"></a>Fenghour, S., Chen, D., Xiao, P., Guo, K. “Disentangling Homophemes in Lip Reading using Perplexity Analysis.” *arXiv preprint*, 2020. arXiv:[2012.07528](https://arxiv.org/abs/2012.07528). Same group; the GPT converter on known visemes of the LRS2 test set (M06, M07). [concurrent] [wiki: arxiv-2012.07528](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.07528/article.md)
9. <a id="ref-9"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). LRS2 visual-only WER with and without an LM (M07). [later] [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
10. <a id="ref-10"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Subword units, Transformer LM, LRS2 table with training hours (M08, M12). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)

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
- [`components/M07/use-time-language-model-visual-speech.csv`](../../components/M07/use-time-language-model-visual-speech.csv): M07 topic "use-time-language-model-visual-speech", every candidate paper with its decision (119 slot-filled, 633 pattern match, usual design in 143, 4 read in full)
- [`components/M08/viseme-map-recognition-units.csv`](../../components/M08/viseme-map-recognition-units.csv): M08 topic "viseme-map-recognition-units", every candidate paper with its decision (3268 slot-filled, 139 pattern match, usual design in 14, 7 read in full)
- [`components/M12/lrs2-visual-only-sentence-evaluation.csv`](../../components/M12/lrs2-visual-only-sentence-evaluation.csv): M12 topic "lrs2-visual-only-sentence-evaluation", every candidate paper with its decision (6960 slot-filled, 127 pattern match, usual design in 4, 7 read in full)


## More reviews in Lip & face video

- [ASR is all you need: cross-modal distillation for lip reading](../asr-is-all-you-need-cross-modal-distillation-for-lip-reading/) (2020). ASR-teacher labels (M02) replaced transcribed-data alignment targets; standard: LRS2 parity holds, but effects differ across datasets, one WER each, and distillation is not isolated.
- [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/) (2020). Gated AV fusion for overlapped speech (M06) is standard: AV-driven fusion weights (2006) and mixture recognition with lips (2016) came first; 15.20% to 10.31% WER, no seeds; test interferers unstated.
- [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/) (2020). Face Cutout (M03) is ahead but untested on mouth crops; the face RoI (M05) is standard, as face and mouth were compared before; the GRID 2.9% claim relies on an LM.
- [Deformation Flow Based Two-Stream Network for Lip Reading](../deformation-flow-based-two-stream-network-for-lip-reading/) (2020). Learned deformation-flow stream (M06) and two-way distillation (M02): standard; flow ties PWC-Net in a like pipeline; 0.06-point LRW margin omits a prior 84.33%; LRW-1000 +3.74.
- [Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers](../hearing-lips-improving-lip-reading-by-distilling-speech-recognizers/) (2020). Recognizer-to-lip-reader distillation (M02) is ahead of the prior record and repeats over two datasets and three teachers; the audio rationale is untested and the LRS2 state-of-the-art claim fails.
- [Learn an Effective Lip Reading Model without Pains](../learn-an-effective-lip-reading-model-without-pains/) (2020). Training tricks (M03), alignment and LRW-1000 window (M05), SE front end (M06): all standard; 85.0% LRW without word boundaries trails a prior 85.3%; most headline gain is word boundaries.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
