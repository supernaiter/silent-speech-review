# Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG/MEG Source Space

Magnabosco, Hauk. eNeuro, 2024. [doi:10.1523/ENEURO.0277-23.2023](https://doi.org/10.1523/ENEURO.0277-23.2023)

## Verdict

At publication there was no earlier result to beat: four-way semantic-category decoding of silently read words from source-estimated EEG and MEG stayed below 0.55 ROC AUC against a chance level of 0.5 [[1]](#ref-1), a task and metric no earlier or later word or concept classifier reports (Appendix); the nearest earlier source-space result, word identity from beamformed MEG, sat about 10 points above a 25% chance level [[2]](#ref-2). The one changed component, source-space input decoded per region or across regions with back-projected patterns [[3]](#ref-3), is standard: per-region source-space word classification precedes it [[2]](#ref-2), and the cross-region readout, absent from the 5 classified earlier classifiers (Appendix), changes how weights are read, not the decoder. By the authors' own account that readout was uninformative for the semantic effect, so their methodological conclusion rests on task decoding alone. The pooled semantic-decision model and the cross-task test put the same 250 words in training and test data (authors' code), so they do not separate category from word identity. Decoding is carried by abstract words, which in Table 1 also differ in frequency (23.64 against 11.03 to 19.67) and neighbourhood size (3.26 against 4.50 to 5.44).

## Against the field, component by component

### M06 Decoder input: source-space regions, per region or across regions

**Usual approach:** 4 of the 5 classified earlier EEG or MEG classifiers of word or concept identity or category read sensor channels or statistical components [[4]](#ref-4) [[5]](#ref-5) [[6]](#ref-6); the fifth classifies word identity from beamformed MEG, one searchlight region at a time [[2]](#ref-2) (Appendix). The paper decodes minimum-norm estimates of six a-priori regions per region or jointly, ranking regions by back-projected weights.

**State of the art:** as of 2026, no classifier in the Appendix reports four-way semantic category of read words on a shared metric, so the paper's below-0.55 AUC stands alone; the 2020 word-identity result [[2]](#ref-2) is a different task and metric.

The cross-region readout has no precedent among the 5 classified earlier classifiers, and none of 39 records with back-projection terms is an earlier word or concept classifier (Appendix). It is the same logistic regression on the same vertices followed by the transformation of [[3]](#ref-3), so the "for the first time" of the Significance Statement holds for pairing two readouts on one data set, not for either part.

The pairing did not pay off for semantics: the cross-region category clusters (328-412 and 524-568 ms) came with "drift-like" patterns, and the authors concede that patterns are less interpretable at low accuracy (Fig. 4). Where the readout was informative, task decoding exceeded 0.7 AUC by about 100 ms in every region (Fig. 3), and the authors note that regional differences may reflect sensor "visibility" (Discussion). No sensor-space classifier is run on the same trials, so whether source estimation adds or loses accuracy is untested. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading under lexical or semantic decision | Cued reading or viewing | – | standard |
| M02 Training-only supervision | Four category labels; task labels | Class labels | – | standard |
| M03 Training and adaptation | Per participant; three-trial averages; five-fold split | Per-participant training | – | standard |
| M04 Use-time action | Same 250 words in four task blocks | One task per data set | – | standard |
| M05 Sensors | Simultaneous EEG and MEG, individual MRI | Scalp EEG or MEG alone | – | standard |
| M06 Processing and decoding | Minimum-norm sources, six regions; logistic regression per region or across regions | Sensor-space input, of 5 classified earlier studies (4) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of four semantic categories, or the task | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Predefined categories; abstract class subsampled | Predefined stimulus classes | – | standard |
| M12 Evaluation | One-vs-rest ROC AUC; cluster permutation tests | Accuracy tested against chance | – | standard |
| M13 Device and cost | Offline; 18 healthy adults; laboratory MEG | Offline, healthy participants | – | standard |

## Where the claims outrun the evidence

- Item repetition. The pooled semantic-decision model concatenates three blocks presenting the same words (Methods), and the authors' code uses a shuffled plain five-fold split (category-decoding script, line 166). Per-block models, except the odour block, still decode more often than the lexical block (Table 2), but the cross-task test trains and tests on the same words, so "semantic information is at least partially stable across tasks" (Discussion) does not separate category from word-specific patterns; the visual region transfers at 184-240 ms before correction (Fig. 5).
- Lexical confound. Abstract words drive decoding (Fig. 6). The authors removed a word-length difference by subsampling, but Table 1 gives the abstract class the highest frequency and the smallest neighbourhood, and "well matched" (Discussion) carries no test.
- Distributed versus focal. Task effects exceed 0.7 AUC (Fig. 3), category effects stay below 0.55 (Fig. 4); fewer significant regions for the weaker effect is what lower signal-to-noise predicts, so "stimulus effects are more focal" (Abstract) is not separated from effect size<!--calc-->. Identical early time courses in all six regions are also what spatial spread of a minimum-norm inverse produces (Fig. 3A).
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
- M06, noninvasive-speech-decoding-source-space-features (topic table, appended). Inclusion rule: classifiers of the identity or semantic category of words or object concepts from scalp EEG or MEG, elicited by reading, listening, viewing or concept imagery, taken from the brain-concept-label-granularity topic table merged by title, plus EEG or MEG word and concept decoders found by a keyword scan of titles and component descriptions and the decoders the target cites; reviews, data descriptors, intracranial or fMRI recordings, analyses without a classifier, relatedness detectors, speech-segment identification and odours excluded; versions merged by title. Designs: classifier input in an anatomical source space versus sensor channels or statistical components; among source-space inputs, a classifier per region versus one classifier across regions read through back-projected patterns. Counts: 7,345 unique studies slot-filled and 655 unique studies by pattern match in the topic table (all years); 32 candidates decided for this review: 23 included (12 prior, 4 [concurrent], 7 [later]), 8 excluded plus the target, 6 merged as versions. Design labels for the 12 prior: sensor space 4 ([[5]](#ref-5), [[4]](#ref-4), [[6]](#ref-6), and one imagined-concept EEG classifier on independent components), source space per region 1 [[2]](#ref-2), one classifier across regions with back-projected patterns 0, unclassified 7 (object-image and word decoders without source text, three of them cited by the target). Keyword scan of the whole collection (main text) for back-projection or Haufe terms with a source-estimation term, EEG or MEG and decoding: 39 records, none an earlier word or concept classifier. Known-item recall: 1.0 (2 of 2) for this review's seeds; 1.0 in the topic table. Read: [[2]](#ref-2), [[4]](#ref-4).
- Same-group work not in the counts: the analysis of the same recordings with evoked responses and connectivity, without a decoder [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-semantics-from-dynamic-brain-activation-patterns-from-trials-to-task-in-eeg.bib](decoding-semantics-from-dynamic-brain-activation-patterns-from-trials-to-task-in-eeg.bib).

1. <a id="ref-1"></a>Magnabosco, F., Hauk, O. “Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG/MEG Source Space.” *eNeuro*, 2024, 11(3), ENEURO.0277-23.2023. doi:[10.1523/ENEURO.0277-23.2023](https://doi.org/10.1523/ENEURO.0277-23.2023). Target. Preprint bioRxiv doi:10.1101/2023.07.20.549326 (posted 2023-07-24); eNeuro version online 2024-02-06. [wiki: pmc-10913025-eegsem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10913025-eegsem/article.md)
2. <a id="ref-2"></a>Keitel, A., Gross, J., Kayser, C. “Shared and modality-specific brain regions that mediate auditory and visual word comprehension.” *eLife*, 2020, 9, e56972. doi:[10.7554/eLife.56972](https://doi.org/10.7554/eLife.56972). Prior; word identity classified from beamformed MEG source activity, grid-point searchlight. [wiki: doi-10.7554-eLife.56972](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7554-eLife.56972/article.md) [wiki: pmc-7470824-avmodal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7470824-avmodal/article.md)
3. <a id="ref-3"></a>Haufe, S., Meinecke, F., Görgen, K., Dähne, S., Haynes, J., Blankertz, B., et al. “On the interpretation of weight vectors of linear models in multivariate neuroimaging.” *NeuroImage*, 2014, 87, 96-110. doi:[10.1016/j.neuroimage.2013.10.067](https://doi.org/10.1016/j.neuroimage.2013.10.067). Prior; method for back-projecting classifier weights to activation patterns, cited by the target.
4. <a id="ref-4"></a>Ling, S., Lee, A. C. H., Armstrong, B. C., Nestor, A. “How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction.” *Human Brain Mapping*, 2019, 40(17), 5056-5068. doi:[10.1002/hbm.24757](https://doi.org/10.1002/hbm.24757). Prior; read-word identity from 64-channel scalp EEG. [wiki: pmc-6865374-worddecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6865374-worddecode/article.md)
5. <a id="ref-5"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; sensor-space EEG and MEG word recognition. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
6. <a id="ref-6"></a>Ebrahiminia, F., Cichy, R. M., Khaligh-Razavi, S. “A multivariate comparison of electroencephalogram and functional magnetic resonance imaging to electrocorticogram using visual object representations in humans.” *Frontiers in Neuroscience*, 2022, 16, 983602. doi:[10.3389/fnins.2022.983602](https://doi.org/10.3389/fnins.2022.983602). Prior; object-image classification from scalp EEG channels. [wiki: pmc-9624066-eegfmricompare](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9624066-eegfmricompare/article.md)
7. <a id="ref-7"></a>Rahimi, S., Farahibozorg, S., Jackson, R., Hauk, O. “Task modulation of spatiotemporal dynamics in semantic brain networks: An EEG/MEG study.” *NeuroImage*, 2022, 246, 118768. doi:[10.1016/j.neuroimage.2021.118768](https://doi.org/10.1016/j.neuroimage.2021.118768). Prior; same group and same recordings (evoked responses and connectivity, no decoder); preprint bioRxiv doi:10.1101/2021.06.28.450126.
