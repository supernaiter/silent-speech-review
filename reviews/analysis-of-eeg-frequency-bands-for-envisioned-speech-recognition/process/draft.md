# Analysis of EEG frequency bands for Envisioned Speech Recognition

Ayush Tripathi. arXiv preprint (eess.SP), 2022. [arXiv:2203.15250](https://arxiv.org/abs/2203.15250)

## Verdict

At publication the paper's 87.3%, 85.9% and 87.5% (ten characters, digits and objects, random split of overlapping windows) [[1]](#ref-1) were below the best earlier result on the same recordings [[2]](#ref-2), 90.1%, 85.1% and 89.4% for the CNN-LSTM with majority vote of Kumar and Scheme [[3]](#ref-3) as the paper's Table IV lists it; today the best figures under the same split are 99.40%, 99.17% and 99.29% [[4]](#ref-4) [later]. The changed component is the input (M06), a 4-15 Hz band stop chosen from per-band runs and fed to the CNN-LSTM of Kumar and Scheme; per-band accuracy comparisons for imagined speech already existed [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), so it is standard. The band stop changes accuracy by +0.11, -0.08 and +0.52 points against the unfiltered input<!--calc-->, within the noise of one seed. The evaluation (M12) undoes the paper's two named conclusions: band and lobe rankings are measured on windows of one 10 s recording per class per participant, split at random, so they rank how well each input identifies a recording. Under participant-wise folds a [later] study finds alpha the most useful single band [[8]](#ref-8), a band this paper discards.

## Against the field, component by component

### M06 Processing: band-split input to a CNN-LSTM

**Usual approach:** 15 of 18 classified earlier imagined-speech EEG decoders use one broadband input or a fixed filter-bank feature set and report no accuracy per band (Appendix); on the Kumar recordings, 2 of 4 earlier decoders put a recurrent layer after a CNN on 32-sample windows [[3]](#ref-3), [[9]](#ref-9). The paper keeps that decoder and window and adds per-band runs and a band stop.

**State of the art:** on the same tasks and split, 99.40%, 99.17% and 99.29% (2026) [[4]](#ref-4) [later], after NetTraST's 97.3%, 97.2% and 96.6% (2024) [[10]](#ref-10) [later]; the paper trails today's best by 11.8 to 13.3 points<!--calc-->.

Per-band classification of imagined speech predates the paper: a separate classifier per band, with theta best for imagined vowels [[5]](#ref-5); covert-speech features ranked by frequency, with 70-128 Hz most useful [[6]](#ref-6); and, for letters shown on screen and read silently, the task closest to this one, theta and alpha most informative [[7]](#ref-7), the reverse of this paper's ranking. The paper's reference list includes neither study. A [concurrent] study found alpha weakest for imagined words [[11]](#ref-11). Table IV is not label-matched: its earlier rows are copied from Kumar and Scheme with a protocol the paper does not state (Table IV caption), and against that paper's CNN-LSTM without majority vote (87.1% on characters) the gain is 0.2 points<!--calc-->. Verdict: standard.

### M12 Evaluation: window-level split on one recording per class

**Usual approach:** the one earlier decoder on these recordings with readable methods holds out 25% of the windowed data with no unit stated [[9]](#ref-9); the paper does the same (Appendix).

**State of the art:** with no data of the test participant in training, the best figure on these recordings is 49.03% on the coarse three-class task (chance 33%), 2026 [[8]](#ref-8) [later] (Appendix); no ten-class figure under that split is reported.

Each participant gave one 10 s recording per class (§ II), and the released code cuts a task's 230 recordings into 36,110 windows that overlap by 24 of 32 samples, then splits the windows at random with one seed<!--calc-->. Every test window has near-copies from its recording in training. A 250 ms window holds less than one delta cycle, so its delta content is mostly the slow offset of that recording; on this reading the delta lead is what recording identification predicts<!--calc-->. Under participant-wise folds alpha alone gives 46.67% and ranks first, which those authors link to the closed-eyes task [[8]](#ref-8); that task is coarser, but the direction contradicts the claim that theta and alpha carry least. The band stop was also chosen on the same test tables it is scored on (§ I). Verdict: standard, as the practice of its time on these recordings; no band or lobe conclusion of the paper is supported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Healthy participants of a public dataset | Cued trials | – | standard |
| M02 Training-only supervision | Class labels | Class labels | – | standard |
| M03 Training and adaptation | One model per task, pooled over participants | Pooled or per-participant training | – | standard |
| M04 Use-time action | Imagining a viewed item for 10 s, eyes closed, offline | Cued imagined speech | – | standard |
| M05 Sensors | 14-channel consumer headset; lobe subsets in analysis only | Full device montage | – | standard |
| M06 Processing and decoding | 4-15 Hz band stop before a 1D-CNN-LSTM, chosen from per-band runs | No per-band comparison (15) | 99.40 / 99.17 / 99.29% on the same random window split [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of ten labels per 250 ms window | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue-defined labels | Cue-defined labels | – | standard |
| M12 Evaluation | Random 80:20 split of overlapping windows, one seed | Windowed share held out, unit not stated (1) | – | standard |
| M13 Device and cost | Wireless consumer headset, 128 Hz | Offline | – | standard |

## Where the claims outrun the evidence

- "Improves the classification accuracy" (§ I) fails for characters: 0.8727 with the band stop, 0.8735 without (Table II).
- Spread exceeds every claimed gain (§ IV): for characters, alpha on all 14 channels scores 0.1311 and on the 8 frontal channels 0.3899 (Table II); for digits, occipital delta+beta+gamma scores 0.1266 against 0.2749 for beta alone (Table I). Adding channels or bands should not cost 15 to 26 points<!--calc-->.
- The lobe claim (§ IV) compares 8 frontal channels with 2 for each other lobe (§ III.A); channel count can explain the frontal lead.
- Text and code disagree: 64 convolution filters (§ III.B) against 128 in the code; alpha is 8-15 Hz in § I and 7-15 Hz in § III.A.
- The paper states no limitation (§ V) and attributes both rankings to the literature without a test.

## What the field needs next

- M12: score these recordings with participants held out, and report the ten-class band ranking under that split.
- M06: repeat each band condition over several seeds, choose bands on validation data, and report spread next to gain.
- M05: compare lobes at equal channel counts (two channels per region).
- M04: add a closed-eyes rest condition, so alpha from the eyes-closed state is separated from the imagined item.

## Questions for the authors

- What are the scores with whole participants held out?
- How many runs stand behind each cell of Tables I-III, and what is their spread?
- Was the band stop chosen on the test windows of Tables I-III?
- Which filter count (64 or 128) and which band edges produced the reported numbers?

## Appendix: literature search

M06 imagined-speech-eeg-per-band-accuracy-comparison. Inclusion rule: scalp-EEG decoders of imagined, covert, inner or envisioned speech items, first public before 2021-09-29 (target arXiv v1 2022-03-29; [concurrent] to 2022-09-29); versions merged by title; reviews, simulations, intracranial recordings, analyses without a decoder and non-speech mental tasks excluded. Design: accuracy or class separability reported per EEG band, against one broadband input or a fixed filter-bank feature set. Population 26 unique studies: 17 in the collection, Jolly 2019 read at its methods, 8 cited by the target or a read prior with no text (Kumar 2018, Tirupattur 2018, Kumar and Scheme 2021, Gonzalez-Castaneda 2017, Hashim 2017, AlSaleh 2018, Nguyen 2017, Jahangiri 2017), unclassified. Classified 18: per-band comparison 3 (Jahangiri 2018 [[6]](#ref-6), Wang 2018 [[7]](#ref-7), Chengaiyan 2020 [[5]](#ref-5), each read at the passage); no per-band comparison 15. [concurrent]: Panachakel and Ganesan 2021 [[11]](#ref-11) (per-band accuracy). Tier: keyword matches over the main text, upper bound, hits read. Index counts: 7,345 studies with a processing record (slot-filled); 171 unique studies match the imagined-speech EEG record pattern, plus 97 entries from the main-text pattern; every one of these candidates was given an include or exclude decision. Known-item recall 1.0 (4 of 4).

M06 kumar-envisioned-speech-eeg-decoder (topic table, appended). Inclusion rule: decoders on the Kumar et al. recordings, same window. 4 prior studies (1 with readable methods): CNN followed by a recurrent layer 2, random forest 1, CNN alone 1; band-split input 0 of 1 classified, 3 unclassified. Known-item recall 1.0 (4 of 4 decoders on these recordings in the collection found).

M12 kumar-envisioned-speech-eeg-test-partition (topic table, appended). Inclusion rule: same 4 prior studies; design is the unit separating test from training. Windowed share with unit not stated 1 of 1 classified (Jolly 2019 [[9]](#ref-9)); whole recordings or participants held out 0; 3 unclassified.

## References

Numbered by first citation. BibTeX in the same order and keys: [analysis-of-eeg-frequency-bands-for-envisioned-speech-recognition.bib](analysis-of-eeg-frequency-bands-for-envisioned-speech-recognition.bib).

1. <a id="ref-1"></a>Tripathi, A. “Analysis of EEG frequency bands for Envisioned Speech Recognition.” *arXiv preprint*, 2022. doi:[10.48550/arXiv.2203.15250](https://doi.org/10.48550/arXiv.2203.15250). arXiv:[2203.15250](https://arxiv.org/abs/2203.15250). Target. [wiki: arxiv-2203.15250-eegbands](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.15250-eegbands/article.md)
2. <a id="ref-2"></a>Kumar, P., Saini, R., Roy, P. P., Sahu, P. K., Dogra, D. P. “Envisioned speech recognition using EEG sensors.” *Personal and Ubiquitous Computing*, 2018, 22(1), 185–199. doi:[10.1007/s00779-017-1083-4](https://doi.org/10.1007/s00779-017-1083-4). Prior; source of the recordings; cited by the target [9].
3. <a id="ref-3"></a>Kumar, P., Scheme, E. “A deep spatio-temporal model for EEG-based imagined speech recognition.” *ICASSP 2021 - 2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 995–999. doi:[10.1109/ICASSP39728.2021.9413989](https://doi.org/10.1109/ICASSP39728.2021.9413989). Prior; values as listed in the target, Table IV; cited by the target [11].
4. <a id="ref-4"></a>Elwasify, F., Shaaban, E., Abdelmoneem, R. M. “EEG imagined speech neuro-signal preprocessing and deep learning classification.” *Scientific Reports*, 2026, 16, 10604. doi:[10.1038/s41598-026-39395-6](https://doi.org/10.1038/s41598-026-39395-6). Later; best ten-class figures under the random window split. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-imagined-speech-neuro-signal-preprocessing-and-deep-learning-classification) [wiki: doi-10.1038-s41598-026-39395-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-026-39395-6/article.md) [wiki: pmc-13039726-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13039726-eeg/article.md) [wiki: pmc-13039726-imdl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13039726-imdl/article.md)
5. <a id="ref-5"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14(1), 1–19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; per-band classification of imagined vowels. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals) [wiki: doi-10.1007-s11571-019-09558-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-019-09558-5/article.md) [wiki: pmc-6974026-vowelcvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6974026-vowelcvc/article.md)
6. <a id="ref-6"></a>Jahangiri, A., Sepulveda, F. “The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data.” *Journal of Medical Systems*, 2019, 43(2), 20. doi:[10.1007/s10916-018-1137-9](https://doi.org/10.1007/s10916-018-1137-9). Prior; frequency ranking of covert-speech features. [wiki: doi-10.1007-s10916-018-1137-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10916-018-1137-9/article.md) [wiki: pmc-6299054-highgammastage](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6299054-highgammastage/article.md)
7. <a id="ref-7"></a>Wang, Y., Wang, P., Yu, Y. “Decoding English Alphabet Letters Using EEG Phase Information.” *Frontiers in Neuroscience*, 2018, 12, 62. doi:[10.3389/fnins.2018.00062](https://doi.org/10.3389/fnins.2018.00062). Prior; per-band accuracy for silently read letters. [wiki: pmc-5808334-alphaegg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5808334-alphaegg/article.md)
8. <a id="ref-8"></a>Trier, F. M., Mao, X., Puthusserypady, S. “Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.29820](https://doi.org/10.48550/arXiv.2609.29820). arXiv:[2609.29820](https://arxiv.org/abs/2609.29820). Later; participant-wise folds on the same recordings. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-a-strictly-subject-independent-approach-using-eeg) [wiki: arxiv-2609.29820](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.29820/article.md) [wiki: arxiv-2609-29820-strictimg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-29820-strictimg/article.md) [wiki: arxiv-2609.29820-siisr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.29820-siisr/article.md) [wiki: arxiv-2609-29820-kumarsi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-29820-kumarsi/article.md)
9. <a id="ref-9"></a>Jolly, B. L. K., Aggrawal, P., Nath, S. S., Gupta, V., Grover, M. S., Shah, R. R. “Universal EEG encoder for learning diverse intelligent tasks.” *2019 IEEE Fifth International Conference on Multimedia Big Data (BigMM)*, 2019, 213–218. doi:[10.1109/BigMM.2019.00-23](https://doi.org/10.1109/BigMM.2019.00-23). arXiv:[1911.12152](https://arxiv.org/abs/1911.12152). Prior; same recordings (objects); cited by the target [14].
10. <a id="ref-10"></a>Gallo, I., Corchs, S. “Thinking is like processing a sequence of spatial and temporal words.” *2024 International Joint Conference on Neural Networks (IJCNN)*, 2024, 1–8. doi:[10.1109/IJCNN60899.2024.10650922](https://doi.org/10.1109/IJCNN60899.2024.10650922). Later; values as reported by Elwasify et al. 2026. [later]
11. <a id="ref-11"></a>Panachakel, J. T., Ganesan, R. A. “Decoding imagined speech from EEG using transfer learning.” *IEEE Access*, 2021, 9, 135371–135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Concurrent; per-band accuracy for imagined words. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
