# Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography

John LaRocco, Qudsia Tahmina, Sam Lecian, Jason Moore, Cole Helbig, Surya Gupta. Frontiers in Neuroinformatics 17:1306277, 2023. [doi:10.3389/fninf.2023.1306277](https://doi.org/10.3389/fninf.2023.1306277)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Glyph and sound cue, then imagery with the glyph shown | Cued imagery trials |  | ● Standard (Glyph stays on screen during imagery.) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Per-participant and pooled detectors | Per-participant classifiers |  | ● Standard (Pooled split does not state unseen participants.) |
| M04 Use-time act | All 44 English phonemes, five trials per session | Seven or fewer sub-word units, fixed set | 19 of 20 | ● Standard (Full inventory new for scalp EEG; decoded earlier from implants.) |
| M05 Sensing | 16-channel OpenBCI, 250 Hz | Multichannel wired EEG |  | ● Standard (Dry consumer headset used for 16 phonemes in 2020.) |
| M06 Decoding | Band power features, ADEN selection, KNN, LDA or SVM | Hand-crafted features, shallow classifier |  | ● Standard (Three to six of 1,120 features kept.) |
| M07 Runtime aids | None | None |  | – Not applicable (Isolated phonemes.) |
| M08 Output | 44 phoneme-versus-rest decisions | One class label per trial |  | ✕ Not reported (No rule combines the 44 detectors.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No feedback.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No correction.) |
| M11 Eval reference | Cue identity as label | Cue identity |  | ● Standard (No check of imagery content.) |
| M12 Evaluation | One-versus-rest accuracy, F1, AUC-ROC; no chance reference | Accuracy on a fixed class set; chance referenced in a minority | 5 of 20 | ▼ Behind (Accuracy equals the always-rest rate.) |
| M13 Hardware & limits | Low-cost hardware, offline | Offline |  | ● Standard (Real-time use named as the main obstacle.) |

</details>

## Verdict

The headline (one-versus-rest accuracy 97%, F1 0.55, AUC-ROC 0.68 and 304.15 bits/min over all 44 English phonemes in 16 participants) [[1]](#ref-1) has no shared measure with earlier work: the largest earlier scalp-EEG set, 16 phonemes on a dry consumer headset, was scored on balanced binary splits (69.0% for consonant versus vowel in imagined trials, mean of five subject-dependent models) [[2]](#ref-2), full inventories had been classified only from implanted electrodes, e.g. 16–21% over 38 phonemes at 2.6% chance [[3]](#ref-3), and today the nearest result is a [later] 127-channel scalp-EEG study that decodes 39 phonemes plus silence within sentences, 31.35% in imagined speech against an 11% most-frequent-phoneme chance [[4]](#ref-4). The class set (M04) is standard: new for scalp EEG (Appendix), but decoded earlier from implants, and never scored as a 44-way choice. The evaluation (M12) is behind and undoes the headline: the reported rows match a 1-in-44 split, on which always answering "rest" scores 97.7% accuracy, AUC-ROC 0.50 and macro F1 near 0.49, the SVM's figures, and the KNN's 97% lies below it <!--calc-->. The bit rate feeds that binary accuracy into the 44-class formula (§2.7). What remains is per-phoneme detection at AUC-ROC 0.68–0.69, untested against chance and open to visual and muscle confounds (§2.3, §3.4).

## Against the field, component by component

### M04 Use-time action: the imagined phoneme class set

**Usual approach:** a fixed set of seven or fewer sub-word units, used by 19 of the 20 classified earlier scalp-EEG sub-word studies: two vowels and rest [[5]](#ref-5), five vowels and mute [[6]](#ref-6), four syllables [[7]](#ref-7) (Appendix). The paper records all 44 English phonemes.

**State of the art:** the largest earlier scalp-EEG set (2020) is 16 English phonemes on a 14-channel dry Emotiv EPOC+, an uncited precedent for inventory and headset [[2]](#ref-2). Full inventories had been classified only from implanted electrodes, from 2011 on [[3]](#ref-3); the [concurrent] Bhadra et al. use two syllables [[8]](#ref-8). A [later] (2025) scalp-EEG decoder covers a full inventory within sentences [[4]](#ref-4) (Appendix).

The authors' claim that "no prior work used a complete phoneme set for a language" (§4.1) holds for scalp EEG and fails once precedents from any signal count [[3]](#ref-3). Standard: the protocol is new for scalp EEG (Appendix), but the paper shows no 44-way decoding (next section). The cost is data per class: 660 trials per participant leave at most 15 positive trials per phoneme against 645 "rest" trials <!--calc-->.

### M12 Evaluation: base rate and chance reference

**Usual approach:** accuracy on a fixed class set; 11 of the 20 classified earlier sub-word studies mention chance, and 5 of 20, read at the passage, state or test it on their own results [[9]](#ref-9), [[5]](#ref-5), [[10]](#ref-10), [[11]](#ref-11) or balance every test set [[2]](#ref-2) (Appendix). The paper gives no chance level, base rate or significance test (§2.6–3.3).

**State of the art:** for a full inventory, Brumberg et al. (2011) report a 38-class accuracy against 1/38 chance and an exact binomial test per phoneme, with 20 of 38 above chance for all three classifiers [[3]](#ref-3); for scalp EEG, the [later] sentence decoder references its 39-phoneme accuracy to the most frequent class, 11% [[4]](#ref-4).

The Methods call the classes balanced (§2.6), but a balanced detector does not reach 98% accuracy at AUC-ROC 0.50 (§3.2–3.3); an always-"rest" detector on a 1:43 split does <!--calc-->. The authors concede that F1 0.55 "needs to be substantially improved" (§4.2), yet the abstract and conclusion lead with 97–98% (§5). The precedent cited for the design, "one-versus-rest ... 96.4%" (§2.6), is a four-class grand average at 25% chance [[7]](#ref-7) <!--calc-->. Behind: at least five earlier studies reference chance or balance test classes, including the best comparable work [[2]](#ref-2). The gap undoes "all 44 phonemes ... correctly identified in the vast majority" (§4.1), the claim that no participant was "BCI illiterate" (§3.2) and the bit rate.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Glyph and sound cue, then imagery with the glyph shown | Cued imagery trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-participant and pooled detectors | Per-participant classifiers | – | standard |
| M04 Use-time action | All 44 English phonemes, five trials per session | Seven or fewer sub-word units, fixed set (19) | [[4]](#ref-4) (2025, later): 39 phonemes plus silence in sentences, 31.35% imagined | standard |
| M05 Sensors | 16-channel OpenBCI, 250 Hz | Multichannel wired EEG | – | standard |
| M06 Processing and decoding | Band power features, ADEN selection, KNN, LDA or SVM | Hand-crafted features, shallow classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | 44 phoneme-versus-rest decisions | One class label per trial | – | not reported |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cue identity as label | Cue identity | – | standard |
| M12 Evaluation | One-versus-rest accuracy, F1, AUC-ROC; no chance reference | Accuracy on a fixed class set; chance referenced in a minority (5) | – | behind |
| M13 Device and cost | Low-cost hardware, offline | Offline | – | standard |

## Where the claims outrun the evidence

- The 304.15 bits/min sets N = 44 and P to the binary accuracy (§2.7); at the 44-way chance level of 2.3% the formula gives 0 bits <!--calc-->. It also assumes 1 s per decision while each feature vector spans 2 s (§2.5), which alone halves it <!--calc-->. The same 5.07 bits per trial is reported for 97% (KNN, §3.2) and 98% (SVM and LDA, §3.3), although Eq. 1 gives 5.21 bits at 98% <!--calc-->.
- The phoneme stays on screen during the imagery window (§2.3), so glyph-evoked activity carries the label; Clayton et al. show a blank screen during imagery [[2]](#ref-2).
- The most separable features are 30–100 Hz power at F7 and F3 (§3.4), frontal and frontotemporal sites, and no EMG or EOG reference excludes muscle or eye activity there (§2.4–2.5).
- "Intersubject" scoring splits pooled data into random blocks (§2.6) without stating that test participants were unseen.

## What the field needs next

- M12: 44-way accuracy with a confusion matrix against 1/44 chance and a permutation null, plus per-phoneme binomial tests as in [[3]](#ref-3).
- M04: a blank-screen imagery window and a viewing-only control.
- M05: EMG reference electrodes, to test the F7 gamma feature against muscle activity.
- M03: leave-one-participant-out scoring.

## Questions for the authors

- What was the positive-to-rest ratio inside each training and test fold, and how were classes balanced?
- Did intersubject test blocks contain participants absent from training?
- What is the 44-way accuracy, from which combination rule (§4.3)?

## Appendix: literature search

**M04, topic imagined-subword-eeg-class-set-and-pair-selection.** Inclusion rule: decoders of imagined, covert or inner speech at the sub-word level (including phoneme sequences) from scalp EEG, cut at the target's first public date 2023-12 (prior before 2023-06; [concurrent] 2023-06 to 2024-06; [later] after); versions merged by title; prior sub-word decoders without a record in the collection count as unclassified. Topic population: 5,595 slot-filled unique studies; 75 unique studies as keyword matches. Prior studies: 26 (20 classified; 6 unclassified: DaSalla et al. 2009, Brigham and Kumar 2010, Chi et al. 2011, Zhao and Rudzicz 2015, Suyuncheva et al. 2020, Panachakel et al. 2021); concurrent 5; later 10. Design counts (confirmed, per study): full phoneme inventory 0 of 20; seven or fewer sub-word units 19 of 20; largest set 16 English phonemes [[2]](#ref-2); full inventory among concurrent and later studies 1 of 15 [[4]](#ref-4). Absence check across the whole collection: 117 records are keyword matches for imagined, covert or inner speech, EEG and "36" to "49" or "all (English) phonemes/phones"; every scalp-EEG match dated 2023 or earlier was read at the matching passage and none decodes a full inventory besides the target's records; the earlier full-inventory decoders found are intracortical or ECoG, including [[3]](#ref-3). Known-item recall: 1 of 1 cited sub-word decoder with a record in the collection found [[7]](#ref-7); topic-table seed recall 0.67. Read at the deciding passages: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[6]](#ref-6), [[5]](#ref-5), [[8]](#ref-8), [[4]](#ref-4).

**M12, topic imagined-speech-eeg-chance-reference.** Inclusion rule: the same 26 prior studies as the M04 entry; design compared: accuracy referenced to chance or to the class base rate (stated chance level, test against chance, or balanced test classes); chance mentions counted in the main text only (upper bound). Topic population: 6,960 slot-filled unique studies; 167 unique studies as keyword matches. Design counts: chance mentioned in the main text 11 of 20 (keyword matches); chance stated or tested, or test classes balanced, confirmed at the passage 5 of 20 ([[9]](#ref-9), [[5]](#ref-5), [[10]](#ref-10), [[11]](#ref-11), [[2]](#ref-2)); the target 0. Topic-table seed recall: 0 of 1. State of the art for a full inventory: [[3]](#ref-3) (2011, intracortical, 38 phonemes); for scalp EEG, [[4]](#ref-4) (2025, most-frequent-class chance).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>LaRocco, J., Tahmina, Q., Lecian, S., Moore, J., Helbig, C., Gupta, S. “Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography.” *Frontiers in Neuroinformatics*, 2023, 17, 1306277. doi:[10.3389/fninf.2023.1306277](https://doi.org/10.3389/fninf.2023.1306277). Target [wiki: doi-10.3389-fninf.2023.1306277](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fninf.2023.1306277/article.md) [wiki: pmc-10773705-phoneme44](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10773705-phoneme44/article.md) [wiki: pmc-10773705-phoneme](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10773705-phoneme/article.md)
2. <a id="ref-2"></a>Clayton, J., Wellington, S., Valentini-Botinhao, C., Watts, O. “Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset.” *Proc. Interspeech 2020*, 2020, 4886–4890. doi:[10.21437/Interspeech.2020-2745](https://doi.org/10.21437/Interspeech.2020-2745). [wiki: isca-clayton20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-clayton20_interspeech/article.md)
3. <a id="ref-3"></a>Brumberg, J. S., Wright, E. J., Andreasen, D. S., Guenther, F. H., Kennedy, P. R. “Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex.” *Frontiers in Neuroscience*, 2011, 5, 65. doi:[10.3389/fnins.2011.00065](https://doi.org/10.3389/fnins.2011.00065). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i) [wiki: pmc-3096823-phoneme-intracortical](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phoneme-intracortical/article.md) [wiki: pmc-3096823-phonintent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phonintent/article.md) [wiki: doi-10.3389-fnins.2011.00065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2011.00065/article.md)
4. <a id="ref-4"></a>Kim, D., Lee, S., Yin, K., Lee, S. “Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication.” *arXiv preprint*, 2025. arXiv:[2510.27247](https://arxiv.org/abs/2510.27247). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun) [wiki: arxiv-2510.27247](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.27247/article.md)
5. <a id="ref-5"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
6. <a id="ref-6"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md)
7. <a id="ref-7"></a>Jahangiri, A., Sepulveda, F. “The relative contribution of high-gamma linguistic processing stages of word production, and motor imagery of articulation in class separability of covert speech tasks in EEG data.” *Journal of Medical Systems*, 2019, 43(2), 20. doi:[10.1007/s10916-018-1137-9](https://doi.org/10.1007/s10916-018-1137-9). [wiki: doi-10.1007-s10916-018-1137-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10916-018-1137-9/article.md) [wiki: pmc-6299054-highgammastage](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6299054-highgammastage/article.md)
8. <a id="ref-8"></a>Bhadra, K., Giraud, A., Marchesotti, S. “Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity.” *Communications Biology*, 2025, 8, 271. doi:[10.1038/s42003-025-07464-7](https://doi.org/10.1038/s42003-025-07464-7). bioRxiv preprint 10.1101/2023.09.11.557181 (2023-09) [concurrent] [wiki: pmc-11842755-bcilearning](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11842755-bcilearning/article.md) [wiki: pmc-pmc11842755](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11842755/article.md) [wiki: biorxiv-2023.09.11.557181](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2023.09.11.557181/article.md)
9. <a id="ref-9"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods) [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
10. <a id="ref-10"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
11. <a id="ref-11"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined) [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md)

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
- [`components/M04/imagined-subword-eeg-class-set-and-pair-selection.csv`](../../components/M04/imagined-subword-eeg-class-set-and-pair-selection.csv): M04 topic "imagined-subword-eeg-class-set-and-pair-selection", every candidate paper with its decision (5595 slot-filled, 75 pattern match, usual design in 25, 3 read in full)
- [`components/M12/imagined-speech-eeg-chance-reference.csv`](../../components/M12/imagined-speech-eeg-chance-reference.csv): M12 topic "imagined-speech-eeg-chance-reference", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 95, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A high-performance neuroprosthesis for speech decoding and avatar control](../a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/) (2023). Text, voice and avatar from ECoG in one participant hold as a demonstration; sensor and decoder are standard, and an LM trained on the test pool inflates the text result.
- [A high-performance speech neuroprosthesis](../a-high-performance-speech-neuroprosthesis/) (2023). First online large-vocabulary decoder of attempted speech: 23.8% WER on 125,000 words, one participant; the same design now reaches 2.5%. Its credit to spiking resolution is untested.
- [BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0](../braintalker-low-resource-brain-to-speech-synthesis-with-transfer-learning-using-wav2vec-2-0/) (2023). No shared benchmark: 0.90 correlation on 13 mel bins from one patient, not comparable to earlier 0.69; first frozen speech-pretrained front end on raw ECoG, but its benefit is within error bars.
- [Cross-Modal Mutual Learning for Cued Speech Recognition](../cross-modal-mutual-learning-for-cued-speech-recognition/) (2023). First recogniser for Mandarin cued speech (9.7% character error, one cuer); on French (24.9% vs 20.37% earlier) and British English it trails earlier results the paper leaves out.
- [Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation](../cuing-without-sharing-a-federated-cued-speech-recognition-framework-via-mutual-knowledge-distillatio/) (2023). Lowest error on the Mandarin four-cuer cued speech set when published (14.8% vs 24.5%), since superseded; first federated cued speech recogniser, but plain federated averaging already reached 17.8%.
- [Decoding and synthesizing tonal language speech from brain activity](../decoding-and-synthesizing-tonal-language-speech-from-brain-activity/) (2023). Separate tone and syllable streams are standard: tone sub-networks and recognize-then-synthesize exist in earlier interfaces. Synthesis evaluation is behind: no decoder-level null.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
