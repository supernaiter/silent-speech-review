# EEG classification of imagined syllable rhythm using Hilbert spectrum methods

Siyi Deng, Ramesh Srinivasan, Tom Lappas, Michael D'Zmura. Journal of Neural Engineering 7(4), 046006, 2010. [doi:10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006)

## Verdict

On the same group's imagined-syllable rhythm paradigm, the paper's held-out six-condition accuracy, 22.10% against 16.67% chance (p = 0.04, Sec. 3.1) [[1]](#ref-1), has no shared measure with the 62% to 87% (beta band, chance 1/6) of the 2009 report [[2]](#ref-2), which scored all 720 trials per subject with filters averaged over those trials and described no held-out set <!--calc-->; the three-rhythm result, 58.05% against one-in-three chance, has no earlier held-out counterpart, and no later study in the 182-study population decodes imagined rhythm (Appendix). The changed component, Hilbert-spectrum features from empirical mode decomposition of blind-source components (M06), is ahead by design: none of the 4 earlier imagined-speech EEG decoders uses it (Appendix). Its advantage is not shown: the conventional methods were run only on S6, the subject chosen as best under the new method (Sec. 3.2), so the Abstract's claim that they are inferior rests on one subject and one split. The strongest confound is the one the authors name themselves: imagery follows a 3.0 s click train, and all seven subjects decode the click-cue period better than the imagery period (Sec. 3.3), so rhythm entrainment by the cue is not separated from imagined production.

## Against the field, component by component

### M06 Processing and decoding: Hilbert-spectrum spot features after source separation

**Usual approach:** Of the 4 earlier imagined-speech EEG decoders (Appendix), 2 match templates built from class averages: least squares against averaged, band-pass-filtered prototypes [[3]](#ref-3) and the same group's matched filters on Hilbert envelopes of theta, alpha and beta bands [[2]](#ref-2); one uses common spatial patterns with an SVM [[4]](#ref-4) and one an HMM [[5]](#ref-5). The [concurrent] work on the same laboratory's /ba/ and /ku/ recordings uses autoregressive coefficients with k-nearest neighbours [[6]](#ref-6). The target replaces fixed band envelopes with empirical modes and a thresholded Hilbert spectrum.

**State of the art:** No later study decodes imagined rhythm (Appendix); the nearest later syllable-imagery result (2024) is online binary control at 55.7% against 50% chance over 20 participants [[7]](#ref-7) [later], a different task.

The design carries the rhythm result in all seven subjects, each above the paper's binomial threshold of 42% (Table 2); what it adds over template matching is not established. The paper's own spectrogram matched filter reached 66.50% on S6 against 72.67% for the new pipeline (Tables 2-3), a gap of 6.17 points <!--calc-->; 66.50% is not a whole number of correct trials out of the 300 test trials stated in Sec. 2.8, so the two scores may rest on different test sets <!--calc-->. The authors themselves say the matched filter "begins to rival" the new pipeline at "far less computational complexity" and concede that a resolution difference could explain the gap (Secs. 3.2, 4.1). Verdict: ahead by design, as the deciding prior [[2]](#ref-2) uses band-pass Hilbert envelopes, not empirical modes; the performance case is unproven.

### M12 Evaluation: held-out trials, chance and the comparison subject

**Usual approach:** Before this paper, the stated or tested chance level was usual: 1/7 tested per case [[3]](#ref-3), 1/6 stated [[2]](#ref-2), chance reached in random order [[5]](#ref-5). Held-out testing was not: the same group's six-condition figures score all trials [[2]](#ref-2), and Suppes et al. test averages of 10 trials, falling to 39% to 46% on single trials [[3]](#ref-3). The target's random partition with per-subject binomial thresholds is stricter, and its six-condition 22.10% against the earlier 74.25% mean <!--calc--> suggests how much the earlier figures owed to scoring the trials that built the filters.

**State of the art:** Later syllable-imagery work (2024) tests online over two sessions on different days [[7]](#ref-7) [later].

The weakness lies in the comparison and selection steps. The four SOBI components were chosen per subject by spectrum and topography, and the spot threshold was set "ad hoc" (Secs. 2.2, 2.6, 4.1), with no statement that either used training trials only. Presentation order is not stated; the predecessor used 20 trials per condition per session in "block-randomized order" [[2]](#ref-2), and with unspoken words a block order gave 45.50% that fell to chance otherwise [[5]](#ref-5). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued trials, 720 per subject | Cued trials | – | standard |
| M02 Training-only supervision | Condition labels from the cue | Cue labels | – | standard |
| M03 Training and adaptation | Per-subject SOBI and LDA | Per-subject training | – | standard |
| M04 Use-time action | Imagined /ba/ or /ku/ in one of three click-cued rhythms | Cued covert production | – | standard |
| M05 Sensors | 128-channel EEG, 1024 Hz | Multi-channel scalp EEG | – | standard |
| M06 Processing and decoding | SOBI, empirical mode decomposition, Hilbert-spectrum spot features, LDA | Template matching against class averages (2) | – | ahead |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Rhythm class (3) or condition (6) | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cued condition as reference | Cue as reference | – | standard |
| M12 Evaluation | Random held-out trials, binomial chance per subject; baselines on S6 only | Chance stated or tested (3) | – | standard |
| M13 Device and cost | Offline analysis | Offline | – | standard |

## Where the claims outrun the evidence

- "Inferior" (Abstract) for the three averaging-based methods rests on S6 alone, picked because it was best under SOBI-HHT (Sec. 3.2); the selection favours the new method.
- Rhythm in the imagery period is not separated from the preceding click train. The authors concede that imagined-task performance may reflect artefacts or "sustained evoked responses from cueing" (Sec. 4.3), and Table 4 shows the cue period decoded better in all seven subjects.
- Trial accounting is incomplete: 720 trials were recorded per subject (Sec. 2.1), but the six-condition partitions use 150 test and 195 to 238 training trials (Table 1).

## What the field needs next

- M04 and M12: a cue-only control (clicks heard, no imagery) and a delay before imagery, so that entrainment by the cue can be subtracted from imagined rhythm.
- M06: SOBI-HHT against matched filters on all subjects, with component choice and thresholds fixed in training folds and repeated random partitions.
- M12: trial order reported and testing on a held-out session.

## Questions for the authors

- In which order were conditions presented, and over how many sessions?
- Why do the six-condition partitions use about half of the 720 recorded trials?
- Were the SOBI components and spot thresholds chosen before the test partition was drawn?
- On how many test trials is the 66.50% matched-filter result computed?

## Appendix: literature search

Setting for both topics: scalp-EEG decoders of imagined, covert, inner, unspoken or subvocalized speech units, one population formed as the union of this review's keyword population (180 unique studies) and the population of the imagined-speech chance-reference topic table (167 unique studies): 182 unique studies, versions merged by title, every record decided. Target first public 2010-06 (published online 16 June 2010); prior before 2009-12; [concurrent] 2009-12 to 2010-12; [later] after 2010-12. Records with an empty index year were dated from their identifiers and venues; all fall after 2010-12. Decided: target 1; prior in the collection 1 ([[3]](#ref-3)); [later] 180. Added because the collection lacks them: 3 priors, [[2]](#ref-2) (cited by the target), [[4]](#ref-4) and [[5]](#ref-5), and 1 [concurrent], [[6]](#ref-6). Cited by the target and excluded: Kruif et al. 2007 (imagined musical beats, not speech). Prior total: 4 decoders.

M06, imagined-speech-eeg-hilbert-huang-time-frequency-features (new topic). Inclusion rule: the setting above, classified by feature family: (A) empirical mode decomposition or Hilbert spectrum, (B) band envelopes or Fourier waveforms with template or matched-filter matching, (C) spatial filters such as common spatial patterns, (D) other hand-crafted features with HMM, kNN, SVM or LDA, (E) learned deep features; non-speech imagery, reviews, datasets without a decoder and perception-only studies excluded. Counts: slot-filled 7,345 unique studies; keyword matches 180 unique studies. Prior designs (confirmed, 4 decoders): B 2 ([[3]](#ref-3), [[2]](#ref-2)), C 1 ([[4]](#ref-4)), D 1 ([[5]](#ref-5)), A 0; [concurrent] D 1 ([[6]](#ref-6)). All years, main text, keyword matches: empirical mode decomposition or Hilbert spectrum 31 of 182 unique studies, none before the target. Imagined rhythm: 27 of 182 unique studies mention it in the main text; 17 opened at the matching passage cite the target, pace imagery with a rhythm cue, or study entrainment without a decoder; none other than the target classifies imagined rhythm. Read in full: [[3]](#ref-3), [[2]](#ref-2) (deciding priors); abstracts: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6); [[7]](#ref-7) ([later]) at the matching passage.

M12, imagined-speech-eeg-chance-reference (topic table, appended). Inclusion rule: the same population; design compared is held-out test trials, a stated or tested chance level per subject, control of trial order, and whether comparison baselines cover all subjects. Topic table population: slot-filled 6,960, keyword matches 167 unique studies; all-years usual design there, no chance term in the main text, 95 of 167 (pattern match). Among the 4 priors (confirmed): chance stated or tested 3 ([[3]](#ref-3), [[2]](#ref-2), [[5]](#ref-5)); held-out single trials scored 0 of 3 with the protocol stated (Suppes et al. test 10-trial averages; D'Zmura et al. score all trials); presentation-order control 1 ([[5]](#ref-5)). State of the art in the topic table: [[7]](#ref-7) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods.bib](eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods.bib).

1. <a id="ref-1"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Target. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
2. <a id="ref-2"></a>D'Zmura, M., Deng, S., Lappas, T., Thorpe, S., Srinivasan, R. “Toward EEG Sensing of Imagined Speech.” *Human-Computer Interaction. New Trends (HCII 2009), Lecture Notes in Computer Science 5610*, 2009, 40-48. doi:[10.1007/978-3-642-02574-7_5](https://doi.org/10.1007/978-3-642-02574-7_5). Prior, same group; same imagined-syllable rhythm paradigm; target ref. D'Zmura et al. 2009a.
3. <a id="ref-3"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; seven words in an internal speech condition, averaged prototypes, chance 1/7 tested. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
4. <a id="ref-4"></a>DaSalla, C. S., Kambara, H., Sato, M., Koike, Y. “Single-trial classification of vowel speech imagery using common spatial patterns.” *Neural Networks*, 2009, 22(9), 1334-1339. doi:[10.1016/j.neunet.2009.05.008](https://doi.org/10.1016/j.neunet.2009.05.008). Prior; imagined /a/, /u/ and a no-action control, common spatial patterns with an SVM.
5. <a id="ref-5"></a>Porbadnigk, A., Wester, M., Calliess, J., Schultz, T. “EEG-based Speech Recognition: Impact of Temporal Effects.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2009)*, 2009, 376-381. doi:[10.5220/0001554303760381](https://doi.org/10.5220/0001554303760381). Prior; five unspoken words, HMM, presentation-order control.
6. <a id="ref-6"></a>Brigham, K., Kumar, B. V. K. V. “Imagined Speech Classification with EEG Signals for Silent Communication: A Preliminary Investigation into Synthetic Telepathy.” *Proceedings of the 4th International Conference on Bioinformatics and Biomedical Engineering (iCBBE 2010)*, 2010, 1-4. doi:[10.1109/ICBBE.2010.5515807](https://doi.org/10.1109/ICBBE.2010.5515807). Concurrent; seven subjects of the same laboratory imagining /ba/ and /ku/, autoregressive features with k-nearest neighbours. [concurrent]
7. <a id="ref-7"></a>Wu, S., Bhadra, K., Giraud, A., Marchesotti, S. “Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables.” *Brain Sciences*, 2024, 14(3), 196. doi:[10.3390/brainsci14030196](https://doi.org/10.3390/brainsci14030196). Later; online binary syllable-imagery control, 20 participants, 50% chance. [later] [wiki: doi-10.3390-brainsci14030196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14030196/article.md)
