# Classification of Overt and Covert Speech for Near-Infrared Spectroscopy-Based Brain Computer Interface

Ernest Nlandu Kamavuako, Usman Ayub Sheikh, Syed Omer Gilani, Mohsin Jamil, Imran Khan Niazi. *Sensors* 18(9):2989, 2018. [doi:10.3390/s18092989](https://doi.org/10.3390/s18092989)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Visual word cue and tone; word repeated at 1 Hz for 30 s | Cued trials |  | ● Standard (Paced repetition, eyes open.) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Per-participant SVM, 8 healthy adults | Per-participant classifiers |  | ● Standard (Authors concede healthy-only sample.) |
| M04 Use-time act | Six directional words, overt and covert | Binary yes/no answers; no word identity | 4 of 5 | ▲ Ahead (First fNIRS set above two word classes.) |
| M05 Sensing | 12-channel fNIRS patch over left IFG, 10 Hz | fNIRS over frontal or frontocentral cortex |  | ● Standard (Authors concede skin blood flow.) |
| M06 Decoding | Stacked 1-s windows; min-max; PCA keeping all components; RBF SVM | Trial-level haemodynamic features with a linear or kernel classifier |  | ● Standard (PCA removes nothing.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed-set classification.) |
| M08 Output | One of six word labels | Class label |  | ● Standard (–) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No user loop.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No user loop.) |
| M11 Eval reference | Cue identity as label | Cue identity |  | ● Standard (No measured check of mouth stillness.) |
| M12 Evaluation | One word per 30-s block; last 20% of each class tested | Classes interleaved within each block or run | 5 of 9 | ▼ Behind (Test windows share blocks with training.) |
| M13 Hardware & limits | Offline; scikit-learn | Offline |  | – Not applicable (–) |

</details>

## Verdict

At publication this was the first fNIRS attempt at more than two word classes (Appendix), reporting 86.81% on six covert and 88.19% on six overt words against 16.67% chance [[1]](#ref-1), where earlier fNIRS speech decoders separated covert yes/no answers, at over 70% [[2]](#ref-2), or speaking modes [[3]](#ref-3); today the best fNIRS-only result on four imagined single words with randomized trials is 30.62% against 25% chance [[4]](#ref-4). The class set (M04) is ahead as a design. The evaluation (M12) is behind: each word fills its own 30-s block, and the test examples, 1-s windows, are the last 20% of each class, cut from the same recording as the training examples (Sec. 2.3-2.4). Nguyen et al. had shown on one participant that such a blocked layout lets a classifier recognise the block, not the item: 99.3% on a blocked reconstruction against 51.0% for the same participant's three vowels in random order [[5]](#ref-5). The claim that covert speech "can be reliably implemented" (Abstract) is untested.

## Against the field, component by component

### M04 Speech classes decoded from a haemodynamic signal

**Usual approach:** of the 5 earlier fNIRS speech decoders, four classify covert yes/no answers and one, Herff et al. 2012, discriminates speaking modes such as audible, silently mouthed and imagined speech; none decodes word identity (Appendix) [[3]](#ref-3). The paper's overt-versus-covert task thus has an fNIRS precedent; its six-word task does not.

**State of the art:** with trials randomized across blocks and runs, Cooney et al. (2022) obtain 28.61-31.32% from fNIRS alone on four imagined classes (30.62% on single words) and 31.73-33.66% on four overt classes, chance 25%, from 2-s trials with optodes at C3 and C4 [[4]](#ref-4); Hons et al. (2026) report 27.75% on four imagined phonemes [[6]](#ref-6). The target's 78.82-88.19% on six classes is far higher, but trial length, montage and class count differ as well as trial order.

Verdict ahead by design: the authors call their scheme "a novel approach" (Sec. 4), and the search agrees for word items: none of the 5 earlier fNIRS speech decoders (Appendix) attempts three or more words, and the [concurrent] fNIRS study of Rezazadeh Sereshkeh et al. still separates yes, no and rest [[7]](#ref-7). The class set is a first; whether it was decoded is what M12 puts in doubt.

### M12 Class order and test split

**Usual approach:** 5 of the 6 earlier covert-speech item decoders with source text interleave classes within each run [[2]](#ref-2), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[5]](#ref-5); two further priors repeated one word in succession, and Porbadnigk et al. 2009 showed such blocks inflate accuracy (Appendix). The paper records each word as one 30-s block of 30 repetitions and tests on the last 20% of the unshuffled 1-s windows of each class (Sec. 2.3-2.4): of the 60 windows per class, the 12 test windows are the final 12 s of the second-session block whose first 18 s are in training<!--calc-->.

**State of the art:** Cooney et al. (2022) randomize trials across blocks and runs (M04) [[4]](#ref-4).

Verdict behind, on both yardsticks: typical practice (5 of 6 prior designs with source text interleave) and the best comparable prior read, Nguyen et al., who reproduced a blocked protocol on one participant, obtained 99.3% and called it "erroneously optimistic" [[5]](#ref-5), after Porbadnigk et al. had shown the same effect. The pipeline leaves the shortcut open: a forward-backward 0.5-Hz low-pass runs over the continuous record before windowing, no per-window baseline is described, scaling and PCA are not stated to be fitted on training windows only, and no block-permutation control is reported (Sec. 2.4, Sec. 3). The 95.14% overt-versus-covert result (Abstract) and 99.48% word pairs (Sec. 3.2) share the confound. Blocking alone does not produce high scores: Hons et al. also block one phoneme per block, with rests between trials, and get 27.75% from fNIRS alone [[6]](#ref-6). The 2018 design adds continuous 30-s repetition and test windows cut from training blocks, where we place most of its accuracy; a block-permutation or cross-session test would settle it.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Visual word cue and tone; word repeated at 1 Hz for 30 s | Cued trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-participant SVM, 8 healthy adults | Per-participant classifiers | – | standard |
| M04 Use-time action | Six directional words, overt and covert | Binary yes/no answers; no word identity (4) | [[4]](#ref-4) (2022): 30.62%, four imagined single words, fNIRS only, 2-s randomized trials | ahead |
| M05 Sensors | 12-channel fNIRS patch over left IFG, 10 Hz | fNIRS over frontal or frontocentral cortex | – | standard |
| M06 Processing and decoding | Stacked 1-s windows; min-max; PCA keeping all components; RBF SVM | Trial-level haemodynamic features with a linear or kernel classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of six word labels | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cue identity as label | Cue identity | – | standard |
| M12 Evaluation | One word per 30-s block; last 20% of each class tested | Classes interleaved within each block or run (5) | [[4]](#ref-4) (2022): 30.62%, fNIRS only, trials randomized | behind |
| M13 Device and cost | Offline; scikit-learn | Offline | – | not applicable |

## Where the claims outrun the evidence

- "Reliably implemented" (Abstract) sits beside participant 5 at 47.22% for overt versus covert with O2Hb, below 50% chance (Table 1).
- PCA is introduced "to reduce the dimensionality of the data", yet every component is kept, a "loss-less change of the coordinate system" (Sec. 2.4).
- Paired t-tests report t(8) for eight participants (Sec. 3.1); seven degrees of freedom apply<!--calc-->.
- The authors credit two confounds themselves: participants could not stop "using their inner voice" (Sec. 4), and skin blood flow "could have contributed" to performance (Sec. 4, Limitations). Covert mouth stillness is "ensured" (Sec. 2.3) without a measure.

## What the field needs next

- M12: randomize word order with jittered rests, test on a held-out session, and permute word labels across blocks as a control.
- M04: report six-word accuracy with per-trial baselined features and a rest class [[6]](#ref-6), [[4]](#ref-4).
- M11: check covert compliance with EMG.

## Questions for the authors

- Were min-max scaling and PCA fitted on training windows only, or on all windows?
- What is the six-word accuracy when session 1 trains and session 2 tests?
- What accuracy does the pipeline reach when word labels are permuted across blocks?
- How was the absence of mouth movement in covert blocks ensured?
- Why do the paired t-tests carry eight degrees of freedom for eight participants?

## Appendix: literature search

**M04 fnirs-speech-item-class-set.** Inclusion rule: decoders that classify speech-production items or speaking conditions (overt, silent, covert or imagined words, syllables, phonemes, sentences, or covertly answered yes/no) from fNIRS, alone or with EEG; prior = first public before 2018-03, [concurrent] 2018-03 to 2019-03, [later] after; versions once; perception decoders, haemodynamic mapping without a decoder, non-speech BCI tasks, EEG-only, MEG and ECoG decoders, reviews and datasets excluded. Counts: slot-filled 5595 unique studies; keyword matches in study records 112 unique studies, plus 49 records from main-text keyword matches; 190 candidate records, 17 included rows, 173 excluded. Usual design: binary yes/no answers 4 of 5 prior fNIRS speech decoders, speaking modes 1 of 5, word identity 0 of 5 (confirmed; 1 with source text [[2]](#ref-2), 4 without source text in the collection: Naito et al. 2007, Herff et al. 2012, Gallegos-Ayala et al. 2014, Hwang et al. 2016). [concurrent]: Rezazadeh Sereshkeh et al. with its thesis version [[7]](#ref-7). [later] fNIRS decoders of three or more items: Cooney et al. 2022, MindGPT 2024, MindSpeech 2024, Hons et al. 2026. Read: [[2]](#ref-2) (prior), [[3]](#ref-3) (prior), [[7]](#ref-7) ([concurrent]), [[4]](#ref-4) and [[6]](#ref-6) (state of the art). Recall sample: 30 main-text keyword matches outside the study records, none an fNIRS decoder of three or more words.

**M12 imagined-speech-class-order-and-test-split.** Inclusion rule: the M04 fNIRS setting widened to scalp-EEG decoders of covert, imagined or subvocalized speech items first public before 2018-03 with source text, because class order is a property of the recording protocol and its effect was measured on EEG [[5]](#ref-5); perception, movement and onset decoders, simulations built from another study's recordings and reviews excluded. Topic table: slot-filled 6960 unique studies; earlier design count 4 of 7 interleaved. This population: 13 prior studies (6 with source text; 7 without: 4 fNIRS, and Wester and Schultz 2006, Porbadnigk et al. 2009 and González-Castañeda et al. 2017 known from Nguyen et al.), 2 [concurrent], 2 [later], 4 excluded. Prior designs classified, 9: classes interleaved 5 (all with source text, confirmed), one class per block 2, both orders compared 1, order within a session not stated 1 [[11]](#ref-11); 4 fNIRS priors unclassified. Read: [[5]](#ref-5) and [[2]](#ref-2) (prior); [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11) read at the matching passage; [[4]](#ref-4) and [[6]](#ref-6) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kamavuako, E. N., Sheikh, U. A., Gilani, S. O., Jamil, M., Niazi, I. K. “Classification of Overt and Covert Speech for Near-Infrared Spectroscopy-Based Brain Computer Interface.” *Sensors*, 2018, 18(9), 2989. doi:[10.3390/s18092989](https://doi.org/10.3390/s18092989). [wiki: doi-10.3390-s18092989](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s18092989/article.md)
2. <a id="ref-2"></a>Chaudhary, U., Xia, B., Silvoni, S., Cohen, L. G., Birbaumer, N. “Brain-Computer Interface-Based Communication in the Completely Locked-In State.” *PLoS Biology*, 2017, 15(1), e1002593. doi:[10.1371/journal.pbio.1002593](https://doi.org/10.1371/journal.pbio.1002593). Retracted 2019-12-16 (doi:10.1371/journal.pbio.3000607) [wiki: pmc-5283652-clisfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5283652-clisfnirs/article.md)
3. <a id="ref-3"></a>Herff, C., Schultz, T. “Automatic Speech Recognition from Neural Signals: A Focused Review.” *Frontiers in Neuroscience*, 2016, 10, 429. doi:[10.3389/fnins.2016.00429](https://doi.org/10.3389/fnins.2016.00429). [wiki: doi-10.3389-fnins.2016.00429](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00429/article.md) [wiki: pmc-5037201-herffrev](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5037201-herffrev/article.md)
4. <a id="ref-4"></a>Cooney, C., Folli, R., Coyle, D. “A Bimodal Deep Learning Architecture for EEG-fNIRS Decoding of Overt and Imagined Speech.” *IEEE Transactions on Biomedical Engineering*, 2022, 69(6), 1983–1994. doi:[10.1109/TBME.2021.3132861](https://doi.org/10.1109/TBME.2021.3132861). [later] [wiki: doi-10.1109-tbme.2021.3132861](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tbme.2021.3132861/article.md)
5. <a id="ref-5"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15, 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
6. <a id="ref-6"></a>Hons, M., Kober, S. E., Wriessnegger, S. C., Wood, G. “Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech.” *Frontiers in Neuroergonomics*, 2026, 7, 1696865. doi:[10.3389/fnrgo.2026.1696865](https://doi.org/10.3389/fnrgo.2026.1696865). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hybrid-eeg-fnirs-phoneme-classification-based-on-imagined-and-perceived-speech) [wiki: doi-10.3389-fnrgo.2026.1696865](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnrgo.2026.1696865/article.md) [wiki: pmc-12929534-fnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12929534-fnirs/article.md) [wiki: pmc-12929534-hybrideegfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12929534-hybrideegfnirs/article.md)
7. <a id="ref-7"></a>Rezazadeh Sereshkeh, A., Yousefi, R., Wong, A. T., Chau, T. “Online classification of imagined speech using functional near-infrared spectroscopy signals.” *Journal of Neural Engineering*, 2019, 16, 016005. doi:[10.1088/1741-2552/aae4b9](https://doi.org/10.1088/1741-2552/aae4b9). arXiv:[1809.00395](https://arxiv.org/abs/1809.00395). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals) [wiki: arxiv-1809.00395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.00395/article.md)
8. <a id="ref-8"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)
9. <a id="ref-9"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
10. <a id="ref-10"></a>Imani, E., Pourmohammad, A., Bagheri, M., Mobasheri, V. “ICA-Based Imagined Conceptual Words Classification on EEG Signals.” *Journal of Medical Signals and Sensors*, 2017, 7(3), 130–144. doi:[10.4103/jmss.JMSS_56_16](https://doi.org/10.4103/jmss.JMSS_56_16). [wiki: pmc-5551297-icaconcept](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5551297-icaconcept/article.md) [wiki: pmc-pmc5551297](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc5551297/article.md)
11. <a id="ref-11"></a>Mohanchandra, K., Saha, S. “A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech.” *Augmented Human Research*, 2016, 1. doi:[10.1007/s41133-016-0001-z](https://doi.org/10.1007/s41133-016-0001-z). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-communication-paradigm-using-subvocalized-speech-translating-brain-signals-into-speech) [wiki: doi-10.1007-s41133-016-0001-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s41133-016-0001-z/article.md)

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
- [`components/M04/fnirs-speech-item-class-set.csv`](../../components/M04/fnirs-speech-item-class-set.csv): M04 topic "fnirs-speech-item-class-set", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/imagined-speech-class-order-and-test-split.csv`](../../components/M12/imagined-speech-class-order-and-test-split.csv): M12 topic "imagined-speech-class-order-and-test-split", every candidate paper with its decision (6960 slot-filled, 7 pattern match, usual design in 4, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Non-Invasive Brain-Computer Interface for Real-Time Speech Synthesis: The Importance of Multimodal Feedback](../a-non-invasive-brain-computer-interface-for-real-time-speech-synthesis-the-importance-of-multimodal/) (2018). Real-time vowel synthesis from scalp EEG in 16 users, 68.3% with audio-visual feedback; repeats the group's 2011 one-user EEG loop, and the edge over audio-only rests on 5 vs 6 people.
- [Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex](../decoding-speech-with-integrated-hybrid-signals-recorded-from-the-human/) (2018). Hybrid unit/LFP/ECoG array and fused decoder are new among intracranial speech decoders but standard: whole-data selection (evaluation, behind); paired tests show no gain.
- [Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG grids](../decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids/) (2018). Spatiotemporal templates on HD-ECoG reuse the group's gesture decoder; the density claim is untested: standard. Voice-onset and rest anchoring confound the temporal gain.
- [Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features](../inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features/) (2018). Covariance tangent-space + RVM is new to imagined-speech EEG but beats only at-chance baselines; evaluation is behind: no test against chance, which 3 of 7 priors ran.
- [Real-time classification of auditory sentences using evoked cortical activity in humans](../real-time-classification-of-auditory-sentences-using-evoked-cortical-activity/) (2018). First online sentence classifier from brain signals, standard across signals; template and phone-scoring decoders standard; tests only re-identify ten training recordings.
- [Speech Recognition via fNIRS Based Brain Signals](../speech-recognition-via-fnirs-based-brain-signals/) (2018). Sensor, per-listener alignment and time-segment output are standard, the latter two following an earlier fMRI model; evaluation is behind: one hearing makes classes equal time.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
