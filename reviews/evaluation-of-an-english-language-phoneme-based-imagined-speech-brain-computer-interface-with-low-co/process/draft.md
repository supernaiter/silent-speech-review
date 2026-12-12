# Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography

John LaRocco, Qudsia Tahmina, Sam Lecian, Jason Moore, Cole Helbig, Surya Gupta. Frontiers in Neuroinformatics 17:1306277, 2023. [doi:10.3389/fninf.2023.1306277](https://doi.org/10.3389/fninf.2023.1306277)

## Verdict

The headline (one-versus-rest accuracy 97%, F1 0.55, AUC-ROC 0.68 and 304.15 bits/min over all 44 English phonemes in 16 participants) [[1]](#ref-1) has no shared measure with earlier work: the largest earlier scalp-EEG set, 16 phonemes on a dry consumer headset, was scored on balanced binary splits (69.0% for consonant versus vowel in imagined trials) [[2]](#ref-2), full inventories had been classified only from implanted electrodes, e.g. 16–21% over 38 phonemes at 2.6% chance [[3]](#ref-3), and no later scalp-EEG study scores a full inventory (Appendix). The class set (M04) is ahead by design. The evaluation (M12) is behind and undoes the headline: on a 1-in-44 split, always answering "rest" scores 97.7% accuracy, AUC-ROC 0.50 and macro F1 near 0.49, which is what the SVM reports <!--calc-->. The bit rate puts that binary accuracy into the 44-class formula (§2.7) and measures no 44-way choice. What remains is per-phoneme detection at AUC-ROC 0.68–0.69, untested against chance and open to visual and muscle confounds (§2.3, §3.4).

## Against the field, component by component

### M04 Use-time action: the imagined phoneme class set

**Usual approach:** a fixed set of seven or fewer sub-word units, used by 16 of the 17 classified earlier scalp-EEG sub-word studies: two vowels and rest [[4]](#ref-4), five vowels and mute [[5]](#ref-5), four syllables [[6]](#ref-6) (Appendix). The paper records all 44 English phonemes.

**State of the art:** the largest earlier scalp-EEG set (2020) is 16 English phonemes from 21 participants on a 14-channel dry Emotiv EPOC+, a precedent for both the inventory and the low-cost headset that the paper does not cite [[2]](#ref-2). Full inventories had been classified only from implanted electrodes, from 2011 on [[3]](#ref-3); the [concurrent] closed-loop study of Bhadra et al. uses two syllables [[7]](#ref-7).

The authors' claim that "no prior work used a complete phoneme set for a language" (§4.1) holds for scalp EEG and fails for neural recordings in general [[3]](#ref-3). Ahead by design: no earlier, concurrent or later scalp-EEG study in the Appendix records a full inventory, and the closest prior was read [[2]](#ref-2). The cost is data per class: 660 trials per participant leave at most 15 positive trials per phoneme against 645 "rest" trials <!--calc-->.

### M12 Evaluation: base rate and chance reference

**Usual approach:** accuracy referenced to chance or to balanced test classes; 9 of the 17 earlier sub-word studies mention chance, and five state or test it on their own results [[8]](#ref-8), [[4]](#ref-4), [[9]](#ref-9), [[10]](#ref-10) or balance every test set [[2]](#ref-2) (Appendix). The paper gives no chance level, base rate or significance test (§2.6–3.3).

**State of the art:** for a full inventory, Brumberg et al. (2011) report a 38-class accuracy against 1/38 chance and an exact binomial test per phoneme, with 20 of 38 above chance for all three classifiers [[3]](#ref-3); no scalp-EEG study reports a 44-way accuracy.

The Methods call the classes balanced (§2.6), but a balanced detector does not reach 98% accuracy at AUC-ROC 0.50 (§3.2–3.3); an always-"rest" detector on a 1:43 split does <!--calc-->. The authors prioritised F1 and AUC-ROC (§2.6) and concede that F1 0.55 "needs to be substantially improved" (§4.2), yet the abstract and conclusion lead with 97–98% (§5). The precedent cited for the design, "one-versus-rest ... 96.4%" (§2.6), is a four-class grand average at 25% chance [[6]](#ref-6) <!--calc-->. Behind, against the best comparable work, Clayton et al., who balance every test set on 16 phonemes with a consumer headset [[2]](#ref-2). The gap undoes "all 44 phonemes ... correctly identified in the vast majority" (§4.1), the claim that no participant was "BCI illiterate" (§3.2) and the bit rate.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Glyph and sound cue, then imagery with the glyph shown | Cued imagery trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-participant and pooled detectors | Per-participant classifiers | – | standard |
| M04 Use-time action | All 44 English phonemes, five trials per session | Seven or fewer sub-word units, fixed set (16) | – | ahead |
| M05 Sensors | 16-channel OpenBCI, 250 Hz | Multichannel wired EEG | – | standard |
| M06 Processing and decoding | Band power features, ADEN selection, KNN, LDA or SVM | Hand-crafted features, shallow classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | 44 phoneme-versus-rest decisions | One class label per trial | – | not reported |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cue identity as label | Cue identity | – | standard |
| M12 Evaluation | One-versus-rest accuracy, F1, AUC-ROC; no chance reference | Accuracy against chance or balanced test classes (9) | – | behind |
| M13 Device and cost | Low-cost hardware, offline | Offline | – | standard |

## Where the claims outrun the evidence

- The 304.15 bits/min sets N = 44 and P to the binary accuracy (§2.7); at the 44-way chance level of 2.3% the formula gives 0 bits <!--calc-->. It also assumes 1 s per decision while each feature vector spans 2 s (§2.5), which alone halves it <!--calc-->.
- No rule combines the 44 detectors into a choice (§4.3), and no confusion matrix is shown.
- The phoneme stays on screen during the imagery window (§2.3), so glyph-evoked activity carries the label.
- The most separable features are 30–100 Hz power at F7 and F3 (§3.4), where temporalis and frontalis muscle activity appears; there is no EMG or EOG reference (§2.4–2.5).
- "Intersubject" scoring splits pooled data into random blocks (§2.6) without stating that test participants were unseen.

## What the field needs next

- M12: 44-way accuracy with a confusion matrix against 1/44 chance and a permutation null, plus per-phoneme binomial tests as in [[3]](#ref-3).
- M04: a blank-screen imagery window and a viewing-only control.
- M05: EMG reference electrodes, to test whether the F7 gamma feature survives muscle regression.
- M03: leave-one-participant-out scoring.

## Questions for the authors

- What was the positive-to-rest ratio inside each training and test fold, and how were classes balanced?
- How many trials per phoneme remained after rejection?
- Did intersubject test blocks contain participants absent from training?
- What is the 44-way accuracy, and why is the bit rate computed for 1 s when each feature vector spans 2 s?

## Appendix: literature search

**M04, topic imagined-subword-eeg-class-set-and-pair-selection.** Inclusion rule: decoders of imagined, covert or inner speech at the sub-word level from scalp EEG, cut at the target's first public date 2023-12 (prior before 2023-06; [concurrent] 2023-06 to 2024-06; [later] after); versions merged by title; the two sub-word decoders the target cites without a record in the collection (Panachakel et al. 2021, Suyuncheva et al. 2020) count as prior and unclassified. Topic population: 5,595 slot-filled unique studies; 75 unique studies by pattern match. Prior studies: 19 (17 classified, 2 unclassified); concurrent 5; later 9. Design counts (confirmed, per study): full phoneme inventory 0 of 17; seven or fewer sub-word units 16 of 17; largest set 16 English phonemes [[2]](#ref-2); full inventory among concurrent and later studies 0 of 14. Absence check across the whole collection: 117 records are keyword matches for imagined, covert or inner speech, EEG and "36" to "49" or "all (English) phonemes/phones"; every scalp-EEG match dated 2023 or earlier was read at the matching passage and none decodes a full inventory besides the target's records; the full-inventory decoders found are intracortical or ECoG, including [[3]](#ref-3). Known-item recall: 1 of 1 cited sub-word decoder with a record in the collection found [[6]](#ref-6); the topic population as first built had recall 0.67. Read at the deciding passages: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4), [[7]](#ref-7).

**M12, topic imagined-speech-eeg-chance-reference.** Inclusion rule: the same 19 prior studies as the M04 entry; design compared: accuracy referenced to chance or to the class base rate (stated chance level, test against chance, or balanced test classes); chance mentions counted in the main text only (upper bound). Topic population: 6,960 slot-filled unique studies; 167 unique studies by pattern match. Design counts: chance mentioned in the main text 9 of 17 (pattern match); chance stated or tested, or test classes balanced, confirmed at the passage 5 of 17 ([[8]](#ref-8), [[4]](#ref-4), [[9]](#ref-9), [[10]](#ref-10), [[2]](#ref-2)); the target 0. Known-item recall of the topic population as first built: 0. State of the art for a full inventory: [[3]](#ref-3) (2011, intracortical, 38 phonemes).

## References

Numbered by first citation. BibTeX in the same order and keys: [evaluation-of-an-english-language-phoneme-based-imagined-speech-brain-computer-interface-with-low-co.bib](evaluation-of-an-english-language-phoneme-based-imagined-speech-brain-computer-interface-with-low-co.bib).

1. <a id="ref-1"></a>LaRocco, J., Tahmina, Q., Lecian, S., Moore, J., Helbig, C., Gupta, S. “Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography.” *Frontiers in Neuroinformatics*, 2023, 17, 1306277. doi:[10.3389/fninf.2023.1306277](https://doi.org/10.3389/fninf.2023.1306277). Target [wiki: doi-10.3389-fninf.2023.1306277](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fninf.2023.1306277/article.md) [wiki: pmc-10773705-phoneme44](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10773705-phoneme44/article.md) [wiki: pmc-10773705-phoneme](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10773705-phoneme/article.md)
2. <a id="ref-2"></a>Clayton, J., Wellington, S., Valentini-Botinhao, C., Watts, O. “Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset.” *Proc. Interspeech 2020*, 2020, 4886–4890. doi:[10.21437/Interspeech.2020-2745](https://doi.org/10.21437/Interspeech.2020-2745). [wiki: isca-clayton20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-clayton20_interspeech/article.md)
3. <a id="ref-3"></a>Brumberg, J. S., Wright, E. J., Andreasen, D. S., Guenther, F. H., Kennedy, P. R. “Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex.” *Frontiers in Neuroscience*, 2011, 5, 65. doi:[10.3389/fnins.2011.00065](https://doi.org/10.3389/fnins.2011.00065). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i) [wiki: pmc-3096823-phoneme-intracortical](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phoneme-intracortical/article.md) [wiki: pmc-3096823-phonintent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phonintent/article.md) [wiki: doi-10.3389-fnins.2011.00065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2011.00065/article.md)
4. <a id="ref-4"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
5. <a id="ref-5"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md)
6. <a id="ref-6"></a>Jahangiri, A., Sepulveda, F. “The relative contribution of high-gamma linguistic processing stages of word production, and motor imagery of articulation in class separability of covert speech tasks in EEG data.” *Journal of Medical Systems*, 2019, 43(2), 20. doi:[10.1007/s10916-018-1137-9](https://doi.org/10.1007/s10916-018-1137-9). [wiki: doi-10.1007-s10916-018-1137-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10916-018-1137-9/article.md) [wiki: pmc-6299054-highgammastage](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6299054-highgammastage/article.md)
7. <a id="ref-7"></a>Bhadra, K., Giraud, A., Marchesotti, S. “Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity.” *Communications Biology*, 2025, 8, 271. doi:[10.1038/s42003-025-07464-7](https://doi.org/10.1038/s42003-025-07464-7). bioRxiv preprint 10.1101/2023.09.11.557181 (2023-09) [concurrent] [wiki: pmc-11842755-bcilearning](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11842755-bcilearning/article.md) [wiki: pmc-pmc11842755](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11842755/article.md) [wiki: biorxiv-2023.09.11.557181](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2023.09.11.557181/article.md)
8. <a id="ref-8"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods) [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
9. <a id="ref-9"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
10. <a id="ref-10"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined) [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md)
