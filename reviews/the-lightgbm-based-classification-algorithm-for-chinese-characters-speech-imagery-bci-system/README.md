# The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system

Pan, H., Li, Z., Tian, C., Wang, L., Fu, Y., Qin, X., Liu, F. *Cognitive Neurodynamics*, 2023, 17(2), 373–384 (online 2022-06-26). doi:[10.1007/s11571-022-09819-w](https://doi.org/10.1007/s11571-022-09819-w)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Healthy adults, untrained | Cued trials |  | ● Standard (Eight right-handed subjects aged 22-27.) |
| M02 Teacher signal | Class labels | Class labels |  | ● Standard (Binary labels.) |
| M03 Train / calibrate | Per subject; settings set empirically | Per-subject calibration |  | ● Standard (Selection data not named; see M12.) |
| M04 Use-time act | Silent reading of two characters, offline | Cued imagined speech |  | ● Standard (Rest taken from the post-imagery relaxation period.) |
| M05 Sensing | 30 or 15 channels, by subject | Recorded montage |  | ● Standard (Montage and subjects confounded (A1-A2 vs B1-B6).) |
| M06 Decoding | LightGBM on wavelet-packet energies | No boosted classifier | 47 of 54 | ▲ Ahead (Boosted trees in 2 of 54 priors (Appendix); gain over the 2013 result exceeds the paper's 2.67-point run spread.) |
| M07 Runtime aids | None; binary | None |  | ● Standard (No language model.) |
| M08 Output | One of two labels | Class label |  | ● Standard (Three binary tasks.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue-defined labels | Cue-defined labels |  | ● Standard (No behavioural check of imagery.) |
| M12 Evaluation | Random 10-fold CV, 20 repeats; no selection data | No selection data named | 31 of 38 | ● Standard (No selection data named in 31 of 38 priors with an available article (Appendix, upper bound); baselines' settings not given.) |
| M13 Hardware & limits | Offline | Offline |  | – Not applicable (No online use.) |

</details>

## Verdict

The paper's Table 2 means [[1]](#ref-1) on the eight-subject Chinese-character imagery recordings of Wang et al. [[2]](#ref-2), 89.21% (left vs rest), 87.37% (one vs rest) and 75.19% (left vs one), were the best reported on these recordings at publication, above the only earlier result, 83.97%, 83.22% and 66.87% for the original study, whose split is not stated; two of eight subjects score lower than in 2013 on both character-vs-rest tasks, and no later result on these recordings was found (Appendix). The changed component is the classifier (M06): boosted trees were already used for imagined-speech EEG on another dataset [[3]](#ref-3), [[4]](#ref-4), so the design is standard, but the gain over Wang et al. exceeds the paper's own run-to-run spread, and on the same features the paper's SVM falls below the 2013 result, so M06 is ahead on these recordings. Evaluation (M12) follows the usual practice and is not a reason to discount the result, but the selection data for the LightGBM settings and the baselines' settings are not given. The left-hemisphere claim compares different people, and the stated gains mix absolute and relative units.

## Against the field, component by component

### M06 Classifier: gradient-boosted trees on wavelet-packet energies

**Usual approach:** 47 of 54 earlier scalp-EEG imagined-speech decoders use no boosted classifier (Appendix): prototype matching, sparse logistic regression, LDA or ELM [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), random forests [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), SVM, or CNN and recurrent networks. Boosted trees are the decoder in 2 of the 54, both XGBoost by Saha et al. on KARA ONE [[3]](#ref-3), [[4]](#ref-4), and a compared classifier in Balaji et al. [[12]](#ref-12), as reported in [[13]](#ref-13). The paper cites neither study by Saha et al. nor Balaji et al. (§ References).

**State of the art:** No later result on these recordings was found (Appendix). For context only, a [later] 2026 benchmark on other public datasets under nested 5x5 cross-validation finds within-category pairs "mostly at or near chance", best 62.7% [[14]](#ref-14); protocol, windows and tasks differ from the paper's.

Against Wang et al. the Table 2 means rise by 5.24, 4.15 and 8.32 points<!--calc-->. LightGBM accuracies for the same subjects differ between Table 2 and Tables 3-5 by up to 2.67 points (left vs one, B4), the paper's own run-to-run spread, so the gain exceeds it<!--calc-->. Tables 3-5 locate the gain in the classifier: on the same features (folds not stated), the SVM averages 81.16% on left vs rest (Table 3 mean), below the 83.97% listed for 2013, while LightGBM averages 89.62%; LightGBM is higher than the best baseline for every subject and task, by 0.33 to 14.15 points<!--calc-->. Verdict: ahead by result on these recordings; the design is standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Healthy adults, untrained | Cued trials | – | standard |
| M02 Training-only supervision | Class labels | Class labels | – | standard |
| M03 Training and adaptation | Per subject; settings set empirically | Per-subject calibration | – | standard |
| M04 Use-time action | Silent reading of two characters, offline | Cued imagined speech | – | standard |
| M05 Sensors | 30 or 15 channels, by subject | Recorded montage | – | standard |
| M06 Processing and decoding | LightGBM on wavelet-packet energies | No boosted classifier (47) | – | ahead |
| M07 Lexicon and LM | None; binary | None | – | standard |
| M08 Output | One of two labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue-defined labels | Cue-defined labels | – | standard |
| M12 Evaluation | Random 10-fold CV, 20 repeats; no selection data | No selection data named (31) | – | standard |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- The abstract's gains of 5.24%, 4.90% and 12.44% mix units: 5.24 is absolute, 12.44 is the relative gain (8.32 points over 66.87%), and 4.90 matches neither the absolute (4.15) nor the relative (4.99%) one-vs-rest difference<!--calc-->. The Introduction gives Wang et al.'s one-vs-rest result as 82.19% where Table 2 has 83.22%, and the Conclusions give 87.28% where Table 2 has 87.37%.
- LightGBM accuracies in Table 2 and Table 3 differ for 7 of 8 subjects (left vs rest), so the two tables report different runs of one method.
- LightGBM settings were set "empirically" without named selection data, and the SVM, LDA and ELM settings are not given (§ Process implementation; § Comparison with traditional classifiers); no statistical test supports the abstract's "statistical analysis methods".
- Table 1 gives a learning rate of 0.01, the text 0.1; with min_data_in_leaf of 20 and about 135-200 training samples, a tree holds at most 6-10 leaves, so num_leaves of 500 never binds<!--calc--> (Table 1; § Process implementation).
- "Rest" is the 6-8 s relaxation after imagery in the same trial, so character-vs-rest accuracy can reflect any task-versus-relax difference (§ Process implementation).
- The 15-channel left-hemisphere "sufficient" claim (§ The performance of proposed method) compares subjects B1-B6 with two other people.

## What the field needs next

- M12: nested cross-validation with every classifier tuned on inner folds, margins reported with spread.
- M06: XGBoost and random forest on the same features, to separate boosting from bagging.
- M05: the 15-channel subset tested within the 30-channel subjects.

## Questions for the authors

- On which data were the LightGBM settings chosen, and were the baselines tuned on the same folds?
- Was the learning rate 0.01 or 0.1?
- How many rest segments per trial enter the character-vs-rest tasks?
- Which split produced the Wang et al. values in Table 2?

## Appendix: literature search

Population for both topics: scalp-EEG imagined, covert or inner speech closed-set decoders first public before 2021-12 (target online 2022-06; [concurrent] 2021-12 to 2022-12). Prior studies 54: 38 with a source in the collection (the published study list of the M12 split-and-selection table dated before 2021-12, less one speaker-identification study), 15 decoders the collection lacks (11 cited by the target, 4 listed in the earlier M06 entry) and Balaji 2017 reported in [[13]](#ref-13). Reviews, datasets without a decoder, speaker identification, fNIRS-only and intracranial recordings excluded; versions merged by title. Later results on the Wang 2013 recordings: none among the [concurrent] and [later] imagined-speech decoders of the collection that name Chinese or Mandarin in the title (each checked for its data source); the recordings are released on request only.

- M06 elm-classifier-imagined-speech-eeg. Inclusion rule: gradient-boosted trees or other boosting as the classifier against non-boosted shallow classifiers and networks; boosting named only in related work or references does not count. Slot-filled 7,345; keyword matches 167 unique studies. Prior designs: boosted trees as decoder 2, boosting compared but not the decoder 1, no boosted classifier 47, unclassified 4 (no classifier stated by the citing paper). Keyword search for LightGBM, XGBoost, CatBoost, gradient boost, GBDT, AdaBoost and boosted trees over all records with imagined-speech and EEG terms, reference lists removed: 82 records; every record first public before 2021-12 decided (two decoders, one reference title, one reported comparison, one related-work mention, one review). Read: [[3]](#ref-3), [[4]](#ref-4), [[10]](#ref-10), [[9]](#ref-9), [[11]](#ref-11), [[13]](#ref-13), [[14]](#ref-14); earlier reads of the topic table: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8). Known-item recall of the topic table 0.4; the keyword search recovers both known boosted-tree decoders (2 of 2).
- M12 imagined-speech-eeg-split-repetition-and-selection. Inclusion rule: selection data named apart from the test data and applied to every compared classifier, against settings chosen without stated selection data. Slot-filled 6,960; keyword matches 167 unique studies. Prior designs among the 38 with a source: selection data named 7 (nested cross-validation 2), none named 31 (keyword matches, upper bound); 16 with no source in the collection unclassified. Read: [[4]](#ref-4), [[11]](#ref-11), [[14]](#ref-14). Known-item recall of the topic table 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Pan, H., Li, Z., Tian, C., Wang, L., Fu, Y., Qin, X., et al. “The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system.” *Cognitive Neurodynamics*, 2023, 17(2), 373–384. doi:[10.1007/s11571-022-09819-w](https://doi.org/10.1007/s11571-022-09819-w). Target. [wiki: doi-10.1007-s11571-022-09819-w](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-022-09819-w/article.md)
2. <a id="ref-2"></a>Wang, L., Zhang, X., Zhong, X., Zhang, Y. “Analysis and classification of speech imagery EEG for BCI.” *Biomedical Signal Processing and Control*, 2013, 8(6), 901–908. doi:[10.1016/j.bspc.2013.07.011](https://doi.org/10.1016/j.bspc.2013.07.011). Prior; source of the target's data; values as listed in the target's Table 2.
3. <a id="ref-3"></a>Saha, P., Fels, S., Abdul-Mageed, M. “Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts.” *ICASSP 2019 - 2019 IEEE International Conference on Acoustics, Speech and Signal Processing*, 2019, 2762–2766. doi:[10.1109/ICASSP.2019.8682330](https://doi.org/10.1109/ICASSP.2019.8682330). arXiv:[1904.04358](https://arxiv.org/abs/1904.04358). Prior; XGBoost as the final classifier on imagined-speech EEG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts) [wiki: arxiv-1904.04358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04358/article.md)
4. <a id="ref-4"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Interspeech 2019*, 2019, 141–145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; XGBoost final classifier; settings chosen on a development set. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
5. <a id="ref-5"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965–14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; least-squares prototype matching of EEG for words, no boosted classifier. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
6. <a id="ref-6"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; sparse multinomial logistic regression, nested cross-validation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
7. <a id="ref-7"></a>Jahangiri, A., Sepulveda, F. “The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data.” *Journal of Medical Systems*, 2019, 43(2), 20. doi:[10.1007/s10916-018-1137-9](https://doi.org/10.1007/s10916-018-1137-9). Prior; pseudo-LDA on covert speech EEG. [wiki: doi-10.1007-s10916-018-1137-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10916-018-1137-9/article.md) [wiki: pmc-6299054-highgammastage](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6299054-highgammastage/article.md)
8. <a id="ref-8"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). Prior; ELM and kernel ELM against SVM and LDA; target ref. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)
9. <a id="ref-9"></a>Torres García, A. A., Reyes García, C. A., Villaseñor Pineda, L. “Toward a silent speech interface based on unspoken speech.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2012)*, 2012, 370–373. doi:[10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373). Prior; random forest and bagged random forest among four classifiers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/toward-a-silent-speech-interface-based-on-unspoken-speech) [wiki: doi-10.5220-0003769603700373](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003769603700373/article.md)
10. <a id="ref-10"></a>Tøttrup, L., Leerskov, K., Hadsund, J. T., Kamavuako, E. N., Kæseler, R. L., Jochumsen, M. “Decoding covert speech for intuitive control of brain-computer interfaces based on single-trial EEG: a feasibility study.” *2019 IEEE 16th International Conference on Rehabilitation Robotics (ICORR)*, 2019. doi:[10.1109/ICORR.2019.8779499](https://doi.org/10.1109/ICORR.2019.8779499). Prior; 128-tree random forest on covert speech EEG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-covert-speech-for-intuitive-control-of-brain-computer-interfaces-based-on-single-trial-eeg-) [wiki: rs-31374711-coverteegltj](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-31374711-coverteegltj/article.md)
11. <a id="ref-11"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Prior; nested cross-validation tuning every classifier, random forest among the benchmarks. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined) [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md)
12. <a id="ref-12"></a>Balaji, A., Haldar, A., Patil, K., Ruthvik, T. S., Valliappan, C. A., Jartarkar, M., et al. “EEG-based classification of bilingual unspoken speech using ANN.” *2017 39th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2017. doi:[10.1109/EMBC.2017.8037000](https://doi.org/10.1109/EMBC.2017.8037000). Prior; SVM, random forest, AdaBoost and ANN compared, as reported by Alsaleh 2019.
13. <a id="ref-13"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <https://etheses.whiterose.ac.uk/24588/> Prior; reports Balaji et al. 2017. [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
14. <a id="ref-14"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; subject-specific nested cross-validation benchmark over public imagined-speech EEG datasets, with oracle-selection differences. [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)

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
- [`components/M06/elm-classifier-imagined-speech-eeg.csv`](../../components/M06/elm-classifier-imagined-speech-eeg.csv): M06 topic "elm-classifier-imagined-speech-eeg", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 4, 5 read in full)
- [`components/M12/imagined-speech-eeg-split-repetition-and-selection.csv`](../../components/M12/imagined-speech-eeg-split-repetition-and-selection.csv): M12 topic "imagined-speech-eeg-split-repetition-and-selection", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 24, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A high-performance neuroprosthesis for speech decoding and avatar control](../a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/) (2023). Text, voice and avatar from ECoG in one participant hold as a demonstration; sensor and decoder are standard, and an LM trained on the test pool inflates the text result.
- [A high-performance speech neuroprosthesis](../a-high-performance-speech-neuroprosthesis/) (2023). First online large-vocabulary decoder of attempted speech: 23.8% WER on 125,000 words, one participant; the same design now reaches 2.5%. Its credit to spiking resolution is untested.
- [BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0](../braintalker-low-resource-brain-to-speech-synthesis-with-transfer-learning-using-wav2vec-2-0/) (2023). No shared benchmark: 0.90 correlation on 13 mel bins from one patient, not comparable to earlier 0.69; first frozen speech-pretrained front end on raw ECoG, but its benefit is within error bars.
- [Cross-Modal Mutual Learning for Cued Speech Recognition](../cross-modal-mutual-learning-for-cued-speech-recognition/) (2023). First recogniser for Mandarin cued speech (9.7% character error, one cuer); on French (24.9% vs 20.37% earlier) and British English it trails earlier results the paper leaves out.
- [Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation](../cuing-without-sharing-a-federated-cued-speech-recognition-framework-via-mutual-knowledge-distillatio/) (2023). Lowest error on the Mandarin four-cuer cued speech set when published (14.8% vs 24.5%), since superseded; first federated cued speech recogniser, but plain federated averaging already reached 17.8%.
- [Decoding and synthesizing tonal language speech from brain activity](../decoding-and-synthesizing-tonal-language-speech-from-brain-activity/) (2023). Separate tone and syllable streams are standard: tone sub-networks and recognize-then-synthesize exist in earlier interfaces. Synthesis evaluation is behind: no decoder-level null.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
