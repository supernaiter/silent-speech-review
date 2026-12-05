# Neural decoding of single vowels during covert articulation using electrocorticography

Ikeda, Shibata, Nakano, Okada, Tsuyuguchi, Ikeda, Kato. Frontiers in Human Neuroscience 8:125, 2014. [doi:10.3389/fnhum.2014.00125](https://doi.org/10.3389/fnhum.2014.00125)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Same cued covert run as test | No separate training-time action |  | ● Standard (Unchanged.) |
| M02 Teacher signal | None; labels from displayed vowel | No training-only signal |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Per-subject SVM; z-scores from training trials | Per-subject training |  | ● Standard (Normalization kept inside training folds (Sec. 2.4).) |
| M04 Use-time act | One covert vowel per trial, 3 vowels, no rest or overt trials | Overt or attempted production; covert in 2 of 7 | 5 of 7 | ● Standard (Covert isolated vowels screened before on ECoG [@leuthardt2011using]; no control condition (Sec. 5).) |
| M05 Sensing | Clinical grids, 10 mm, 170 electrodes, 4 patients | Clinical ECoG grids |  | ● Standard (Unchanged; electrode count only in Fig. 1.) |
| M06 Decoding | Linear SVM per electrode and band, FFT power | Per-electrode decoding, best location (covert priors) | 2 of 2 | ● Standard (Mapping design of Pei 2011; no joint decoder.) |
| M07 Runtime aids | None; closed three-class set | No LM, closed set |  | ● Standard (Unchanged.) |
| M08 Output | Vowel class /a/, /i/, /u/ | Class label |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Offline study |  | – Not applicable (Offline mapping study.) |
| M10 Correction | None (offline) | Offline study |  | – Not applicable (Offline mapping study.) |
| M11 Eval reference | Displayed letter as label; no EMG or timing check | Prompt-defined labels |  | ● Standard (Covert articulation not verified (Sec. 2.2).) |
| M12 Evaluation | 15-fold CV, p<0.05 per electrode, uncorrected over 170 electrodes and 4 bands | Uncorrected per-site threshold | 4 of 7 | ● Standard (Usual approach (4 of 7, all ECoG priors); 22 hits vs 34 expected; one Broca beta result survives correction (inference).) |
| M13 Hardware & limits | Bedside clinical ECoG, offline, no code | Offline clinical recording |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper [[1]](#ref-1) maps cortex by decoding. Its use-time action (M04), covert articulation of three isolated vowels on clinical ECoG, is standard: covert isolated vowels had been screened against rest on ECoG [[2]](#ref-2), a precedent the authors cite (Sec. 1). Its decoder (M06), one linear SVM per electrode and band, and its uncorrected per-electrode tests (M12) are standard for its time [[3]](#ref-3). The uncorrected tests carry the maps: 22 significant results from about 680 tests at p<0.05 do not exceed the 34 expected by chance, and only beta-band electrode 26 over Broca's area in Subject 4 survives a family-wise correction (inference; Fig. 1, Table 5). That survivor, which the authors themselves read as vowel information in Broca's area (Sec. 4), contradicts the abstract's claim that Broca's area does not process single vowels.

## Against the field, component by component

### M04 Use-time action: isolated covert vowels, no control condition

**Usual approach:** of 7 intracranial speech decoders first public before 2013-09, 5 decode overt or attempted production and 2 covert production (Appendix): vowels in covert words with an overt condition [[3]](#ref-3), and covert 'oo', 'ah', 'eh', 'ee' with rest and overt screening [[2]](#ref-2). The target has one covert vowel per trial, 90 trials per subject, no rest or overt trials (Sec. 2.2).

**State of the art:** Zhao et al. (2026) [later] decode imagined syllables from high-density ECoG in nine participants with checks of silence, median 80.4% for six or eight classes (chance 16.7% or 12.5%) [[4]](#ref-4); the target's best single electrode reaches 46.7% against 33.3% (Table 3), a mapping statistic, not a decoder.

The authors also credit EEG vowel imagery [[5]](#ref-5) and claim only localization (Sec. 1). What it adds, cross-validated classification among covert isolated vowels (0 of 7 priors, Appendix), comes without a control condition, as the authors concede (Sec. 5). Cue letters differ per class; a decoding window free of visual information is, as the authors say, an assumption (Sec. 5). Repetition: four subjects. Verdict: standard.

### M06 Decoding: one linear SVM per electrode and band

**Usual approach:** single- and multi-electrode decoding are each mentioned in 2 of 7 priors (pattern match); for covert speech, both priors analyse one electrode at a time and report the best location (2 of 2, confirmed, Appendix) [[3]](#ref-3), [[2]](#ref-2). The target keeps this with a linear SVM on band power (Sec. 2.4, 2.5, 4).

**State of the art:** joint input from encoding electrodes into a ResNet-34, 80.4% median in 2026 [[4]](#ref-4) [later]; the target reports no multi-electrode accuracy.

The authors report significant Broca's-area electrodes in alpha and beta, including the paper's best accuracy, 55.6% at electrode 26 of Subject 4, and conclude in Sec. 4 that Broca's area carries covert vowel information (Table 5). Right amygdala and hippocampus electrodes (47.8%, 50.0%) go undiscussed (Sec. 4). Verdict: standard.

### M12 Evaluation: per-electrode tests without correction

**Usual approach:** an uncorrected per-site or best-site threshold, 4 of 7 priors and all three ECoG priors, classification on reading (Appendix), as in Pei's bootstrap at the best location [[3]](#ref-3). The target tests each of 170 electrodes (Fig. 1) at p<0.05 in four bands (Sec. 2.5).

**State of the art:** Zhao et al. (2026) [later] select electrodes with Benjamini–Hochberg correction and set chance with shuffled-label models [[4]](#ref-4).

The best prior practice is false-discovery-rate control over units and vowels [[6]](#ref-6); Bonferroni over phoneme classes [[7]](#ref-7) corrects classes, not electrodes. For the target, 680 tests at 0.05 give about 34 false positives against 22 reported; seven of nine high-gamma hits sit at 42.2%, the lowest passing count, while 50 of 90 at Broca's electrode 26 gives p near 4e-6, below 0.05/680 (inference). Fold stratification is not stated (Sec. 2.5). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Same cued covert run as test | No separate training-time action | – | standard |
| M02 Training-only supervision | None; labels from displayed vowel | No training-only signal | – | standard |
| M03 Training and adaptation | Per-subject SVM; z-scores from training trials | Per-subject training | – | standard |
| M04 Use-time action | One covert vowel per trial, 3 vowels, no rest or overt trials | Overt or attempted production; covert in 2 of 7 (pattern match 5) | [[4]](#ref-4) (2026): 80.4% median imagined syllables, 6 or 8 classes, HD-ECoG | standard |
| M05 Sensors | Clinical grids, 10 mm, 170 electrodes, 4 patients | Clinical ECoG grids | – | standard |
| M06 Processing and decoding | Linear SVM per electrode and band, FFT power | Per-electrode decoding, best location (covert priors) (confirmed 2) | [[4]](#ref-4) (2026): multi-electrode, 80.4% | standard |
| M07 Lexicon and LM | None; closed three-class set | No LM, closed set | – | standard |
| M08 Output | Vowel class /a/, /i/, /u/ | Class label | – | standard |
| M09 Confirmation | None (offline) | Offline study | – | not applicable |
| M10 Correction | None (offline) | Offline study | – | not applicable |
| M11 Reference construction | Displayed letter as label; no EMG or timing check | Prompt-defined labels | – | standard |
| M12 Evaluation | 15-fold CV, p<0.05 per electrode, uncorrected over 170 electrodes and 4 bands | Uncorrected per-site threshold (confirmed 4) | [[4]](#ref-4) (2026): Benjamini-Hochberg electrode selection | standard |
| M13 Device and cost | Bedside clinical ECoG, offline, no code | Offline clinical recording | – | standard |

## Where the claims outrun the evidence

- The abstract's "no electrodes over Broca's area showed significant decoding accuracies" holds for high gamma only, five electrodes in two subjects, best 40.0% with p 0.09 (Table 4); Sec. 4 and Table 5 report significant Broca's-area electrodes in alpha and beta, yet the abstract and Sec. 5 conclude against single-vowel processing there.
- Pei's Broca's-area result is from the overt task; covert words gave small temporal and frontal foci [[3]](#ref-3). The contrast confounds isolated versus embedded with covert versus overt (Sec. 5 concedes a within-subject test is needed).
- "Decoding individual vowels within words ... may be more difficult" (Sec. 4): chance-normalised best-location accuracy is 0.167 for Pei's 37.5% over four classes [[3]](#ref-3) and 0.158 for the target's mean per-subject best of 43.9% over three (inference).
- The reference list gives the DaSalla 2009 entry the DOI of Crone 1998 [[5]](#ref-5).

## What the field needs next

- M12: decoding maps with false-discovery-rate control over electrodes and bands [[4]](#ref-4).
- M04: isolated and within-word vowels in the same patients, with rest and EMG.
- M06: a joint decoder against the best single electrode.

## Questions for the authors

- Were folds stratified by vowel, and with which seed?
- Was covert articulation confirmed by EMG or video?

## Appendix: literature search

- **M04 / intracranial-covert-isolated-vowel-task.** Inclusion rule: ledger text names an intracranial signal and a speech term; population: human intracranial decoders of produced, attempted or imagined speech, hand-screened, versions merged, first public before 2013-09; design of interest: production mode (overt, attempted, covert), isolated vowels versus words, and rest or overt conditions; attempted speech by paralysed participants counts as attempted. Ledger counts: slot-filled 5,595; pattern match 618 unique studies. Prior population: 7 decoders (Guenther 2009, Kellis 2010, Brumberg 2011, Leuthardt 2011, Pei 2011, Tankus 2012, Matthews 2012 thesis); [concurrent] Mugler 2014, Martin 2014, Bouchard 2014; Kanas 2014 date unresolved. Design counts: overt or attempted production only 5 (pattern match); covert production 2, covert isolated vowels 1, cross-validated classification among covert isolated vowels 0, rest condition with covert trials 1, overt condition on the same items 2 (confirmed). Outside the ledger: cross-signal precedent cited by the target, [[5]](#ref-5); Blakely et al. 2008 (EMBC, overt phonemes on ECoG grids), cited by Leuthardt 2011, would add one overt decoder. Earlier papers by the same group in the ledger: 0. All years, full-text mentions over 618: covert production 248, rest or control condition 77, isolated vowels 46. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4). Known-item recall 1.0.
- **M06 / intracranial-speech-unit-classification** (published table, reused). Inclusion rule: ledger text names an intracranial signal with phonemes, vowels, consonants or syllables; design of interest: decoding from each electrode separately versus several electrodes jointly. Ledger counts: slot-filled 7,345; pattern match 101 unique studies; published usual approach multi-electrode decoding 2 of 3 studies before 2011. Population above: single-electrode decoding mentioned in 2 of 7, multi-electrode decoding in 2 of 7 (pattern match); per-electrode analysis in 2 of 2 covert priors (confirmed). Read in full: [[3]](#ref-3), [[6]](#ref-6), [[4]](#ref-4). Known-item recall 0.33.
- **M12 / intracranial-electrode-wise-significance-correction.** Inclusion rule: same pattern and population; design of interest: correction for multiple comparisons when decoding or tuning significance is tested across many electrodes, units or classes; a correction discussed and declined counts as uncorrected. Ledger counts: slot-filled 6,960; pattern match 618 unique studies. Population above, hand classification: correction applied 3 of 7 (Brumberg 2011 over phoneme classes and Tankus 2012 over units and vowels, both read; Matthews 2012 thesis per unit, same participant as Brumberg 2011, statistics section only), uncorrected 4 of 7 (Leuthardt 2011 and Pei 2011, read; Kellis 2010; Guenther 2009, correction quantified, not applied); full-text mention of a correction 5 of 7 (pattern match). All years, full-text mentions over 618: multiple-comparison correction 266, permutation or shuffle null 275, binomial or theoretical chance 50. Read in full: [[7]](#ref-7), [[6]](#ref-6), [[3]](#ref-3), [[4]](#ref-4). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ikeda, S., Shibata, T., Nakano, N., Okada, R., Tsuyuguchi, N., Ikeda, K., et al. “Neural decoding of single vowels during covert articulation using electrocorticography.” *Frontiers in Human Neuroscience*, 2014, 8, 125. doi:[10.3389/fnhum.2014.00125](https://doi.org/10.3389/fnhum.2014.00125). Target. Published article (PMC3945950). [wiki: pmc-3945950-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3945950-covertvowel/article.md) [wiki: pmc-3945950-covertvowl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3945950-covertvowl/article.md) [wiki: doi-10.3389-fnhum.2014.00125](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2014.00125/article.md)
2. <a id="ref-2"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain-computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). Prior; deciding prior for M04 and M06 (covert isolated vowels against rest on ECoG). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md) [wiki: pmc-3701859-ecognetwork](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3701859-ecognetwork/article.md)
3. <a id="ref-3"></a>Pei, X., Barbour, D. L., Leuthardt, E. C., Schalk, G. “Decoding vowels and consonants in spoken and imagined words using electrocorticographic signals in humans.” *Journal of Neural Engineering*, 2011, 8(4), 046028. doi:[10.1088/1741-2560/8/4/046028](https://doi.org/10.1088/1741-2560/8/4/046028). Prior; deciding prior for M04, M06 and M12 (covert vowels in words, per-electrode decoding). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h) [wiki: doi-10.1088-1741-2560-8-4-046028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-4-046028/article.md) [wiki: pmc-3772685-vowelcons](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3772685-vowelcons/article.md)
4. <a id="ref-4"></a>Zhao, Z., Wang, Z., Liu, Y., Qian, Y., Yin, Y., Gao, X., et al. “A neural architecture for imagined and overt speech motor dynamics.” *Nature Neuroscience*, 2026. doi:[10.1038/s41593-026-02456-0](https://doi.org/10.1038/s41593-026-02456-0). State of the art for M04, M06 and M12. [later] [wiki: natneuro-02456-motordyn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/natneuro-02456-motordyn/article.md)
5. <a id="ref-5"></a>DaSalla, C. S., Kambara, H., Sato, M., Koike, Y. “Single-trial classification of vowel speech imagery using common spatial patterns.” *Neural Networks*, 2009, 22(9), 1334-1339. doi:[10.1016/j.neunet.2009.05.008](https://doi.org/10.1016/j.neunet.2009.05.008). Prior; scalp EEG classification of imagined vowels, cited by the target (Sec. 1).
6. <a id="ref-6"></a>Tankus, A., Fried, I., Shoham, S. “Structured neuronal encoding and decoding of human speech features.” *Nature Communications*, 2012, 3, 1015. doi:[10.1038/ncomms1995](https://doi.org/10.1038/ncomms1995). Prior; best practice for M12 (false-discovery-rate control over units and vowels); overt isolated vowels. [wiki: doi-10.1038-ncomms1995](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-ncomms1995/article.md)
7. <a id="ref-7"></a>Brumberg, J. S., Wright, E. J., Andreasen, D. S., Guenther, F. H., Kennedy, P. R. “Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex.” *Frontiers in Neuroscience*, 2011, 5, 65. doi:[10.3389/fnins.2011.00065](https://doi.org/10.3389/fnins.2011.00065). Prior; M12 (Bonferroni-corrected binomial tests per phoneme); attempted speech, one locked-in participant. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i) [wiki: doi-10.3389-fnins.2011.00065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2011.00065/article.md) [wiki: pmc-3096823-phonintent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phonintent/article.md) [wiki: pmc-3096823-phoneme-intracortical](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phoneme-intracortical/article.md)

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
- [`components/M04/intracranial-covert-isolated-vowel-task.csv`](../../components/M04/intracranial-covert-isolated-vowel-task.csv): M04 topic "intracranial-covert-isolated-vowel-task", every candidate paper with its decision (5595 slot-filled, 618 pattern match, usual design in 5, 3 read in full)
- [`components/M06/intracranial-speech-unit-classification.csv`](../../components/M06/intracranial-speech-unit-classification.csv): M06 topic "intracranial-speech-unit-classification", every candidate paper with its decision (7345 slot-filled, 101 pattern match, usual design in 2, 3 read in full)
- [`components/M12/intracranial-electrode-wise-significance-correction.csv`](../../components/M12/intracranial-electrode-wise-significance-correction.csv): M12 topic "intracranial-electrode-wise-significance-correction", every candidate paper with its decision (6960 slot-filled, 618 pattern match, usual design in 4, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Decoding spectrotemporal features of overt and covert speech from the human cortex](../decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex/) (2014). Overt-trained ECoG decoding of covert reading (M04), spectral outputs (M08) and the overt-recording covert reference (M11) are standard; DTW-aligned rest reaches r 0.30 vs covert 0.34.
- [Direct classification of all American English phonemes using signals from functional speech motor cortex](../direct-classification-of-all-american-english-phonemes-using-signals-from-functional-speech-motor-co/) (2014). Phoneme-onset events within words (M06) are ahead as a protocol; full-inventory classification predates it (Brumberg 2011); the 36% headline is consonants only, on hand-labelled onsets.
- [Brain-to-text: decoding spoken phrases from phone representations in the brain](../brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain/) (2015). Phone-model decoder (M06) is the EMG recognizer moved to ECoG: standard. 25% WER uses per-phrase dictionaries holding the spoken words (M07); the time-shift null (M12) is sound.
- [Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS](../fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als/) (2016). Skin-closed ECoG implant used at home without investigators (M13): standard, one user, skin-closed telemetry predates it; main-text 89% spelling accuracy pools inactive steps, no chance level.
- [Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity](../neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human/) (2016). ASR decoding (M06) and phoneme LM (M07) on heard-speech ECoG: standard, with ECoG precedents of 2015. Electrodes chosen on the test set (M12); LM effect not isolated from smoothing.
- [Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces](../real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces/) (2016). Closed-loop EMA synthesis (M06) and linear speaker calibration (M03) extend the authors' uncited one-speaker 2015 pilot to four speakers; closed-loop output is scored only by forced choice (M12).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
