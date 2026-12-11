# Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces: Regionally Distributed Sensor Placement Strategy Considering Articulatory Dynamics

Heejin Choi, Sungmin Jung, Jangjay Sohn, Chang-Hwan Im. Research Square preprint, 2026. [doi:10.21203/rs.3.rs-10442598/v1](https://doi.org/10.21203/rs.3.rs-10442598/v1)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Prompted silent repetitions, five sessions | Prompted repetitions |  | ● Standard (–) |
| M02 Teacher signal | Word class labels | Class labels |  | ● Standard (–) |
| M03 Train / calibrate | Subject-dependent, three sessions to train | Per-speaker training |  | ● Standard (–) |
| M04 Use-time act | Silent English words, 20 Korean speakers | Silent articulation by healthy speakers |  | ● Standard (–) |
| M05 Sensing | Ten face and neck accelerometers, all 1,023 subsets scored, five kept | Subsets scored with trained decoders | 9 of 24 | ● Standard (Region grouping new; exhaustive search not (Appendix).) |
| M06 Decoding | CNN-BiLSTM from the 2023 system | Neural network classifier |  | ● Standard (–) |
| M07 Runtime aids | None, closed set of 100 words | None (closed set) |  | – Not applicable (–) |
| M08 Output | Word class | Word or phrase class |  | ● Standard (–) |
| M09 Confirmation | Predicted word shown in a demonstration video | None |  | ● Standard (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | Prompted word labels | Prompted labels |  | ● Standard (–) |
| M12 Evaluation | Session folds; sets chosen and compared on the same test folds | Selection on reported accuracies |  | ● Standard (Undoes the five-sensor significance claim (M12 section).) |
| M13 Hardware & limits | Wired sensors, shoulder units, Wi-Fi to a PC | Laboratory prototype |  | ● Standard (–) |

</details>

## Verdict

No matched result exists: 92.30% on 100 silent words, the best of 252 five-sensor sets chosen on the test folds (20 participants, session split) [[1]](#ref-1), shares neither vocabulary nor protocol with the same group's 95.58% on 40 silent words with four accelerometers [[2]](#ref-2) or 97.4% on 93 voiced words from lip and chin inertial sensors with a head reference (random 30/70 split) [[3]](#ref-3), and it is still the only result on its word set (Appendix). The changed component, an exhaustive search over all 1,023 subsets of ten sites, is standard: scoring subsets with trained decoders is the largest design group (9 of 24 earlier studies, Appendix), including an accelerometer system that kept above 95% with two or three of six face channels [[4]](#ref-4) and a 2018 search over all 2047 subsets of 11 face and neck EMG sensors [[5]](#ref-5). The paper's statement that accelerometer placement "has not been systematically examined" (Abstract) passes over both: it cites the first only as model work and the second only as a recognizer (Sec. 1). Its five-sensor coverage test (1.01 points, p = 0.0009) compares maxima of 204 and 48 sets on the folds that chose them, with coverage tied to single-site quality, so it shows no coverage effect; the three- and four-sensor pattern is stronger evidence<!--calc-->. Re-attachment between sessions is not stated (Sec. 2.2.2).

## Against the field, component by component

### M05 Sensors: site count and placement

**Usual approach:** worn-sensor decoders that reduce their sensor set most often score subsets with trained decoders (9 of 24 earlier studies, the largest design group; Appendix), from greedy selection over 120 electrodes [[6]](#ref-6) to exhaustive search over 11 sensors [[5]](#ref-5). The paper runs the exhaustive variant on ten accelerometers and groups sites into labial, buccal-mandibular and submental regions.

**State of the art:** nothing else reports this task (Appendix). The closest design remains the 2018 search, best 8 of 11 sensors at 10.4% WER on subvocal speech [[5]](#ref-5). Two face inertial sensors with a head reference reached 97.4% on 93 voiced words in 2024 [[3]](#ref-3), on a random sample split, which does not show five sites to be too many.

Region comparisons are rare, not new: 2 of 24 earlier studies compare regions, neck-only against neck-and-face EMG [[7]](#ref-7) and face-only against around-ear magnetometers, 71.45% against 74.87% on 12 silent commands [[8]](#ref-8). Among accelerometers, a 2025 system scored one to six face channels, above 95% with two or three (16 words, 4 participants) [[4]](#ref-4); the authors report their group's earlier site removal and addition themselves [[2]](#ref-2), [[9]](#ref-9) (Sec. 1). New are the ten-site exhaustive search and the region grouping. Verdict: standard. Randomizing the layout side (Sec. 2.1.1) is a sound control.

### M12 Evaluation: selecting and comparing on the same test folds

**Usual approach:** subset studies pick the best combination from their reported accuracies [[5]](#ref-5), as the paper does (Sec. 2.4).

**State of the art:** the [concurrent] 2026 ranking of all 70 four-of-eight EMG subsets also chooses on reported accuracies [[10]](#ref-10); the paper is level with the field.

The five-sensor test compares group maxima: 204 of 252 subsets span all regions and 48 span two, the larger group wins by 1.01 points (p = 0.0009), and a maximum over 4.25 times as many candidates is expected to be higher with no regional effect<!--calc-->. A set missing a region must also lose Sensor 7 (85.69% alone), Sensors 4 and 8 (81.47% and 79.44%) or Sensor 5 (77.32%) (Sec. 4), so that test confounds coverage with losing strong sites. The wider pattern holds better: at three sensors the 36 three-region sets tie the larger two-region group (90.98% against 90.95%, p = 0.75), and the best three- and four-sensor sets span all regions in both word sets (Tables 3, 7), where only 30% and 60% of subsets do, about a 3% chance if independent<!--calc-->. The authors' best-pair-versus-best-triple point (Sec. 4) recurs in the second set (Table 7). Verdict: standard, as the field selects the same way; raised because it undoes the five-sensor significance claim.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted silent repetitions, five sessions | Prompted repetitions | – | standard |
| M02 Training-only supervision | Word class labels | Class labels | – | standard |
| M03 Training and adaptation | Subject-dependent, three sessions to train | Per-speaker training | – | standard |
| M04 Use-time action | Silent English words, 20 Korean speakers | Silent articulation by healthy speakers | – | standard |
| M05 Sensors | Ten face and neck accelerometers, all 1,023 subsets scored, five kept | Subsets scored with trained decoders (9) | – | standard |
| M06 Processing and decoding | CNN-BiLSTM from the 2023 system | Neural network classifier | – | standard |
| M07 Lexicon and LM | None, closed set of 100 words | None (closed set) | – | not applicable |
| M08 Output | Word class | Word or phrase class | – | standard |
| M09 Confirmation | Predicted word shown in a demonstration video | None | – | standard |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word labels | Prompted labels | – | standard |
| M12 Evaluation | Session folds; sets chosen and compared on the same test folds | Selection on reported accuracies | – | standard |
| M13 Device and cost | Wired sensors, shoulder units, Wi-Fi to a PC | Laboratory prototype | – | standard |

## Where the claims outrun the evidence

- **Prior accelerometer work.** The paper claims priority for studying "both sensor count and placement strategy in accelerometer-based SSIs" (Sec. 1) yet cites as model work a study that scored one to six accelerometer channels [[4]](#ref-4) (Appendix).
- **A general strategy.** The "generalizable design strategy" (Sec. 4) is tested on one other word set with five participants, where the best five-sensor set changed (Table 7).
- **One set for all users.** For 8 of 20 participants their own best set is significantly better (Fig. 11)<!--calc-->, as the authors note (Sec. 4).
- **The reduced {5, 7, 8} set.** Its 90.14% is on the data that chose it; 89.82% comes from the second word set, five participants, after its results were known (Sec. 4, Table 7).

## What the field needs next

- M05: compare sets of matched single-site accuracy that differ only in region count.
- M12: choose the set on some participants or sessions and report it on others; compare group means, not maxima.
- M13: re-attach the sensors on another day and retest the five sites.

## Questions for the authors

- Were the sensors re-attached between the five sessions, and were sessions on separate days?
- What are the mean accuracies of the full- and partial-coverage five-sensor groups?

## Appendix: literature search

Setting: speech decoders (recognition or synthesis, silent or voiced) from sensors worn on the face, neck or ear that record muscle activity or skin motion (surface EMG, accelerometers or inertial units, wearable magnetometers) and that evaluate reduced sensor subsets, rank sites or compare placements; strain, piezoelectric and triboelectric films, radar, video, ultrasound and articulography are outside, because the target frames its comparison against surface EMG. Candidates: the keyword candidates of the two topics below and every work in the target reference list, versions merged by title, same-group papers counted as separate designs. Prior = first public before 2026-01 (target posted 2026-07-23); [concurrent] 2026-01 to 2027-01.

- **M05 / emg-speech-electrode-subset.** Inclusion rule (topic table): surface-EMG speech studies that evaluate a reduced electrode subset or rank electrodes, by how the subset is chosen; widened here to the setting above. Counts: 7,329 slot-filled (papers with any sensor entry, not topic-specific); 42 unique studies by keyword matches in the main text. Dated population: 24 earlier unique studies (20 surface EMG, 3 accelerometer, 1 magnetometer). Designs: subsets scored with trained decoders 9 (exhaustive over every subset size 2: Colby et al. 2009 and [[5]](#ref-5); partial, sampled or greedy 7: Deng et al. 2014, Meltzner et al. 2017, [[6]](#ref-6), Gaddy 2022 (thesis, 35 random four-channel subsets, as reported by [[10]](#ref-10)), Zhu et al. 2024, [[4]](#ref-4), [[8]](#ref-8)); single-channel ranking 4; information-theoretic or association ranking 2; fixed removals or additions 4 ([[7]](#ref-7), [[2]](#ref-2), [[9]](#ref-9), Tang et al. 2025); array-guided site selection 1; unresolved 4. Region-level comparisons: 2 of 24 ([[7]](#ref-7), [[8]](#ref-8)). Usual design: subsets scored with trained decoders, 9 of 24 (confirmed, unique studies). [concurrent]: [[10]](#ref-10); Kaushal et al. 2026, unsupervised selection per subject. Known-item recall, the three of the four EMG subset studies in the target reference list that have source text: 2 of 3 (0.67); the missed one, [[5]](#ref-5), was added to the population.
- **M05 / wearable-inertial-silent-speech-sensing.** Inclusion rule (topic table): silent-speech studies with wearable accelerometers, gyroscopes or inertial units on the face, jaw or neck, by the inertial quantity used and whether sensor count, subsets or axes are compared. Counts: 7,329 slot-filled; 13 unique studies by keyword matches plus 8 found only in the main text, 20 unique. Of these, [[8]](#ref-8) and [[4]](#ref-4) enter the population; [[3]](#ref-3) compares no subsets and is excluded from the count; [[2]](#ref-2) and [[9]](#ref-9) enter from the target reference list and have no source text in the collection. Nearest inertial word result: 97.4% on 93 words [[3]](#ref-3); no other result on the target's word set. Known-item recall, two inertial systems in the target reference list: 2 of 2 (1.0).

Read in full or at the matching passage: [[5]](#ref-5), [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7), [[8]](#ref-8), [[10]](#ref-10), [[6]](#ref-6) (topic table).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Choi, H., Jung, S., Sohn, J., Im, C. “Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces: Regionally Distributed Sensor Placement Strategy Considering Articulatory Dynamics.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-10442598/v1](https://doi.org/10.21203/rs.3.rs-10442598/v1). Target. [wiki: rs-10442598-accssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10442598-accssi/article.md)
2. <a id="ref-2"></a>Kwon, J., Nam, H., Chae, Y., Lee, S., Kim, I. Y., Im, C. “Novel three-axis accelerometer-based silent speech interface using deep neural network.” *Engineering Applications of Artificial Intelligence*, 2023, 120, 105909. doi:[10.1016/j.engappai.2023.105909](https://doi.org/10.1016/j.engappai.2023.105909). Cited by the target (Sec. 1); no source text in the collection.
3. <a id="ref-3"></a>Liu, S., Fawden, T., Zhu, R., Malliaras, G. G., Bance, M. “A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction.” *Science Advances*, 2024, 10(26), eado9576. doi:[10.1126/sciadv.ado9576](https://doi.org/10.1126/sciadv.ado9576). [wiki: doi-10.1126-sciadv.ado9576](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.ado9576/article.md) [wiki: pmc-11204283-liplang-wearable](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-liplang-wearable/article.md) [wiki: pmc-11204283-lip-mocap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-lip-mocap/article.md) [wiki: pmc-11204283-wearlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-wearlip/article.md) [wiki: pmc-11204283-wearlipiface](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-wearlipiface/article.md)
4. <a id="ref-4"></a>Xie, Y., Han, Z., Xiao, Q., Liang, L., Tao, L., Ren, T. “Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm.” *Proc. IEEE ICASSP 2026*, 2026. arXiv:[2502.17829](https://arxiv.org/abs/2502.17829). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-sentence-recognition-with-six-axis-accelerometers-using-conformer-and-ctc-algorith) [wiki: arxiv-2502.17829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.17829/article.md)
5. <a id="ref-5"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Development of sEMG sensors and algorithms for silent speech recognition.” *Journal of Neural Engineering*, 2018, 15(4), 046031. doi:[10.1088/1741-2552/aac965](https://doi.org/10.1088/1741-2552/aac965). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition) [wiki: doi-10.1088-1741-2552-aac965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aac965/article.md)
6. <a id="ref-6"></a>Zhu, M., Zhang, H., Wang, X., Wang, X., Yang, Z., Wang, C., et al. “Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography.” *Journal of Neural Engineering*, 2021, 18(1), 016005. doi:[10.1088/1741-2552/abca14](https://doi.org/10.1088/1741-2552/abca14). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-optimizing-electrode-configurations-for-silent-speech-recognition-based-on-high-density-surf) [wiki: doi-10.1088-1741-2552-abca14](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abca14/article.md)
7. <a id="ref-7"></a>Wu, P., Kaveh, R., Nautiyal, R., Zhang, C., Guo, A., Kachinthaya, A., et al. “Towards EMG-to-Speech with a Necklace Form Factor.” *Proc. Interspeech 2024*, 2024. arXiv:[2407.21345](https://arxiv.org/abs/2407.21345). [wiki: doi-10.48550-arxiv.2407.21345](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.48550-arxiv.2407.21345/article.md) [wiki: arxiv-2407.21345](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.21345/article.md)
8. <a id="ref-8"></a>Dash, D., Kittle, E., Gerrard, I., Csaky, R., Gonzalez, G., Taylor, D., et al. “Silent Speech Recognition with Wearable Magnetometers.” *bioRxiv (preprint)*, 2025. doi:[10.1101/2025.08.04.668236](https://doi.org/10.1101/2025.08.04.668236). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-with-wearable-magnetometers) [wiki: doi-10.1101-2025.08.04.668236](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.04.668236/article.md)
9. <a id="ref-9"></a>Kwon, J., Hwang, J., Sung, J. E., Im, C. “Speech synthesis from three-axis accelerometer signals using conformer-based deep neural network.” *Computers in Biology and Medicine*, 2024, 182, 109090. doi:[10.1016/j.compbiomed.2024.109090](https://doi.org/10.1016/j.compbiomed.2024.109090). Cited by the target (Sec. 1); no source text in the collection.
10. <a id="ref-10"></a>Hwang, I., Lee, J., Lee, K. “EMG-to-Speech with Fewer Channels.” *arXiv preprint*, 2026. arXiv:[2602.06460](https://arxiv.org/abs/2602.06460). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-with-fewer-channels) [wiki: arxiv-2602.06460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.06460/article.md)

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
- [`components/M05/emg-speech-electrode-subset.csv`](../../components/M05/emg-speech-electrode-subset.csv): M05 topic "emg-speech-electrode-subset", every candidate paper with its decision (7329 slot-filled, 42 pattern match, usual design in 10, 4 read in full)
- [`components/M05/wearable-inertial-silent-speech-sensing.csv`](../../components/M05/wearable-inertial-silent-speech-sensing.csv): M05 topic "wearable-inertial-silent-speech-sensing", every candidate paper with its decision (7329 slot-filled, 13 pattern match, usual design in 14, 3 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Brain-inspired cascaded EEG speech decoding with conformal calibration and adaptive exit: simulation validation and five-stage real-data assessment](../brain-inspired-cascaded-eeg-speech-decoding-with-conformal-calibration-and-adaptive-exit-simulation/) (2026). Earlier work on these recordings decodes sentences, not envelopes; no listener shows envelope tracking (best |r| 0.19, not tracking); the online conformal exit is new but needs true labels.
- [Evaluating the Intelligibility-Articulatory Fidelity Trade-Off in Speaker-Dependent Articulatory Copy Synthesis](../evaluating-the-intelligibility-articulatory-fidelity-trade-off-in-speaker-dependent-articulatory-cop/) (2026). Decoder acoustic loss and joint WER/EMA scoring are standard; best EMA r 0.291 matches the reimplemented baseline 0.289, and the trade-off rests on one seed.
- [Interpretable MEG Decoding of Perceived Speech: Cortical Sources and the Stimulus Features That Drive Retrieval](../interpretable-meg-decoding-of-perceived-speech-cortical-sources-and-the-stimulus-features-that-d/) (2026). No shared measure: 39.75% top-1 among 1,005 MEG-MASC windows vs a prior 41.3% on another bank. First source-mapped deep front end for this task; which speech features it uses stays unranked.
- [NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction](../nasovoce/) (2026). No shared measure with earlier whisper wearables: about 14% whispered word error at 0 dB SNR, but noise was added to the microphone only, so robustness in real noise is unmeasured.
- [Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise](../soft-multiaxial-strain-mapping-interface-with-ai-driven-decoding-for-silent-speech-in-noise/) (2026). A camera-tracked strain choker reaches 85.8% on 26 words, below earlier wearables (95.25% on 20, 97.4% on 93); its subject-independent split cannot be reproduced from the paper.
- [SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces](../sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces/) (2026). First open-vocabulary silent speech result from acoustic-sensing glasses (26.3% WER, one speaker); the same test set now reaches 14.9% with a language model and ensembling.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
