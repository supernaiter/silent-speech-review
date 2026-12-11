# Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network

Hyeong-jun Park, Boreom Lee. Frontiers in Human Neuroscience 17:1186594, 2023. [doi:10.3389/fnhum.2023.1186594](https://doi.org/10.3389/fnhum.2023.1186594)

## Verdict

At publication in August 2023 the 73.09% mean six-class accuracy (five imagined vowels plus a mute rest cue, nine participants, chance 16.67%) [[1]](#ref-1) had no matched comparison, and it has none today, because no other study reports these recordings or this class set; the nearest earlier imagined-vowel decoder, also a multivariate EMD before a CNN, reports 85.66% on five vowels from 50 subjects under a random 70/30 split of 85%-overlapping windows [[2]](#ref-2). Both changed parts of the decoder (M06) are standard: 3 of 69 classified earlier imagined-speech EEG decoders already decomposed EEG by EMD, and 1 of 69 already used a multi-scale CNN (Appendix). Its controls share trials, folds and features, yet no headline comparison in Tables 1–3 isolates the factor it names: band layout, network capacity and input type are each confounded. The six-class figure also mixes vowel discrimination with an easy imagery-versus-rest contrast (Sec. 3.3).

## Against the field, component by component

### M06 Decomposition: noise-assisted multivariate EMD features

**Usual approach:** 66 of 69 classified earlier imagined-speech EEG decoders use no empirical mode decomposition (Appendix); the 3 that do are a Hilbert spectrum of intrinsic mode functions [[3]](#ref-3), EMD with an SVM [[4]](#ref-4), and a multivariate EMD feeding CNNs [[2]](#ref-2). The paper adds noise channels to a multivariate EMD (Sec. 2.3).

**State of the art:** No result exists on the same task. The closest multivariate-EMD decoder (2021) reaches 85.66% (50 subjects) and 65.62% (15 subjects) on five imagined vowels, chance 20% [[2]](#ref-2), on overlapping windows split at random, a weaker partition than this paper's trial-level folds (Sec. 2.3).

The claim in Sec. 4 that "no other studies have used NA-MEMD and MRF-CNN" holds only for that exact pair (Appendix): multivariate EMD on vowel EEG goes back to the same group's 2014 study of heard vowels [[5]](#ref-5), and before CNNs on imagined vowels to 2021 [[2]](#ref-2); neither is cited. The gain over wavelet packets is measured cleanly, 73.09% against 64.59% (Table 1), +8.50 points or 13.2% relative<!--calc-->. But a 3-level packet tree at 250 Hz gives eight equal bands of about 15.6 Hz, so delta to alpha share one band, while the IMFs split the low range and the lowest IMF alone gives 56.36% (Table 4)<!--calc-->. The control tests band layout as much as decomposition. Verdict: standard.

### M06 Classifier: multi-receptive-field CNN on statistical features

**Usual approach:** 68 of 69 classified earlier decoders are single-scale, and hand-crafted features with a shallow classifier remained the most common family, 36 of 55 to March 2022 (Appendix). The paper concatenates four CNN branches with different first-kernel lengths (Sec. 2.4).

**State of the art:** The one earlier multi-scale imagined-speech classifier (2021) reports 54.31% on eight imagined words [[6]](#ref-6), a different task; multi-receptive-field fusion also entered imagined-speech EEG-to-voice generation in January 2023 [[7]](#ref-7).

The paper cites that network (Sec. 1). Its 73.09% against 62.49–64.46% for single branches (Table 2) is credited to receptive-field range (Sec. 3.1), but four branches carry about four times one branch's parameters and average four learners, and no four-branch control with one kernel size is run. Single branches swing by up to 15.59 points across folds (Table 2), which any ensemble would smooth<!--calc-->. On identical features an RBF SVM trails by only 4.44 points (68.65%, Table 1) and is level or ahead for participants 2 (64.33% against 64.17%) and 9 (67.86% against 66.16%)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery of a vowel heard 2 s earlier, no user training | Cued imagery | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-participant models | Per-participant training | – | standard |
| M04 Use-time action | Five vowels plus a mute rest cue, 50 trials per class, one day | Cued imagined speech, closed set | – | standard |
| M05 Sensors | 64-channel scalp EEG, 250 Hz; no EMG reference | Scalp EEG | – | standard |
| M06 Processing and decoding | NA-MEMD into 8 IMFs, six statistics per IMF and channel, four-branch multi-receptive-field CNN | No EMD decomposition, of 69 prior (single-scale: 68 of 69) (66) | – | standard |
| M07 Lexicon and LM | None (closed set) | No lexicon | – | not applicable |
| M08 Output | Six-class label per 1-s segment | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cued class label | Cue as reference | – | standard |
| M12 Evaluation | 10 x 10-fold CV within participant on trial-level folds; paired t-tests | Within-participant k-fold cross-validation | – | standard |
| M13 Device and cost | Offline; preprocessing too slow for real time (Sec. 5) | Offline laboratory analysis | – | standard |

## Where the claims outrun the evidence

- "Statistical features are more effective than simply giving raw EEG as input" (Sec. 4) rests on Table 3: the network on features scores 73.09%, EEGNet, DeepConvNet and ShallowConvNet on raw EEG 47.09%, 51.47% and 41.09%. No network sees both inputs, and the raw-EEG baselines' settings are not given (Sec. 2.4).
- The mute cue is separated well by every classifier (Sec. 3.3); five-vowel accuracy is not reported, so 73.09% overstates vowel discrimination.
- "Gamma and delta" (Sec. 4) labels IMFs by order without frequency ranges (Sec. 3.2), and with only visual trial rejection (Sec. 2.3) high-IMF information is not separated from muscle activity.
- Participants: ten in the Abstract, nine in Sec. 2.1 and Tables 1–4.
- The authors note that preprocessing is too slow for real-time use and that other BCI tasks are untested (Sec. 5).

## What the field needs next

- M06: each network on raw EEG and on IMF statistics, plus a four-branch network with one kernel size.
- M06: NA-MEMD against a filter bank with matched band edges, with IMF frequency ranges reported.
- M05: EMG reference channels before high-frequency IMFs are credited to imagery.
- M12: five-vowel accuracy, a separate-day test, and released recordings.

## Questions for the authors

- Nine or ten participants?
- Which NA-MEMD settings (noise channels, noise power, directions, stopping rule), and which frequency ranges do IMFs 2–9 span?
- What are the kernel sizes of branches 2–4?
- Do the paired t-tests pair participants or folds, with what correction?
- How were the end-to-end baselines configured?

## Appendix: literature search

Shared population. Inclusion rule: scalp-EEG decoders of imagined, covert or inner speech into a closed set (vowels, syllables, words, commands), first public before 2023-02-10 (target online 2023-08-10; [concurrent] to 2024-02-10). Built from the 55 prior studies screened in the decoder-architecture topic table below, 13 decoders of 2020-09 to 2023-01 from 445 scalp-EEG imagined-speech records of the collection, and 8 decoders the target cites that the collection lacks. Reviews, dataset descriptors, perceived or overt speech, synthetic data, subject identification, speech-activity detection, analyses without a decoder, MEG and intracranial recordings excluded; versions merged by title; papers of one group counted separately. Result: 76 prior decoders, 69 classified, 7 unclassified (no text and no feature description). Same-group priors: Min et al. 2016 [[8]](#ref-8) (same five-vowel and mute paradigm), Qureshi et al. 2017; Kim et al. 2014 [[5]](#ref-5) lies outside the population (heard vowels).

M06, topic imagined-speech-eeg-hilbert-huang-time-frequency-features. Inclusion rule: the shared population; design is EMD, EEMD, MEMD or NA-MEMD into intrinsic mode functions as the feature basis, and whether it is multivariate; a decomposition named only in related work or references does not count. Topic table: slot-filled 7,345 unique studies, keyword matches 180 unique studies. Usual design (confirmed, study by study): no EMD, 66 of 69; EMD family 3 of 69 (Deng 2010, Sarmiento 2021, Wei 2022); multivariate 1 of 69. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4). Known-item recall 2 of 2 (1.0). Recall sample: 20 prior decoders without a design hit, searched for mode decomposition, IMF, Hilbert, multi-scale, kernel size and receptive field; all matches were related work or unrelated uses.

M06, topic cnn-recurrent-hybrid-imagined-speech-eeg. Inclusion rule: the shared population; design is parallel convolution branches or layers with different kernel sizes in the study's own decoder; designs named only in related work do not count. Topic table: slot-filled 7,345 unique studies, keyword matches 167 unique studies; its stored usual design for a 2022 target, hand-crafted features with a shallow classifier, 36 of 55 (keyword-match tier; 33 of 53 in its entry for a 2024 target); known-item recall stored for an earlier target 0.33. This review: single-scale 68 of 69; multi-scale 1 of 69 (Li et al. 2021 [[6]](#ref-6), abstract). Outside the population: multi-receptive-field fusion in an EEG-to-voice generator [[7]](#ref-7). Read in full: [[2]](#ref-2); read at the matching passage: [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [multiclass-classification-of-imagined-speech-eeg-using-noise-assisted-multivariate-empirical-mode-de.bib](multiclass-classification-of-imagined-speech-eeg-using-noise-assisted-multivariate-empirical-mode-de.bib).

1. <a id="ref-1"></a>Park, H., Lee, B. “Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network.” *Frontiers in Human Neuroscience*, 2023, 17, 1186594. doi:[10.3389/fnhum.2023.1186594](https://doi.org/10.3389/fnhum.2023.1186594). Target. Published online 10 August 2023; received 15 March 2023, accepted 21 July 2023. [wiki: doi-10.3389-fnhum.2023.1186594](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2023.1186594/article.md) [wiki: pmc-10461632-namemd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10461632-namemd/article.md) [wiki: pmc-10461632-noiseassist](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10461632-noiseassist/article.md)
2. <a id="ref-2"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Prior; APIT-MEMD before CNNs, five imagined vowels; not cited by the target. [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md) [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)
3. <a id="ref-3"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; EMD and Hilbert spectrum; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods) [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
4. <a id="ref-4"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square preprint*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Prior; EMD into intrinsic mode functions, then SVM. [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
5. <a id="ref-5"></a>Kim, J., Lee, S., Lee, B. “EEG classification in a single-trial basis for vowel speech perception using multivariate empirical mode decomposition.” *Journal of Neural Engineering*, 2014, 11(3), 036010. doi:[10.1088/1741-2560/11/3/036010](https://doi.org/10.1088/1741-2560/11/3/036010). Prior, same group; MEMD on heard vowels; not cited by the target.
6. <a id="ref-6"></a>Li, F., Chao, W., Li, Y., Fu, B., Ji, Y., Wu, H., et al. “Decoding imagined speech from EEG signals using hybrid-scale spatial-temporal dilated convolution network.” *Journal of Neural Engineering*, 2021, 18(4), 0460c4. doi:[10.1088/1741-2552/ac13c0](https://doi.org/10.1088/1741-2552/ac13c0). Prior; hybrid-scale temporal convolution; cited by the target.
7. <a id="ref-7"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030-6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Prior (arXiv January 2023); multi-receptive-field fusion in an EEG-to-voice generator. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech) [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md) [wiki: arxiv-2301-07173-neurotalk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301-07173-neurotalk/article.md) [wiki: doi-10.1609-aaai.v37i5.25745](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v37i5.25745/article.md)
8. <a id="ref-8"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). Prior, same group; same five-vowel and mute paradigm; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)
