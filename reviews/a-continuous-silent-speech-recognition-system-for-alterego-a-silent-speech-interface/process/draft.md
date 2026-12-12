# A Continuous Silent Speech Recognition System for AlterEgo, a Silent Speech Interface

Eric J. Wadkins. Master of Engineering thesis, Massachusetts Institute of Technology, 2019. [hdl:1721.1/123121](https://hdl.handle.net/1721.1/123121)

## Verdict

The headline has no shared measure with earlier or later work: 14.8% error without and 10.7% with a language model on unseen 3-6-word sentences from a 20-word vocabulary, tested in the training session [[1]](#ref-1), against 8.9% word error on mouthed phrases over a 2200-word vocabulary before it [[2]](#ref-2) and 12.2% on open-vocabulary mouthed EMG today [[3]](#ref-3). The one changed component, CTC sentence decoding, is standard: CTC decoded silent lip video in 2016 [[4]](#ref-4) and throat EMG with a microphone in 2017 [[5]](#ref-5), and 11 of 15 classified earlier silent-sensor sentence recognizers used hidden Markov models (Appendix). Its real gain is internal: CTC beats the thesis's own word-plus-activation classifier on all four datasets. The 10.7% and the language-model gain are not held-out results, because the n-gram counts include the 50 test sentences and test sets are evaluated during training. Articulation without visible movement, the defining condition, is asserted rather than measured, and the number of users goes unstated (the 20-word set refers to "the user", Sec. 3.2.3), so user and session generalization stays open, as the author concedes (Sec. 5.3).

## Against the field, component by component

### M06 Decoding: sentence decoding objective

**Usual approach:** Of 21 earlier silent sentence or phrase recognizers on non-video sensors (Appendix), 15 can be classified: 11 decode with hidden Markov models, as in the mouthed-EMG systems of Deng et al. [[6]](#ref-6) and Meltzner et al. [[2]](#ref-2), 2 classify whole phrases and 1 uses CTC [[5]](#ref-5); the thesis replaces both the hidden Markov model and its lineage's trigger-segmented word classifier (92.01% on isolated digits [[7]](#ref-7)) with a CNN over 1-s windows trained with CTC.

**State of the art:** The best silent-EMG sentence result in 2024 is 12.2% word error on the open-vocabulary Gaddy benchmark with CTC and language-model rescoring [[3]](#ref-3); mouthed speech on an open vocabulary shares no scale with 14.8% on 20 words.

The within-paper comparison is label-matched. CTC lowers the error from 17.3% to 11.5% on the 10-word set and from 26.2% to 14.8% on the 20-word set (Table 5.1), 43.5% relative on the latter <!--calc-->. The 20-word set was spoken at 102.4 words per minute, beyond the 40 the author gives as the classifier's ceiling (Sec. 5.1), so the largest gap partly measures a baseline run outside its range.

The objective is a transplant, not a new capability. Elmahdy and Morsy trained a CNN and recurrent network with CTC on murmured phrases from a 20-word corpus, reaching 8.44% word error with a microphone plus one throat EMG channel [[5]](#ref-5), and hidden Markov models decoded continuous silent EMG at 11.2% mean word error on test subsets with unseen words from six speakers [[6]](#ref-6). The thesis is the earliest in this population to train CTC on EMG alone (Appendix), but a 20-word vocabulary does not show it outperforming those systems. Verdict: standard.

### M12 Evaluation: language model and selection on the test sentences

**Usual approach:** Earlier silent-EMG sentence studies such as these separate the linguistic constraint from the scored sentences or label it: Meltzner et al. call the grammar built from their corpus-generation rules (5.8% word error) an upper bound and adopt one at 6.8% [[2]](#ref-2), and Deng et al. reserve a 199-sentence validation set [[6]](#ref-6).

**State of the art:** The best current result, from 2024, selects models on a validation split and scores sentences absent from training [[3]](#ref-3); the thesis meets the second condition (150 training and 50 test sentences, Sec. 3.2.3) and misses the first.

The language model halves a hypothesis's probability for each bigram or trigram absent from counts taken from "the sentences in the dataset of interest" (Sec. 4.3), test sentences included, so the model favours the test transcripts. The drop from 14.8% to 10.7% (27.7% relative <!--calc-->) is an upper bound of the kind Meltzner et al. label as such. Selection adds to it: "most of the experiments reported in Chapter 4 use test sets evaluated during training time" (Sec. 3.3). This undoes the conclusion that 10.7% is "remarkably low" at over 100 words per minute (Sec. 5.2) and the claim that the language model reduces error by 4-15% (Sec. 4.3); the defensible figure is 14.8%.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Self-recorded digit and 20-word sentence sets | Recorded sentence data | – | standard |
| M02 Training-only supervision | Word sequences without alignment | Word or phoneme labels | – | standard |
| M03 Training and adaptation | Per user and session | Per-speaker training | – | standard |
| M04 Use-time action | Described as without visible movement; not measured | Mouthed articulation | – | not reported |
| M05 Sensors | Eight face and neck electrodes, 250 Hz | Facial and neck sEMG | – | standard |
| M06 Processing and decoding | CNN over 1-s windows with CTC | Hidden Markov models, of 15 classified earlier (11) | – | standard |
| M07 Lexicon and LM | Bigram and trigram rescoring of the n-best list | n-gram model or grammar | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | No real-time results | Offline scoring | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted sentences | Prompted sentences | – | standard |
| M12 Evaluation | Unseen test sentences; language model counted on them | Held-out sentences and independent language model | – | not reported |
| M13 Device and cost | User count not stated; ALS and MS use without data | One to ten speakers | – | not reported |

## Where the claims outrun the evidence

- The 20-word result has two value pairs: 14.8% and 10.7% (Sec. 4.2.3, Table 5.1) and 16.4% and 11.4% (Sec. 4.3). The 345.8 bits per minute uses 10.7%; 14.8% gives 316.3 <!--calc-->.
- "This action does not result in any sound or visible movement" (Sec. 1.2.2) rests on instructions, although the thesis notes that lip-movement EMG overlaps the band of internal articulation (Sec. 3.1.1).
- ALS and MS users are said to have transcribed a small vocabulary accurately (Sec. 1.1), with no data given.

## What the field needs next

- M04: record video or audio with the electrodes and score trials with and without detectable movement.
- M12: rebuild the language model without the test sentences, select checkpoints on a validation block, and report several users and sessions.
- M06: run CTC and an HMM decoder on the same recordings and vocabulary.

## Questions for the authors

- How many users recorded each dataset, and in how many sessions?
- What is the 20-word error with the test sentences removed from the n-gram counts?
- Which epoch produced each value in Table 5.1, and how was it chosen?
- How were the 10-word set's samples split, given the stated aim of transcribing unseen sentences (Sec. 3.2.2)?

## Appendix: literature search

- **M06 wearable-silent-sentence-decoding.** Inclusion rule: sentence or phrase recognition from silently articulated speech (mouthed, murmured or described as internal articulation) with body-worn or contact non-video sensors; one decoder label per earlier study from its method passage (hidden Markov model decoding, CTC, attention sequence-to-sequence, whole-phrase classification); dated against the thesis's DSpace deposit (2019-12; thesis dated June 2019): prior before 2019-06, [concurrent] 2019-06 to 2020-06; lip video, imagined speech, overt-only and synthesis-only studies and isolated-word classifiers are excluded; versions count once. Keyword matches: 54 unique studies (slot-filled 7,345). Population: the 71 candidates of the topic table merged by title, plus three additions (Elmahdy and Morsy 2017 from a CTC keyword check over the collection; Wand and Schultz 2011, cited by the thesis; Meltzner et al. 2018). Earlier included studies: 21; with source text 15: hidden Markov model decoding 11, whole-phrase classification 2, CTC 1, decoder not named 1; no source text 6. [concurrent]: 0; [later]: 24. Excluded among the target's citations: AlterEgo 2018 (isolated words), Jorgensen et al. 2003 (isolated words), Anumanchipalli et al. 2019 (ECoG, overt), Brumberg et al. 2010 (review), EMG-UKA corpus (dataset); also excluded: Toth et al. 2009 (synthesis only), Wand and Schultz 2014 (audible EMG only). Tier: confirmed. Read at the method or result passage: [[7]](#ref-7), [[5]](#ref-5), [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4); state of the art [[3]](#ref-3). Known-item recall of the keyword population: 0.5 (1 of 2 sentence recognizers cited by the thesis and in the collection; Wand and Schultz 2011 added).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-continuous-silent-speech-recognition-system-for-alterego-a-silent-speech-interface.bib](a-continuous-silent-speech-recognition-system-for-alterego-a-silent-speech-interface.bib).

1. <a id="ref-1"></a>Wadkins, E. J. “A Continuous Silent Speech Recognition System for AlterEgo, a Silent Speech Interface.” *Master of Engineering thesis, Massachusetts Institute of Technology*, 2019. <https://hdl.handle.net/1721.1/123121> Target. MEng thesis dated June 2019, deposited in DSpace@MIT. [wiki: oa-W2992647453](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2992647453/article.md)
2. <a id="ref-2"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Development of sEMG sensors and algorithms for silent speech recognition.” *Journal of Neural Engineering*, 2018, 15(4), 046031. doi:[10.1088/1741-2552/aac965](https://doi.org/10.1088/1741-2552/aac965). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition) [wiki: doi-10.1088-1741-2552-aac965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aac965/article.md)
3. <a id="ref-3"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
4. <a id="ref-4"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
5. <a id="ref-5"></a>Elmahdy, M. S., Morsy, A. A. “Subvocal Speech Recognition via Close-Talk Microphone and Surface Electromyogram Using Deep Learning.” *Proceedings of the 2017 Federated Conference on Computer Science and Information Systems (FedCSIS)*, 2017, 165-168. doi:[10.15439/2017F153](https://doi.org/10.15439/2017F153). [wiki: doi-10.15439-2017f153](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.15439-2017f153/article.md)
6. <a id="ref-6"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Interspeech 2014*, 2014, 1164-1168. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-a-practical-silent-speech-recognition-system) [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md) [wiki: isca-deng14b-practicalssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b-practicalssi/article.md)
7. <a id="ref-7"></a>Kapur, A., Kapur, S., Maes, P. “AlterEgo: A Personalized Wearable Silent Speech Interface.” *Proceedings of the 23rd International Conference on Intelligent User Interfaces (IUI '18)*, 2018, 43-53. doi:[10.1145/3172944.3172977](https://doi.org/10.1145/3172944.3172977). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/alterego-a-personalized-wearable-silent-speech-interface)
