# An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech

Jianrong Wang, Nan Gu, Mei Yu, Xuewei Li, Qiang Fang, Li Liu. Interspeech 2021, pp. 626-630. [doi:10.21437/Interspeech.2021-440](https://doi.org/10.21437/Interspeech.2021-440) · [arXiv:2106.14016](https://arxiv.org/abs/2106.14016)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | French one-cuer corpus; British sets incl. four new cuers | Recorded cued sentences |  | ● Standard (The four new British cuers are shared with the concurrent same-group distillation paper.) |
| M02 Teacher signal | Phonemes; audio-segmented hand labels plus 10% manual relabelling | Phoneme and audio-segmented frame labels |  | ● Standard (Manual re-annotation of 10% of training frames replaces audio-derived labels for fine-tuning.) |
| M03 Train / calibrate | Contrastive pretraining on own hand crops, 10% manual relabelling, CTC decoder | Finger-marker coordinates | 3 of 6 | ▲ Ahead (No earlier system with a hand-shape stream pretrains contrastively on its own crops and fine-tunes on relabelled frames; label-free and video-pretrained hand features existed. Label-matched frame gain 2.07 to 8.63 points; French sentence-level gain 0.93 hand-shape points.) |
| M04 Use-time act | Recorded cuers producing sentences | Recorded cuers |  | ● Standard (Professional cuers.) |
| M05 Sensing | RGB upper-body video (British at 25 fps) | RGB video |  | ● Standard (No depth or markers.) |
| M06 Decoding | Lip ROI, hand ROI and hand-position coordinates, concatenated | Segmented hand and lip regions |  | ● Standard (Three-stream layout of the 2018 system with a CTC-trained recurrent-attention decoder.) |
| M07 Runtime aids | No lexicon or language model | No lexicon or language model |  | ● Standard (Phoneme decoding only.) |
| M08 Output | Phoneme sequence; hand-shape sequence | Phoneme sequence |  | ● Standard (33 French and 41 British phonemes.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcriptions; aligned and hand-checked for new cuers | Corpus transcriptions |  | ● Standard (Reference phonemes from aligned audio.) |
| M12 Evaluation | Random 80/20, five draws; repetitions and spread not stated | Ten sentence-disjoint splits (2 of 3) |  | ✕ Not reported (French ablation differences of 0.04 and 0.11 points lie within test-set uncertainty.) |
| M13 Hardware & limits | Not reported | Not reported |  | ✕ Not reported (No latency or hardware figures.) |

</details>

## Verdict

On the one-cuer French corpus the paper [[1]](#ref-1) reports 20.37% phoneme error against 29.12% for the best earlier system [[2]](#ref-2), whose random partitions, like the paper's, leave the repeated recordings unaccounted for, and 38.5% for the best system that kept repetitions together [[3]](#ref-3); there is no shared measure, and the best later French figure, 24.8% [[4]](#ref-4), is on another protocol. The changed component is the hand-shape encoder's training: contrastive pretraining on the corpus's own hand crops, then fine-tuning on relabelled frames, is absent from all 6 earlier systems with a hand-shape stream (Appendix), and with labels matched it adds 2.07 to 8.63 points of single-image accuracy (Table 2) <!--calc-->. It is ahead by design, but on French it nearly vanishes at sentence level: 0.93 points of hand-shape correctness and 2.9 points of phoneme error over a noisy-label encoder with the same decoder (Tables 3-4) <!--calc-->. That noisy-label row already reaches 23.27%, 5.85 points below the 29.12% prior, so two thirds of the claimed 8.75-point lead comes from the CTC-trained decoder <!--calc-->. The claim that "all modules" matter rests on French differences of 0.04 and 0.11 points, inside the test-set uncertainty <!--calc-->.

## Against the field, component by component

### M03 Training: self-supervised hand-shape encoder, then 10% manual labels

**Usual approach:** Of the 9 earlier cued speech systems, 3 are lip-only; of the 6 with a hand-shape stream (Appendix), 3 use coordinates of finger markers [[5]](#ref-5), 2 from the corresponding author's group train a CNN on hand-shape classes cut from the audio segmentation [[3]](#ref-3), [[6]](#ref-6), and 1 uses a Kinetics-pretrained 3D ResNet [[2]](#ref-2); label-free PCA [[3]](#ref-3) and auto-encoder [[2]](#ref-2) hand features were compared before. The paper pretrains a ResNet18 contrastively on all training hand crops, then fine-tunes it on hand-annotated frames, 10% of the training set (Sec. 1, Sec. 4.2.1).

**State of the art:** The same senior author's [later] systems drop frame labels and train an ImageNet-initialised front-end end to end from sentence labels with CTC [[7]](#ref-7), reaching 24.8% phoneme error on French distinct sentences (2024) [[4]](#ref-4); both tables list the [concurrent] distillation paper [[8]](#ref-8), not this paper.

The frame-level test is fair: ResNet18 reaches 94.32% on French, the pretrained encoder 96.39% (Table 2), and the authors state that both use "the same amount of manually annotated data" (Sec. 4.3.1). The sequence tables lose that matching: their only baseline, ResNet18(n)+S3, has audio-derived labels and no pretraining, so the lead (83.99 to 84.92 hand-shape correctness, 23.27 to 20.37 phoneme error on French, Tables 3-4) mixes pretraining with manual labels, and no ResNet18(a)+S3 row exists.

Verdict: ahead by design, on the narrow design. None of the 6 earlier systems with a hand-shape stream (Appendix) pretrains contrastively on its own hand crops and then fine-tunes on relabelled frames; the closest train on audio-segmented classes [[3]](#ref-3), [[6]](#ref-6) or start from Kinetics [[2]](#ref-2). The credited gain is the label-matched frame accuracy.

### M12 Evaluation: random splits of a corpus of repeated sentences

**Usual approach:** 2 of the 3 earlier recognisers on this corpus kept each sentence and its repetition on one side and averaged ten partitions [[3]](#ref-3), [[6]](#ref-6); the third split at random without saying so and is listed by Sankar et al. as shuffled [[2]](#ref-2), [[9]](#ref-9). The paper draws a random 80/20 split "of the dataset" five times (Sec. 4.2), silent on the repetitions, with no spread.

**State of the art:** [later] work fixes a 4:1 split without repeated sentences (2024) [[4]](#ref-4), after shuffling repetitions was shown to add more than 8 points on this corpus [[9]](#ref-9).

The headline 8.75-point gain over [[2]](#ref-2) (Table 4) compares two undocumented random splits with test fractions of 20% and 10%. Within the paper the split is shared, so what it undoes is the ablation: about 2,350 test phonemes (20% of the 11,770 in [[3]](#ref-3)) give a 95% binomial interval of roughly ±1.6 points at 80% accuracy, wider for hand-shape tokens, and [[3]](#ref-3) reports about ±4 points; both exceed the French hand-shape effects of self-attention (0.04) and manual fine-tuning (0.11) (Table 3) <!--calc-->. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | French one-cuer corpus; British sets incl. four new cuers | Recorded cued sentences | – | standard |
| M02 Training-only supervision | Phonemes; audio-segmented hand labels plus 10% manual relabelling | Phoneme and audio-segmented frame labels | – | standard |
| M03 Training and adaptation | Contrastive pretraining on own hand crops, 10% manual relabelling, CTC decoder | Finger-marker coordinates (3) | – | ahead |
| M04 Use-time action | Recorded cuers producing sentences | Recorded cuers | – | standard |
| M05 Sensors | RGB upper-body video (British at 25 fps) | RGB video | – | standard |
| M06 Processing and decoding | Lip ROI, hand ROI and hand-position coordinates, concatenated | Segmented hand and lip regions | – | standard |
| M07 Lexicon and LM | No lexicon or language model | No lexicon or language model | – | standard |
| M08 Output | Phoneme sequence; hand-shape sequence | Phoneme sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Corpus transcriptions; aligned and hand-checked for new cuers | Corpus transcriptions | – | standard |
| M12 Evaluation | Random 80/20, five draws; repetitions and spread not stated | Ten sentence-disjoint splits (2 of 3) | – | not reported |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- "Our model solves the problem caused by excessive noisy annotation" (Sec. 5) and "all modules in our model are important" (Sec. 4.3.1) rest on frame accuracy and the British cuers, not on French sentences (Table 3).
- "Our model is not affected by multiple speakers" (Sec. 4.3.1) is tested only with every cuer in both training and test (Sec. 4.3.2).

## What the field needs next

- M03: ResNet18(a)+S3 and pretraining-only sequence rows.
- M03: the pretrained encoder against the ImageNet-initialised front-end of later systems [[7]](#ref-7).
- M12: sentence-disjoint partitions with spread, and a held-out-cuer test on the British set.

## Questions for the authors

- Were both recordings of each French sentence kept on the same side of the 80/20 split?
- Are the Table 2 test frames scored against manual or audio-derived labels?

## Appendix: literature search

**Population.** Automatic cued speech recognisers (hand cues, lips or both, from video to phonemes, syllables or words), as in the topic table: 165 candidates (keyword matches in 44 unique studies, main text, plus 103 further entries naming cued speech in the main text), each given an include or exclude decision. For this paper, prior means first public before 2020-12-26: 9 unique systems, three lip-only recognisers from 2006-2008 (Aboutabit et al.) and 6 with a hand-shape stream: [[5]](#ref-5), Heracleous et al. 2010 and 2012 (no source text; markers per [[3]](#ref-3) Sec. 1), [[3]](#ref-3), [[6]](#ref-6) and [[2]](#ref-2) (proceedings PDF online 2020-10). Concurrent: [[8]](#ref-8) (2021-06). All 32 references of the target were decided: 3 included [[3]](#ref-3), [[6]](#ref-6), [[2]](#ref-2); excluded are the 2019 EUSIPCO first version of [[6]](#ref-6), segmentation and lip-feature studies without recognition, a hand-gesture tool, and methods, tools and gesture or sign-language work outside cued speech. Known-item recall 1.0 (2 of 2 cited recognisers with source text found).

**M03 / cued-speech-auxiliary-alignment-losses.** Inclusion rule: the prior systems with a hand-shape stream classified by how the hand-shape features are obtained and trained: coordinates of finger markers; a CNN supervised on frame-level hand-shape classes derived from the audio segmentation; an encoder pretrained on another video or image corpus; contrastive self-supervised pretraining on the corpus's own hand crops then fine-tuning on manually relabelled frames; label-free variants compared within a paper are recorded separately. Counts: slot-filled 1,526 unique studies; keyword matches 44 unique studies (main text). Usual design at the paper's date (confirmed, 6 prior systems with a hand-shape stream of 9 prior systems): finger-marker coordinates 3 of 6; CNN supervised on audio-derived labels 2 of 6; Kinetics-pretrained 3D CNN 1 of 6; contrastive pretraining then manual labels 0 of 6; label-free hand features compared as variants 2 of 6 (PCA, auto-encoder). Read for this paper: [[3]](#ref-3), [[6]](#ref-6), [[5]](#ref-5), [[2]](#ref-2), [[9]](#ref-9), [[7]](#ref-7), [[4]](#ref-4). Also read for this topic: [[8]](#ref-8) [concurrent], [[10]](#ref-10) [later], [[11]](#ref-11) [later], [[12]](#ref-12), [[13]](#ref-13). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, J., Gu, N., Yu, M., Li, X., Fang, Q., Liu, L. “An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech.” *Interspeech 2021*, 2021, 626-630. doi:[10.21437/Interspeech.2021-440](https://doi.org/10.21437/Interspeech.2021-440). arXiv:[2106.14016](https://arxiv.org/abs/2106.14016). [wiki: arxiv-2106.14016](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.14016/article.md)
2. <a id="ref-2"></a>Papadimitriou, K., Potamianos, G. “A Fully Convolutional Sequence Learning Approach for Cued Speech Recognition from Videos.” *28th European Signal Processing Conference (EUSIPCO 2020)*, 2021, 326-330. doi:[10.23919/EUSIPCO47968.2020.9287365](https://doi.org/10.23919/EUSIPCO47968.2020.9287365). Proceedings PDF online 2020-10; conference held 2021-01.
3. <a id="ref-3"></a>Liu, L., Hueber, T., Feng, G., Beautemps, D. “Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach.” *Interspeech 2018*, 2018, 2643-2647. doi:[10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434). [wiki: isca-liu18h_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h_cuedspeech/article.md) [wiki: isca-liu18h-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h-cuedspeech/article.md)
4. <a id="ref-4"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [later] [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)
5. <a id="ref-5"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects.” *Interspeech 2009*, 2009, 1383-1386. doi:[10.21437/Interspeech.2009-427](https://doi.org/10.21437/Interspeech.2009-427). [wiki: isca-heracleous09_cuedrecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_cuedrecog/article.md) [wiki: isca-heracleous09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_interspeech/article.md)
6. <a id="ref-6"></a>Liu, L., Feng, G., Beautemps, D., Zhang, X. “Re-synchronization Using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition.” *IEEE Transactions on Multimedia*, 2021, 23, 292-305. doi:[10.1109/TMM.2020.2976493](https://doi.org/10.1109/TMM.2020.2976493). arXiv:[2001.00854](https://arxiv.org/abs/2001.00854). First version: EUSIPCO 2019, doi:10.23919/EUSIPCO.2019.8903053. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/re-synchronization-using-the-hand-preceding-model-for-multi-modal-fusion-in-automatic-continuous-cue) [wiki: arxiv-2001.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00854/article.md)
7. <a id="ref-7"></a>Liu, L., Liu, L. “Cross-Modal Mutual Learning for Cued Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095271](https://doi.org/10.1109/ICASSP49357.2023.10095271). arXiv:[2212.01083](https://arxiv.org/abs/2212.01083). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-mutual-learning-for-cued-speech-recognition) [wiki: arxiv-2212.01083-cmlcsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.01083-cmlcsr/article.md)
8. <a id="ref-8"></a>Wang, J., Tang, Z., Li, X., Yu, M., Fang, Q., Liu, L. “Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition.” *Interspeech 2021*, 2021, 2986-2990. doi:[10.21437/Interspeech.2021-432](https://doi.org/10.21437/Interspeech.2021-432). arXiv:[2106.13686](https://arxiv.org/abs/2106.13686). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-knowledge-distillation-method-for-automatic-cued-speech-recognition) [wiki: arxiv-2106.13686-cmkdcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.13686-cmkdcs/article.md)
9. <a id="ref-9"></a>Sankar, S., Beautemps, D., Hueber, T. “Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022, 8477-8481. doi:[10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976). arXiv:[2204.04965](https://arxiv.org/abs/2204.04965). [later] [wiki: arxiv-2204.04965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.04965/article.md)
10. <a id="ref-10"></a>Sankar, S., Beautemps, D., Elisei, F., Perrotin, O., Hueber, T. “Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding.” *Interspeech 2023*, 2023, 4978-4982. doi:[10.21437/Interspeech.2023-1669](https://doi.org/10.21437/Interspeech.2023-1669). arXiv:[2306.08290](https://arxiv.org/abs/2306.08290). [later] [wiki: arxiv-2306.08290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.08290/article.md) [wiki: isca-sankar23-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23-cuedspeech/article.md) [wiki: isca-sankar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23_interspeech/article.md)
11. <a id="ref-11"></a>Zhang, Y., Liu, L., Liu, L. “Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023, 8781-8789. doi:[10.1145/3581783.3612134](https://doi.org/10.1145/3581783.3612134). arXiv:[2308.03432](https://arxiv.org/abs/2308.03432). [later] [wiki: arxiv-2308.03432](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.03432/article.md)
12. <a id="ref-12"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2020)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
13. <a id="ref-13"></a>Zhao, Y., Xu, R., Wang, X., Hou, P., Tang, H., Song, M. “Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers.” *Proceedings of the AAAI Conference on Artificial Intelligence 34(04)*, 2020, 6917-6924. doi:[10.1609/aaai.v34i04.6174](https://doi.org/10.1609/aaai.v34i04.6174). arXiv:[1911.11502](https://arxiv.org/abs/1911.11502). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hearing-lips-improving-lip-reading-by-distilling-speech-recognizers) [wiki: arxiv-1911.11502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11502/article.md) [wiki: doi-10.1609-aaai.v34i04.6174](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v34i04.6174/article.md)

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
- [`components/M03/cued-speech-auxiliary-alignment-losses.csv`](../../components/M03/cued-speech-auxiliary-alignment-losses.csv): M03 topic "cued-speech-auxiliary-alignment-losses", every candidate paper with its decision (1526 slot-filled, 44 pattern match, usual design in 13, 5 read in full)


## More reviews in Lip & face video

- [Analysis of Visual Features for Continuous Lipreading in Spanish](../analysis-of-visual-features-for-continuous-lipreading-in-spanish/) (2021). No shared measure: 23.7% WER on Spanish TV video, but with a language model built from the 120 test sentences; open decoding exceeded 90%. The feature ranking is within the error bars.
- [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/) (2021). No shared benchmark: 95.73% frame accuracy on a private car test set, 0.99 points over its own audio-only detector. Bilinear fusion and teacher-student training each add under a point.
- [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/) (2021). With a same-conference rival, first to transcribe two overlapping talkers from every face in one encoder: 9.10% WER, half its audio-only baseline. No matched earlier result or face-order control.
- [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../audio-visual-speech-recognition-is-worth-32x32x8-voxels/) (2021). Tubelet-transformer lip-reading front end with no prior match (decoding, Appendix), but standard: 5.3x baseline parameters, no spread; video-only gain on two test sets, AV gain absent.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.
- [Correlating Subword Articulation with Lip Shapes for Embedding Aware Audio-Visual Speech Enhancement](../correlating-subword-articulation-with-lip-shapes-for-embedding-aware-audio-visual-speech-enhancement/) (2021). No shared test exists; over its own word-level lip-reading baseline the audio-visual embedding adds 0.13 PESQ at -5 dB. Its place labels and fusion had precursors; the early-fusion test is confounded.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
