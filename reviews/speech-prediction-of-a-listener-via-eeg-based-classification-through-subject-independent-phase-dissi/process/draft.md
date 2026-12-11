# Speech prediction of a listener via EEG-based classification through subject-independent phase dissimilarity model

Alireza Malekmohammadi, Josef P. Rauschecker, Gordon Cheng. Scientific Reports 15, 26174 (2025). [doi:10.1038/s41598-025-12135-y](https://doi.org/10.1038/s41598-025-12135-y)

## Verdict

At first public (July 2025) the 74.96% for naming which of 22 one-minute audiobook passages a held-out listener heard, from one EEG trial with chance at 10.61% [[1]](#ref-1), had no shared measure before or since: the closest earlier listener-transfer figure, 90% for 48 heard sentences, averaged its test samples over trials and a second listener group [[2]](#ref-2). The one component the paper changes, building class templates only from other listeners, is standard: 4 of 15 earlier studies of heard-speech identification already held the test listener out [[2]](#ref-2) [[3]](#ref-3) [[4]](#ref-4) [[5]](#ref-5), and the paper cites none of them (Appendix). The headline contrast with the listener's own model, 74.96% against 36.57%, compares 48 averaged templates with one, as the authors concede (Table 1). The claim that a new listener needs no data of their own is weakened by electrode and frequency selection on labelled trials of all 17 listeners, the tested one included. What holds is narrower: delta and theta phase evoked by one recording is shared across listeners well enough to name one of 22 known passages from a minute of EEG.

## Against the field, component by component

### M03 Training data: class templates from other listeners only

**Usual approach:** 9 of 15 earlier studies that identify a heard speech stimulus from scalp EEG or MEG build the decoder or templates from the test listener's own labelled trials, including the phase-template work this paper extends [[6]](#ref-6) [[7]](#ref-7) [[8]](#ref-8); 4 of 15 evaluate on listeners absent from training, and 2 of 15 pool listeners with the test listener seen [[9]](#ref-9) (Appendix).

**State of the art:** no study before or after (2025 to 2026) reports closed-set passage identification for a held-out EEG listener, so 74.96% is the only figure on its task. The nearest earlier design (1999) matched prototypes from one group of listeners to test samples from another, at 90% for 48 sentences, both sides averaged over trials and listeners [[2]](#ref-2); match-mismatch decoders scored on unseen listeners reach 93% on a two-way choice (2023) [[5]](#ref-5); later cross-listener work fine-tunes on the test listener [[10]](#ref-10) [later].

The verdict is standard: other-listener templates with a held-out listener date from 1999 [[2]](#ref-2) and recur in three match-mismatch studies [[3]](#ref-3) [[4]](#ref-4) [[5]](#ref-5); only the combination of single-trial tests, 22 classes and minute-long passages is new, with no earlier result to beat.

The gain credited to listener independence is a template-count effect, which the authors acknowledge (Results). Their Table 1 prices it: at 60 s one own trial (36.6%) is worth between six other-listener trials (31.8%) and nine (39.3%), and three templates from one other listener give 20.7%. Pooling 16 listeners beats one own trial; other listeners are not shown to be better templates than the listener's own.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Heard audiobook passages (passive listening) | Heard speech, closed stimulus set | – | standard |
| M02 Training-only supervision | Passage identity labels only | Stimulus class labels | – | standard |
| M03 Training and adaptation | Templates averaged over 16 other listeners | Test listener's own labelled trials (9) | No matched result; nearest: 90%, 48 sentences, averaged test samples across listener groups [[2]](#ref-2) | standard |
| M04 Use-time action | Offline; 17 listeners; 22 one-minute passages, 3 listens | Offline closed-set listening | – | standard |
| M05 Sensors | 59-channel EEG; 20 electrodes chosen on all 17 listeners | Scalp EEG, recorded channels | – | standard |
| M06 Processing and decoding | Nearest phase template; logistic regression; small network | Phase templates or linear classifiers per listener | – | standard |
| M07 Lexicon and LM | None, closed set | None | – | not applicable |
| M08 Output | One of 22 passage labels | Stimulus class label | – | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None, offline | None | – | not applicable |
| M11 Reference construction | Passage identity from the presentation log | Stimulus identity | – | standard |
| M12 Evaluation | Leave-one-listener-out; binomial chance | Per-listener cross-validation | – | standard |
| M13 Device and cost | Offline; data and code announced | Offline analysis | – | standard |

## Where the claims outrun the evidence

- **Selection on the test listener.** The 20 electrodes and the 1-8 Hz band come from phase dissimilarity "averaged across all 17 subjects" (Fig. 1C; Methods), over within-groups of 51 labelled trials that include the listener later held out. Classifying "a new subject without requiring any training data from that subject" overstates; the effect is not measured.
- **Comparisons with earlier studies share no measure.** Cohen's kappa of 0.72 is set against 15.3% for 10 stimuli [[7]](#ref-7) and under 15% for 30 stimuli [[8]](#ref-8). Kappa corrects for class count, not segment length, sensor or listener transfer; with 5 s segments the model reaches 15.86% on 22 classes (Fig. 6), so the claimed superiority rests on 60 s inputs.
- **Internal inconsistencies.** The Discussion puts all 17 listeners above chance with 5 s of input; the Results and Fig. 3C require 20 s. The minimum template count is 18 from 40 s with a maximum of 27 in the text, but 18 above 30 s with a maximum of 24 in Fig. 5. The headline appears as 74.96% and 74.94%.
- **Model ranking without spread.** Logistic regression (80.84%) and the network (77.01%) beat the template model at 60 s; at 5 s the order reverses (15.86% against 8.91% and 14.62%) (Fig. 6). With no repeated runs or intervals, "more robust under limited temporal information" rests on one ordering.
- The authors concede offline-only ICA cleaning and non-native listeners [[1]](#ref-1).

## What the field needs next

- M03 and M05: repeat leave-one-listener-out with electrode and band selection recomputed inside each fold, and report the drop.
- M03: compare own-listener and other-listener templates at equal template counts, which needs more than three repetitions per passage per listener.
- M04 and M12: test on new recordings of the same texts, to separate naming a known recording from decoding speech content.

## Questions for the authors

- Were the 20 electrodes and the 1-8 Hz band reselected without the test listener in the leave-one-listener-out runs?
- Was the passage order the same for every listener, and were the three repetitions consecutive?
- Which statement on the shortest above-chance segment is correct, 5 s or 20 s, and for how many of the 17 listeners?
- How many training runs with different seeds underlie the logistic-regression and network accuracies?

## Appendix: literature search

M03, eeg-meg-heard-speech-identification-listener-transfer. Inclusion rule: decoders that identify which heard speech stimulus (word, syllable, sentence, passage or story segment) a listener heard, by choosing among two or more candidates, from scalp EEG or MEG; match-mismatch counts. Design compared: own listener; other listeners only with the test listener held out; pooled with the test listener seen. Attended-talker decoding, reconstruction scored only by correlation, text generation, imagined, read, typed or produced speech, non-speech sounds, encoding or ERP analyses, datasets and reviews are excluded; versions count once. Counts: 1526 unique studies with the slot filled; 104 unique studies by keyword match on the component records, plus 523 entries by keyword match on the main text and 13 works added<!--calc--> from the target's reference list and the listener-transfer check; every candidate received a decision (28 included, 633 excluded, versions merged). Prior population (first public before 2025-01-18): 15 unique studies; own listener 9 (confirmed), other listeners only 4, pooled with the test listener seen 2. One study received in 2024-11 with an unresolved preprint date is not counted. Recall sample of 30 main-text keyword matches: none had the included design. Known-item recall 1.0 (4 of 4). Read in full or at the matching passage: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[9]](#ref-9), [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [speech-prediction-of-a-listener-via-eeg-based-classification-through-subject-independent-phase-dissi.bib](speech-prediction-of-a-listener-via-eeg-based-classification-through-subject-independent-phase-dissi.bib).

1. <a id="ref-1"></a>Malekmohammadi, A., Rauschecker, J. P., Cheng, G. “Speech prediction of a listener via EEG-based classification through subject-independent phase dissimilarity model.” *Scientific Reports*, 2025, 15, 26174. doi:[10.1038/s41598-025-12135-y](https://doi.org/10.1038/s41598-025-12135-y). Target. Version of record; received 2 March 2025, published 18 July 2025. [wiki: pmc-12274610-phasepred](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12274610-phasepred/article.md)
2. <a id="ref-2"></a>Suppes, P., Han, B., Epelboim, J., Lu, Z. “Invariance between subjects of brain wave representations of language.” *Proceedings of the National Academy of Sciences*, 1999, 96(22), 12953-12958. doi:[10.1073/pnas.96.22.12953](https://doi.org/10.1073/pnas.96.22.12953). [wiki: pmc-23179-invariance](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-23179-invariance/article.md)
3. <a id="ref-3"></a>Jalilpour Monesi, M., Accou, B., Francart, T., Van hamme, H. “Extracting different levels of speech information from EEG using an LSTM-based model.” *Proc. Interspeech 2021*, 2021. doi:[10.21437/Interspeech.2021-336](https://doi.org/10.21437/Interspeech.2021-336). [wiki: isca-monesi21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-monesi21_interspeech/article.md)
4. <a id="ref-4"></a>Puffay, C., Van Canneyt, J., Vanthornhout, J., Van hamme, H., Francart, T. “Relating the fundamental frequency of speech with EEG using a dilated convolutional network.” *Proc. Interspeech 2022*, 2022, 4038-4042. doi:[10.21437/Interspeech.2022-315](https://doi.org/10.21437/Interspeech.2022-315). [wiki: isca-puffay22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-puffay22_interspeech/article.md) [wiki: isca-puffay22-f0eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-puffay22-f0eeg/article.md)
5. <a id="ref-5"></a>Soman, A., Sinha, V., Ganapathy, S. “Enhancing the EEG speech match mismatch tasks with word boundaries.” *Proc. Interspeech 2023*, 2023. doi:[10.21437/Interspeech.2023-2378](https://doi.org/10.21437/Interspeech.2023-2378). [wiki: isca-soman23-matchmismatch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-soman23-matchmismatch/article.md) [wiki: isca-soman23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-soman23_interspeech/article.md)
6. <a id="ref-6"></a>Luo, H., Poeppel, D. “Phase patterns of neuronal responses reliably discriminate speech in human auditory cortex.” *Neuron*, 2007, 54(6), 1001-1010. doi:[10.1016/j.neuron.2007.06.004](https://doi.org/10.1016/j.neuron.2007.06.004).
7. <a id="ref-7"></a>Ng, B. S. W., Logothetis, N. K., Kayser, C. “EEG phase patterns reflect the selectivity of neural firing.” *Cerebral Cortex*, 2013, 23(2), 389-398. doi:[10.1093/cercor/bhs031](https://doi.org/10.1093/cercor/bhs031).
8. <a id="ref-8"></a>Zuk, N. J., Teoh, E. S., Lalor, E. C. “EEG-based classification of natural sounds reveals specialized responses to speech and music.” *NeuroImage*, 2020, 210, 116558. doi:[10.1016/j.neuroimage.2020.116558](https://doi.org/10.1016/j.neuroimage.2020.116558).
9. <a id="ref-9"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
10. <a id="ref-10"></a>Zhang, A., Wang, B., Wu, X., Cheng, H., Chen, J. “Cross-subject generalization in decoding perceived speech from non-invasive brain recordings.” *arXiv preprint*, 2026. arXiv:[2608.22420](https://arxiv.org/abs/2608.22420). [later] [wiki: arxiv-2608.22420](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.22420/article.md)
