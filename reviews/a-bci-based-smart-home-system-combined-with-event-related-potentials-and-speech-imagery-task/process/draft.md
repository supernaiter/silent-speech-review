# A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task

Hyeong-Jin Kim, Min-Ho Lee, Minji Lee. 2020 8th International Winter Conference on Brain-Computer Interface (BCI), February 2020; arXiv preprint 2020. [DOI](https://doi.org/10.1109/BCI48061.2020.9061634) · [arXiv:2002.01116](https://arxiv.org/abs/2002.01116)

## Verdict

At publication the headline, 88.1% for selecting one of 36 virtual smart-home objects after seven flash sequences on a 5.7-inch smartphone with eight participants [[1]](#ref-1), was no new best: the same laboratory's 36-symbol monitor speller had reached 84.0% from one sequence [[2]](#ref-2), and the authors quote 94.0% over three subjects for an earlier smart-home ERP speller [[3]](#ref-3); displays and tasks differ; no later study reports this task. The one changed component, the user's task at each flash (M04), is ahead by design: none of 16 earlier ERP selection studies pairs the target flash with covert speech, and where the instruction is stated users attend to or count the target (Appendix). The paper's own control undercuts the reason given for the gain: imagining a meaningless "Ah" raised accuracy from 59.4% to 77.5% at the sixth sequence and did not differ significantly from imagining the object's name [[1]](#ref-1), so any added covert task explains the result as well as speech imagery does. The strongest confound is the baseline, which asks users only to "react" to flashes rather than count them and, at 59.4% after six sequences, sits where the same laboratory's row-column speller stood after one (58.4%) [[2]](#ref-2). The claims that the paradigm is "highly intuitive" and can take the place of the conventional ERP paradigm rest on no usability measure and no counting baseline.

## Against the field, component by component

### M04 Use-time action: covert speech at each flash

**Usual approach:** None of the 16 earlier ERP selection studies (Appendix) asks for covert speech at the target event; where the instruction is stated, users attend to the target or count its flashes. Users count intensifications in a visual speller [[4]](#ref-4), "silently count" a target sound [[5]](#ref-5), count or press a button in rapid serial presentation [[6]](#ref-6), and "attend to (or count)" target flashes in the same laboratory's face speller [[2]](#ref-2); users of an auditory word speller reported counting [[7]](#ref-7). The target replaces counting by imagining "Ah" or the object's name at each flash, against a condition 1 told to "react to the visual stimuli" (§II-B).

**State of the art:** No [concurrent] or [later] study in the population combines covert speech with ERP selection (Appendix), so the design has no later result to beat. The nearest design, Lu et al. (2019) [concurrent], plays the spoken name of the flashed characters while users count and reports a larger frontal ERP at 700–800 ms [[8]](#ref-8), the window of the target's N700 effect (§II-C): hearing the name gives a comparable late frontal change without imagery.

Verdict: ahead by design, over eight participants. What it buys is not isolated: conditions 2 and 3 do not differ in accuracy (§III-A), as the authors concede (§IV), so the meaningful word shows no gain over a meaningless syllable. The same laboratory had written that "task complexity shows a strong positive correlation with the amplitude of the ERP responses" [[2]](#ref-2); a heavier task at each flash predicts both the accuracy gain and the larger late negativity that the Discussion assigns to speech. No condition uses the counting instruction of the field (§II-B).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Training phase with the same three conditions, 20 selections each | Calibration run with the use-time task | – | standard |
| M02 Training-only supervision | Target and non-target labels from the cued object | Target/non-target labels | – | standard |
| M03 Training and adaptation | Per-participant regularized LDA from the training phase | Per-user calibration | – | standard |
| M04 Use-time action | Imagined 'Ah' or object name at each flash, 36 objects | Attend to or count the target, no covert speech task (16) | No later result; [concurrent] spoken-name speller enlarges the 700-800 ms frontal ERP [[8]](#ref-8) | ahead |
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
- Condition 1 is weaker than the conventional paradigm it stands for: 59.4 ± 28.8% over eight participants (§III-A). The authors attribute the low level to the small display, citing Obeidat et al. [[9]](#ref-9) (§IV), but run no monitor or counting condition to test it.
- Condition order and counterbalancing are not stated (§II-B); practice or fatigue can favour one condition.
- "Highly intuitive" (Abstract) has no questionnaire, workload or preference measure behind it (§§II-III).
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
- Was the EEG recorded at 100 Hz or downsampled to it?

## Appendix: literature search

**M04 erp-selection-covert-speech-task.** Inclusion rule: primary event-related-potential selection BCIs (EEG or MEG; visual, auditory or audiovisual oddball; spellers and environment or smart-home control) in which the user selects one of several presented items and a classifier detects the response to the attended item, plus every ERP selection system the target cites, with or without source text in the collection. Design compared: the covert task at each target event, attend to or count the target against covert speech of a word or of the item's name. Reviews, surveys, focus groups and keynote abstracts, passive oddball and mismatch-negativity perception studies, SSVEP and motor-imagery selection, and imagined-speech decoders without an oddball stimulus excluded; versions merged by title. Chronology from the target's first public date 2020-02: prior before 2019-08, [concurrent] 2019-08 to 2020-08, [later] after 2020-08.

Counts: slot-filled 5,595 unique studies; topic keyword matches 88 unique studies in the study records, plus 27 found only by the main-text keyword search pairing P300 or oddball with imagined, covert, silent or inner speech; 10 ERP selection systems cited by the target added, the face speller [[2]](#ref-2) read at its methods passage. Every candidate decided: 25 unique included studies, the rest excluded as the target, reviews, perception or oddball neuroscience, SSVEP, intracortical or attempted-speech control, or acoustic systems. Population: 16 prior, 1 [concurrent], 8 [later] unique studies. Usual design at the target's time: attend to or count the target, 16 of 16 prior (confirmed); covert speech at the target event, 0 of 16. Instruction stated as counting, attend or count, or count or press a button in 5 prior studies [[4]](#ref-4) [[5]](#ref-5) [[6]](#ref-6) [[2]](#ref-2) [[7]](#ref-7); attention to the target with no covert speech task named in the other 11 (two in the collection, nine from abstracts of works the target cites). [concurrent]: spoken item names played by the system, users count [[8]](#ref-8). [later]: 8 studies, covert speech at the target event in 0. Keyword recall check: all 27 main-text-only matches are reviews, imagined-speech decoders or datasets naming P300 as a contrast, or reference lines; none pairs ERP selection with covert speech. State of the art: no [concurrent] or [later] result on this design. Papers read at the deciding passage: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4), [[7]](#ref-7), [[6]](#ref-6) (priors); [[8]](#ref-8) ([concurrent]).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-bci-based-smart-home-system-combined-with-event-related-potentials-and-speech-imagery-task.bib](a-bci-based-smart-home-system-combined-with-event-related-potentials-and-speech-imagery-task.bib).

1. <a id="ref-1"></a>Kim, H., Lee, M., Lee, M. “A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task.” *2020 8th International Winter Conference on Brain-Computer Interface (BCI); arXiv preprint*, 2020, 1–6. doi:[10.1109/BCI48061.2020.9061634](https://doi.org/10.1109/BCI48061.2020.9061634). arXiv:[2002.01116](https://arxiv.org/abs/2002.01116). Target; arXiv v1 2020-02-04; conference paper February 2020. [wiki: arxiv-2002.01116](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2002.01116/article.md)
2. <a id="ref-2"></a>Yeom, S., Fazli, S., Müller, K., Lee, S. “An Efficient ERP-Based Brain-Computer Interface Using Random Set Presentation and Face Familiarity.” *PLoS ONE*, 2014, 9(11), e111157. doi:[10.1371/journal.pone.0111157](https://doi.org/10.1371/journal.pone.0111157). Prior; the target's ref. [14]; same laboratory; 36-symbol ERP speller.
3. <a id="ref-3"></a>Edlinger, G., Holzner, C., Guger, C., Groenegress, C., Slater, M. “Brain-computer interfaces for goal orientated control of a virtual smart home environment.” *4th International IEEE/EMBS Conference on Neural Engineering*, 2009, 463–465. doi:[10.1109/NER.2009.5109333](https://doi.org/10.1109/NER.2009.5109333). Prior; the target's ref. [15]; value as stated by the target.
4. <a id="ref-4"></a>Utsumi, K., Takano, K., Okahara, Y., Komori, T., Onodera, O., Kansaku, K. “Operation of a P300-based brain-computer interface in patients with Duchenne muscular dystrophy.” *Scientific Reports*, 2018, 8, 1753. doi:[10.1038/s41598-018-20125-6](https://doi.org/10.1038/s41598-018-20125-6). Prior; visual P300 speller with counting. [wiki: pmc-5788861-p300duchenne](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5788861-p300duchenne/article.md)
5. <a id="ref-5"></a>Onishi, A., Nakagawa, S. “How Does the Degree of Valence Influence Affective Auditory P300-Based BCIs?.” *Frontiers in Neuroscience*, 2019, 13, 45. doi:[10.3389/fnins.2019.00045](https://doi.org/10.3389/fnins.2019.00045). Prior; auditory P300 selection with silent counting. [wiki: pmc-6390079-affp300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6390079-affp300/article.md)
6. <a id="ref-6"></a>Solon, A. J., Lawhern, V. J., Touryan, J., McDaniel, J. R., Ries, A. J., Gordon, S. M. “Decoding P300 Variability Using Convolutional Neural Networks.” *Frontiers in Human Neuroscience*, 2019, 13, 201. doi:[10.3389/fnhum.2019.00201](https://doi.org/10.3389/fnhum.2019.00201). Prior; RSVP target detection with counting or button press. [wiki: pmc-6587927-p300var](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6587927-p300var/article.md)
7. <a id="ref-7"></a>Kleih, S. C., Herweg, A., Kaufmann, T., Staiger-Sälzer, P., Gerstner, N., Kübler, A. “The WIN-speller: a new intuitive auditory brain-computer interface spelling application.” *Frontiers in Neuroscience*, 2015, 9, 346. doi:[10.3389/fnins.2015.00346](https://doi.org/10.3389/fnins.2015.00346). Prior; auditory word speller. [wiki: pmc-4594437-winspeller](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4594437-winspeller/article.md)
8. <a id="ref-8"></a>Lu, Z., Li, Q., Gao, N., Yang, J., Bai, O. “A Novel Audiovisual P300-Speller Paradigm Based on Cross-Modal Spatial and Semantic Congruence.” *Frontiers in Neuroscience*, 2019, 13, 1040. doi:[10.3389/fnins.2019.01040](https://doi.org/10.3389/fnins.2019.01040). Concurrent; spoken character names played with the flash. [concurrent] [wiki: pmc-6777004-avp300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6777004-avp300/article.md)
9. <a id="ref-9"></a>Obeidat, Q. T., Campbell, T. A., Kong, J. “Spelling With a Small Mobile Brain-Computer Interface in a Moving Wheelchair.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2017, 25(11), 2169–2179. doi:[10.1109/TNSRE.2017.2700025](https://doi.org/10.1109/TNSRE.2017.2700025). Prior; the target's ref. [39]; smartphone ERP speller.
