# EEG classification of imagined syllable rhythm using Hilbert spectrum methods

Siyi Deng, Ramesh Srinivasan, Tom Lappas, Michael D'Zmura. Journal of Neural Engineering 7(4), 046006, 2010. [doi:10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006)

## Verdict

On the same group's imagined-syllable rhythm paradigm, the paper's three-rhythm accuracy, 58.05% against one-in-three chance with all seven subjects above the 42% threshold at α = 0.001 (Sec. 3.1) [[1]](#ref-1), is the first held-out result: the 2009 report gave 62% to 87% for six conditions (beta band, chance 1/6) by scoring all 720 trials per subject with filters averaged over those trials [[2]](#ref-2), and no later study in the 182-study population decodes imagined rhythm (Appendix) <!--calc-->. The target's own six-condition 22.10% is, in the authors' words, "not significant" at α = 0.001 (Sec. 3.1). The changed component, Hilbert-spectrum features from empirical mode decomposition (M06), was already used for motor-imagery and mental-task EEG classification in 2008-2009 [[3]](#ref-3) [[4]](#ref-4); it is ahead only as a first demonstration on imagined speech, repeated in seven subjects. Its advantage over template matching is not shown: the conventional methods were run only on S6, the subject chosen as best under the new method (Sec. 3.2). The strongest confound, which the authors name themselves, is entrainment by the 3.0 s click train that precedes imagery: all seven subjects decode the cue period better (Sec. 3.3).

## Against the field, component by component

### M06 Processing and decoding: Hilbert-spectrum spot features after source separation

**Usual approach:** Of the 4 earlier imagined-speech EEG decoders (Appendix), 2 match templates built from class averages: least squares against averaged, band-pass-filtered prototypes [[5]](#ref-5) and the same group's matched filters on Hilbert envelopes of theta, alpha and beta bands [[2]](#ref-2); one uses common spatial patterns with an SVM [[6]](#ref-6) and one an HMM [[7]](#ref-7). [Concurrent] work on the laboratory's /ba/ and /ku/ data uses autoregressive features with k-nearest neighbours [[8]](#ref-8). The target replaces fixed band envelopes with empirical modes and a thresholded Hilbert spectrum, a technique of EEG motor-imagery and mental-task classification [[3]](#ref-3) [[9]](#ref-9) [[10]](#ref-10) [[4]](#ref-4) new to imagined speech (0 of 4, Appendix).

**State of the art:** No study from 2011 to 2026 decodes imagined rhythm (Appendix), so no matched result exists today.

The design carries the rhythm result in all seven subjects, each above the paper's binomial threshold of 42% (Sec. 3.1; Table 2); what it adds over template matching is not established. The paper's own spectrogram matched filter reached 66.50% on S6 against 72.67% for the new pipeline (Tables 2-3), a gap of 6.17 points <!--calc-->; 66.50% is not a whole number of correct trials out of the 300 test trials stated in Sec. 2.8, so the scores may rest on different test sets <!--calc-->. The authors themselves say the matched filter "begins to rival" the new pipeline at "far less computational complexity" and concede that a resolution difference could explain the gap (Secs. 3.2, 4.1). Verdict: ahead under the first-demonstration rule; the capability is held-out single-trial decoding of imagined rhythm, repeated in seven of seven subjects, against the closest prior, which scored no held-out trials [[2]](#ref-2). No superiority over template matching is credited.

### M12 Evaluation: held-out trials, chance and the comparison subject

**Usual approach:** Before this paper, the stated or tested chance level was usual: 1/7 tested per case [[5]](#ref-5), 1/6 stated [[2]](#ref-2), chance reached in random order [[7]](#ref-7). Held-out testing was not: the same group's six-condition figures score all trials [[2]](#ref-2), and Suppes et al. test averages of 10 trials, falling to 39% to 46% on single trials [[5]](#ref-5). The target's random partition with per-subject binomial thresholds is stricter. Its six-condition 22.10% and the earlier 74.25% mean <!--calc--> also differ in subjects (seven against four, overlap unstated) and features, so the drop cannot be assigned to protocol alone; the held-out matched filter within the paper reaches 66.50% for three rhythms on S6 (Table 3).

**State of the art:** Later syllable-imagery work (2024) tests online over two sessions on different days [[11]](#ref-11) [later].

The four SOBI components were chosen per subject by spectrum and topography, and the spot threshold was set "ad hoc" (Secs. 2.2, 2.6, 4.1), with no statement that either used training trials only. Presentation order is not stated; the predecessor used 20 trials per condition per session in "block-randomized order" [[2]](#ref-2), and with unspoken words a block order gave 45.50% that fell to chance otherwise [[7]](#ref-7). Verdict: standard.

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
- Imagined rhythm is not separated from the click train: the authors concede possible "sustained evoked responses from cueing" (Sec. 4.3).
- Trial accounting is incomplete: 720 trials were recorded per subject (Sec. 2.1), but the six-condition partitions use 150 test and 195 to 238 training trials (Table 1).

## What the field needs next

- M04 and M12: a cue-only control (clicks, no imagery) and a delay before imagery.
- M06: SOBI-HHT against matched filters on all subjects, with component choice and thresholds fixed in training folds and repeated random partitions.
- M12: trial order reported and testing on a held-out session.

## Questions for the authors

- In which order were conditions presented, and over how many sessions?
- Why do the six-condition partitions use about half of the 720 recorded trials?
- Were the SOBI components and spot thresholds chosen before the test partition was drawn?
- On how many test trials is the 66.50% matched-filter result computed?

## Appendix: literature search

Setting for both topics: scalp-EEG decoders of imagined, covert, inner, unspoken or subvocalized speech units, one population formed as the union of this review's keyword population (180 unique studies) and the population of the imagined-speech chance-reference topic table (167 unique studies): 182 unique studies, versions merged by title, every record decided. Target first public 2010-06 (published online 16 June 2010); prior before 2009-12; [concurrent] 2009-12 to 2010-12; [later] after 2010-12. Records with an empty index year were dated from their identifiers and venues; all fall after 2010-12. Decided: target 1; prior in the collection 1 ([[5]](#ref-5)); [later] 180. Same-group reports: D'Zmura et al. 2009b, a Society for Neuroscience 2009 abstract with the target's title that analysed these data with conventional spectral methods (target, Sec. 1), is treated as a prior abstract, not a version, since its analysis differs; the window is set from the journal article. Wester 2006 (Karlsruhe diploma thesis on unspoken speech, the base of [[7]](#ref-7)) is excluded as a thesis whose result its successor attributes to temporally correlated artifacts. Added because the collection lacks them: 3 priors, [[2]](#ref-2) (cited by the target), [[6]](#ref-6) and [[7]](#ref-7), and 1 [concurrent], [[8]](#ref-8). Cited by the target and excluded: Kruif et al. 2007 (imagined musical beats, not speech). Prior total: 4 decoders.

M06, imagined-speech-eeg-hilbert-huang-time-frequency-features (new topic). Inclusion rule: the setting above, classified by feature family: (A) empirical mode decomposition or Hilbert spectrum, (B) band envelopes or Fourier waveforms with template or matched-filter matching, (C) spatial filters such as common spatial patterns, (D) other hand-crafted features with HMM, kNN, SVM or LDA, (E) learned deep features; non-speech imagery, reviews, datasets without a decoder and perception-only studies excluded. Counts: slot-filled 7,345 unique studies; keyword matches 180 unique studies. Boundary: imagined-speech decoders only, because the verdict concerns the first use of the feature for speech imagery; Hilbert-Huang or empirical-mode features for EEG BCI classification outside speech precede the target ([[3]](#ref-3), [[9]](#ref-9), [[10]](#ref-10), [[4]](#ref-4); motor imagery, mental tasks, continuous EEG). Prior designs (confirmed, 4 decoders; 2 judged from abstracts): B 2 ([[5]](#ref-5), [[2]](#ref-2)), C 1 ([[6]](#ref-6)), D 1 ([[7]](#ref-7)), A 0; [concurrent] D 1 ([[8]](#ref-8)). All years, main text, keyword matches: empirical mode decomposition or Hilbert spectrum 31 of 182 unique studies, none before the target. Imagined rhythm: 27 of 182 unique studies mention it in the main text; 17 opened at the matching passage cite the target, pace imagery with a rhythm cue, or study entrainment without a decoder; none other than the target classifies imagined rhythm. Read in full: [[5]](#ref-5), [[2]](#ref-2) (deciding priors); abstracts: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8); [[11]](#ref-11) ([later]) at the matching passage.

M12, imagined-speech-eeg-chance-reference (topic table, appended). Inclusion rule: the same population; design compared is held-out test trials, a stated or tested chance level per subject, control of trial order, and whether comparison baselines cover all subjects. Topic table population: slot-filled 6,960, keyword matches 167 unique studies; all-years usual design there, no chance term in the main text, 95 of 167 (pattern match). Among the 4 priors (confirmed): chance stated or tested 3 ([[5]](#ref-5), [[2]](#ref-2), [[7]](#ref-7)); held-out single trials scored 0 of 3 with the protocol stated (Suppes et al. test 10-trial averages; D'Zmura et al. score all trials); presentation-order control 1 ([[7]](#ref-7)). State of the art in the topic table: [[11]](#ref-11) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Target. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
2. <a id="ref-2"></a>D'Zmura, M., Deng, S., Lappas, T., Thorpe, S., Srinivasan, R. “Toward EEG Sensing of Imagined Speech.” *Human-Computer Interaction. New Trends (HCII 2009), Lecture Notes in Computer Science 5610*, 2009, 40-48. doi:[10.1007/978-3-642-02574-7_5](https://doi.org/10.1007/978-3-642-02574-7_5). Prior, same group; same imagined-syllable rhythm paradigm; target ref. D'Zmura et al. 2009a.
3. <a id="ref-3"></a>Wang, L., Xu, G., Wang, J., Yang, S., Yan, W. “Application of Hilbert-Huang transform for the study of motor imagery tasks.” *2008 30th Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2008, 3848-3851. doi:[10.1109/IEMBS.2008.4650049](https://doi.org/10.1109/IEMBS.2008.4650049). Prior; Hilbert-Huang features for motor-imagery EEG.
4. <a id="ref-4"></a>Diez, P. F., Mut, V., Laciar, E., Torres, A., Avila, E. “Application of the empirical mode decomposition to the extraction of features from EEG signals for mental task classification.” *2009 Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2009, 2579-2582. doi:[10.1109/IEMBS.2009.5335278](https://doi.org/10.1109/IEMBS.2009.5335278). Prior; empirical-mode features for mental-task EEG.
5. <a id="ref-5"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; seven words in an internal speech condition, averaged prototypes, chance 1/7 tested. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
6. <a id="ref-6"></a>DaSalla, C. S., Kambara, H., Sato, M., Koike, Y. “Single-trial classification of vowel speech imagery using common spatial patterns.” *Neural Networks*, 2009, 22(9), 1334-1339. doi:[10.1016/j.neunet.2009.05.008](https://doi.org/10.1016/j.neunet.2009.05.008). Prior; imagined /a/, /u/ and a no-action control, common spatial patterns with an SVM.
7. <a id="ref-7"></a>Porbadnigk, A., Wester, M., Calliess, J., Schultz, T. “EEG-based Speech Recognition: Impact of Temporal Effects.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2009)*, 2009, 376-381. doi:[10.5220/0001554303760381](https://doi.org/10.5220/0001554303760381). Prior; five unspoken words, HMM, presentation-order control.
8. <a id="ref-8"></a>Brigham, K., Kumar, B. V. K. V. “Imagined Speech Classification with EEG Signals for Silent Communication: A Preliminary Investigation into Synthetic Telepathy.” *Proceedings of the 4th International Conference on Bioinformatics and Biomedical Engineering (iCBBE 2010)*, 2010, 1-4. doi:[10.1109/ICBBE.2010.5515807](https://doi.org/10.1109/ICBBE.2010.5515807). Concurrent; seven subjects of the same laboratory imagining /ba/ and /ku/, autoregressive features with k-nearest neighbours. [concurrent]
9. <a id="ref-9"></a>Huang, M., Wu, P., Liu, Y., Bi, L., Chen, H. “Application and Contrast in Brain-Computer Interface between Hilbert-Huang Transform and Wavelet Transform.” *2008 The 9th International Conference for Young Computer Scientists*, 2008, 1706-1710. doi:[10.1109/ICYCS.2008.537](https://doi.org/10.1109/ICYCS.2008.537). Prior; Hilbert-Huang against wavelet features for EEG BCI.
10. <a id="ref-10"></a>Yuan, L., Yang, B., Ma, S., Cen, B. “Combination of wavelet packet transform and Hilbert-Huang transform for recognition of continuous EEG in BCIs.” *2009 2nd IEEE International Conference on Computer Science and Information Technology*, 2009, 594-599. doi:[10.1109/ICCSIT.2009.5234632](https://doi.org/10.1109/ICCSIT.2009.5234632). Prior; Hilbert-Huang features for continuous EEG in BCIs.
11. <a id="ref-11"></a>Wu, S., Bhadra, K., Giraud, A., Marchesotti, S. “Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables.” *Brain Sciences*, 2024, 14(3), 196. doi:[10.3390/brainsci14030196](https://doi.org/10.3390/brainsci14030196). Later; online binary syllable-imagery control, 20 participants, 50% chance. [later] [wiki: doi-10.3390-brainsci14030196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14030196/article.md)
