# Exploratory methods for high-performance EEG speech decoding

Lindy Comstock, Claudia Lainscsek, Vinícius R. Carvalho, Eduardo M. A. M. Mendes, Aria Fallah, Terrence J. Sejnowski. bioRxiv preprint, 2021. [doi:10.1101/2021.11.16.468876](https://doi.org/10.1101/2021.11.16.468876)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Heard CV syllables, button-press identification | Passive or attentive listening |  | ● Standard (–) |
| M02 Teacher signal | Consonant labels | Stimulus labels |  | ● Standard (–) |
| M03 Train / calibrate | Per-participant models; generalized model picks the channel per participant | Test listener's own trials |  | ● Standard (Test participants inside the selection.) |
| M04 Use-time act | Listening with TMS or catch trials, offline | Listening, offline |  | ● Standard (–) |
| M05 Sensing | Two TMS pulses (lip or tongue area) or none; 61 EEG channels | Listening only, no stimulation | 14 of 14 | ● Standard (New (0 of 14 prior); benefit not shown.) |
| M06 Decoding | DDA coefficients per channel, one-against-all | Linear signal features (templates or ERP/spectral features) | 14 of 14 | ● Standard (No same-trial feature comparison.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed set of four.) |
| M08 Output | Consonant label | Class label |  | ● Standard (Four classes.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline analysis.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline analysis.) |
| M11 Eval reference | Presented consonant | Stimulus identity |  | ● Standard (–) |
| M12 Evaluation | In-sample first analysis; best channel and condition reported; no chance test | Selection inside training data, held-out test trials |  | ▼ Behind (Three read priors hold out test data.) |
| M13 Hardware & limits | Speed claimed, no runtime | Offline analysis |  | ✕ Not reported (No runtime for a speed claim (Sec. IV).) |

</details>

## Verdict

No earlier study shares the paper's measure: its 70-100% per-consonant accuracy on four heard consonants is the best of three conditions per phoneme [[1]](#ref-1), while the closest earlier single-trial decoder of heard speech sounds (two vowels by two talkers) reached a one-against-all AUC of 0.729 on held-out trials [[2]](#ref-2), and no later result matches the task [[3]](#ref-3). Recording under TMS (M05) is new among 14 earlier heard-speech decoders (Appendix) but standard: later tests find weak to moderate [[4]](#ref-4) or no significant [[5]](#ref-5) TMS effects. The delay differential analysis features (M06) are standard; the same rerun puts them level with ERP features [[5]](#ref-5). Evaluation (M12) is behind: the first analysis is scored on its own selection data, which undoes the "essentially perfect classification" of Sec. V, and the leave-out headline is reported without a chance test. The claimed lead over imagined-speech EEG (20%-54%) and intracranial decoding (47%) compares tasks of different size and kind.

## Against the field, component by component

### M05 Measurement: TMS during the decoded recording

**Usual approach:** all 14 earlier closed-set decoders of heard speech from scalp EEG or MEG record during plain listening (Appendix) [[6]](#ref-6), [[2]](#ref-2); the paper fires two pulses over the lip or tongue motor area before each consonant.

**State of the art:** two later tests: the group's 2024 study of the 2019 and 2021 cohorts, with weak to moderate Bayesian evidence [[4]](#ref-4) [later], and a 2026 rerun on the released data with no significant effect of TMS condition [[5]](#ref-5) [later].

New (0 of 14, Appendix) but not shown to help, M05 is standard. The authors themselves "cannot state with certainty whether the hypotheses regarding TMS target/phoneme pairs are upheld" (Section V), and the sham condition "also performs well in select participants"; the conclusion's "good evidence" for more uniform responses rests on Fig. 6 without a test.

### M06 Decoding: delay differential analysis features

**Usual approach:** the 14 earlier studies use linear signal features, waveform or phase templates in 7 and ERP or spectral features with a trained classifier in 7, and nonlinear dynamical features in none (Appendix); the paper classifies per-channel coefficients and fit error of a three-term delay model, one-against-all.

**State of the art:** on the released data of this paradigm, an 11-class leave-one-subject-out task gives real-word WER 0.671 with ERP features and 0.688 with DDA [[5]](#ref-5) [later]; the group's 2024 imagined-speech study tests DDA against deep networks outside heard speech [[7]](#ref-7) [later].

Sparsity, noise insensitivity and speed (Section IV) are argued, not measured: no same-split feature baseline, no runtime. M06 is standard.

### M12 Evaluation: selection and test data

**Usual approach:** the three earlier heard-speech decoders read for this point select inside the training data and score held-out data: tuning within the training set and testing on the next 50 trials per stimulus [[2]](#ref-2), nested cross-validation excluding the test participant [[6]](#ref-6), prediction on unseen test data [[8]](#ref-8).

**State of the art:** no later result matches the task; a 2026 leakage-audited rerun on this experiment's control trials gets 21.474% for five vowels across listeners, chance 20% [[3]](#ref-3) [later].

The first analysis "identified the optimal model using cross-validation and tested this model on all available data" (Section V), so the 100% cells of Fig. 3 and the claim of "essentially perfect classification" are in-sample. The individual leave-out models select on 5 trials of one channel plus 5 of a neighbour and test each channel separately; generalized models select on 10 trials per condition across channels and subjects, without stating on which trials each participant's channel was picked (Section V). The headline then takes the best of three conditions per phoneme, with about 20 trials per cell, untested against chance; as the per-phoneme figure is a hit rate after an argmax over one-against-all classifiers, the best condition per phoneme favours conditions biased toward it<!--calc-->. Three earlier comparable studies meet the held-out condition the paper misses; M12 is behind against the best comparable work, and the "clear advantage" of Section VI is not shown.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Heard CV syllables, button-press identification | Passive or attentive listening | – | standard |
| M02 Training-only supervision | Consonant labels | Stimulus labels | – | standard |
| M03 Training and adaptation | Per-participant models; generalized model picks the channel per participant | Test listener's own trials | – | standard |
| M04 Use-time action | Listening with TMS or catch trials, offline | Listening, offline | – | standard |
| M05 Sensors | Two TMS pulses (lip or tongue area) or none; 61 EEG channels | Listening only, no stimulation (14) | No significant TMS effect on released data [[5]](#ref-5) [later] | standard |
| M06 Processing and decoding | DDA coefficients per channel, one-against-all | Linear signal features (templates or ERP/spectral features) (14) | Same released data, held-out subjects: WER 0.671 ERP vs 0.688 DDA [[5]](#ref-5) [later] | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Consonant label | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Presented consonant | Stimulus identity | – | standard |
| M12 Evaluation | In-sample first analysis; best channel and condition reported; no chance test | Selection inside training data, held-out test trials | – | behind |
| M13 Device and cost | Speed claimed, no runtime | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- The 20%-54% band comes from imagined-speech EEG, e.g. 53.36% on 11 imagined tokens [[9]](#ref-9), and the 47% from 50 attempted words decoded intracranially (p. 1); chance is 25% for four consonants and 2% for 50 words<!--calc-->.
- "Perfect separation could be found with just one EEG channel, optimized for each sound and participant" (p. 6) is selection over 4392 classifiers.
- One TMS target was stimulated per run [[10]](#ref-10), so lip versus tongue condition is confounded with run; the Fig. 6 suppression of /d/ and /b/ carries that confound [[5]](#ref-5).

## What the field needs next

- M12: rerun on the group's released datasets [[10]](#ref-10) [later] with channel, delay and condition selection nested in training folds and a label-permutation null.
- M05: sham-coil TMS with targets randomized within runs and a preregistered phoneme-by-site test.

## Questions for the authors

- On which trials was each participant's channel chosen for Figs. 4 and 5?
- The 35 ms window begins 50 ms after the last pulse: how were TMS-evoked responses kept out of the consonant features?

## Appendix: literature search

One population serves the three topics. Inclusion rule: closed-set decoders that identify heard speech (phonemes, syllables, vowels, consonants, words, sentences or segments) from scalp EEG or MEG, first public before 2022-05-16; imagined, produced, read or typed speech, intracranial or animal recordings, reconstruction scored by correlation, text generation, attention decoding, neurophysiology without a decoder, datasets and reviews excluded; versions merged; works the target cites screened by the same rule. Prior = before 2021-05-16, [concurrent] 2021-05-16 to 2022-05-16. Candidates: 316 unique studies by keyword matches over the recorded method fields, joined with the heard-speech identification topic table and a title search, 956 candidate entries screened<!--calc-->, every candidate decided; 14 prior unique studies, 2 [concurrent], one with an unresolved date.

- M05 heard-speech-eeg-decoding-with-brain-stimulation. Inclusion rule as above. Slot filled for 7329 unique studies; keyword matches 316 unique. Usual design: no brain stimulation during the decoded recording, 14 of 14 prior (confirmed). Later work read: [[5]](#ref-5). A main-text search for TMS within 300 characters of decoding or classification over the whole collection returns 92 entries; none first public before the target is a speech decoder recorded under stimulation. Read in full: [[2]](#ref-2), [[6]](#ref-6), [[8]](#ref-8), [[4]](#ref-4).
- M06 heard-speech-unit-eeg-decoder-features. Inclusion rule as above. Slot filled for 7345 unique studies; keyword matches 316 unique. Usual design: linear signal features, 14 of 14 prior (templates 7, ERP or spectral features with a trained classifier 7; confirmed); nonlinear dynamical features 0 of 14. Later work read: [[5]](#ref-5), [[7]](#ref-7).
- M12 heard-speech-unit-eeg-selection-and-test-data. Inclusion rule as above. Slot filled for 6960 unique studies; keyword matches 316 unique. Selection inside the training data with held-out test trials or participants in 3 of 3 prior studies read at the split passage (the other 11 of 14 not labelled for this design). Read: [[2]](#ref-2), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9), [[3]](#ref-3), [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Comstock, L., Lainscsek, C., Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J. “Exploratory methods for high-performance EEG speech decoding.” *bioRxiv preprint*, 2021. doi:[10.1101/2021.11.16.468876](https://doi.org/10.1101/2021.11.16.468876). Target. [wiki: doi-10.1101-2021.11.16.468876](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.11.16.468876/article.md)
2. <a id="ref-2"></a>Yi, H. G., Xie, Z., Reetzke, R., Dimakis, A. G., Chandrasekaran, B. “Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach.” *Brain and Behavior*, 2017, 7(6), e00665. doi:[10.1002/brb3.665](https://doi.org/10.1002/brb3.665). Prior; four heard vowel stimuli, single-trial FFR, held-out trials. [wiki: pmc-5474698-voweldecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5474698-voweldecode/article.md)
3. <a id="ref-3"></a>Li, X., Tao, Z. “Leakage-audited benchmarking reveals limited evidence for cross-subject auditory-evoked EEG vowel perception decoding.” *Journal of Neural Engineering*, 2026, 23(5), 056023. doi:[10.1088/1741-2552/aea4f7](https://doi.org/10.1088/1741-2552/aea4f7). Later; leave-one-subject-out benchmark of heard vowels. [later] [wiki: doi-10.1088-1741-2552-aea4f7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aea4f7/article.md)
4. <a id="ref-4"></a>Comstock, L., Carvalho, V. R., Lainscsek, C., Fallah, A., Sejnowski, T. J. “Transcranial magnetic stimulation facilitates neural speech decoding.” *Brain Sciences*, 2024, 14(9), 895. doi:[10.3390/brainsci14090895](https://doi.org/10.3390/brainsci14090895). Later; same group, same paradigm. [later] [wiki: pmc-11430724-tmsdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11430724-tmsdecode/article.md) [wiki: pmc-11430724-tmsfacil](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11430724-tmsfacil/article.md) [wiki: doi-10.3390-brainsci14090895](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14090895/article.md)
5. <a id="ref-5"></a>Madishetty, V. “CIPHER: Conformer-based Inference of Phonemes from High-density EEG Representations.” *arXiv preprint*, 2026. arXiv:[2604.02362](https://arxiv.org/abs/2604.02362). Later; ERP and DDA features on the released data of this paradigm. [later] [wiki: arxiv-2604.02362-cipher](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.02362-cipher/article.md) [wiki: arxiv-2604.02362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.02362/article.md)
6. <a id="ref-6"></a>Brandmeyer, A., Farquhar, J. D. R., McQueen, J. M., Desain, P. W. M. “Decoding speech perception by native and non-native speakers using single-trial electrophysiological data.” *PLoS ONE*, 2013, 8(7), e68261. doi:[10.1371/journal.pone.0068261](https://doi.org/10.1371/journal.pone.0068261). Prior; heard syllables, nested cross-validation. [wiki: pmc-3708957-native](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3708957-native/article.md)
7. <a id="ref-7"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L., Lainscsek, C. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024, 18, 1398065. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). Later; same group; imagined speech, outside the heard-speech population. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-with-delay-differential-analysis) [wiki: pmc-11140152-dda-imagined-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-dda-imagined-speech/article.md) [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md) [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md)
8. <a id="ref-8"></a>Mahmud, M. S., Yeasin, M., Bidelman, G. M. “Data-driven machine learning models for decoding speech categorization from evoked brain responses.” *bioRxiv preprint*, 2020. doi:[10.1101/2020.08.03.234997](https://doi.org/10.1101/2020.08.03.234997). Prior; heard vowel categories, unseen test data. [wiki: doi-10.1101-2020.08.03.234997-megcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2020.08.03.234997-megcat/article.md) [wiki: pmc-8738965-speechcatdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8738965-speechcatdecode/article.md) [wiki: pmc-pmc8738965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc8738965/article.md)
9. <a id="ref-9"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards imagined speech recognition with hierarchical deep learning.” *arXiv preprint*, 2019. arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; imagined speech; the target's EEG comparator. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
10. <a id="ref-10"></a>Moreira, J. P. C., Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Lainscsek, C., et al. “An open-access EEG dataset for speech decoding: Exploring the role of articulation and coarticulation.” *bioRxiv preprint*, 2022. doi:[10.1101/2022.11.15.516461](https://doi.org/10.1101/2022.11.15.516461). Later; the group's open datasets from the paradigm. [later] [wiki: biorxiv-2022.11.15.516461](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2022.11.15.516461/article.md) [wiki: pmc-12174370-eegdataset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12174370-eegdataset/article.md) [wiki: pmc-12174370-opends](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12174370-opends/article.md) [wiki: pmc-pmc12174370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc12174370/article.md)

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
- [`components/M05/heard-speech-eeg-decoding-with-brain-stimulation.csv`](../../components/M05/heard-speech-eeg-decoding-with-brain-stimulation.csv): M05 topic "heard-speech-eeg-decoding-with-brain-stimulation", every candidate paper with its decision (7329 slot-filled, 316 pattern match, usual design in 14, 5 read in full)
- [`components/M06/heard-speech-unit-eeg-decoder-features.csv`](../../components/M06/heard-speech-unit-eeg-decoder-features.csv): M06 topic "heard-speech-unit-eeg-decoder-features", every candidate paper with its decision (7345 slot-filled, 316 pattern match, usual design in 14, 5 read in full)
- [`components/M12/heard-speech-unit-eeg-selection-and-test-data.csv`](../../components/M12/heard-speech-unit-eeg-selection-and-test-data.csv): M12 topic "heard-speech-unit-eeg-selection-and-test-data", every candidate paper with its decision (6960 slot-filled, 316 pattern match, usual design in 3, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A dual-channel language decoding from brain activity with progressive transfer training](../a-dual-channel-language-decoding-from-brain-activity-with-progressive-transfer-training/) (2021). No shared benchmark: a mean word-vector similarity of about 0.62 on unreleased data cannot be ranked. Its gradual image-to-brain training schedule helps slightly but extends known designs.
- [A note on decoding elicited and self-generated inner speech](../a-note-on-decoding-elicited-and-self-generated-inner-speech/) (2021). First decoder trained on cued inner speech and scored on syllables the participant chose: 47% for 3 consonants or vowels (chance 33%); significance rests on 50 test trials.
- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes and 10-h wear tests are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (evaluation, behind); all-weather rests on 4-8 word subsets.
- [Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition](../cross-modal-knowledge-distillation-method-for-automatic-cued-speech-recognition/) (2021). 79% French cued speech accuracy on one split of unstated sentence handling, against 61.5% over ten sentence-disjoint splits; a CTC student gives 77% without the audio teacher.
- [Decoding EEG Brain Activity for Multi-Modal Natural Language Processing](../decoding-eeg-brain-activity-for-multi-modal-natural-language-processing/) (2021). No shared measure: 0.723 F1 on ternary ZuCo sentiment vs 60.3% for the group's 2019 EEG system on other folds. Not the first EEG-for-NLP study; gains not significance-tested against noise.
- [Decoding Imagined Speech and Computer Control using Brain Waves](../decoding-imagined-speech-and-computer-control-using-brain-waves/) (2021). Below an earlier deep-network result on the same EEG data on all four tasks, with folds that split each trial; the computer control replayed recorded trials instead of running online.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
