# Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications

Bocquelet, F., Hueber, T., Girin, L., Badin, P., Yvert, B. · Proc. Interspeech 2014, pp. 2288–2292 · 2014 · [doi:10.21437/Interspeech.2014-449](https://doi.org/10.21437/Interspeech.2014-449)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt read corpus, one speaker | Overt speech, parallel audio |  | ● Standard (–) |
| M02 Teacher signal | 20 mel-cepstra as regression targets | Paired-audio regression |  | ● Standard (–) |
| M03 Train / calibrate | Speaker-dependent, 4 of 5 random folds | Speaker-dependent training |  | ● Standard (–) |
| M04 Use-time act | Overt speech | Overt articulation |  | ● Standard (–) |
| M05 Sensing | 2D EMA, 6 coils, 12 coordinates | Point tracking or imaging |  | ● Standard (–) |
| M06 Decoding | Network, 3 hidden layers | Parallel-data mapping, GMM most frequent | 17 of 8,995 | ● Standard (below GMM on phones, level for listeners (clean)) |
| M07 Runtime aids | None | None |  | – Not applicable (–) |
| M08 Output | MLSA, constant or null pitch | Vocoder output |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | Intended phone or item | Intended item |  | ● Standard (–) |
| M12 Evaluation | Noise and reduced-input sweeps | Clean input only | 13 of 8,995 | ▲ Ahead (first degraded-input test; GMM falls further at SNR 10) |
| M13 Hardware & limits | Offline; no timing | Offline |  | ✕ Not reported (real-time asserted, not measured) |

</details>

## Verdict

On clean input the network of this paper [[1]](#ref-1) trailed the best prior method on phones and matched it for listeners, 71.13% and 69.77% against 75.68% and 66.59% for the authors' run of the trajectory GMM of Toda, Black and Tokuda [[2]](#ref-2) on one French speaker's EMA (Sec. 3.1.2); today's best listener figure, 18.5% WER from EMA plus recorded F0 for one English speaker [[3]](#ref-3), uses another corpus and measure. The mapping (M06) is standard, a transfer into this task of deep regression already used for EMA inversion [[4]](#ref-4). The degraded-input test (M12) is ahead: none of the 13 earlier decoders checked (Appendix) tests noisy or reduced input, as the authors themselves state (Sec. 1), and at a peak-to-peak SNR of 10 the network kept 58.59% phone accuracy and 59.32% listener identification where the GMM fell to 44.54% and 32.27% (Sec. 3.3). This rests on one speaker and synthetic noise added only at test, so the step to a cortical decoder's structured errors is untested. Real-time use is asserted without timing (Sec. 4).

## Against the field, component by component

### M06 Processing: articulatory-to-acoustic mapping

**Usual approach:** Of 21 decoders that synthesized speech from measured EMA, PMA, ultrasound or surface EMG before 2014-03, 17 learn a mapping from parallel recordings: GMM or HMM regression 6, lookup or unit selection 5, networks 4, linear 1, one unclassified; 4 drive a model-based synthesizer (Appendix). The GMM [[2]](#ref-2), also applied to surface EMG [[5]](#ref-5) and ultrasound [[6]](#ref-6), is the standard named by the authors and by the [concurrent] [[7]](#ref-7).

**State of the art:** In 2022, 18.5% listener WER on MNGU0, one English speaker, offline, with F0 estimated from the recorded speech added to EMA [[3]](#ref-3) [later]; in 2024 an ASR scored 6.67% WER on the same corpus from EMA, F0 and loudness, against 6.589% for the real recordings [[8]](#ref-8) [later].

Earlier forward networks were shallow: Engwall's per-LSP estimator has one hidden layer (Sec. 4.2 of [[9]](#ref-9)), and Kello and Plaut's is described as single-layer by the target (Sec. 1) and by [[7]](#ref-7). Regression networks with three hidden layers already existed for EMA inversion [[4]](#ref-4). On the field's only shared condition, clean input, the GMM wins on phones (P < 10^-3) and listeners see no difference (P > 0.3), with 25,920 network parameters against 274,560 (Sec. 3.1.2). The noisy-input lead belongs to the test protocol and is judged under M12. Verdict: standard.

### M12 Evaluation: degraded articulatory input

**Usual approach:** None of the 13 earlier decoders in the setting checked (Appendix) scores degraded input; three drove an articulatory model through six EMA-derived parameters [[10]](#ref-10) without testing quality against parameter count. The paper adds low-pass white noise to test input and feeds PCA- or DAE-reduced-then-recovered input of 12 down to 1 dimension (Sec. 2.4).

**State of the art:** The nearest later step, from 2019, lies outside this setting: Anumanchipalli et al. trained the articulation-to-acoustics stage on kinematics decoded from ECoG [[11]](#ref-11) [later], the noise-aware training this paper lacks; it measures a different quantity.

Under noise the network was better across SNRs (P < 10^-4); the GMM needs SNR above 20 to stay above 60% phone accuracy, the network only above 10 (Sec. 3.3, Fig. 4). With DAE reduction 7 dimensions keep both mappings above 60%, PCA needs 9 (Sec. 3.2). Reduced input with noise still gives 53.86% listener identification, above the full noisy GMM (P = 0.01) and level with clean reduced input (P > 0.2; Sec. 3.3). The mapping still receives 12 recovered coordinates (Sec. 2.4.2), so the test shows what a 7-unit bottleneck preserves, not that 7 controllable degrees of freedom suffice. Verdict: ahead, a first demonstration repeated over both mappings, 5 folds and full sweeps.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read corpus, one speaker | Overt speech, parallel audio | – | standard |
| M02 Training-only supervision | 20 mel-cepstra as regression targets | Paired-audio regression | – | standard |
| M03 Training and adaptation | Speaker-dependent, 4 of 5 random folds | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt speech | Overt articulation | – | standard |
| M05 Sensors | 2D EMA, 6 coils, 12 coordinates | Point tracking or imaging | – | standard |
| M06 Processing and decoding | Network, 3 hidden layers | Parallel-data mapping, GMM most frequent (17) | 18.5% listener WER, EMA plus F0 [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | MLSA, constant or null pitch | Vocoder output | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Intended phone or item | Intended item | – | standard |
| M12 Evaluation | Noise and reduced-input sweeps | Clean input only (13) | Acoustic stage trained on decoded kinematics, ECoG [[11]](#ref-11) | ahead |
| M13 Device and cost | Offline; no timing | Offline | – | not reported |

## Where the claims outrun the evidence

- "More robust to noise" (Sec. 4) holds for independent white noise added only at test to mappings trained on clean data. The GMM commits to one Viterbi mixture sequence (Sec. 2.2) and predicts other acoustic targets than the network (Sec. 2.1); model family is not separated from these choices.
- Vowels, VCVs and CVC words were recorded twice and shuffled at random into folds whose unit is not stated (Sec. 2.1, 2.5.1); each repeated item's twin may sit in training, which would raise both systems' absolute scores.
- Both model sizes were chosen on the reported cross-validation results, with no separate validation set (Sec. 3.1.1, 3.1.2).
- Listener scores are closed choices among 10 vowels or 10 consonants plus an unintelligible option, chance at most 10%<!--calc--> (Sec. 2.5.3), not open transcription.
- "Compatible with real time applications" (Sec. 4) has no runtime figure.

## What the field needs next

- M12: input noise correlated in time and across channels like real decoding errors, or neurally decoded input.
- M06: noise-augmented training for both GMM and network, with matched output targets.
- M12: synthesis driven directly by the 7-dimensional code, under a user's closed-loop control.

## Questions for the authors

- Was the fold shuffle by frame, utterance or item, and did both repetitions of an item stay in one fold?
- Was the HMM phone decoder trained only on training-fold utterances?
- In the reduced condition, was noise added to the 12 coordinates or to the 7-unit code?
- What is the per-frame inference time?

## Appendix: literature search

Setting for both topics: decoders that synthesize speech audio or acoustic synthesis parameters from measured articulatory signals (EMA, PMA, ultrasound with or without lip video, surface EMG); inversion, talking heads, recognisers, body-conducted acoustic input, synthesizers driven by targets, corpora and reviews excluded; versions merged by title. Prior = first public before 2014-03; [concurrent] 2014-03 to 2015-03.

- **M06 / articulatory-to-acoustic-mapping-family.** Inclusion rule: decoders in the setting, classified by mapping family; the decoders the target cites and those named in the reference list of [[7]](#ref-7) are included. Counts: 7,345 slot-filled unique studies; 140 unique studies by keyword match, all years. Dated population: 21 prior unique studies, 13 in the collection and 8 known from citing works (Toda, Black and Tokuda 2004 and 2008; Kello and Plaut 2004; Denby and Stone 2004; Denby et al. 2006; Nakamura et al. 2006; Felps, Geng and Gutierrez-Osuna 2012; Aryal and Gutierrez-Osuna 2013); every candidate carries an include or exclude decision. Mapping families: GMM or HMM regression 6, lookup or unit selection 5, network 4 (one hidden layer in the one read; layer count not stated for the two Denby studies), linear 1, unclassified 1, model-based synthesizer 4; data-driven mapping 17 of 21 (confirmed for the 13 in the collection). Priors with a co-author of the target (Hueber): 4. [Concurrent]: Berry et al. 2014, Tobing et al. 2014, Zahner et al. 2014, Aryal and Gutierrez-Osuna 2014 and 2015. Cross-direction precedent excluded as inversion: [[4]](#ref-4). Cited but outside the setting: Guenther et al. 2009, Wee et al. 2010, Lo and Ching 1996, Silva 1998. Read: [[9]](#ref-9), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[4]](#ref-4), [[3]](#ref-3), [[8]](#ref-8). Known-item recall 1.0.
- **M12 / degraded-articulatory-input-test.** Inclusion rule: studies in the setting that test synthesis when the articulatory input is degraded at test time (added noise, fewer sensors or parameters, reduced control space); audio noise, PCA used only for features and models with a parameter count fixed by construction excluded. Counts: 6,960 slot-filled unique studies; 77 unique studies by keyword match, all years. Degraded-input test 0 of the 13 prior studies in the collection (confirmed); the 8 others are not described as testing it; fixed six-parameter model control from EMA 3 of 21. A main-text keyword search over all studies with text for noise or perturbation added to articulatory, EMA, EMG, sensor or ultrasound input matches only the target and its second record; the recall sample holds 1 later study. Read: [[10]](#ref-10), [[6]](#ref-6), [[5]](#ref-5), [[11]](#ref-11). Known-item recall 0.5 (the ECoG seed lies outside the setting).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Bocquelet, F., Hueber, T., Girin, L., Badin, P., Yvert, B. “Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications.” *Proc. Interspeech 2014*, 2014, 2288–2292. doi:[10.21437/Interspeech.2014-449](https://doi.org/10.21437/Interspeech.2014-449). Target. [wiki: doi-10.21437-interspeech.2014-449](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2014-449/article.md) [wiki: isca-bocquelet14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet14_interspeech/article.md)
2. <a id="ref-2"></a>Toda, T., Black, A. W., Tokuda, K. “Statistical mapping between articulatory movements and acoustic spectrum using a Gaussian mixture model.” *Speech Communication*, 2008, 50(3), 215–227. doi:[10.1016/j.specom.2007.09.001](https://doi.org/10.1016/j.specom.2007.09.001).
3. <a id="ref-3"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Proc. Interspeech 2022*, 2022, 779–783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). [later] [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
4. <a id="ref-4"></a>Uria, B., Murray, I., Renals, S., Richmond, K. “Deep Architectures for Articulatory Inversion.” *Proc. Interspeech 2012*, 2012. doi:[10.21437/Interspeech.2012-263](https://doi.org/10.21437/Interspeech.2012-263). [wiki: isca-uria12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uria12_interspeech/article.md)
5. <a id="ref-5"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography using Voice Transformation Techniques.” *Proc. Interspeech 2009*, 2009, 652–655. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
6. <a id="ref-6"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593–596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md)
7. <a id="ref-7"></a>Aryal, S., Gutierrez-Osuna, R. “Data driven articulatory synthesis with deep neural networks.” *Computer Speech and Language*, 2016, 36, 260–273. doi:[10.1016/j.csl.2015.02.003](https://doi.org/10.1016/j.csl.2015.02.003). Available online 5 March 2015. [concurrent] [wiki: doi-10.1016-j.csl.2015.02.003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.02.003/article.md)
8. <a id="ref-8"></a>Liu, Y., Yu, B., Lin, D., Wu, P., Cho, C. J., Anumanchipalli, G. K. “Fast, High-Quality and Parameter-Efficient Articulatory Synthesis using Differentiable DSP.” *arXiv preprint*, 2024. arXiv:[2409.02451](https://arxiv.org/abs/2409.02451). [later] [wiki: arxiv-2409.02451](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.02451/article.md)
9. <a id="ref-9"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005, 1909–1912. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
10. <a id="ref-10"></a>Toutios, A., Narayanan, S. S. “Articulatory Synthesis of French Connected Speech from EMA Data.” *Proc. Interspeech 2013*, 2013, 2738–2742. doi:[10.21437/Interspeech.2013-628](https://doi.org/10.21437/Interspeech.2013-628). [wiki: isca-toutios13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toutios13_interspeech/article.md)
11. <a id="ref-11"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568, 493–498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md)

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
- [`components/M06/articulatory-to-acoustic-mapping-family.csv`](../../components/M06/articulatory-to-acoustic-mapping-family.csv): M06 topic "articulatory-to-acoustic-mapping-family", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/degraded-articulatory-input-test.csv`](../../components/M12/degraded-articulatory-input-test.csv): M12 topic "degraded-articulatory-input-test", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition](../across-speaker-articulatory-normalization-for-speaker-independent-silent-speech-recognition/) (2014). Speaker-independent tongue-and-lip tracking reached near speaker-dependent accuracy (95.90% on 12 phrases) with no earlier match on this task, but the speech was audible and the baseline unmatched.
- [Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome](../brain-computer-interface-with-language-model-electroencephalography-fusion-for-locked-in-syndrome/) (2014). Fusing an n-gram model was standard: 10 earlier spellers did, the group's 2012 RSVP Keyboard among them. No condition without the language model is tested; new is the size of the LIS cohort.
- [Decoding spectrotemporal features of overt and covert speech from the human cortex](../decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex/) (2014). Overt-trained ECoG decoding of covert reading, spectral outputs and the overt-recording covert reference are standard; DTW-aligned rest reaches r 0.30 vs covert 0.34.
- [Direct classification of all American English phonemes using signals from functional speech motor cortex](../direct-classification-of-all-american-english-phonemes-using-signals-from-functional-speech-motor-co/) (2014). Phoneme-onset events within words are ahead as a protocol; full-inventory classification predates it (Brumberg 2011); the 36% headline is consonants only, on hand-labelled onsets.
- [Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals](../joint-spatial-spectral-feature-space-clustering-for-speech-activity-detection-from-ecog-signals/) (2014). First ECoG detector scored against the timing of spoken speech (98.8%, one patient); the figure is a speech-window hit rate with no false-alarm rate, and every setting was picked on the scored folds.
- [Neural decoding of single vowels during covert articulation using electrocorticography](../neural-decoding-of-single-vowels-during-covert-articulation-using-electrocorticography/) (2014). Covert isolated-vowel decoding, per-electrode SVM maps and uncorrected tests are standard; the one robust Broca beta result contradicts the abstract.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
