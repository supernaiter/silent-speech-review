# Analysis of EEG frequency bands for Envisioned Speech Recognition

Ayush Tripathi. arXiv preprint (eess.SP), 2022. [arXiv:2203.15250](https://arxiv.org/abs/2203.15250)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Healthy participants of a public dataset | Cued trials |  | ● Standard (23 participants aged 15-40, recorded by Kumar et al.) |
| M02 Teacher signal | Class labels | Class labels |  | ● Standard (Ten labels per task.) |
| M03 Train / calibrate | One model per task, pooled over participants | Pooled or per-participant training |  | ● Standard (No calibration step; per-participant results not given.) |
| M04 Use-time act | Imagining a viewed item for 10 s, eyes closed, offline | Cued imagined speech |  | ● Standard (Closed eyes raise alpha regardless of the item; see M12.) |
| M05 Sensing | 14-channel consumer headset; lobe subsets in analysis only | Full device montage |  | ● Standard (Lobe subsets differ in size (8 frontal, 2 for each other lobe).) |
| M06 Decoding | 4-15 Hz band stop before a 1D-CNN-LSTM, chosen from per-band runs | No per-band comparison | 15 of 18 | ● Standard (Per-band comparisons existed (Jahangiri 2019, Wang 2018, Chengaiyan 2020); band-stop effect mostly within five-seed spread.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed-set labels per window.) |
| M08 Output | One of ten labels per 250 ms window | Class label |  | ● Standard (No trial-level vote.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue-defined labels | Cue-defined labels |  | ● Standard (Label is the item shown before the imagination period.) |
| M12 Evaluation | Random 80:20 split of overlapping windows, one seed | Whole trials or participants held out | 7 of 18 | ▼ Behind (Windows of every recording on both sides; band and lobe rankings unsupported. Yardstick: earlier decoders read at their split passage (Deng 2010, Chengaiyan 2020, Sharon and Murthy 2020).) |
| M13 Hardware & limits | Wireless consumer headset, 128 Hz | Offline |  | ● Standard (No latency or online use reported.) |

</details>

## Verdict

At publication the paper's per-window 87.3%, 85.9% and 87.5% (ten characters, digits and objects) [[1]](#ref-1) were level with the best earlier results on the same recordings [[2]](#ref-2): 0.2, 3.1 and 0.9 points above the per-window CNN-LSTM of Kumar and Scheme (87.1%, 82.8%, 86.6%) [[3]](#ref-3), but below that paper's majority-vote scores on characters and objects (90.1%, 89.4%), all as the paper's Table IV copies them<!--calc-->; today a random split of the same windows gives 99.40%, 99.17% and 99.29% [[4]](#ref-4) [later]. The changed component is the input (M06), a 4-15 Hz band stop chosen from per-band runs; per-band accuracy comparisons for imagined speech already existed [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), so it is standard; its effect (+0.11, -0.08, +0.52 points) is mostly inside a five-seed spread<!--calc-->. Evaluation (M12) is behind and undoes the paper's two named conclusions: band and lobe rankings come from windows of one 10 s recording per class per participant split at random, while 7 of 18 earlier imagined-speech decoders kept whole trials or participants out of training (Appendix).

## Against the field, component by component

### M06 Processing: band-split input to a CNN-LSTM

**Usual approach:** 15 of 18 classified earlier imagined-speech EEG decoders use one broadband input or a fixed filter-bank feature set and report no accuracy per band (Appendix); on these recordings, 2 of 4 earlier decoders put a recurrent layer after a CNN on 32-sample windows [[3]](#ref-3), [[8]](#ref-8). The paper runs a 1D-CNN-LSTM on Kumar and Scheme's windowing and adds per-band runs and a band stop.

**State of the art:** on a random split of the same overlapping windows (90:10, five seeds, ICA-based filtering), 99.40%, 99.17% and 99.29% (2026) [[4]](#ref-4) [later], after NetTraST's 97.3%, 97.2% and 96.6% (2024) [[9]](#ref-9) [later]; the paper trails today's best by 11.8 to 13.3 points<!--calc-->.

Per-band classification of imagined speech predates the paper: a separate classifier per band, with theta best for imagined vowels [[5]](#ref-5); covert-speech features ranked by frequency, with 70-128 Hz most useful [[6]](#ref-6); and per-band accuracy for letters viewed on screen and read silently, with theta and alpha most informative [[7]](#ref-7). The per-window lead over Kumar and Scheme does not come from the band stop: the unfiltered input already scores 0.8735, 0.8582 and 0.8699 (Tables I-III), above the copied 87.1%, 82.8% and 86.6% (Table IV), whose protocol the paper does not state. For a random window split, five seeds gave 95% margins of 0.26-0.48 points [[4]](#ref-4); the band stop's +0.11 and -0.08 fall inside, +0.52 just outside<!--calc-->. Verdict: standard.

### M12 Evaluation: window-level split on one recording per class

**Usual approach:** 7 of 18 earlier imagined-speech decoders keep whole trials or participants out of training, among them Deng et al. (trials) [[10]](#ref-10), Chengaiyan et al. (three participants for testing) [[5]](#ref-5) and Sharon and Murthy (leave one subject out) [[11]](#ref-11); one, on these recordings, holds out a share of windows with no unit stated [[8]](#ref-8) (Appendix).

**State of the art:** with no data of the test participant in training, 49.03% with all bands and 52.83% with a band subset chosen on the same folds, coarse three-class task, chance 33% (2026) [[12]](#ref-12) [later]; with calibration data of the held-out participant, 78.86% on 30 classes (2026) [[4]](#ref-4) [later] (Appendix).

Each participant gave one 10 s recording per class (§ II), and the released code cuts a task's 230 recordings into 36,110 windows overlapping by 24 of 32 samples and splits the windows at random with one seed<!--calc-->. A 250 ms window holds less than one delta cycle, so we read the delta lead as consistent with recording identification<!--calc-->. Under participant-wise folds, on the coarser task of telling the three categories apart from band power, alpha alone ranks first at 46.67%, which those authors link to the closed-eyes task [[12]](#ref-12) (a sign, not a test, that the ranking depends on protocol). The band stop was also chosen on the same test tables it is scored on (§ I). Verdict: behind, against the earlier works read at their split passage, which keep the test trial or participant out of training; no band or lobe conclusion of the paper is supported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Healthy participants of a public dataset | Cued trials | – | standard |
| M02 Training-only supervision | Class labels | Class labels | – | standard |
| M03 Training and adaptation | One model per task, pooled over participants | Pooled or per-participant training | – | standard |
| M04 Use-time action | Imagining a viewed item for 10 s, eyes closed, offline | Cued imagined speech | – | standard |
| M05 Sensors | 14-channel consumer headset; lobe subsets in analysis only | Full device montage | – | standard |
| M06 Processing and decoding | 4-15 Hz band stop before a 1D-CNN-LSTM, chosen from per-band runs | No per-band comparison (15) | 99.40 / 99.17 / 99.29% on a random 90:10 split of the same windows [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of ten labels per 250 ms window | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue-defined labels | Cue-defined labels | – | standard |
| M12 Evaluation | Random 80:20 split of overlapping windows, one seed | Whole trials or participants held out (7) | – | behind |
| M13 Device and cost | Wireless consumer headset, 128 Hz | Offline | – | standard |

## Where the claims outrun the evidence

- "Improves the classification accuracy" (§ I) fails for characters: 0.8727 with the band stop, 0.8735 without (Table II).
- Differences between conditions dwarf the claimed gain (§ IV): for characters, alpha on all 14 channels scores 0.1311 and on the 8 frontal channels 0.3899 (Table II); for digits, occipital delta+beta+gamma scores 0.1266 against 0.2749 for beta alone (Table I)<!--calc-->.
- The lobe claim (§ IV) compares 8 frontal channels with 2 for each other lobe (§ III.A); channel count can explain the frontal lead.
- Text and code disagree: 64 convolution filters (§ III.B) against 128 in the code; alpha is 8-15 Hz in § I and 7-15 Hz in § III.A.

## What the field needs next

- M12: score these recordings with participants held out, and report the ten-class band ranking under that split.
- M06: repeat each band condition over several seeds, choose bands on validation data, and report spread next to gain.
- M05: compare lobes at equal channel counts (two channels per region).
- M04: add a closed-eyes rest condition to separate eyes-closed alpha from the imagined item.

## Questions for the authors

- What are the scores with whole participants held out?
- Was the band stop chosen on the test windows of Tables I-III?
- Which filter count (64 or 128) and which band edges produced the reported numbers?

## Appendix: literature search

M06 imagined-speech-eeg-per-band-accuracy-comparison. Inclusion rule: scalp-EEG decoders of imagined, covert, inner or envisioned speech items, first public before 2021-09-29 (target arXiv v1 2022-03-29; [concurrent] to 2022-09-29); versions merged by title; reviews, simulations, intracranial recordings, analyses without a decoder and non-speech mental tasks excluded. Design: accuracy or class separability reported per EEG band, against one broadband input or a fixed filter-bank feature set. Population 26 unique studies: 17 in the collection, Jolly 2019 read at its methods, 8 cited by the target or a read prior with no text (Kumar 2018, Tirupattur 2018, Kumar and Scheme 2021, Gonzalez-Castaneda 2017, Hashim 2017, AlSaleh 2018, Nguyen 2017, Jahangiri 2017), unclassified. Classified 18: per-band comparison 3 (Jahangiri 2019, online 2018-12 [[6]](#ref-6), Wang 2018 [[7]](#ref-7), Chengaiyan 2020 [[5]](#ref-5), each read at the passage); no per-band comparison 15. [concurrent]: Panachakel and Ganesan 2021 [[13]](#ref-13) (per-band accuracy). Tier: keyword matches over the main text, upper bound, hits read. Index counts: 7,345 studies with a processing record (slot-filled); 171 unique studies match the imagined-speech EEG record pattern, plus 97 entries from the main-text pattern; every one of these candidates was given an include or exclude decision. Known-item recall 1.0 (4 of 4).

M06 kumar-envisioned-speech-eeg-decoder (topic table, appended). Inclusion rule: decoders on the Kumar et al. recordings, same window. 4 prior studies (1 with readable methods): CNN followed by a recurrent layer 2, random forest 1, CNN alone 1; band-split input 0 of 1 classified, 3 unclassified. Known-item recall 1.0 (4 of 4 decoders on these recordings in the collection found).

M12 kumar-envisioned-speech-eeg-test-partition (topic table, appended). Inclusion rule: the same 26-study population as the M06 per-band topic; design is the unit separating test from training (windows of the same recording; whole trials or recordings; participants), read at each study's split passage. Of 18 classified: whole trials or participants held out 7 (Deng 2010 [[10]](#ref-10), Jahangiri 2019, Saha 2019, Tottrup 2019, Chengaiyan 2020 [[5]](#ref-5), Sharon and Murthy 2020, two studies [[11]](#ref-11)); a share of windows with no unit stated 1 (Jolly 2019 [[8]](#ref-8)); unit not stated at the split passage 10; 8 with no text unclassified. On the Kumar recordings alone: 4 prior studies, 1 classified (Jolly 2019), 3 unclassified.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Tripathi, A. “Analysis of EEG frequency bands for Envisioned Speech Recognition.” *arXiv preprint*, 2022. doi:[10.48550/arXiv.2203.15250](https://doi.org/10.48550/arXiv.2203.15250). arXiv:[2203.15250](https://arxiv.org/abs/2203.15250). Target. [wiki: arxiv-2203.15250-eegbands](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.15250-eegbands/article.md)
2. <a id="ref-2"></a>Kumar, P., Saini, R., Roy, P. P., Sahu, P. K., Dogra, D. P. “Envisioned speech recognition using EEG sensors.” *Personal and Ubiquitous Computing*, 2018, 22(1), 185–199. doi:[10.1007/s00779-017-1083-4](https://doi.org/10.1007/s00779-017-1083-4). Prior; source of the recordings; cited by the target [9].
3. <a id="ref-3"></a>Kumar, P., Scheme, E. “A deep spatio-temporal model for EEG-based imagined speech recognition.” *ICASSP 2021 - 2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 995–999. doi:[10.1109/ICASSP39728.2021.9413989](https://doi.org/10.1109/ICASSP39728.2021.9413989). Prior; values as listed in the target, Table IV; cited by the target [11].
4. <a id="ref-4"></a>Elwasify, F., Shaaban, E., Abdelmoneem, R. M. “EEG imagined speech neuro-signal preprocessing and deep learning classification.” *Scientific Reports*, 2026, 16, 10604. doi:[10.1038/s41598-026-39395-6](https://doi.org/10.1038/s41598-026-39395-6). Later; best ten-class figures under the random window split. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-imagined-speech-neuro-signal-preprocessing-and-deep-learning-classification) [wiki: doi-10.1038-s41598-026-39395-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-026-39395-6/article.md) [wiki: pmc-13039726-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13039726-eeg/article.md) [wiki: pmc-13039726-imdl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13039726-imdl/article.md)
5. <a id="ref-5"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14(1), 1–19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; per-band classification of imagined vowels. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals) [wiki: doi-10.1007-s11571-019-09558-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-019-09558-5/article.md) [wiki: pmc-6974026-vowelcvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6974026-vowelcvc/article.md)
6. <a id="ref-6"></a>Jahangiri, A., Sepulveda, F. “The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data.” *Journal of Medical Systems*, 2019, 43(2), 20. doi:[10.1007/s10916-018-1137-9](https://doi.org/10.1007/s10916-018-1137-9). Prior; frequency ranking of covert-speech features. [wiki: doi-10.1007-s10916-018-1137-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10916-018-1137-9/article.md) [wiki: pmc-6299054-highgammastage](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6299054-highgammastage/article.md)
7. <a id="ref-7"></a>Wang, Y., Wang, P., Yu, Y. “Decoding English Alphabet Letters Using EEG Phase Information.” *Frontiers in Neuroscience*, 2018, 12, 62. doi:[10.3389/fnins.2018.00062](https://doi.org/10.3389/fnins.2018.00062). Prior; per-band accuracy for silently read letters. [wiki: pmc-5808334-alphaegg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5808334-alphaegg/article.md)
8. <a id="ref-8"></a>Jolly, B. L. K., Aggrawal, P., Nath, S. S., Gupta, V., Grover, M. S., Shah, R. R. “Universal EEG encoder for learning diverse intelligent tasks.” *2019 IEEE Fifth International Conference on Multimedia Big Data (BigMM)*, 2019, 213–218. doi:[10.1109/BigMM.2019.00-23](https://doi.org/10.1109/BigMM.2019.00-23). arXiv:[1911.12152](https://arxiv.org/abs/1911.12152). Prior; same recordings (objects); cited by the target [14].
9. <a id="ref-9"></a>Gallo, I., Corchs, S. “Thinking is like processing a sequence of spatial and temporal words.” *2024 International Joint Conference on Neural Networks (IJCNN)*, 2024, 1–8. doi:[10.1109/IJCNN60899.2024.10650922](https://doi.org/10.1109/IJCNN60899.2024.10650922). Later; values as reported by Elwasify et al. 2026. [later]
10. <a id="ref-10"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; whole trials held out. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods) [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
11. <a id="ref-11"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2011.02195](https://doi.org/10.48550/arXiv.2011.02195). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). Prior; leave-one-subject-out testing. [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)
12. <a id="ref-12"></a>Trier, F. M., Mao, X., Puthusserypady, S. “Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.29820](https://doi.org/10.48550/arXiv.2609.29820). arXiv:[2609.29820](https://arxiv.org/abs/2609.29820). Later; participant-wise folds on the same recordings. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-a-strictly-subject-independent-approach-using-eeg) [wiki: arxiv-2609.29820](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.29820/article.md) [wiki: arxiv-2609-29820-strictimg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-29820-strictimg/article.md) [wiki: arxiv-2609.29820-siisr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.29820-siisr/article.md) [wiki: arxiv-2609-29820-kumarsi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-29820-kumarsi/article.md)
13. <a id="ref-13"></a>Panachakel, J. T., Ganesan, R. A. “Decoding imagined speech from EEG using transfer learning.” *IEEE Access*, 2021, 9, 135371–135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Concurrent; per-band accuracy for imagined words. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)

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
- [`components/M06/imagined-speech-eeg-per-band-accuracy-comparison.csv`](../../components/M06/imagined-speech-eeg-per-band-accuracy-comparison.csv): M06 topic "imagined-speech-eeg-per-band-accuracy-comparison", every candidate paper with its decision (7345 slot-filled, 171 pattern match, usual design in 15, 5 read in full)
- [`components/M06/kumar-envisioned-speech-eeg-decoder.csv`](../../components/M06/kumar-envisioned-speech-eeg-decoder.csv): M06 topic "kumar-envisioned-speech-eeg-decoder", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/kumar-envisioned-speech-eeg-test-partition.csv`](../../components/M12/kumar-envisioned-speech-eeg-test-partition.csv): M12 topic "kumar-envisioned-speech-eeg-test-partition", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition](../cnn-architectures-and-feature-extraction-methods-for-eeg-imaginary-speech-recognition/) (2022). 37.6% on 11 KARA ONE prompts, below the 53-57% earlier whole-trial results; windows of one recording sit in both training and test, so the gains it claims are not shown.
- [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/) (2022). First word classification from single neurons in the supramarginal gyrus (about 90% and 76% over two five-word sets), but the words were spoken aloud with no acoustic or silent control.
- [Decoding High-level Imagined Speech using Attention-based Deep Neural Networks](../decoding-high-level-imagined-speech-using-attention-based-deep-neural-networks/) (2022). No shared benchmark: 56.5% on four imagined syllables (lab's own data). Attention after EEGNet was new against prior imagined-speech EEG work and beats plain EEGNet; split and chance unstated.
- [EEG-Based Multiword Imagined Speech Classification for Persian Words](../eeg-based-multiword-imagined-speech-classification-for-persian-words/) (2022). No shared measure: 32% for six Persian words plus rest on private EEG, up to 88% when each class comes from a different recording, a recording-time confound the paper's own results reveal.
- [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/) (2022). Self-attention standard: no attention-free baseline. Channel subset standard: 4 of 33 priors. Evaluation behind: 11.11% chance for 13 classes, no spread.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling, closed-lexicon beam search and a hand-squeeze stop are standard; one participant, and >9,000 words only offline.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
