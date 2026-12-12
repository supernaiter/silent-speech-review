# Building Large-vocabulary Speaker-independent Lipreading Systems

Kwanchiva Thangthai, Richard Harvey. Interspeech 2018, 2018, pp. 2648-2652. [doi:10.21437/Interspeech.2018-2112](https://doi.org/10.21437/Interspeech.2018-2112)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | TCD-TIMIT volunteers, frontal, read sentences | Corpus read speech |  | ● Standard (3 folds; fold 1 official.) |
| M02 Teacher signal | Visual SAT GMM-HMM alignments | Forced-alignment labels |  | ● Standard (Group's 2017 recipe.) |
| M03 Train / calibrate | CE, then 10 sMBR iterations | Kaldi DNN-HMM recipe |  | ● Standard (sMBR from [@thangthai2017improving].) |
| M04 Use-time act | Offline, video only | Offline |  | ● Standard (No audio at test.) |
| M05 Sensing | Corpus lip ROI, 64 x 128 | Camera mouth ROI |  | ● Standard (Frontal only.) |
| M06 Decoding | 30-D autoencoder, LDA/MLLT, fMLLR, DNN-HMM | Hand-crafted features (6 of 6 prior TCD-TIMIT); fMLLR DNN-HMM 4 | 6 of 6 | ● Standard (No matched Eigenlips run.) |
| M07 Runtime aids | Uniform to 4-gram; LM text unstated | Word bigram (2 of 2 prior word-level TCD-TIMIT) | 2 of 2 | ● Standard (No shared-sentence control.) |
| M08 Output | Words, 6019-word vocabulary | Word output |  | ● Standard (Corpus dictionary.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcripts and dictionary | Corpus transcripts |  | ✕ Not reported (LM text not stated.) |
| M12 Evaluation | 3-fold mean, ±1 SE, SD and SI | Fixed official split |  | ● Standard (Official fold not reported alone.) |
| M13 Hardware & limits | None | None |  | – Not applicable (Offline study.) |

</details>

## Verdict

At publication the paper's 53.83% speaker-independent word accuracy on TCD-TIMIT with a word bigram [[1]](#ref-1) was level with the best, not ahead: its 2.54-point margin over the group's 51.29% [[2]](#ref-2) sets a three-fold mean against a ten-subset mean on the official test speakers. The earlier figure was itself picked at the best sMBR iteration and LM scale [[2]](#ref-2). Today the best result from TCD-TIMIT data alone, 44.86% WER on the official split [[3]](#ref-3), is 55.14% word accuracy, level with the target on different folds<!--calc-->; the author's thesis [concurrent] reaches 59.42% only after trimming sentence-end silence located with the audio [[4]](#ref-4). Both changed components are standard: the autoencoder replaces Eigenlips or DCT inside the LDA, fMLLR and DNN-HMM chain used by 4 of the 6 earlier TCD-TIMIT recognisers (Appendix), autoencoder lip features were older [[5]](#ref-5), and no Eigenlips run under the same folds isolates its effect. The strongest overreach is the language-model sweep: TCD-TIMIT speakers share sentences [[6]](#ref-6), [[7]](#ref-7), the LM text is not specified (Sec. 5.3), and the rise to 68.45% with 4-grams is more likely sentence recall than lip reading.

## Against the field, component by component

### M06 Visual front end and speaker normalisation

**Usual approach:** All 6 earlier TCD-TIMIT recognisers used hand-crafted DCT, Eigenlips or AAM features, and 4 of 6 fed LDA and fMLLR speaker-adapted features to a Kaldi DNN-HMM [[8]](#ref-8), [[2]](#ref-2), [[9]](#ref-9) (Appendix). The paper swaps in a 30-dimensional deep autoencoder and widens the LDA context to ±10 frames (Sec. 3.1).

**State of the art:** Koumparoulis et al. (2020) [later] reach 44.86% WER on the official split (39 training, 17 test subjects) with a CNN-TDNN ensemble and a training-set bigram [[3]](#ref-3); all 7 later TCD-TIMIT recognisers use learned CNN front ends without fMLLR (Appendix).

The authors credit the autoencoder (Sec. 1, refs. 13-15) and the hybrid chain, including their group's speaker-adaptive lip reader [[10]](#ref-10), to earlier work; deep autoencoder lip features (video input, trained to reconstruct audio as well) had reached 64.4% on AVLetters letters [[5]](#ref-5); the target cites Paleček 2014 (ref. 15) as a closer video-only precedent. No earlier TCD-TIMIT recogniser had a learned front end (0 of 6, Appendix), yet the gain over Eigenlips is unmeasured: Fig. 4 compares only with DCT, and the 51.29% of Sec. 5.2 comes from 10-fold training subsets, a 15-frame LDA context, 40 fMLLR dimensions the best (eighth) sMBR iteration and the best LM scale on the scored data [[2]](#ref-2), against ten fixed iterations and an unreported scale here (Table 2). Verdict: standard.

### M07 Language model order

**Usual approach:** Both earlier word-level TCD-TIMIT recognisers decode with a word bigram from TCD-TIMIT text [[2]](#ref-2), [[9]](#ref-9); none of the 6 earlier TCD-TIMIT recognisers varies the LM order or controls for sentences shared across speakers (Appendix). The paper adds an order sweep and a noise input (Table 3).

**State of the art:** With TCD-TIMIT data and an in-domain bigram, Koumparoulis et al. (2020) [later] reach 44.86% WER [[3]](#ref-3). LipSound2 (2021) [later] reaches 43.53% with LibriSpeech and VoxCeleb2 pretraining and an out-of-domain 6-gram LM [[11]](#ref-11), which lacks the in-domain sentence advantage, so it is not like-for-like.

Table 3 moves word accuracy from 6.24% (uniform) to 53.83% (bigram), 67.69% (trigram) and 68.45% (4-gram). Sterpu et al. [concurrent] removed the SA sentences, "common across all speakers", for "giving misleading high performance" [[6]](#ref-6); Sterpu et al. [later] find repeated sx sentences scored better in audio and audio-visual systems and say this "can likely be attributed to a language model that becomes strongly tuned" to them [[7]](#ref-7). The target says only that an LM "is usually learnt from the training text" (Sec. 5.3), and keeps every sentence, since its Table 1 lists 5,488 sentences, 98 for each of 56 volunteers<!--calc-->. The 2017 bigram used "only text provided in the training set" [[2]](#ref-2), so the bigram headline carries the same exposure; its comparisons with 51.29% and 44.86% hold only because those also used training-text bigrams. In our reading, a trigram that has seen a test sentence completes it from a few visible words, which fits the 14-point rise from bigram to trigram better than a gain in lip reading<!--calc-->. The noise control (about 2%, Table 3) does not test recall, which still needs visual evidence to pick the sentence. Verdict: standard; the sweep is new among TCD-TIMIT recognisers (Appendix), but without a sentence-disjoint LM the 68.45% is not a lip-reading figure.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | TCD-TIMIT volunteers, frontal, read sentences | Corpus read speech | – | standard |
| M02 Training-only supervision | Visual SAT GMM-HMM alignments | Forced-alignment labels | – | standard |
| M03 Training and adaptation | CE, then 10 sMBR iterations | Kaldi DNN-HMM recipe | – | standard |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | Corpus lip ROI, 64 x 128 | Camera mouth ROI | – | standard |
| M06 Processing and decoding | 30-D autoencoder, LDA/MLLT, fMLLR, DNN-HMM | Hand-crafted features (6 of 6 prior TCD-TIMIT); fMLLR DNN-HMM 4 (6) | 44.86% WER, official SI split [[3]](#ref-3) | standard |
| M07 Lexicon and LM | Uniform to 4-gram; LM text unstated | Word bigram (2 of 2 prior word-level TCD-TIMIT) (2) | 44.86% WER, official SI split, training-set bigram [[3]](#ref-3) | standard |
| M08 Output | Words, 6019-word vocabulary | Word output | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Corpus transcripts and dictionary | Corpus transcripts | – | not reported |
| M12 Evaluation | 3-fold mean, ±1 SE, SD and SI | Fixed official split | – | standard |
| M13 Device and cost | None | None | – | not applicable |

## Where the claims outrun the evidence

- "This is the best known accuracy on the TCD-TIMIT data" (Sec. 6) compares a three-fold mean with a 10-subset mean on other partitions [[2]](#ref-2); standard errors appear only in Fig. 4 and the official fold is not reported alone (Sec. 5).
- The abstract's 50% needs a bigram of unstated text; without an LM the system scores 6.24% (Table 3).

## What the field needs next

- M07: train the LM on text without any test sentence and report SA, sx and si sentences apart.
- M06: run Eigenlips, DCT and the autoencoder through the same folds and settings, with per-fold values.
- M12: report the official speaker-independent split alone, to compare with later official-split results [[3]](#ref-3).

## Questions for the authors

- Which text trained each n-gram LM, and did it contain sentences read by the test speakers (SA or sx)?
- What is the word accuracy on the official speaker-independent fold alone?
- Were the LDA context and the ten sMBR iterations chosen on the test folds?

## Appendix: literature search


Population for both topics: visual-only or audio-visual recognisers trained and tested on TCD-TIMIT video. Every collection study whose text names TCD-TIMIT (139 collection entries) received an include or exclude decision; versions were merged by real title; the corpus paper cited by the target as ref. 16 was added, with its design taken from the target (Sec. 3.1); the target was excluded. Excluded entries 110: enhancement or separation 40, video-to-speech synthesis 23, TCD-TIMIT named only as another corpus 20, dataset papers 10, surveys, reviews or theses 9, face animation 4, perception studies 2, speech coding 1, singing study 1. Every work the target cites was classified; the decoders among them that were not evaluated on TCD-TIMIT (LRS, MV-LRS, OuluVS2, the RM corpus [[10]](#ref-10), AVLetters [[5]](#ref-5), and the cited systems of Rahmani and Almasganj 2017 and Paleček 2014 on other data) are excluded from the counts. Included: 17 unique studies, dated against 2018-09: 6 prior (before 2018-03: the corpus baseline, [[8]](#ref-8), its turbo-decoding companion, [[2]](#ref-2), [[9]](#ref-9), and Sterpu and Harte's AAM study), 4 [concurrent] (2018-03 to 2019-03, incl. [[6]](#ref-6) and the author's thesis [[4]](#ref-4), added from the same group's record because theses that report a new TCD-TIMIT recogniser are included), 7 [later] (incl. [[7]](#ref-7), [[3]](#ref-3), [[11]](#ref-11)). Each included study carries design labels assigned from its own text; all counts above are design counts over these labels. Known-item recall 1.0 (7 of 7 TCD-TIMIT recognisers cited by the target or by the papers read).

- M06 lipreading-temporal-model-and-feature-learning. Inclusion rule: the population above, labelled by front end (hand-crafted DCT, PCA/Eigenlips or AAM against learned autoencoder or CNN features), LDA with fMLLR speaker-adapted features, and recogniser. Prior 6: hand-crafted front end 6, learned front end 0, fMLLR 4, DNN-HMM 4, word-level output 2. [Concurrent] 4: learned front end 3, fMLLR 1. [Later] 7: learned front end 7, fMLLR 0. Topic table totals: slot-filled 7345, pattern match 975 unique studies (keyword matches; no count in this review is taken from them). Read: [[2]](#ref-2), [[5]](#ref-5), [[8]](#ref-8), [[3]](#ref-3). Known-item recall 1.0.
- M07 use-time-language-model-visual-speech. Inclusion rule: the population above, labelled by use-time language model (order, text, scale), LM ablation, and control for TIMIT sentences repeated across speakers. Prior 6: word bigram from TCD-TIMIT text 2, LM order varied 0, repeated-sentence control 0. [Concurrent] 4: SA sentences removed 1, LM order varied 1 (the thesis repeats Table 3). [Later] 7: repeated and unique sentences scored apart 1, training-set word bigram 2, 6-gram LM after lip-to-speech 1, LM order varied 0. Topic table totals: slot-filled 119, pattern match 633 unique studies (keyword matches; no count in this review is taken from them). Read: [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[11]](#ref-11). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Thangthai, K., Harvey, R. “Building Large-vocabulary Speaker-independent Lipreading Systems.” *Interspeech 2018*, 2018, 2648-2652. doi:[10.21437/Interspeech.2018-2112](https://doi.org/10.21437/Interspeech.2018-2112). Target. [wiki: isca-thangthai18-largevocab](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai18-largevocab/article.md) [wiki: isca-thangthai18_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai18_lipread/article.md) [wiki: isca-thangthai18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai18_interspeech/article.md)
2. <a id="ref-2"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Interspeech 2017*, 2017, 3657-3661. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Prior; same group; Eigenlips, fMLLR and sMBR DNN-HMM on TCD-TIMIT; the earlier best speaker-independent result. [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md) [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md)
3. <a id="ref-3"></a>Koumparoulis, A., Potamianos, G., Thomas, S., Morais, E. “Resource-adaptive Deep Learning for Visual Speech Recognition.” *Interspeech 2020*, 2020, 3510-3514. doi:[10.21437/Interspeech.2020-3003](https://doi.org/10.21437/Interspeech.2020-3003). Best TCD-TIMIT speaker-independent word result from TCD-TIMIT data alone (official split, training-set bigram). [later] [wiki: isca-koumparoulis20-resource](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20-resource/article.md) [wiki: isca-koumparoulis20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20_interspeech/article.md)
4. <a id="ref-4"></a>Thangthai, K. “Computer Lipreading via Hybrid Deep Neural Network Hidden Markov Models.” *PhD thesis, University of East Anglia*, 2018. <https://ueaeprints.uea.ac.uk/id/eprint/69215/> Same author; 59.42% speaker-independent word accuracy under the target's three folds after removing sentence-end silence located by acoustic alignment. [concurrent]
5. <a id="ref-5"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal Deep Learning.” *Proceedings of the 28th International Conference on Machine Learning (ICML 2011)*, 2011, 689-696. <https://ai.stanford.edu/~ang/papers/icml11-MultimodalDeepLearning.pdf> Prior; cited by the target; video-only deep autoencoder lip features. [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)
6. <a id="ref-6"></a>Sterpu, G., Saam, C., Harte, N. “Can DNNs Learn to Lipread Full Sentences?.” *IEEE International Conference on Image Processing (ICIP 2018)*, 2018, 16-20. doi:[10.1109/ICIP.2018.8451388](https://doi.org/10.1109/ICIP.2018.8451388). arXiv:[1805.11685](https://arxiv.org/abs/1805.11685). Removes the SA sentences shared by all TCD-TIMIT speakers. [concurrent] [wiki: arxiv-1805.11685](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.11685/article.md)
7. <a id="ref-7"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Scores repeated sx and unique si TCD-TIMIT sentences apart. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition) [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
8. <a id="ref-8"></a>Abdelaziz, A. H. “NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition.” *Interspeech 2017*, 2017, 3752-3756. doi:[10.21437/Interspeech.2017-860](https://doi.org/10.21437/Interspeech.2017-860). Prior; cited by the target; DCT and PCA features, LDA and fMLLR, DNN-HMM phone recognition on TCD-TIMIT. [wiki: isca-abdelaziz17b-ntcdtimit](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz17b-ntcdtimit/article.md) [wiki: isca-abdelaziz17b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz17b_interspeech/article.md) [wiki: isca-abdelaziz17b_ntcd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz17b_ntcd/article.md)
9. <a id="ref-9"></a>Thangthai, K., Bear, H. L., Harvey, R. “Comparing Phonemes and Visemes with DNN-based Lipreading.” *British Machine Vision Conference (BMVC) 2017, Workshop on Deep Learning for Machine Lip Reading*, 2017. arXiv:[1805.02924](https://arxiv.org/abs/1805.02924). Prior; same group; DCT and Eigenlips with fMLLR, CD-DNN-HMM, word bigram. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading) [wiki: arxiv-1805.02924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02924/article.md)
10. <a id="ref-10"></a>Almajai, I., Cox, S., Harvey, R., Lan, Y. “Improved Speaker Independent Lip Reading using Speaker Adaptive Training and Deep Neural Networks.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2016)*, 2016, 2722-2726. doi:[10.1109/ICASSP.2016.7472172](https://doi.org/10.1109/ICASSP.2016.7472172). Prior; same group; cited by the target; speaker-adaptive training with a DNN for speaker-independent lip reading.
11. <a id="ref-11"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Best TCD-TIMIT speaker-independent word result overall; external pretraining and a 6-gram LM. [later] [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/lipreading-temporal-model-and-feature-learning.csv`](../../components/M06/lipreading-temporal-model-and-feature-learning.csv): M06 topic "lipreading-temporal-model-and-feature-learning", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 113, 6 read in full)
- [`components/M07/use-time-language-model-visual-speech.csv`](../../components/M07/use-time-language-model-visual-speech.csv): M07 topic "use-time-language-model-visual-speech", every candidate paper with its decision (119 slot-filled, 633 pattern match, usual design in 143, 4 read in full)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture](../audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture/) (2018). No earlier sentence-level AVSR study trains hybrid CTC/attention (0 of 32), but no CTC- or attention-only result, LRW under the no-external-data claim, a lone run: standard.
- [Audio-visual speech-processing system for Polish applicable to human-computer interaction](../audio-visual-speech-processing-system-for-polish-applicable-to-human-computer-interaction/) (2018). Level with the author's own uncited 2015 result on the same corpus: 79% of Polish phrases at 0 dB against 76%, but the audio-only baseline differs and the fusion ranking has no spread.
- [Can DNNs Learn to Lipread Full Sentences?](../can-dnns-learn-to-lipread-full-sentences/) (2018). Highest reported speaker-dependent TCD-TIMIT viseme accuracy (66.27% vs 46.61%), on its own viseme map; a decoder given no video already scores 45.87%.
- [Deep Audio-Visual Speech Recognition](../deep-audio-visual-speech-recognition/) (2018). LRS2-BBC outlasts the models: the CTC vs seq2seq comparison is confounded, the 22-point gain is not attributable to the new architecture, and test speaker overlap is unreported.
- [Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language](../deep-learning-for-lip-reading-using-audio-visual-information-for-urdu-language/) (2018). No shared measure: the paper reports no lip-reading result on its new Urdu corpus, only 62% audio word accuracy with no stated split; the visual network was never trained.
- [Deep Lip Reading: a comparison of models and an online application](../deep-lip-reading-a-comparison-of-models-and-an-online-application/) (2018). Standard: first CTC and Transformer lip readers side by side on LRS2, but objective and architecture are confounded and runs single; online decoding lacks partial-hypothesis accuracy and ms delay.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
