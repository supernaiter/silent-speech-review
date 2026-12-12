# A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task

Hyeong-Jin Kim, Min-Ho Lee, Minji Lee. 2020 8th International Winter Conference on Brain-Computer Interface (BCI), February 2020; arXiv preprint 2020. [DOI](https://doi.org/10.1109/BCI48061.2020.9061634) · [arXiv:2002.01116](https://arxiv.org/abs/2002.01116)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Training phase with the same three conditions, 20 selections each | Calibration run with the use-time task |  | ● Standard (Same task in training and testing.) |
| M02 Teacher signal | Target and non-target labels from the cued object | Target/non-target labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Per-participant regularized LDA from the training phase | Per-user calibration |  | ● Standard (Usual ERP calibration.) |
| M04 Use-time act | Imagined 'Ah' or object name at each flash, 36 objects | Attend to or count the target where stated; arithmetic or memory in one study | 6 of 17 | ▲ Ahead (Covert speech at the flash is new (0 of 17); a meaningless 'Ah' did not do significantly worse than the name.) |
| M05 Sensing | 32-channel EEG at 100 Hz; 5.7-inch smartphone display | Scalp EEG, 16-64 channels |  | ● Standard (Small display named by the authors as a cause of lower accuracy.) |
| M06 Decoding | Windowed mean amplitudes, 320 features, regularized LDA | Windowed ERP amplitudes with a linear classifier |  | ● Standard (The 600-800 ms window lies inside the usual epoch.) |
| M07 Runtime aids | None | None for object selection |  | – Not applicable (Closed set of 36 objects.) |
| M08 Output | One of 36 objects and its action | One item per selection |  | ● Standard (Character speller reachable through one icon.) |
| M09 Confirmation | Online display of selections not stated | Online feedback of the selected item |  | ✕ Not reported (Sec. II-B does not say.) |
| M10 Correction | None | Undo or error-potential correction |  | – Not applicable (No correction step proposed.) |
| M11 Eval reference | Cued target object | Cued target |  | ● Standard (Copy-selection task.) |
| M12 Evaluation | 8 participants; training to testing phase; best sequence per condition | Per-user accuracy over sequence counts |  | ● Standard (Headline at a sequence count chosen after testing; order of conditions unstated.) |
| M13 Hardware & limits | Needs intact vision and hearing; smartphone | Visual ERP needs gaze and vision |  | ● Standard (Authors state the sensory limit (Sec. IV).) |

</details>

## Verdict

At publication the headline, 88.1% for selecting one of 36 virtual smart-home objects after seven flash sequences on a 5.7-inch smartphone with eight participants [[1]](#ref-1), had no shared benchmark: no earlier 36-item ERP selection on a phone gives a matched value; the same laboratory's monitor speller with familiar faces reached 84.0% from one sequence offline [[2]](#ref-2), and the quoted 94.0% for a smart-home speller comes from three subjects doing different tasks [[3]](#ref-3); no later study reports this task. The one changed component, the user's task at each flash (M04), is ahead by design: none of 17 earlier ERP studies pairs the target flash with covert speech, although one had already replaced counting with arithmetic and memory tasks [[4]](#ref-4) (Appendix). The paper's own control shows no value in word meaning: imagining a meaningless "Ah" gave 77.5% against 59.4% for the ERP-only condition at the sixth sequence (significant only at the third and fourth) and did not do significantly worse than imagining the object's name over eight participants [[1]](#ref-1). The paper has no non-speech task, but the same group's pitch-imagery speller gained about as much over passive attention (89.2% against 71.4% after four sequences) [[5]](#ref-5) [concurrent], so task load explains the gain as well as speech does<!--calc-->. The strongest confound is the baseline, which asks users only to "react" to flashes rather than count them; in that speller, passive attention lost 12.1 points against counting (71.4% against 83.5%) [[5]](#ref-5)<!--calc-->; the "highly intuitive" claim rests on no usability measure.

## Against the field, component by component

### M04 Use-time action: covert speech at each flash

**Usual approach:** None of the 17 earlier ERP studies (Appendix) asks for covert speech at the target event; where the instruction is stated, users attend to the target or count its flashes, for example counting intensifications [[6]](#ref-6) or silently counting a target sound [[7]](#ref-7). Wenzel et al. (2016) replaced counting with mental arithmetic and memorising, and targets stayed detectable under every task, an effect they assign to "attention allocation or ... augmented workload" [[4]](#ref-4). The target imagines "Ah" or the object's name at each flash, against a condition 1 told to "react to the visual stimuli" (§II-B).

**State of the art:** No [concurrent] or [later] study combines covert speech with ERP selection (Appendix), so the design has no later result to beat. Two [concurrent] designs bracket it. The target's second author, with colleagues, asked users to imagine a high-pitch tone at each target flash: 89.2% against 83.5% for counting after four sequences, with a late N500 that grew with "mental effort" [[5]](#ref-5). Lu et al. (2019) play the spoken name of the flashed characters and report a larger frontal ERP at 700–800 ms [[8]](#ref-8), the window of the target's N700 effect (§II-C), which suggests that hearing the name, without imagery, enlarges a similar late frontal component.

Verdict: ahead by design for covert speech as the target-event task, over eight participants; other covert tasks were not new [[4]](#ref-4). Conditions 2 and 3 do not differ significantly (§III-A), as the authors concede (§IV). The same laboratory had written that "task complexity shows a strong positive correlation with the amplitude of the ERP responses" [[2]](#ref-2), and pitch imagery raised a late negativity with effort [[5]](#ref-5); a heavier task predicts the gain and the late negativity that the Discussion assigns to speech.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Training phase with the same three conditions, 20 selections each | Calibration run with the use-time task | – | standard |
| M02 Training-only supervision | Target and non-target labels from the cued object | Target/non-target labels | – | standard |
| M03 Training and adaptation | Per-participant regularized LDA from the training phase | Per-user calibration | – | standard |
| M04 Use-time action | Imagined 'Ah' or object name at each flash, 36 objects | Attend to or count the target where stated; arithmetic or memory in one study (6) | No later result; [concurrent] same-group pitch imagery 89.2% vs counting 83.5% at four sequences [[5]](#ref-5) | ahead |
| M05 Sensors | 32-channel EEG at 100 Hz; 5.7-inch smartphone display | Scalp EEG, 16-64 channels | – | standard |
| M06 Processing and decoding | Windowed mean amplitudes, 320 features, regularized LDA | Windowed ERP amplitudes with a linear classifier | – | standard |
| M07 Lexicon and LM | None | None for object selection | – | not applicable |
| M08 Output | One of 36 objects and its action | One item per selection | – | standard |
| M09 Confirmation | Online display of selections not stated | Online feedback of the selected item | – | not reported |
| M10 Correction | None | Undo or error-potential correction | – | not applicable |
| M11 Reference construction | Cued target object | Cued target | – | standard |
| M12 Evaluation | 8 participants; training to testing phase; best sequence per condition | Per-user accuracy over sequence counts | – | standard |
| M13 Device and cost | Needs intact vision and hearing; smartphone | Visual ERP needs gaze and vision | – | standard |

## Where the claims outrun the evidence

- The headline is the best sequence count per condition on the testing phase: 88.1% at the seventh sequence against 59.4% at the sixth (§III-A), so the 28.7-point gap mixes two sequence counts<!--calc-->, and no rule fixes the count in advance.
- Condition 1, 59.4 ± 28.8% over eight participants (§III-A), has no counting instruction (§II-B); the authors blame the small display, citing Obeidat et al. [[9]](#ref-9) (§IV), but run no monitor or counting condition.
- Condition order and counterbalancing are not stated (§II-B); practice or fatigue can favour one condition.
- The N700 explanation of the gain (§IV) rests on target and non-target differences per channel (Fig. 4, Table III); no analysis links N700 size to per-user accuracy.

## What the field needs next

- M04: compare counting, imagined "Ah", imagined object name and a non-speech task such as mental arithmetic at each flash, in counterbalanced order, to separate speech content from task load.
- M04 and M13: test the task with people who have motor or speech impairments, and on a full-size display where the counting baseline is not depressed.
- M12: report accuracy and bit rate at a sequence count fixed before testing, with per-user values.

## Questions for the authors

- In which order were the conditions run, and was it counterbalanced?
- Were participants in condition 1 asked to count the flashes, or only to look at the target?
- Did the testing phase show and actuate the selected object online?
- Which sequence count would a deployed system use, chosen how?
- What were the per-participant accuracies in each condition?

## Appendix: literature search

**M04 erp-selection-covert-speech-task.** Inclusion rule: primary event-related-potential selection BCIs (EEG or MEG; visual, auditory or audiovisual oddball; spellers and environment or smart-home control) in which the user selects one of several presented items and a classifier detects the response to the attended item, plus every ERP selection system the target cites, with or without source text in the collection. Design compared: the covert task at each target event, attend to or count the target against covert speech of a word or of the item's name. Reviews, surveys, focus groups and keynote abstracts, passive oddball and mismatch-negativity perception studies, SSVEP and motor-imagery selection, and imagined-speech decoders without an oddball stimulus excluded; versions merged by title. Chronology from the target's first public date 2020-02: prior before 2019-08, [concurrent] 2019-08 to 2020-08, [later] after 2020-08.

Counts: slot-filled 5,595 unique studies; topic keyword matches 88 unique studies in the study records, plus 27 found only by the main-text keyword search pairing P300 or oddball with imagined, covert, silent or inner speech; 10 ERP selection systems cited by the target and 2 found by a citation search added (open-access records read at the matching passage for [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5)). Every candidate decided: 27 unique included studies, the rest excluded as the target, reviews, perception or oddball neuroscience, SSVEP, intracortical or attempted-speech control, or acoustic systems. Population: 17 prior, 2 [concurrent], 8 [later] unique studies. Prior design: task instruction stated in 6 of 17 (counting, attend or count, count or press a button, and counting against arithmetic and memory tasks [[6]](#ref-6) [[7]](#ref-7) [[10]](#ref-10) [[2]](#ref-2) [[11]](#ref-11) [[4]](#ref-4)); no instruction beyond attention in 11 (two in the collection, nine judged from abstracts of works the target cites); a non-counting covert task at the target in 1 of 17 [[4]](#ref-4); covert speech at the target event in 0 of 17. [concurrent]: spoken item names played by the system, users count [[8]](#ref-8); passive attention, counting or high-pitch tone imagery at the target, same group as the target [[5]](#ref-5). [later]: 8 studies, covert speech at the target event in 0. Keyword recall check: all 27 main-text-only matches are reviews, imagined-speech decoders or datasets naming P300 as a contrast, or reference lines; none pairs ERP selection with covert speech. State of the art: no [concurrent] or [later] result on this design. Papers read at the deciding passage: [[2]](#ref-2), [[4]](#ref-4), [[7]](#ref-7), [[6]](#ref-6), [[11]](#ref-11), [[10]](#ref-10) (priors); [[5]](#ref-5), [[8]](#ref-8) ([concurrent]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, H., Lee, M., Lee, M. “A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task.” *2020 8th International Winter Conference on Brain-Computer Interface (BCI); arXiv preprint*, 2020, 1–6. doi:[10.1109/BCI48061.2020.9061634](https://doi.org/10.1109/BCI48061.2020.9061634). arXiv:[2002.01116](https://arxiv.org/abs/2002.01116). Target; arXiv v1 2020-02-04; conference paper February 2020. [wiki: arxiv-2002.01116](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2002.01116/article.md)
2. <a id="ref-2"></a>Yeom, S., Fazli, S., Müller, K., Lee, S. “An Efficient ERP-Based Brain-Computer Interface Using Random Set Presentation and Face Familiarity.” *PLoS ONE*, 2014, 9(11), e111157. doi:[10.1371/journal.pone.0111157](https://doi.org/10.1371/journal.pone.0111157). Prior; the target's ref. [14]; same laboratory; 36-symbol ERP speller.
3. <a id="ref-3"></a>Edlinger, G., Holzner, C., Guger, C., Groenegress, C., Slater, M. “Brain-computer interfaces for goal orientated control of a virtual smart home environment.” *4th International IEEE/EMBS Conference on Neural Engineering*, 2009, 463–465. doi:[10.1109/NER.2009.5109333](https://doi.org/10.1109/NER.2009.5109333). Prior; the target's ref. [15]; value as stated by the target.
4. <a id="ref-4"></a>Wenzel, M. A., Almeida, I., Blankertz, B. “Is Neural Activity Detected by ERP-Based Brain-Computer Interfaces Task Specific?.” *PLoS ONE*, 2016, 11(10), e0165556. doi:[10.1371/journal.pone.0165556](https://doi.org/10.1371/journal.pone.0165556). Prior; counting, arithmetic and memory tasks at ERP targets.
5. <a id="ref-5"></a>Lee, M., Williamson, J., Kee, Y., Fazli, S., Lee, S. “Robust detection of event-related potentials in a user-voluntary short-term imagery task.” *PLoS ONE*, 2019, 14(12), e0226236. doi:[10.1371/journal.pone.0226236](https://doi.org/10.1371/journal.pone.0226236). Concurrent; same group as the target (second author); pitch imagery at the target flash. [concurrent]
6. <a id="ref-6"></a>Utsumi, K., Takano, K., Okahara, Y., Komori, T., Onodera, O., Kansaku, K. “Operation of a P300-based brain-computer interface in patients with Duchenne muscular dystrophy.” *Scientific Reports*, 2018, 8, 1753. doi:[10.1038/s41598-018-20125-6](https://doi.org/10.1038/s41598-018-20125-6). Prior; visual P300 speller with counting. [wiki: pmc-5788861-p300duchenne](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5788861-p300duchenne/article.md)
7. <a id="ref-7"></a>Onishi, A., Nakagawa, S. “How Does the Degree of Valence Influence Affective Auditory P300-Based BCIs?.” *Frontiers in Neuroscience*, 2019, 13, 45. doi:[10.3389/fnins.2019.00045](https://doi.org/10.3389/fnins.2019.00045). Prior; auditory P300 selection with silent counting. [wiki: pmc-6390079-affp300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6390079-affp300/article.md)
8. <a id="ref-8"></a>Lu, Z., Li, Q., Gao, N., Yang, J., Bai, O. “A Novel Audiovisual P300-Speller Paradigm Based on Cross-Modal Spatial and Semantic Congruence.” *Frontiers in Neuroscience*, 2019, 13, 1040. doi:[10.3389/fnins.2019.01040](https://doi.org/10.3389/fnins.2019.01040). Concurrent; spoken character names played with the flash. [concurrent] [wiki: pmc-6777004-avp300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6777004-avp300/article.md)
9. <a id="ref-9"></a>Obeidat, Q. T., Campbell, T. A., Kong, J. “Spelling With a Small Mobile Brain-Computer Interface in a Moving Wheelchair.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2017, 25(11), 2169–2179. doi:[10.1109/TNSRE.2017.2700025](https://doi.org/10.1109/TNSRE.2017.2700025). Prior; the target's ref. [39]; smartphone ERP speller.
10. <a id="ref-10"></a>Solon, A. J., Lawhern, V. J., Touryan, J., McDaniel, J. R., Ries, A. J., Gordon, S. M. “Decoding P300 Variability Using Convolutional Neural Networks.” *Frontiers in Human Neuroscience*, 2019, 13, 201. doi:[10.3389/fnhum.2019.00201](https://doi.org/10.3389/fnhum.2019.00201). Prior; RSVP target detection with counting or button press. [wiki: pmc-6587927-p300var](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6587927-p300var/article.md)
11. <a id="ref-11"></a>Kleih, S. C., Herweg, A., Kaufmann, T., Staiger-Sälzer, P., Gerstner, N., Kübler, A. “The WIN-speller: a new intuitive auditory brain-computer interface spelling application.” *Frontiers in Neuroscience*, 2015, 9, 346. doi:[10.3389/fnins.2015.00346](https://doi.org/10.3389/fnins.2015.00346). Prior; auditory word speller. [wiki: pmc-4594437-winspeller](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4594437-winspeller/article.md)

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
- [`components/M04/erp-selection-covert-speech-task.csv`](../../components/M04/erp-selection-covert-speech-task.csv): M04 topic "erp-selection-covert-speech-task", every candidate paper with its decision (5595 slot-filled, 88 pattern match, usual design in 6, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A comparison of oscillatory characteristics in covert speech and speech perception](../a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/) (2020). Perception-then-covert dyads and t-CWT band analysis with pseudo-PAC are standard; evaluation is behind: no chance level, features chosen on all trials.
- [Brain2Char: a deep architecture for decoding text from brain recordings](../brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/) (2020). Character CTC decoding from ECoG; all changes are standard. The 7.0-10.6% WER relies on repeated sentences, as the authors concede, and unseen sentences average 80% WER.
- [Brain2Word: Decoding Brain Activity for Language Generation](../brain2word-decoding-brain-activity-for-language-generation/) (2020). First 180-word fMRI word classifier for unseen subjects (5.22% Top-1, not reproduced: the authors later report 2.62%) and first fMRI decoder to steer GPT-2; no wrong-anchor control.
- [Classification of Imagined Speech Using Siamese Neural Network](../classification-of-imagined-speech-using-siamese-neural-network/) (2020). Level with, not above, the best earlier six-word result on its dataset (31.4% vs a reported 33.6%); the earliest Siamese imagined-speech EEG decoder, with margins over near-chance in-house baselines.
- [Continuous Silent Speech Recognition using EEG](../continuous-silent-speech-recognition-using-eeg/) (2020). Standard on silent reading and CTC decoding; 83% WER on 30 sentences repeated in training, with an undisclosed 4-gram LM and no chance baseline, does not show EEG decoding.
- [Correlation based Multi-phasal models for improved imagined speech EEG recognition](../correlation-based-multi-phasal-models-for-improved-imagined-speech-eeg-recognition/) (2020). Best held-out-subject KARA ONE result of 2020 on five binary tasks; training with spoken EEG absent at test was new, but accuracy-only scoring on unbalanced tasks leaves the gain unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
