# EEG-Based Multiword Imagined Speech Classification for Persian Words

Mohammad Reza Asghari Bejestani, Gholam Reza Mohammad Khani, Vahid Reza Nafisi, Fatemeh Darakeh. BioMed Research International, 2022, article 8333084. DOI: [10.1155/2022/8333084](https://doi.org/10.1155/2022/8333084)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent repetition of a heard word, eyes closed | Cued imagined repetition of the prompt |  | ● Standard (–) |
| M02 Teacher signal | Class labels only | Class labels only |  | ● Standard (–) |
| M03 Train / calibrate | Per-participant models, no adaptation across recordings | Per-participant training |  | ● Standard (–) |
| M04 Use-time act | Offline; six Persian words plus rest; five participants, five sessions | Offline cued imagined speech, closed set of commands |  | ● Standard (–) |
| M05 Sensing | 19-channel wet scalp EEG, 10-20 system, 500 Hz | Scalp EEG, research montage |  | ● Standard (–) |
| M06 Decoding | Normalized spectrum, 1 Hz bins, 19 channels; pairwise linear SVMs, majority vote | Hand-crafted features with a shallow classifier, of 31 classified earlier decoders | 17 of 17 | ● Standard (No ablation) |
| M07 Runtime aids | None; closed set | None for closed-set classification |  | – Not applicable (–) |
| M08 Output | One of seven class labels, or Unknown on a tie | One class label per trial |  | ● Standard (–) |
| M09 Confirmation | None; offline | None in offline studies |  | – Not applicable (–) |
| M10 Correction | None; offline | None in offline studies |  | – Not applicable (–) |
| M11 Eval reference | Cue identity; rest cue and articulation check not described | Cue identity |  | ✕ Not reported (EMG channel unused) |
| M12 Evaluation | Monte-Carlo 70/30 splits per participant, three modes; best mode draws each class from a different recording | Split: all classes interleaved within each block, of 6 earlier decoders with order established | 4 of 4 | ▼ Behind (Within-test word pairs among the weakest in the record detailed (Sec. 3.1.2)) |
| M13 Hardware & limits | Offline; real-time aim, no timing given | Offline analysis |  | ✕ Not reported (–) |

</details>

## Verdict

At publication in January 2022 the paper had no shared measure: on private recordings of five participants (random 70/30 instance splits, so test trials share recordings with training, Sec. 2.5.1), its six Persian words plus rest score 32.0% (chance 14.3%) with each participant's ten recordings pooled per class and 88.2% when every class comes from a different recording (Table 6) [[1]](#ref-1); the closest earlier figures are 24.97% for six imagined Spanish words under nested cross-validation (chance 16.67%) [[2]](#ref-2) and 50.1% for three short words recorded in random order (chance 33.3%) [[3]](#ref-3), and a [concurrent] 45.00% on those six words [[4]](#ref-4); today a nested benchmark finds imagined pairs within one category mostly at or near chance, best 62.7% balanced accuracy [[5]](#ref-5) [later]. The pairwise linear SVM decoder is standard (Appendix). The evaluation is behind: the block confound was published before (Sec. 6.1 of [[3]](#ref-3)), yet the best mode here draws each class from a different recording (Sec. 2.6), and in the one record detailed the three within-test word pairs are among the five weakest at 50-60% (Sec. 3.1.2). The abstract's claim of results comparable with the best earlier ones is of the right order for the long-time mode, but the mixed-time figures compared with AlSaleh et al. (Sec. 4) measure recording separation, not words.

## Against the field, component by component

### M12 Evaluation: classification modes and recording blocks

**Usual approach:** The field was split. Of 6 earlier decoders whose trial order is established, 4 interleave every class within each recording block [[6]](#ref-6) [[7]](#ref-7) [[8]](#ref-8) [[3]](#ref-3), 1 records one class per run [[9]](#ref-9) and 1 compares both [[10]](#ref-10); 3 more cited priors are blocked by their quoted descriptions (Appendix). Here each word sits in one 4-minute test only (Sec. 2.1.3), and the mixed-time mode takes every class from a different record (Sec. 2.6).

**State of the art:** Under nested cross-validation, within-category imagined pairs are mostly near chance across nine datasets, best 62.7% balanced accuracy (2026) [[5]](#ref-5) [later]; the paper's long-time 59.5% for word pairs is closest in design (Table 6).

The block effect was known. Nguyen et al. summarise that with words in random order "the accuracy dropped to the chance level" [[3]](#ref-3) [[11]](#ref-11), and their blocked reconstruction reached 99.3% for three vowels, which they call "erroneously optimistic" (Sec. 6.1). Alsaleh reports 71.65% for five words within one block per word and 62.94% once two blocks per word are mixed, on different trial sets with 175 and 270 training trials [[10]](#ref-10). The paper's comparison partner, AlSaleh et al. at 87.4% [[12]](#ref-12), used block recording, which the authors place in their mixed-time mode (Sec. 4). Verdict behind against the best comparable work: the confound was known and 4 earlier decoders meet the interleaving condition the headline modes lack.

The authors see the effect: the weakest pairs are the words "paired into three designed tests" (Sec. 3.1.2), and they conclude "we should not use (too) old EEG data" (Sec. 4), yet the abstract still presents mixed-time accuracies up to 97.1% (Table 6) as word classification.

### M06 Decoding: spectrum features and pairwise SVM vote

**Usual approach:** Of 31 classified earlier decoders, 17 use hand-crafted features with a shallow classifier and 12 a neural network, but of the 21 since 2019, 7 are shallow and 12 neural networks (Appendix) [[6]](#ref-6) [[2]](#ref-2); both families were common.

**State of the art:** The recordings are available on request only (Data Availability) and no later decoder reports on them (Appendix), so through 2026 there is no state of the art on this task.

Verdict standard. The claim that this combination "has not been seen in previous studies" (Sec. 5) rests on resampling the spectrum to 1 Hz bins; no ablation is reported (Sec. 4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent repetition of a heard word, eyes closed | Cued imagined repetition of the prompt | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-participant models, no adaptation across recordings | Per-participant training | – | standard |
| M04 Use-time action | Offline; six Persian words plus rest; five participants, five sessions | Offline cued imagined speech, closed set of commands | – | standard |
| M05 Sensors | 19-channel wet scalp EEG, 10-20 system, 500 Hz | Scalp EEG, research montage | – | standard |
| M06 Processing and decoding | Normalized spectrum, 1 Hz bins, 19 channels; pairwise linear SVMs, majority vote | Hand-crafted features with a shallow classifier, of 31 classified earlier decoders (17) | – | standard |
| M07 Lexicon and LM | None; closed set | None for closed-set classification | – | not applicable |
| M08 Output | One of seven class labels, or Unknown on a tie | One class label per trial | – | standard |
| M09 Confirmation | None; offline | None in offline studies | – | not applicable |
| M10 Correction | None; offline | None in offline studies | – | not applicable |
| M11 Reference construction | Cue identity; rest cue and articulation check not described | Cue identity | – | not reported |
| M12 Evaluation | Monte-Carlo 70/30 splits per participant, three modes; best mode draws each class from a different recording | Split: all classes interleaved within each block, of 6 earlier decoders with order established (4) | Within-category pairs near chance, best 62.7% balanced accuracy, nested CV [[5]](#ref-5) [later] | behind |
| M13 Device and cost | Offline; real-time aim, no timing given | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- Word identity is not separated from recording time: in the short-time and long-time modes pairs recorded apart score higher than pairs recorded together (Secs. 3.1.2, 3.2.1, 3.3.1), and two recordings of the same seven classes are "almost completely separated" (Sec. 3.3.3, Fig. 22(b)).
- Word versus rest reaches 95.7% (Table 6), but the rest cue and an articulation check are not described, despite an EMG channel (Sec. 2.1.1).
- The novelty claim for Persian words (Sec. 5) sits beside the group's 2020 two-word study [[13]](#ref-13) and a 2021 study of Persian imagined words (ref. 29), both same-group priors (Appendix).

## What the field needs next

- M12: record all words interleaved, test on held-out recordings, and report within-test and across-test word pairs side by side.
- M11: monitor silent articulation with the EMG channel and describe the rest cue.

## Questions for the authors

- What did participants hear on rest instances?
- Methods were chosen after "many (hundreds in some cases) possible substitutions" (Sec. 4): which data selected them and the parameters of Table 2 (ref. 29)?
- Which test gave p < 0.05 (Sec. 4), and over which unit?

## Appendix: literature search

Window: prior = first public before 2021-07; [concurrent] 2021-07 to 2022-07; [later] after 2022-07 (version of record, 19 January 2022; no earlier version). Population for both topics: 46 prior scalp-EEG decoders of imagined, covert or subvocalized speech into a closed set, versions merged by title: 31 with a record, labelled study by study, and 15 cited by the target without a record (unclassified; among them Porbadnigk et al. 2009, AlSaleh et al. 2018 and 2 same-group papers). Excluded: reviews, perception-only, continuous-sentence decoding, subject identification, MEG, intracranial recordings and the target's non-decoder references. [Concurrent]: 11 decoders, from Lee et al. 2021-07 to Tripathi 2022-03. Known-item recall: 7 of 22 decoders or decoder datasets cited by the target have a record (0.318); the other 15 are added as unclassified.

- M06, imagined-speech-eeg-word-classification. Inclusion rule: the population above; design compared: hand-crafted features with a shallow non-network classifier versus a neural-network classifier. Slot-filled: 7,345 unique studies; keyword matches (main text): 167 unique studies. Prior designs (of 31): shallow 17; neural network 12; both compared 2; first public 2019 to 2021-06 (of 21): shallow 7, neural network 12, both 2. Target: pairwise SVMs over a normalized 1 Hz spectrum. Read at the matching passage: [[6]](#ref-6), [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4).
- M12, imagined-speech-class-order-and-test-split. Inclusion rule: the same population; design compared: whether every scored pair of classes was recorded interleaved within one block, or classes come from different blocks or recordings. Slot-filled: 6,960 unique studies; keyword matches: 7 unique studies. Trial order established for 6 priors: all classes interleaved 4; one class per run 1 [[9]](#ref-9); block and interleaved designs compared 1 [[10]](#ref-10); classes drawn from different recordings by design 0; order not established for the other 25; blocked by quoted descriptions (no record): Porbadnigk et al. 2009, Gonzalez-Castaneda et al. 2017, AlSaleh et al. 2018. Read at the matching passage: [[3]](#ref-3), [[10]](#ref-10), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Asghari Bejestani, M. R., Mohammad Khani, G. R., Nafisi, V. R., Darakeh, F. “EEG-Based Multiword Imagined Speech Classification for Persian Words.” *BioMed Research International*, 2022, 2022, 8333084. doi:[10.1155/2022/8333084](https://doi.org/10.1155/2022/8333084). Target. Version of record, 19 January 2022. [wiki: doi-10.1155-2022-8333084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2022-8333084/article.md) [wiki: pmc-8791746-persian](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8791746-persian/article.md) [wiki: pmc-8791746-persianwords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8791746-persianwords/article.md) [wiki: pmc8791746-persian](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc8791746-persian/article.md)
2. <a id="ref-2"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Prior; six imagined Coretto words 24.97%, chance 16.67%, nested cross-validation; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined) [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md)
3. <a id="ref-3"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; classes shown in random order; blocked reconstruction at 99.3%; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
4. <a id="ref-4"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Concurrent; 45.00% on six imagined Coretto words, 5-fold cross-validation; cited by the target (ref. 22). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
5. <a id="ref-5"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; nested cross-validation benchmark over nine imagined-speech datasets. [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
6. <a id="ref-6"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). Prior; vowels and mute sound in random order; cited by the target (ref. 12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)
7. <a id="ref-7"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; pseudo-random task order. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
8. <a id="ref-8"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; pseudorandom trial order. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
9. <a id="ref-9"></a>Jahangiri, A., Sepulveda, F. “The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data.” *Journal of Medical Systems*, 2019, 43, 20. doi:[10.1007/s10916-018-1137-9](https://doi.org/10.1007/s10916-018-1137-9). Prior; each recording run holds one class; not cited by the target. [wiki: doi-10.1007-s10916-018-1137-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10916-018-1137-9/article.md) [wiki: pmc-6299054-highgammastage](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6299054-highgammastage/article.md)
10. <a id="ref-10"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <https://openalex.org/W2975100131> Prior; one block per word against mixed blocks (Sec. 5.3.3). [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
11. <a id="ref-11"></a>Porbadnigk, A., Wester, M., Calliess, J., Schultz, T. “EEG-based Speech Recognition - Impact of Temporal Effects.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS)*, 2009. doi:[10.5220/0001554303760381](https://doi.org/10.5220/0001554303760381). Prior; block versus random word order; cited by the target (ref. 24).
12. <a id="ref-12"></a>AlSaleh, M., Moore, R., Christensen, H., Arvaneh, M. “Examining Temporal Variations in Recognizing Unspoken Words Using EEG Signals.” *2018 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2018. doi:[10.1109/SMC.2018.00173](https://doi.org/10.1109/SMC.2018.00173). Prior; block recording; cited by the target (ref. 32) at 87.4%.
13. <a id="ref-13"></a>Asghari Bejestani, M. R., Mohammadkhani, G. R., Gorgin, S., Nafisi, V. R., Farahani, G. R. “Classification of EEG Signals for Discrimination of Two Imagined Words.” *Signal and Data Processing (Journal of Signal and Data Processing)*, 2020, 17(2), 120. doi:[10.29252/jsdp.17.2.120](https://doi.org/10.29252/jsdp.17.2.120). Prior, same group; cited by the target (ref. 30).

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
- [`components/M06/imagined-speech-eeg-word-classification.csv`](../../components/M06/imagined-speech-eeg-word-classification.csv): M06 topic "imagined-speech-eeg-word-classification", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 48, 2 read in full)
- [`components/M12/imagined-speech-class-order-and-test-split.csv`](../../components/M12/imagined-speech-class-order-and-test-split.csv): M12 topic "imagined-speech-class-order-and-test-split", every candidate paper with its decision (6960 slot-filled, 7 pattern match, usual design in 4, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition](../cnn-architectures-and-feature-extraction-methods-for-eeg-imaginary-speech-recognition/) (2022). 37.6% on 11 KARA ONE prompts, below the 53-57% earlier whole-trial results; windows of one recording sit in both training and test, so the gains it claims are not shown.
- [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/) (2022). First word classification from single neurons in the supramarginal gyrus (about 90% and 76% over two five-word sets), but the words were spoken aloud with no acoustic or silent control.
- [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/) (2022). Self-attention standard: no attention-free baseline. Channel subset standard: 4 of 33 priors. Evaluation behind: 11.11% chance for 13 classes, no spread.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling, closed-lexicon beam search and a hand-squeeze stop are standard; one participant, and >9,000 words only offline.
- [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/) (2022). Adds low-frequency power (precedent: Pei 2011, Ikeda 2014) and phase-amplitude coupling (new) to imagined-speech ECoG decoding; CFC effect unshown: 12 of 144 uncorrected tests.
- [Imagined Speech Classification Using Six Phonetically Distributed Words](../imagined-speech-classification-using-six-phonetically-distributed-words/) (2022). On the shared six-word benchmark the paper's decoder scores 18.14% against a prior 45.00%; its 28.61% on new recordings has no comparator, and the phonetic-spread claim is confounded.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
