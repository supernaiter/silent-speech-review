# Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG/MEG Source Space

Magnabosco, Hauk. eNeuro, 2024. [doi:10.1523/ENEURO.0277-23.2023](https://doi.org/10.1523/ENEURO.0277-23.2023)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent reading under lexical or semantic decision | Cued reading or viewing |  | ● Standard (Same blocks for training and test.) |
| M02 Teacher signal | Four category labels; task labels | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Per participant; three-trial averages; five-fold split | Per-participant training |  | ● Standard (Folds not grouped by word.) |
| M04 Use-time act | Same 250 words in four task blocks | One task per data set |  | ● Standard (Enables a cross-task test; repeats words.) |
| M05 Sensing | Simultaneous EEG and MEG, individual MRI | Scalp EEG or MEG alone |  | ● Standard (Usual for minimum-norm estimation.) |
| M06 Decoding | Minimum-norm sources, six regions; logistic regression per region or across regions | Sensor-space input | 5 of 7 | ● Standard (Per-region and whole-cortex minimum-norm decoding precede it [@sudre2012tracking]; the per-region back-projected readout changes interpretation only.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed set.) |
| M08 Output | One of four semantic categories, or the task | Class label |  | ● Standard (Closed set.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline analysis.) |
| M10 Correction | None | None |  | – Not applicable (Offline analysis.) |
| M11 Eval reference | Predefined categories; abstract class subsampled | Predefined stimulus classes |  | ● Standard (Abstract words differ in frequency, mainly from auditory and visual words (Table 1).) |
| M12 Evaluation | One-vs-rest ROC AUC; cluster permutation tests | Accuracy tested against chance |  | ● Standard (No sensor-space baseline; repeated words across folds.) |
| M13 Hardware & limits | Offline; 18 healthy adults; laboratory MEG | Offline, healthy participants |  | ● Standard (Not a device study.) |

</details>

## Verdict

At publication there was no earlier result on this measure: four-way semantic-category decoding of silently read words from source-estimated EEG and MEG stayed below 0.55 ROC AUC against a chance level of 0.5 [[1]](#ref-1), a task and metric none of the 7 classified earlier word or concept classifiers reports (Appendix); the nearest earlier category result is living versus non-living decoding of written words from MEG and EEG sensors, 76% against 50% chance [[2]](#ref-2). The one changed component, source-space input decoded per region or across regions with back-projected patterns [[3]](#ref-3), is standard: per-region and whole-cortex minimum-norm decoding precede it [[4]](#ref-4), and the per-region readout of back-projected patterns, absent from the classified earlier classifiers (Appendix), changes how weights are read, not the decoder. The authors found those patterns "less informative" for the semantic effect, so their methodological conclusion rests mainly on task decoding. The pooled semantic-decision model and the cross-task test put the same 200 words in training and test data (authors' code), so they do not separate category from word identity. Decoding is carried by abstract words, which in Table 1 also differ in frequency (23.64 against 11.03 to 19.67) and neighbourhood size (3.26 against 4.50 to 5.44).

## Against the field, component by component

### M06 Decoder input: source-space regions, per region or across regions

**Usual approach:** 5 of the 7 classified earlier EEG or MEG classifiers of word or concept identity or category read sensor channels or statistical components [[2]](#ref-2) [[5]](#ref-5); two use source space: minimum-norm estimates of 67 regions and of the whole cortex for semantic features of written nouns [[4]](#ref-4), and beamformer searchlights for heard and lip-read words [[6]](#ref-6) (Appendix). The paper uses six a-priori regions.

**State of the art:** as of 2026, no classified study in the Appendix reports four-way semantic category of read words on a shared metric; the 2011 binary result [[2]](#ref-2) is a different task and metric.

Whole-cortex and per-region source classifiers on one data set already appear in [[4]](#ref-4). Only the per-region readout of one cross-region classifier through back-projected patterns lacks a precedent among the classified earlier classifiers, and none of 39 records with back-projection terms is an earlier word or concept classifier (Appendix). It is the same logistic regression followed by the transformation of [[3]](#ref-3), so the "for the first time" of the Significance Statement holds for pairing two readouts on one data set, not for either part.

The pairing did not pay off for semantics: the cross-region category clusters (328-412 and 524-568 ms) came with "drift-like" patterns, and the authors concede that patterns are less interpretable at low accuracy (Fig. 4). Where the readout was informative, lexical-versus-semantic task decoding exceeded 0.7 AUC by about 100 ms in every region, while semantic-versus-semantic decoding peaked below 0.7 (Fig. 3), and the authors note that regional differences may reflect sensor "visibility" (Discussion). No sensor-space classifier is run on the same trials. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading under lexical or semantic decision | Cued reading or viewing | – | standard |
| M02 Training-only supervision | Four category labels; task labels | Class labels | – | standard |
| M03 Training and adaptation | Per participant; three-trial averages; five-fold split | Per-participant training | – | standard |
| M04 Use-time action | Same 250 words in four task blocks | One task per data set | – | standard |
| M05 Sensors | Simultaneous EEG and MEG, individual MRI | Scalp EEG or MEG alone | – | standard |
| M06 Processing and decoding | Minimum-norm sources, six regions; logistic regression per region or across regions | Sensor-space input, of 7 classified earlier studies (5) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of four semantic categories, or the task | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Predefined categories; abstract class subsampled | Predefined stimulus classes | – | standard |
| M12 Evaluation | One-vs-rest ROC AUC; cluster permutation tests | Accuracy tested against chance | – | standard |
| M13 Device and cost | Offline; 18 healthy adults; laboratory MEG | Offline, healthy participants | – | standard |

## Where the claims outrun the evidence

- Item repetition. The pooled semantic-decision model concatenates three blocks of the same words (Methods) under a shuffled plain five-fold split (authors' code, line 166). Per-block models (Table 2) partly answer this, but the cross-task test trains and tests on the same words, so "semantic information is at least partially stable across tasks" (Discussion) does not separate category from word-specific patterns; the visual region transfers at 184-240 ms before correction (Fig. 5).
- Lexical confound. Abstract words drive decoding (Fig. 6). The authors removed a word-length difference by subsampling, but Table 1 gives the abstract class the highest frequency and the smallest neighbourhood, mainly against auditory and visual words<!--calc-->, and "well matched" (Discussion) carries no test.
- Distributed versus focal. Lexical-versus-semantic task effects exceed 0.7 AUC (Fig. 3), category effects stay below 0.55 (Fig. 4); fewer significant regions for the weaker effect is what lower signal-to-noise predicts, so "stimulus effects are more focal" (Abstract) is not separated from effect size. Very similar early time courses in all six regions are also what spatial spread of a minimum-norm inverse produces (Fig. 3A).
- Blocked tasks. Chance-level baseline decoding (Discussion) does not exclude stimulus-locked block differences in attention or response set (Fig. 3).

## What the field needs next

- M12: category and cross-task decoding with folds grouped by word.
- M11: categories matched on frequency and neighbourhood size, or these decoded as control labels.
- M06: a sensor-space classifier on the same trials, and a cross-talk analysis of the six regions.
- M04: tasks cued trial by trial, separating task set from block state.

## Questions for the authors

- Are a word's presentations kept in one fold in the pooled and cross-task analyses?
- What are the peak category AUC values per region, and how many of the 18 participants exceed chance individually?
- Were frequency and neighbourhood size tested across the four classes?
- How much do the six regional estimates leak into each other?

## Appendix: literature search

- Window: target first public 2023-07 (bioRxiv, posted 2023-07-24; eNeuro version online 2024-02-06); prior before 2023-01; [concurrent] 2023-01 to 2024-01; [later] after 2024-01.
- M06, noninvasive-speech-decoding-source-space-features (topic table, appended). Inclusion rule: classifiers of the identity or semantic category of words or object concepts from scalp EEG or MEG, elicited during reading, listening, viewing or concept imagery, taken from the brain-concept-label-granularity topic table merged by title, plus EEG or MEG word and concept decoders found by a keyword scan of titles and component descriptions and the decoders the target cites; reviews, data descriptors, intracranial or fMRI recordings, analyses without a classifier, relatedness detectors, speech-segment identification and odours excluded; versions merged by title. Designs: classifier input in an anatomical source space versus sensor channels or statistical components; among source-space inputs, a classifier per region versus one classifier across regions read through back-projected patterns. Counts: 7,345 unique studies slot-filled and 655 unique studies by pattern match in the topic table (all years); 34 candidates decided for this review: 24 included (14 prior, 4 [concurrent], 6 [later]), 9 excluded plus the target, 6 merged as versions. Design labels for the 14 prior: sensor space 5 ([[7]](#ref-7), [[2]](#ref-2), [[5]](#ref-5), [[8]](#ref-8), and one imagined-concept EEG classifier on independent components), source space 2 (per region and whole cortex [[4]](#ref-4); per searchlight region [[6]](#ref-6)), one cross-region classifier read per region through back-projected patterns 0, unclassified 7 (object-image and word decoders without source text, three of them cited by the target). Sudre et al. 2012 and Chan et al. 2011 are added from outside the collection. Keyword scan of the whole collection (main text) for back-projection or Haufe terms with a source-estimation term, EEG or MEG and decoding: 39 records, none an earlier word or concept classifier. Known-item recall: 1.0 (2 of 2) for this review's seeds; 1.0 in the topic table. Read: [[2]](#ref-2), [[4]](#ref-4), [[6]](#ref-6), [[5]](#ref-5).
- Same-group work not in the counts: the analysis of the same recordings with evoked responses and connectivity, without a decoder [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Magnabosco, F., Hauk, O. “Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG/MEG Source Space.” *eNeuro*, 2024, 11(3), ENEURO.0277-23.2023. doi:[10.1523/ENEURO.0277-23.2023](https://doi.org/10.1523/ENEURO.0277-23.2023). Target. Preprint bioRxiv doi:10.1101/2023.07.20.549326 (posted 2023-07-24); eNeuro version online 2024-02-06. [wiki: pmc-10913025-eegsem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10913025-eegsem/article.md)
2. <a id="ref-2"></a>Chan, A. M., Halgren, E., Marinkovic, K., Cash, S. S. “Decoding word and category-specific spatiotemporal representations from MEG and EEG.” *NeuroImage*, 2011, 54(4), 3028-3039. doi:[10.1016/j.neuroimage.2010.10.073](https://doi.org/10.1016/j.neuroimage.2010.10.073). Prior; written and spoken words, living versus non-living category from MEG and EEG sensors.
3. <a id="ref-3"></a>Haufe, S., Meinecke, F., Görgen, K., Dähne, S., Haynes, J., Blankertz, B., et al. “On the interpretation of weight vectors of linear models in multivariate neuroimaging.” *NeuroImage*, 2014, 87, 96-110. doi:[10.1016/j.neuroimage.2013.10.067](https://doi.org/10.1016/j.neuroimage.2013.10.067). Prior; method for back-projecting classifier weights to activation patterns, cited by the target.
4. <a id="ref-4"></a>Sudre, G., Pomerleau, D., Palatucci, M., Wehbe, L., Fyshe, A., Salmelin, R., et al. “Tracking neural coding of perceptual and semantic features of concrete nouns.” *NeuroImage*, 2012, 62(1), 451-463. doi:[10.1016/j.neuroimage.2012.04.048](https://doi.org/10.1016/j.neuroimage.2012.04.048). Prior; semantic features of written nouns decoded from MEG minimum-norm sources per region (67) and across the cortex.
5. <a id="ref-5"></a>Ling, S., Lee, A. C. H., Armstrong, B. C., Nestor, A. “How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction.” *Human Brain Mapping*, 2019, 40(17), 5056-5068. doi:[10.1002/hbm.24757](https://doi.org/10.1002/hbm.24757). Prior; read-word identity from 64-channel scalp EEG. [wiki: pmc-6865374-worddecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6865374-worddecode/article.md)
6. <a id="ref-6"></a>Keitel, A., Gross, J., Kayser, C. “Shared and modality-specific brain regions that mediate auditory and visual word comprehension.” *eLife*, 2020, 9, e56972. doi:[10.7554/eLife.56972](https://doi.org/10.7554/eLife.56972). Prior; word identity classified from beamformed MEG source activity, grid-point searchlight. [wiki: doi-10.7554-eLife.56972](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7554-eLife.56972/article.md) [wiki: pmc-7470824-avmodal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7470824-avmodal/article.md)
7. <a id="ref-7"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; sensor-space EEG and MEG word recognition. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
8. <a id="ref-8"></a>Ebrahiminia, F., Cichy, R. M., Khaligh-Razavi, S. “A multivariate comparison of electroencephalogram and functional magnetic resonance imaging to electrocorticogram using visual object representations in humans.” *Frontiers in Neuroscience*, 2022, 16, 983602. doi:[10.3389/fnins.2022.983602](https://doi.org/10.3389/fnins.2022.983602). Prior; object-image classification from scalp EEG channels. [wiki: pmc-9624066-eegfmricompare](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9624066-eegfmricompare/article.md)
9. <a id="ref-9"></a>Rahimi, S., Farahibozorg, S., Jackson, R., Hauk, O. “Task modulation of spatiotemporal dynamics in semantic brain networks: An EEG/MEG study.” *NeuroImage*, 2022, 246, 118768. doi:[10.1016/j.neuroimage.2021.118768](https://doi.org/10.1016/j.neuroimage.2021.118768). Prior; same group and same recordings (evoked responses and connectivity, no decoder); preprint bioRxiv doi:10.1101/2021.06.28.450126.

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
- [`components/M06/noninvasive-speech-decoding-source-space-features.csv`](../../components/M06/noninvasive-speech-decoding-source-space-features.csv): M06 topic "noninvasive-speech-decoding-source-space-features", every candidate paper with its decision (7345 slot-filled, 655 pattern match, usual design in 8, 6 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Transcranial Magnetic Stimulation Facilitates Neural Speech Decoding](../transcranial-magnetic-stimulation-facilitates-neural-speech-decoding/) (2024). Reports only Bayes factors for differences between stimulation sites, with no absolute decoding accuracy; 2 of 14 tests reach 3, so the claim that TMS helps decoding is not shown.
- [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/) (2024). Standard sensor and decoder: one throat strain channel, small CNN. 95.25% on 20 words, with split grouping and production mode unstated, does not show silent, session-independent decoding.
- [Unvoiced: Designing an LLM-assisted Unvoiced User Interface using Earables](../unvoiced-designing-an-llm-assisted-unvoiced-user-interface-using-earables/) (2024). Twin-IMU earable captures jaw motion during unvoiced speech; spectrograms are transcribed by Whisper and gaps filled by GPT-4, giving 93-99% task completion and 0.07-0.14 WER across 19 users.
- [NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models](../nam-to-speech-conversion-with-multitask-enhanced-autoregressive-models/) (2025). Lowest murmur-to-speech error on three of four speakers of two public corpora when published (16.97% vs 20.78% WER), with more training data; the 59.19% headline uses a weakened baseline.
- [Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning](../poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult/) (2025). Sensing, shared model and joint word-plus-identity output are each standard; whisper adds nothing over the 91.4% ultrasonic-only baseline, and impostors are training participants (evaluation behind).
- [Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm](../silent-speech-sentence-recognition-with-six-axis-accelerometers-using-conformer-and-ctc-algorith/) (2025). CTC decoder, concatenated training sentences and six IMUs are standard: CTC silent-phrase decoding predates it; 97.17% is a word ratio on 4 people, split unstated.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
