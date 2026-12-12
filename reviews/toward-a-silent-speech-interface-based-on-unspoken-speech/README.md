# Toward a Silent Speech Interface Based on Unspoken Speech

Alejandro Antonio Torres García, Carlos Alberto Reyes García, Luis Villaseñor Pineda. Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2012), 370–373, 2012. [doi:10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Self-paced imagined pronunciation | Cued imagery trials |  | ● Standard (Same action at training and use.) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Per-subject classifiers | Per-subject classifiers |  | ● Standard (21 subjects, no transfer.) |
| M04 Use-time act | Five Spanish words, click-bounded windows | Cued imagined words or syllables |  | ● Standard (Presentation order unstated.) |
| M05 Sensing | 14-electrode wireless headset, 4 channels used | Research-grade wired amplifier | 3 of 8 | ▲ Ahead (No 14-channel or amplifier comparison.) |
| M06 Decoding | db2 wavelets; RF and bagged RF | No shared pipeline |  | ● Standard (Wavelet features used before (Porbadnigk 2009).) |
| M07 Runtime aids | None | None |  | – Not applicable (Isolated words.) |
| M08 Output | One of five word labels | Class label |  | ● Standard (Five-way output.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No feedback.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No correction.) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (No check of imagery content.) |
| M12 Evaluation | 10-fold accuracy vs 20% chance | Accuracy referenced to chance |  | ● Standard (No significance test; word order unstated.) |
| M13 Hardware & limits | Offline analysis | Offline |  | – Not applicable (Offline.) |

</details>

## Verdict

At publication the headline, about 40% for bagged random forests averaged over 21 subjects from the bars of Fig. 2<!--calc-->, on five imagined Spanish words with 10-fold cross-validation and 20% chance [[1]](#ref-1), sat below the 45.50% Porbadnigk et al. averaged over their block-presentation sessions (45.95% for the seven subjects the target cites), a level that fell to chance under interleaved orders [[2]](#ref-2); on the same Emotiv corpus later work reports 70% with all 14 channels and 83.34% after re-encoding the signals [[3]](#ref-3). The sensor (M05) is ahead by design: none of the three classifiable earlier decoders, and no earlier record in the collection, used a consumer wireless headset (Appendix). The decoder (M06) is standard: one more pipeline, not run against any earlier one on the same recordings (Sec. 3). The strongest confound is word order: the paper does not state it, a later description of the corpus says the words were recorded in blocks [[3]](#ref-3), and blocks are exactly the condition under which Porbadnigk et al.'s accuracy proved temporal artefact [[2]](#ref-2); zero-padded windows add word duration as a second route (Sec. 2.1–2.2). That the group-average accuracy above 20% reflects imagined pronunciation is unsupported.

## Against the field, component by component

### M05 Sensors: consumer wireless headset, four a-priori channels

**Usual approach:** the three earlier imagined-speech decoders with classifiable hardware used research-grade wired systems: 16 sensors in a shielded laboratory and a 64-channel NeuroScan [[4]](#ref-4), a 128-channel Geodesic net with an ANT amplifier [[5]](#ref-5), and 16 channels of a 128-position cap [[2]](#ref-2) (0 of 3 classified prior studies on a consumer headset, 5 unclassified, Appendix). The paper uses a 14-electrode wireless Emotiv kit at 128 Hz and keeps F7, FC5, T7 and P7 on anatomical grounds (Sec. 2, 2.1).

**State of the art:** for five imagined words on a consumer headset, 70% with all 14 channels and 83.34% after textification on the extended corpus of this paper (2016–2017, as reported in [[3]](#ref-3) [later]; evaluation protocol not given there).

None of the 163 records in the collection that name a consumer headset holds an imagined-speech decoder dated before this paper (Appendix), and the corpus, extended to 27 subjects, was reused by other groups [[6]](#ref-6). Verdict: ahead, by design: the earliest imagined-word decoder recorded on a consumer wireless headset (Appendix). Whether the headset captures imagery is untested: four channels are not compared with all 14, nor the headset with an amplifier on the same subjects (Sec. 2.1, Fig. 2).

### M06 Decoder: wavelet features and random-forest ensembles

**Usual approach:** before 2012 the three classifiable decoders match trial-averaged prototypes by least squares [[4]](#ref-4), classify Hilbert-spectrum features with linear discriminant analysis [[5]](#ref-5), or run hidden Markov models on dual-tree complex wavelet features [[2]](#ref-2) (Appendix); the paper uses six-level db2 wavelet coefficients with naive Bayes, SVM, random forest and bagged random forests (Sec. 2.3–2.5).

**State of the art:** 82.6% for the best BCI Competition 2020 Track 3 entry (2022) on held-out trials of five imagined words or phrases, 64 channels, random cue order with four consecutive repetitions per cue [[7]](#ref-7) [later].

Wavelet features were not new to the task [[2]](#ref-2). Four channels of 140 coefficients make 560 features (Sec. 2.4), not the 540 of the Table 2 caption, and after the 4–25 Hz band-pass (Sec. 2.2) the discarded detail band holds only filter residue<!--calc-->. Bagging a forest gains about 7 points over RF in Fig. 2, with tree counts not given, and its base classifier was chosen on three of the 21 scored subjects (Sec. 3.1)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Self-paced imagined pronunciation | Cued imagery trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-subject classifiers | Per-subject classifiers | – | standard |
| M04 Use-time action | Five Spanish words, click-bounded windows | Cued imagined words or syllables | – | standard |
| M05 Sensors | 14-electrode wireless headset, 4 channels used | Research-grade wired amplifier (3) | [[3]](#ref-3) (2019, reporting 2016–2017 work): 70% with 14 channels, 83.34% textified, five words, same corpus | ahead |
| M06 Processing and decoding | db2 wavelets; RF and bagged RF | No shared pipeline | [[7]](#ref-7) (2022): 82.6%, five imagined words or phrases, held-out trials, four repetitions per cue | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of five word labels | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | 10-fold accuracy vs 20% chance | Accuracy referenced to chance | – | standard |
| M13 Device and cost | Offline analysis | Offline | – | not applicable |

## Where the claims outrun the evidence

- Word order. Under block presentation Porbadnigk et al. reached 45.50%; short blocks of five gave 22.10% and sequential or random order gave chance [[2]](#ref-2). The paper calls its results "relatively comparable" to that work (Sec. 3.2) without stating its own order, while the extended corpus is described as "recorded in blocks, with 33 trials for each word" [[3]](#ref-3).
- Window length. Mouse markers delimit each instance (Sec. 2.1) and shorter windows are zero-padded to 256 samples (Sec. 2.2), so window length can enter the features; "seleccionar" has four syllables against three for the others and ranks first for Bagging-RF, though third for RF (Sec. 3.2, Fig. 3)<!--calc-->. No duration-only control is reported (Sec. 3).
- Chance. The paper states 20% without a test (Sec. 3.2); with at most 165 instances per subject the one-sided 5% binomial threshold is 26.1%<!--calc-->, so RF for S20 (about 22%) and Bagging-RF for S15 (about 24%) are not significantly above chance, though counted as above it (Fig. 2, Sec. 3.2)<!--calc-->. Earlier work tested this [[4]](#ref-4) [[5]](#ref-5).
- Contradiction. Sec. 3.2 calls F-measures above 0.4 "twice bigger than random"; Sec. 4 says "the average f-measure was below the percentages due to chance". The authors call the results preliminary (Abstract).

## What the field needs next

- M04 and M12: interleaved word order with fixed cue-locked windows, scored against duration-only baselines and per-subject binomial thresholds.
- M05: the same subjects on the headset and an amplifier, and all 14 channels against four.

## Questions for the authors

- Were the five words presented in blocks, in sequence or at random?
- How many instances per subject and word survived the 256-sample cut, and how long were windows per word?

## Appendix: literature search

- **M05 / imagined-speech-eeg-consumer-headset** (also used for M06). Inclusion rule: scalp-EEG decoders that classify imagined, unspoken, covert or inner speech into a closed set of words, syllables or vowels, first public before 2011-08 (prior; target first public 2012-02, [concurrent] 2011-08 to 2012-08, [later] after); taken from this topic's keyword population plus the target and every imagined-speech decoder the target cites; reviews, perception-only decoding, MEG-only and intracranial recordings excluded; versions and theses reporting the same experiment merged. Collection counts: 7,329 unique studies with the slot filled; 167 unique studies (256 records) from the topic keyword pattern, each given a decision: 1 prior (Deng 2010), 166 [later]. Added by identifier: the target and Suppes 1997 (both missed by the pattern). Added without a record in the collection: Porbadnigk et al. 2009 with the 2008 thesis it reports, Wester 2006 (thesis), DaSalla et al. 2009 [[8]](#ref-8), D'Zmura et al. 2009 [[9]](#ref-9), Brigham and Kumar 2010 [[10]](#ref-10), and Calliess 2006 (thesis, cited by Porbadnigk et al. as earlier unspoken-speech recognition). Same-group search (authors' names in the collection and the target's reference list): no earlier imagined-speech decoder by the authors before 2012-02. Population: 8 prior, 0 [concurrent]. Design counts, M05 (confirmed): research-grade wired amplifier 3 of 3 classified, consumer or wireless headset 0 of 3 classified, unclassified 5 (no text in the collection). Design counts, M06 (3 classified): trial-averaged prototypes 1, Hilbert-spectrum LDA 1, dual-tree complex wavelet features with LDA and HMM 1, wavelet features with tree ensembles 0; unclassified 5. Usual design: research-grade wired amplifier, 3 of 3 classified. Absence check: 163 records in the whole collection name Emotiv, EPOC, NeuroSky, MindWave, OpenBCI or Muse in their text; the 9 dated before 2013 are the target, one 2010 review of BCI and assistive technology and 7 audiovisual speech papers; the earliest later imagined-speech records naming a consumer headset date from 2018 and 2019 [[6]](#ref-6) [[3]](#ref-3). Known-item recall 0.33 for this review's seeds (1 of 3: Deng 2010 found; the target and Suppes 1997 added by identifier); the topic table's stored recall is 0.5. Read in full or at the matching passage: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), [[7]](#ref-7), [[11]](#ref-11), [[3]](#ref-3), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Torres García, A. A., Reyes García, C. A., Villaseñor Pineda, L. “Toward a Silent Speech Interface Based on Unspoken Speech.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2012)*, 2012, 370–373. doi:[10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373). Target; SciTePress proceedings, BIOSIGNALS 2012. [wiki: doi-10.5220-0003769603700373](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003769603700373/article.md)
2. <a id="ref-2"></a>Porbadnigk, A., Wester, M., Calliess, J., Schultz, T. “EEG-based speech recognition: Impact of temporal effects.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2009)*, 2009, 376–381. doi:[10.5220/0001554303760381](https://doi.org/10.5220/0001554303760381). Prior; reports the five-word experiment of Porbadnigk's 2008 thesis cited by the target; block, sequential and random presentation.
3. <a id="ref-3"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <http://etheses.whiterose.ac.uk/24588/> Later; describes the extended five-word Emotiv corpus and results reported on it. [later] [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
4. <a id="ref-4"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965–14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; cited by the target. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
5. <a id="ref-5"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods) [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
6. <a id="ref-6"></a>Moctezuma, L. A., Molinas, M. “EEG-based Subjects Identification based on Biometrics of Imagined Speech using EMD.” *arXiv preprint*, 2018. arXiv:[1809.06697](https://arxiv.org/abs/1809.06697). Later; uses the extended 27-subject Emotiv corpus of five Spanish words. [later] [wiki: arxiv-1809.06697](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.06697/article.md)
7. <a id="ref-7"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Later; Track 3 five-class imagined speech, released test trials. [later] [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md)
8. <a id="ref-8"></a>DaSalla, C. S., Kambara, H., Sato, M., Koike, Y. “Single-trial classification of vowel speech imagery using common spatial patterns.” *Neural Networks*, 2009, 22(9), 1334–1339. doi:[10.1016/j.neunet.2009.05.008](https://doi.org/10.1016/j.neunet.2009.05.008). Prior; cited by the target in its i-CREATe 2009 version; no text in the collection, unclassified.
9. <a id="ref-9"></a>D'Zmura, M., Deng, S., Lappas, T., Thorpe, S., Srinivasan, R. “Toward EEG Sensing of Imagined Speech.” *Human-Computer Interaction. New Trends (HCI International 2009), LNCS*, 2009, 40–48. doi:[10.1007/978-3-642-02574-7_5](https://doi.org/10.1007/978-3-642-02574-7_5). Prior; cited by the target; no text in the collection, unclassified.
10. <a id="ref-10"></a>Brigham, K., Kumar, B. V. K. V. “Imagined Speech Classification with EEG Signals for Silent Communication: A Preliminary Investigation into Synthetic Telepathy.” *2010 4th International Conference on Bioinformatics and Biomedical Engineering (iCBBE)*, 2010, 1–4. doi:[10.1109/ICBBE.2010.5515807](https://doi.org/10.1109/ICBBE.2010.5515807). Prior; cited by the target; no text in the collection, unclassified.
11. <a id="ref-11"></a>Adedotun, H., Akah, P., Ali, N. O. “A Lightweight Real-Time EEG-Based Brain-Computer Interface for Imagined Speech-Controlled Robotics via Machine Learning.” *Emerging Science Innovation*, 2026, 6, 32–49. doi:[10.46604/emsi.2026.15979](https://doi.org/10.46604/emsi.2026.15979). Later; 14-channel Emotiv Epoc X, random 80/20 split. [later] [wiki: emsi-15979-lightweight](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/emsi-15979-lightweight/article.md)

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
- [`components/M05/imagined-speech-eeg-consumer-headset.csv`](../../components/M05/imagined-speech-eeg-consumer-headset.csv): M05 topic "imagined-speech-eeg-consumer-headset", every candidate paper with its decision (7329 slot-filled, 167 pattern match, usual design in 61, 2 read in full)


## More reviews in Other sensors

- [Structured neuronal encoding and decoding of human speech features](../structured-neuronal-encoding-and-decoding-of-human-speech-features/) (2012). Single units from STG and rAC/MOF and a sparse linear decoder are standard; the 93% vowel accuracy pools 606 units over 11 patients, behind per-patient decoding.
- [Multimodal Deep Learning](../multimodal-deep-learning/) (2011). Best visual-only AVLetters result when published (64.4% vs 58.85%), now well behind (81.85%); the lead comes from audio used only in training, with extra unlabeled data.
- [Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach](../conversion-from-facial-myoelectric-signals-to-speech-a-unit-selection-approach/) (2014). Level with the group's earlier Gaussian mapping on two shared sessions (5.75/5.19 vs 5.92/5.6 dB), on 20 and 13 utterances that also set the unit settings; claimed naturalness gain unmeasured.
- [Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study](../real-time-control-of-a-dnn-based-articulatory-synthesizer-for-silent-speech-conversion-a-pilot-study/) (2015). First real-time frame-by-frame conversion of silent articulator motion into audible speech (one speaker, 56.8% of phones vs 78.8% offline); the claimed benefit of feedback is never tested.
- [Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory](../articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory/) (2018). No matched benchmark at the time: 30.1% listener WER from EMA alone on the full mngu0 split; predicting F0 and voicing from articulation predates it, and its superiority claims rest on other data.
- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
