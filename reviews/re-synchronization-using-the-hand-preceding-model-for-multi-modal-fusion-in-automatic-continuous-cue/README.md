# Re-synchronization using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition

Li Liu, Gang Feng, Denis Beautemps, Xiao-Ping Zhang. IEEE Transactions on Multimedia 23:292-305, 2021; method and results first public at EUSIPCO 2019, September 2019. [DOI 10.1109/TMM.2020.2976493](https://doi.org/10.1109/TMM.2020.2976493) · [arXiv 2001.00854](https://arxiv.org/abs/2001.00854) · [EUSIPCO 2019 DOI 10.23919/EUSIPCO.2019.8903053](https://doi.org/10.23919/EUSIPCO.2019.8903053)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | One French cuer, 238 sentences twice | One cuer, read sentences |  | ● Standard (Same corpus as the 2018 baseline.) |
| M02 Teacher signal | Phoneme labels from audio alignment | Phoneme labels |  | ● Standard (Annotated hand targets used only to fit the lag model.) |
| M03 Train / calibrate | Small CNNs from scratch; lag-shifted hand training segments | Trained on cued speech data |  | ● Standard (Training labels shifted by the lag model; the 2018 baseline extended them by one phoneme.) |
| M04 Use-time act | Cueing while speaking aloud | Cueing while speaking |  | ● Standard (Normal-hearing professional cuer.) |
| M05 Sensing | RGB video, no markers | RGB video |  | ● Standard (Marker-free since the 2018 baseline.) |
| M06 Decoding | Hand streams delayed by 140 ms and 60 ms before a 3-stream HMM | Synchronous lip-hand fusion | 4 of 5 | ▲ Ahead (First lag compensation for continuous decoding; an isolated-vowel identifier compensated earlier; gain shown mainly with annotated hand positions.) |
| M07 Runtime aids | None | None |  | – Not applicable (Phoneme output without lexicon or language model.) |
| M08 Output | Phoneme sequence | Phoneme sequence |  | ● Standard (34 French phoneme classes.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Audio forced alignment, manual check | Audio alignment |  | ● Standard (Hand targets manually annotated for the lag model.) |
| M12 Evaluation | Not reported: accuracy with insertions (correctness only) | Correctness and accuracy |  | ✕ Not reported (Insertion-inclusive accuracy missing; headline uses annotated hand positions.) |
| M13 Hardware & limits | Offline GPU training | Offline |  | ● Standard (No latency figures.) |

</details>

## Verdict

On the one-cuer French corpus (476 sentences, sentence-disjoint 80/20 splits, no lexicon or language model), the system [[1]](#ref-1) reaches 72.67% phoneme correctness with automatically extracted hand positions, level with the 73.3% the same group reported in 2018 for its synchronous CNN-HMM [[2]](#ref-2); the headline 76.63% needs manually annotated hand positions at test time, and the best later result on this cuer, 24.8% character error rate under a different split protocol [[3]](#ref-3), is an insertion-inclusive measure the paper does not give. Shifting the hand streams by fixed lags before frame-level decoding is ahead by design for continuous cued speech recognition, as the authors claim: four of five earlier lip-hand recognisers fuse the streams synchronously, and the fifth compensates the hand lead only for isolated vowel targets [[4]](#ref-4) (Appendix); a [later] study finds the constant shift close to finer lag models [[5]](#ref-5). The strongest overreach is the abstract's "4.6%" gain over "the state-of-the-art architecture (72.04%)": both numbers use annotated hand positions, and with the automatic positions of the published baseline the gain is 1.67 points (the authors call it "weak", Sec. VI-C), within the roughly 4% binomial 95% interval the 2018 paper reports for this corpus. The paper reports correctness only, which ignores insertions, although its own baseline paper showed accuracy about 12 points lower <!--calc-->. Unsupported: a gain for a fully automatic recogniser, and any advantage over a decoder that models asynchrony itself.

## Against the field, component by component

### M06 Fusion: compensating the hand advance before decoding

**Usual approach:** earlier lip-hand recognisers fused the streams synchronously (concatenation or a synchronous multi-stream HMM), 4 of 5 (Appendix) [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7); the fifth, an isolated-vowel identifier, took the hand decision ahead of the lip target [[4]](#ref-4). The paper instead delays hand position by 140 ms and hand shape by 60 ms (Eq. 8-9) before a three-stream HMM-GMM.

**State of the art:** on the same French cuer the best result is 24.8% character error rate (2024; 238 sentences, one 4:1 split, 35 phonemes; 24.9% for its predecessor) from a fusion transformer that learns the alignment [[3]](#ref-3), after 74.2% accuracy (2021) [[8]](#ref-8); a 2022 RNN-CTC system on the same data argues that middle fusion learns the hand advance [[9]](#ref-9).

The claim holds as the authors scope it: "the first work to tackle the asynchronous multi-modal fusion in the automatic continuous CS recognition" (Abstract; Appendix). The 2018 baseline handled the hand advance only in CNN training labels (Sec. 2.1.3) [[2]](#ref-2); Heracleous 2009 fused "synchronous" features [[6]](#ref-6). Lag compensation itself is older: the same group's isolated-vowel identifier validated a hand decision taken "in advance" of the lip target [[4]](#ref-4), and product HMMs for multimodal asynchrony are cited by Heracleous 2009 but never tested here. Repetition: ten random splits of one cuer; lags fitted on two French cuers (Sec. IV). The [later] Mandarin study supports the mechanism: five-cuer vowel accuracy is 95.76% with the paper's mean shift, 96.06% with a learned lag model and 96.56% with annotated targets, against 90.01% for audio-based segmentation [[5]](#ref-5). Verdict: ahead by design, for continuous frame-level decoding.

### M12 Evaluation: the baseline and the metric behind the headline

**Usual approach:** the same group's 2018 baseline reported both correctness and insertion-inclusive accuracy on this corpus over ten random sentence-disjoint splits, with a binomial 95% interval of about 4% [[2]](#ref-2). The paper keeps the splits but drops accuracy.

**State of the art:** later work here reports accuracy or error rate (2022, 2024) [[9]](#ref-9), [[3]](#ref-3).

This undoes the named conclusion of a 4.6-point gain over the state of the art: the 72.04% is the paper's own re-run with annotated hand positions (Sec. VI-C), not the published 73.3% [[2]](#ref-2). With automatic positions, S3 gives 71.0% and the re-synchronized system 72.67%, an improvement the authors call "weak" (Sec. VI-C). Significance rests on split standard deviations below 0.5% (Fig. 10), not on the cross-paper gap. Because correctness ignores insertions, and the baseline lost about 12 points from correctness to accuracy (73.3% to 61.5%) <!--calc-->, no number in the paper can be placed against later systems. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One French cuer, 238 sentences twice | One cuer, read sentences | – | standard |
| M02 Training-only supervision | Phoneme labels from audio alignment | Phoneme labels | – | standard |
| M03 Training and adaptation | Small CNNs from scratch; lag-shifted hand training segments | Trained on cued speech data | – | standard |
| M04 Use-time action | Cueing while speaking aloud | Cueing while speaking | – | standard |
| M05 Sensors | RGB video, no markers | RGB video | – | standard |
| M06 Processing and decoding | Hand streams delayed by 140 ms and 60 ms before a 3-stream HMM | Synchronous lip-hand fusion (4) | 24.8% CER, French single cuer, one 4:1 split [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Phoneme sequence | Phoneme sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Audio forced alignment, manual check | Audio alignment | – | standard |
| M12 Evaluation | Not reported: accuracy with insertions (correctness only) | Correctness and accuracy | – | not reported |
| M13 Device and cost | Offline GPU training | Offline | – | standard |

## Where the claims outrun the evidence

- "Practical" recogniser (Sec. VII): the headline needs manually tracked hand positions at test time (Sec. VI-C); the fully automatic system (72.67%) does not exceed the published baseline (73.3%) [[2]](#ref-2).
- The 140 ms and 60 ms lags were tuned on the same cuer's data, the 60 ms by test accuracy of hand-shape recognition (Sec. IV-C, Fig. 6); the authors state the model is speaker-dependent (Sec. VI-C).

## What the field needs next

- M06: compare the fixed shift with an asynchronous decoder (product or coupled HMM) and with learned alignment on automatic hand features, with accuracy reported.
- M06: estimate the lag from held-out cuers, as the [later] normalised model does [[5]](#ref-5), and test it on hearing-impaired cuers.
- M12: report insertion-inclusive accuracy next to correctness on the public split protocol, so cued speech results remain comparable.

## Questions for the authors

- What is the accuracy, including insertions, of S3 and the re-synchronized system with automatic hand positions?
- Why does the re-run S3 with automatic positions (71.0%) fall below the 73.3% reported in 2018 on the same corpus and protocol?
- Were the 140 ms and 60 ms lags estimated on sentences that later appear in test sets?

## Appendix: literature search

**M06 / cued-speech-lip-hand-asynchrony.** Inclusion rule: automatic cued speech recognition systems (hand cues, lips or both, from video to phonemes, syllables or words) classified by how lip and hand streams are combined in time: lip only; synchronous fusion with no lag compensation at decoding; hand lag compensated at decoding (isolated targets or continuous decoding); learned alignment. Cue synthesis, perception and neuroimaging studies, temporal segmentation or hand-only classification without a lip-hand recogniser, and system definitions are excluded; versions count once (the EUSIPCO 2019 paper is the first version of the target, first public 2019-09); first public within six months of 2019-09 is concurrent. Counts: slot-filled 7,345 unique studies; keyword matches 44 unique studies; 165 candidates, each given an include or exclude decision. Prior systems in the collection: 5 unique (confirmed): lip only 3; synchronous fusion 2 [[6]](#ref-6), [[2]](#ref-2). Prior lip-hand systems cited by the target and absent from the collection, counted: Heracleous et al. 2010 [[7]](#ref-7) and 2012, synchronous concatenation by the target's own description (Sec. I), no source available; Aboutabit et al. 2007 [[4]](#ref-4), part of the Aboutabit thesis the target cites, hand lag compensated for isolated vowels. Lip-hand recognisers: 5 prior; synchronous 4 of 5; lag compensated in continuous decoding 0 of 5. Cited and excluded: the cited TELMA system paper (design not given by the target), Liu et al. 2018 [[10]](#ref-10) and Burger et al. 2005 (hand-only classification), Aboutabit et al. 2006 (hand-flow segmentation analysis). Concurrent: none. Later: 13 unique systems, among them a modelled-lag successor [[5]](#ref-5) and learned-alignment systems [[8]](#ref-8), [[9]](#ref-9), [[3]](#ref-3). Read: [[2]](#ref-2), [[6]](#ref-6), [[11]](#ref-11), [[4]](#ref-4), [[3]](#ref-3), [[5]](#ref-5), [[9]](#ref-9), [[8]](#ref-8). Known-item recall 1.0 (5 of 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, L., Feng, G., Beautemps, D., Zhang, X. “Re-synchronization Using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition.” *IEEE Transactions on Multimedia*, 2021, 23, 292-305. doi:[10.1109/TMM.2020.2976493](https://doi.org/10.1109/TMM.2020.2976493). arXiv:[2001.00854](https://arxiv.org/abs/2001.00854). First version: EUSIPCO 2019, doi:10.23919/EUSIPCO.2019.8903053. [wiki: arxiv-2001.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00854/article.md)
2. <a id="ref-2"></a>Liu, L., Hueber, T., Feng, G., Beautemps, D. “Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach.” *Interspeech 2018*, 2018, 2643-2647. doi:[10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434). [wiki: isca-liu18h_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h_cuedspeech/article.md) [wiki: isca-liu18h-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h-cuedspeech/article.md)
3. <a id="ref-3"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [later] [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)
4. <a id="ref-4"></a>Aboutabit, N., Beautemps, D., Besacier, L. “Automatic Identification of Vowels in the Cued Speech Context.” *6th International Conference on Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://hal.science/hal-00266694>
5. <a id="ref-5"></a>Gao, L., Huang, S., Liu, L. “A Novel Interpretable and Generalizable Re-synchronization Model for Cued Speech based on a Multi-Cuer Corpus.” *Interspeech 2023*, 2023, 3407-3411. doi:[10.21437/Interspeech.2023-663](https://doi.org/10.21437/Interspeech.2023-663). arXiv:[2306.02596](https://arxiv.org/abs/2306.02596). [later] [wiki: arxiv-2306.02596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.02596/article.md) [wiki: isca-gao23c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gao23c_interspeech/article.md)
6. <a id="ref-6"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects.” *Interspeech 2009*, 2009, 1383-1386. doi:[10.21437/Interspeech.2009-427](https://doi.org/10.21437/Interspeech.2009-427). [wiki: isca-heracleous09_cuedrecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_cuedrecog/article.md) [wiki: isca-heracleous09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_interspeech/article.md)
7. <a id="ref-7"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech Automatic Recognition in Normal-hearing and Deaf Subjects.” *Speech Communication*, 2010, 52, 504-512. doi:[10.1016/j.specom.2010.03.001](https://doi.org/10.1016/j.specom.2010.03.001).
8. <a id="ref-8"></a>Wang, J., Tang, Z., Li, X., Yu, M., Fang, Q., Liu, L. “Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition.” *Interspeech 2021*, 2021, 2986-2990. doi:[10.21437/Interspeech.2021-432](https://doi.org/10.21437/Interspeech.2021-432). arXiv:[2106.13686](https://arxiv.org/abs/2106.13686). [later] [wiki: arxiv-2106.13686-cmkdcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.13686-cmkdcs/article.md)
9. <a id="ref-9"></a>Sankar, S., Beautemps, D., Hueber, T. “Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022, 8477-8481. doi:[10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976). arXiv:[2204.04965](https://arxiv.org/abs/2204.04965). [later] [wiki: arxiv-2204.04965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.04965/article.md)
10. <a id="ref-10"></a>Liu, L., Feng, G., Beautemps, D. “Automatic Temporal Segmentation of Hand Movements for Hand Positions Recognition in French Cued Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 3061-3065. doi:[10.1109/ICASSP.2018.8462090](https://doi.org/10.1109/ICASSP.2018.8462090).
11. <a id="ref-11"></a>Aboutabit, N., Beautemps, D., Besacier, L. “Characterization of Cued Speech Vowels from the Inner Lip Contour.” *Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-309](https://doi.org/10.21437/Interspeech.2006-309). [wiki: isca-aboutabit06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit06_interspeech/article.md)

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
- [`components/M06/cued-speech-lip-hand-asynchrony.csv`](../../components/M06/cued-speech-lip-hand-asynchrony.csv): M06 topic "cued-speech-lip-hand-asynchrony", every candidate paper with its decision (7345 slot-filled, 44 pattern match, usual design in 4, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A dual-channel language decoding from brain activity with progressive transfer training](../a-dual-channel-language-decoding-from-brain-activity-with-progressive-transfer-training/) (2021). No shared benchmark: a mean word-vector similarity of about 0.62 on unreleased data cannot be ranked. Its gradual image-to-brain training schedule helps slightly but extends known designs.
- [A note on decoding elicited and self-generated inner speech](../a-note-on-decoding-elicited-and-self-generated-inner-speech/) (2021). First decoder trained on cued inner speech and scored on syllables the participant chose: 47% for 3 consonants or vowels (chance 33%); significance rests on 50 test trials.
- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes and 10-h wear tests are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (evaluation, behind); all-weather rests on 4-8 word subsets.
- [Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition](../cross-modal-knowledge-distillation-method-for-automatic-cued-speech-recognition/) (2021). 79% French cued speech accuracy on one split of unstated sentence handling, against 61.5% over ten sentence-disjoint splits; a CTC student gives 77% without the audio teacher.
- [Decoding EEG Brain Activity for Multi-Modal Natural Language Processing](../decoding-eeg-brain-activity-for-multi-modal-natural-language-processing/) (2021). No shared measure: 0.723 F1 on ternary ZuCo sentiment vs 60.3% for the group's 2019 EEG system on other folds. Not the first EEG-for-NLP study; gains not significance-tested against noise.
- [Decoding Imagined Speech and Computer Control using Brain Waves](../decoding-imagined-speech-and-computer-control-using-brain-waves/) (2021). Below an earlier deep-network result on the same EEG data on all four tasks, with folds that split each trial; the computer control replayed recorded trials instead of running online.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
