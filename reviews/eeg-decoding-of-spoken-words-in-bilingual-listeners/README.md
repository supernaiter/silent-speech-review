# EEG decoding of spoken words in bilingual listeners: from words to language invariant semantic-conceptual representations

João M. Correia, Bernadette Jansma, Lars Hausfeld, Sanne Kikkert, Milene Bonte. Frontiers in Psychology 6, 71 (2015). [doi:10.3389/fpsyg.2015.00071](https://doi.org/10.3389/fpsyg.2015.00071)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to isolated spoken nouns, Dutch and English blocks | Listening to isolated heard words |  | ● Standard (–) |
| M02 Teacher signal | Word identity labels only | Stimulus class labels |  | ● Standard (–) |
| M03 Train / calibrate | Train on one language, test on the translations; within language, train on two speakers, test on the third | Held-out trials of the trained word forms | 6 of 6 | ▲ Ahead (Design from fMRI [@buchweitz2012identifying] [@correia2014brain]; first on scalp EEG; later EEG with read words did not transfer [@cho2025decoding].) |
| M04 Use-time act | Offline; 16 bilingual listeners; 4 animal nouns per language, 48 presentations each | Offline closed-set listening |  | ● Standard (One semantic category, four concepts.) |
| M05 Sensing | 62-channel scalp EEG, 250 Hz; ICA components rejected by visual inspection | Scalp EEG, recorded channels |  | ● Standard (–) |
| M06 Decoding | Linear SVM on 40 ms windows over all channels; leave-band-out filtering | Linear classifier on time windows |  | ● Standard (40 ms windows also in [@simanova2010identifying].) |
| M07 Runtime aids | None, binary decisions | None |  | – Not applicable (–) |
| M08 Output | Binary word or concept decision, averaged over 6 pairs | Stimulus class label |  | ● Standard (–) |
| M09 Confirmation | None, offline | None |  | – Not applicable (–) |
| M10 Correction | None, offline | None |  | – Not applicable (–) |
| M11 Eval reference | Word identity from the presentation log | Stimulus identity |  | ● Standard (–) |
| M12 Evaluation | Leave-one-speaker-out and cross-language tests; 200 permutations per listener; binomial count over 16 listeners, FDR | Per-listener cross-validation |  | ● Standard (No per-listener accuracies or per-direction results.) |
| M13 Hardware & limits | Offline; no code or data release stated | Offline analysis |  | ● Standard (–) |

</details>

## Verdict

At first public (February 2015) this was the first scalp-EEG decoding of a heard concept across a change of language, at a peak of 0.511 against a chance of 0.5 [[1]](#ref-1), with no earlier EEG or MEG figure (Appendix); the nearest earlier transfer, from MEG and EEG, reached 67.7% for living versus non-living, spoken to written words [[2]](#ref-2), and the one later EEG attempt, with written words, found no cross-language transfer of lexical items [[3]](#ref-3). The one changed component, training on one language and testing on the other, is ahead as a first demonstration, but the design dates from fMRI with written nouns [[4]](#ref-4) and was carried to heard words by the same group with the same four nouns and three speakers [[5]](#ref-5). The within-language result (peak 0.537, speaker held out) is standard for its time [[6]](#ref-6). The overreach is the step from a gain of 1.1 points over chance in one window to "language invariant semantic-conceptual representations"<!--calc-->: covert activation of the native word is minimized, not excluded. What holds is a weak signal at 550-600 ms, surviving a change of language, of which of four animals was heard.

## Against the field, component by component

### M03 Training data: train on one language, test on its translations

**Usual approach:** 6 of 6 earlier non-invasive decoders of heard words score held-out trials of the trained word forms [[7]](#ref-7) [[6]](#ref-6) [[2]](#ref-2) [[8]](#ref-8) [[9]](#ref-9) [[5]](#ref-5); 4 of 6 also transfer meaning to another input form at category level, and 1 of 6, the group's fMRI study, transfers single concepts between translation equivalents (Appendix). The paper runs that item-level test on scalp EEG, in both directions, with 48 trials per word on each side.

**State of the art:** no other study in the population reports item-level cross-language decoding of heard words from scalp EEG or MEG (Appendix), so 0.511 (2015) is the only figure on its task. The nearest earlier results are category-level and cross-modal: 67.7% (2011), significant in 5 of 9 participants, 57.5% in the reverse direction [[2]](#ref-2); 0.66 for spoken words (2010) from a model fitted jointly on three input forms in four selected participants [[6]](#ref-6). The closest later test, EEG of 18 Korean-English bilinguals reading words (2025), decoded lexical items within each language but not between them [[3]](#ref-3); other later transfer concerns attempted speech from ECoG (2024) [[10]](#ref-10) and inflection in produced speech from MEG (2026) [[11]](#ref-11).

The verdict is ahead under first demonstration: no earlier EEG or MEG decoder named a heard concept across languages at any accuracy (Appendix), and the closest priors differ in signal [[5]](#ref-5) or in granularity [[2]](#ref-2). Repetition is across 16 listeners, but the group test counts individually significant listeners, which three or four of 16 can satisfy<!--calc-->; the count at 550-600 ms is not reported, and the later EEG attempt did not transfer [[3]](#ref-3). The across-language test is label- and trial-matched, 48 trials per word on each side, so it is no training-size artefact; the within-language test trains on 32 and tests on 16 trials per word, so 0.537 and 0.511 are not on equal footing (Methods).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to isolated spoken nouns, Dutch and English blocks | Listening to isolated heard words | – | standard |
| M02 Training-only supervision | Word identity labels only | Stimulus class labels | – | standard |
| M03 Training and adaptation | Train on one language, test on the translations; within language, train on two speakers, test on the third | Held-out trials of the trained word forms (6) | No matched result; nearest: 67.7%, living vs non-living, spoken to written words, MEG and EEG [[2]](#ref-2) | ahead |
| M04 Use-time action | Offline; 16 bilingual listeners; 4 animal nouns per language, 48 presentations each | Offline closed-set listening | – | standard |
| M05 Sensors | 62-channel scalp EEG, 250 Hz; ICA components rejected by visual inspection | Scalp EEG, recorded channels | – | standard |
| M06 Processing and decoding | Linear SVM on 40 ms windows over all channels; leave-band-out filtering | Linear classifier on time windows | – | standard |
| M07 Lexicon and LM | None, binary decisions | None | – | not applicable |
| M08 Output | Binary word or concept decision, averaged over 6 pairs | Stimulus class label | – | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None, offline | None | – | not applicable |
| M11 Reference construction | Word identity from the presentation log | Stimulus identity | – | standard |
| M12 Evaluation | Leave-one-speaker-out and cross-language tests; 200 permutations per listener; binomial count over 16 listeners, FDR | Per-listener cross-validation | – | standard |
| M13 Device and cost | Offline; no code or data release stated | Offline analysis | – | standard |

## Where the claims outrun the evidence

- **Concept or native word.** Separate language blocks and same-language catch trials mean the effect of direct translations "was minimized" [[1]](#ref-1) (Discussion), not excluded. A Dutch word-form code activated by English nouns would generalize as well as a concept code. The two transfer directions, the most direct test of this, are not reported separately (Fig. 4).
- **Effect size against wording.** The across-language maxima are 0.511 and 0.508, gains of 1.1 and 0.8 points<!--calc-->; group significance is a binomial count over 16 listeners of those passing a 200-permutation test, which three or four listeners can reach<!--calc-->, and per-listener accuracies are not given (Fig. 4). The authors concede the accuracies "are relatively low" [[1]](#ref-1).
- **One window carries the claim.** The authors suggest the late windows (850-900 ms across languages) may reflect the paradigm, for example subvocal rehearsal [[1]](#ref-1); that leaves 550-600 ms, and the 400 ms trend (0.507) is uncorrected (Fig. 4).
- **Four concepts in one category.** Six pairs from four animals<!--calc--> cannot separate a conceptual code from other attributes the translation pairs share; the authors themselves call for other word sets and languages [[1]](#ref-1).

## What the field needs next

- M03: report both directions and each pair, and add transfer to pictures of the same animals, which would rule out the native word form as the carrier.
- M04 and M03: more concepts across categories, with concepts held out of training.
- M12: per-listener accuracies with a random-effects test beside the binomial count.

## Questions for the authors

- What are the across-language accuracies for English-to-Dutch and Dutch-to-English, and per word pair?
- How many of the 16 listeners were individually significant at 550-600 ms?
- Did any listener also take part in the fMRI study with the same stimuli?

## Appendix: literature search

M03, cross-language-decoder-training (topic table, appended for this target). Inclusion rule: for this target the setting of the topic table (two-language decoders of produced speech) is widened to non-invasive neural decoders (scalp EEG, MEG, fMRI, fNIRS) of heard words or of the meaning of heard words; design compared: decoder scored on held-out trials of the same word forms, transfer of meaning to another word form at category level, or item-level transfer between translation equivalents. Speech sounds, syllables, vowels, voices and sentences without word classes, reading-only or picture-only studies, intracranial recordings, studies without a decoder, reviews and simulations are excluded; versions count once; prior = first public before 2014-08-06, [concurrent] 2014-08-06 to 2015-08-06. Counts: 1526 unique studies with the component slot-filled; for this target, 36 main-text keyword matches over EEG, MEG, fMRI and fNIRS studies dated 2015 or earlier or undated, plus 16 decoders from the target's 83 references, 3 studies from the heard-speech decoder population and 4 from the literature on cross-modal and cross-language semantic decoding; every candidate has a decision: 6 included, 27 excluded, 25 first public 2016 or later, and the target. Prior population: 6 unique studies (confirmed); same word forms 6 of 6; category-level transfer 4 of 6; item-level cross-language transfer 1 of 6 (fMRI, same group); item-level cross-language transfer from scalp EEG or MEG 0 of 3. Reading studies outside the rule: [[4]](#ref-4) (prior, fMRI) and [[3]](#ref-3) (later, EEG). All two-language decoders of the topic table are first public in 2019 or later; a main-text search over intracranial studies finds no cross-language decoder before 2016. [concurrent]: none. Known-item recall 1.0 (4 of 4). Read in full or at the matching passage: [[5]](#ref-5), [[8]](#ref-8) and [[9]](#ref-9) (abstracts), [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[4]](#ref-4), [[3]](#ref-3) (abstract). Later two-language or cross-participant decoders of the topic table, on other signals and tasks: [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15), [[16]](#ref-16), [[17]](#ref-17).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Correia, J. M., Jansma, B., Hausfeld, L., Kikkert, S., Bonte, M. “EEG decoding of spoken words in bilingual listeners: from words to language invariant semantic-conceptual representations.” *Frontiers in Psychology*, 2015, 6, 71. doi:[10.3389/fpsyg.2015.00071](https://doi.org/10.3389/fpsyg.2015.00071). Target. Version of record; received 24 June 2014, accepted 13 January 2015, published 6 February 2015. [wiki: pmc-4319403-bilingual](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4319403-bilingual/article.md)
2. <a id="ref-2"></a>Chan, A. M., Halgren, E., Marinkovic, K., Cash, S. S. “Decoding word and category-specific spatiotemporal representations from MEG and EEG.” *NeuroImage*, 2011, 54(4), 3028-3039. doi:[10.1016/j.neuroimage.2010.10.073](https://doi.org/10.1016/j.neuroimage.2010.10.073). Prior; spoken-to-written transfer of semantic category from simultaneous MEG and EEG; cited by the target.
3. <a id="ref-3"></a>Cho, J., Brennan, J. R. “Decoding of lexical items and grammatical features in EEG: A cross-linguistic study.” *Neuropsychologia*, 2025, 213, 109150. doi:[10.1016/j.neuropsychologia.2025.109150](https://doi.org/10.1016/j.neuropsychologia.2025.109150). Later; EEG of Korean-English bilinguals reading words; lexical items decoded within but not across languages. [later]
4. <a id="ref-4"></a>Buchweitz, A., Shinkareva, S. V., Mason, R. A., Mitchell, T. M., Just, M. A. “Identifying bilingual semantic neural representations across languages.” *Brain and Language*, 2012, 120(3), 282-289. doi:[10.1016/j.bandl.2011.09.003](https://doi.org/10.1016/j.bandl.2011.09.003). Prior; fMRI item-level cross-language decoding of written nouns, Portuguese and English.
5. <a id="ref-5"></a>Correia, J., Formisano, E., Valente, G., Hausfeld, L., Jansma, B., Bonte, M. “Brain-based translation: fMRI decoding of spoken words in bilinguals reveals language-independent semantic representations in anterior temporal lobe.” *Journal of Neuroscience*, 2014, 34(1), 332-338. doi:[10.1523/JNEUROSCI.1302-13.2014](https://doi.org/10.1523/JNEUROSCI.1302-13.2014). Prior, same group; fMRI within- and across-language decoding of the same four animal nouns from three speakers; cited by the target.
6. <a id="ref-6"></a>Simanova, I., van Gerven, M., Oostenveld, R., Hagoort, P. “Identifying object categories from event-related EEG: toward decoding of conceptual representations.” *PLoS ONE*, 2010, 5(12), e14465. doi:[10.1371/journal.pone.0014465](https://doi.org/10.1371/journal.pone.0014465). Prior; EEG category decoding from pictures, spoken and written words, unseen-exemplar and joint cross-modal tests; cited by the target.
7. <a id="ref-7"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; EEG and MEG recognition of seven heard words from averaged prototypes and test samples. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
8. <a id="ref-8"></a>Akama, H., Murphy, B., Na, L., Shimizu, Y., Poesio, M. “Decoding semantics across fMRI sessions with different stimulus modalities: a practical MVPA study.” *Frontiers in Neuroinformatics*, 2012, 6, 24. doi:[10.3389/fninf.2012.00024](https://doi.org/10.3389/fninf.2012.00024). Prior; fMRI category decoding from spoken-word to written-word sessions and back.
9. <a id="ref-9"></a>Simanova, I., Hagoort, P., Oostenveld, R., van Gerven, M. A. J. “Modality-independent decoding of semantic information from the human brain.” *Cerebral Cortex*, 2014, 24(2), 426-434. doi:[10.1093/cercor/bhs324](https://doi.org/10.1093/cercor/bhs324). Prior; fMRI category decoding trained and tested across spoken and written names, photographs and sounds.
10. <a id="ref-10"></a>Silva, A. B., Liu, J. R., Metzger, S. L., Bhaya-Grossman, I., Dougherty, M. E., Seaton, M. P., et al. “A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages.” *Nature Biomedical Engineering*, 2024, 8(8), 977-991. doi:[10.1038/s41551-024-01207-5](https://doi.org/10.1038/s41551-024-01207-5). Later; cross-language transfer of attempted-speech decoders from ECoG in one participant. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages) [wiki: pmc-11554235-bilingual](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11554235-bilingual/article.md) [wiki: pmc-pmc11554235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11554235/article.md)
11. <a id="ref-11"></a>Chen, X. J., Blanco-Elorrieta, E. “A shared neural mechanism for abstract grammatical computations across languages in bilinguals.” *Journal of Neuroscience*, 2026, 46(26), e2341252026. doi:[10.1523/JNEUROSCI.2341-25.2026](https://doi.org/10.1523/JNEUROSCI.2341-25.2026). Later; MEG classifiers of grammatical inflection in produced nouns trained in one language and tested in the other. [later] [wiki: pmc-13326865-grammar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13326865-grammar/article.md)
12. <a id="ref-12"></a>Luo, M., Yang, S., Chen, X., Liu, Z., Shan, S. “Synchronous bidirectional learning for multilingual lip reading.” *British Machine Vision Conference (BMVC)*, 2020. arXiv:[2005.03846](https://arxiv.org/abs/2005.03846). Later; joint training of English and Mandarin lip reading (video). [later] [wiki: arxiv-2005.03846](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.03846/article.md)
13. <a id="ref-13"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-supervised pre-training for lip-to-speech reconstruction and lip reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Later; multilingual pretraining for lip-to-speech and lip reading (video). [later] [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
14. <a id="ref-14"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Later; visual speech recognition in several languages with English pretraining (video). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md)
15. <a id="ref-15"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). Later; ECoG text decoding with transfer across participants, English only. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md)
16. <a id="ref-16"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning cross-lingual visual speech representations.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10094585](https://doi.org/10.1109/ICASSP49357.2023.10094585). arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). Later; cross-lingual pretraining of visual speech representations (video). [later] [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
17. <a id="ref-17"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620(7976), 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). Later; ECoG speech decoding initialised from an earlier participant, English only. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md)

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
- [`components/M03/cross-language-decoder-training.csv`](../../components/M03/cross-language-decoder-training.csv): M03 topic "cross-language-decoder-training", every candidate paper with its decision (1526 slot-filled, 0 pattern match, usual design in 12, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Brain-to-text: decoding spoken phrases from phone representations in the brain](../brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain/) (2015). Phone-model decoder is the EMG recognizer moved to ECoG: standard. 25% WER uses per-phrase dictionaries holding the spoken words; the time-shift null is sound.
- [Speech Reconstruction from Human Auditory Cortex with Deep Neural Networks](../speech-reconstruction-from-human-auditory-cortex-with-deep-neural-networks/) (2015). First deep-network decoder of heard speech from intracranial recordings: correlation 0.69 vs 0.58 linear on the same data; now superseded by listener-scored decoders. No per-patient result.
- [A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech](../a-communication-paradigm-using-subvocalized-speech-translating-brain-signals-into-speech/) (2016). Subvocal action and SVM decoder are standard; evaluation is behind: no chance level or per-subject result, and 80–92% is one-vs-rest accuracy (implied 5-class 0.44).
- [Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks](../articulatory-to-acoustic-conversion-with-cascaded-prediction-of-spectral-and-excitation-features-usi/) (2016). No matched earlier result; a later bidirectional model with 12 times more data halved its F0 error. First learned recurrent EMA-to-speech mapping; equal naturalness of predicted pitch unproven.
- [Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents](../decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents/) (2016). Decoding standard: fMRI-prior EEG source currents, new against 11 prior speech decoders, beat raw sensors in 10 people, with no filtered baseline; own fMRI alone adds nothing over others'.
- [Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS](../fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als/) (2016). Skin-closed ECoG implant used at home without investigators: standard, one user, skin-closed telemetry predates it; main-text 89% spelling accuracy pools inactive steps, no chance level.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
