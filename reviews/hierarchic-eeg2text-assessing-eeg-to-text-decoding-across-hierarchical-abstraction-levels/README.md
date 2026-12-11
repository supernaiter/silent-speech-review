# Hierarchic-EEG2Text: Assessing EEG-To-Text Decoding across Hierarchical Abstraction Levels

Anupam Sharma, Harish Katti, Prajwal Singh, Shanmuganathan Raman, Krishna Miyapuram. arXiv preprint, 2026. arXiv: [2602.20932](https://arxiv.org/abs/2602.20932)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Viewing words in free-recall sessions, often with size or animacy judgments | Reading, listening or viewing |  | ● Standard (Task judgments not separated from category.) |
| M02 Teacher signal | Word labels; ancestor concept labels after pruning | Stimulus word or category labels |  | ● Standard (As PEERS.) |
| M03 Train / calibrate | Supervised pretraining or first-order MAML; per-episode fine-tuning | Within-subject training |  | ● Standard (Meta-learners stay at chance.) |
| M04 Use-time act | Viewing words, unseen subjects | Reading, listening or viewing |  | ● Standard (Perception only.) |
| M05 Sensing | 96 matched channels from three caps; 1-s windows, 200 Hz | Research EEG or MEG |  | ● Standard (As CBraMod preprocessing.) |
| M06 Decoding | EEGNet, NICE-EEG or CBraMod with a linear head | Classifier on EEG features |  | ● Standard (Off-the-shelf architectures.) |
| M07 Runtime aids | None | None |  | – Not applicable (No language model.) |
| M08 Output | One of 2-10 classes per episode; 1,126 flat | Class label |  | ● Standard (Class label.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | WordNet graph; L−2 to L−4 pruned labels | One label level; 17 classified | 15 of 17 | ● Standard (Deeper hierarchy; direction already shown.) |
| M12 Evaluation | WordNet episodes; mean ± SD over nodes; no chance test | Test against chance; 14 classified | 8 of 14 | ▼ Behind (No chance test or node counts; abstraction conclusions untested.) |
| M13 Hardware & limits | Offline, public dataset | Offline |  | – Not applicable (No device study.) |

</details>

## Verdict

Hierarchic-EEG2Text sets a new measure, not a new best: its best result on unseen subjects and words, 3.53 ± 6.0 normalized accuracy points in 2-way WordNet episodes for pretrained CBraMod (Table 1) [[1]](#ref-1), a node mean of about 51.8% accuracy against 50% chance<!--calc-->, has no earlier or later result on the same task; the nearest cross-subject, unseen-class anchor, NICE-EEG on viewed images, reaches 6.2% top-1 in 200-way zero-shot against 0.5% chance [[2]](#ref-2), about 5.7 normalized points<!--calc-->. Of the two changed components, the WordNet label hierarchy (M11) is standard, since category-plus-exemplar EEG decoding already existed [[3]](#ref-3), and the hierarchy-sampled episodes (M12) are new but behind in reporting: 8 of 14 classified earlier EEG and MEG word or concept classifiers test accuracy against chance, and this paper gives only standard deviations across nodes, without node counts or a test (Appendix). That leaves its abstraction conclusions untested: the span and pruning differences behind them are shown only in figures whose 2-way spreads reach ±11 (Figs. 1, 3). The main confound of the pruning analysis is the about 25% class overlap with training, which the authors report (Sec. 5.2.2). What stands is the authors' negative result: flat 1,126-class word classification does not generalize (Table 3).

## Against the field, component by component

### M11 Reference construction: WordNet label hierarchy

**Usual approach:** Of 17 classified earlier EEG and MEG classifiers of word or concept identity, 15 classify at one label level, such as the semantic category of visual words [[4]](#ref-4) or word identity [[5]](#ref-5), [[6]](#ref-6); 2 classify at two levels, 6 categories and 72 exemplars [[3]](#ref-3) and 40 coarse classes plus five 8-way WordNet groups [[7]](#ref-7) (Appendix). This paper samples episodes under WordNet nodes and re-labels at L−2 to L−4 (Sec. 5.2.2).

**State of the art:** The strongest multi-level EEG result remains EEG-ImageNet (2024), within subject on viewed images: 53.39% on 40 coarse classes and 81.63% over the 8-way fine tasks (MLP, Table 2) [[7]](#ref-7); no study reports several WordNet levels under this protocol (Appendix).

The authors count 75 test concepts against EEG-ImageNet's 5 WordNet groups (Sec. 3), but the direction is known: EEG-ImageNet found coarse 8-way tasks easier than fine ones [[7]](#ref-7). Here the coarse advantage holds only for 2-way episodes, as the authors state (Sec. 7). The L−4 gain is confounded twice: the class overlap the authors report, and merged classes that pool several words' samples and so fill more of the support cap in Eq. 2<!--calc-->. Standard.

### M12 Evaluation: hierarchy-sampled episodes without a chance test

**Usual approach:** 8 of 14 classified earlier EEG and MEG word or concept classifiers test accuracy against chance (Appendix): a binomial null [[3]](#ref-3), permutation [[5]](#ref-5), [[4]](#ref-4), t-tests [[6]](#ref-6), shuffled-pair chance [[2]](#ref-2). This paper reports standard deviations across internal nodes (Sec. 4.3) and no test.

**State of the art:** None on this benchmark (Appendix); the closest held-out design, NICE-EEG (2023), tests 200 untrained concepts on unseen subjects and checks accuracy against shuffled pairs [[2]](#ref-2).

None of the 14 classified earlier studies samples test episodes from a semantic hierarchy (Appendix), and disjoint subjects and words (Sec. 5.1) make the design strict. Its reporting does not match it. All 18 trained-baseline cells in Tables 1-2 are positive, from 0.40 to 5.17<!--calc-->, so pooled decoding may be above chance; but without node or episode counts (Sec. 4.3) neither the means nor the differences between span groups and pruning levels can be tested. The untrained CBraMod baseline scores exactly 0.00 ± 0.0 in all six cells (Tables 1-2), as a classifier returning one class would<!--calc-->. Behind, against the best comparable work [[2]](#ref-2): the missing test leaves "coarse-grained tasks were easier than fine-grained tasks" (Sec. 7) and the gain from more abstract classes (Sec. 1) untested.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Viewing words in free-recall sessions, often with size or animacy judgments | Reading, listening or viewing | – | standard |
| M02 Training-only supervision | Word labels; ancestor concept labels after pruning | Stimulus word or category labels | – | standard |
| M03 Training and adaptation | Supervised pretraining or first-order MAML; per-episode fine-tuning | Within-subject training | – | standard |
| M04 Use-time action | Viewing words, unseen subjects | Reading, listening or viewing | – | standard |
| M05 Sensors | 96 matched channels from three caps; 1-s windows, 200 Hz | Research EEG or MEG | – | standard |
| M06 Processing and decoding | EEGNet, NICE-EEG or CBraMod with a linear head | Classifier on EEG features | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of 2-10 classes per episode; 1,126 flat | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | WordNet graph; L−2 to L−4 pruned labels | One label level; 17 classified (15) | – | standard |
| M12 Evaluation | WordNet episodes; mean ± SD over nodes; no chance test | Test against chance; 14 classified (8) | – | behind |
| M13 Device and cost | Offline, public dataset | Offline | – | not applicable |

## Where the claims outrun the evidence

- Episodic against flat evaluation (Sec. 7): Table 3 is a 1,126-class task on a split of unstated subject grouping (Sec. 5.3), NICE-EEG scoring 53.24 on training and 0.01 on test; it differs from the episodes in class count, data and split, so it is not evidence of "hierarchical representations in EEG".
- Pretraining over meta-learning (Sec. 7): first-order MAML with pretrained CBraMod gives 0.04, −0.04 and −0.03 (Table 1) under one hyperparameter setting (Table 5); the advantage is over learners that stayed at chance.
- Task confound, for training and the seen-subject test only (Table 2): in ltpFR Experiments 1 and 3, 12 of 16 trials per session carry size or animacy judgments (Appendix A)<!--calc-->, and task is decodable from EEG/MEG from 50 to 100 ms after a word [[4]](#ref-4); the unseen-subject recordings (Experiment 4) carry no judgment task.

## What the field needs next

- M12: report node and episode counts and test each level against a label-permutation null, as Ling et al. do [[5]](#ref-5).
- M11: compare WordNet groupings with random groupings of equal size, without overlapping classes.

## Questions for the authors

- How many nodes and episodes enter each cell of Tables 1-2 and Figs. 1 and 3, and do the span and pruning differences survive a permutation test?
- Why does the untrained CBraMod baseline give exactly 0.00 ± 0.0?
- Is the Table 3 split grouped by subject?

## Appendix: literature search

Window (by month): prior = first public before 2025-08; [concurrent] 2025-08 to 2026-08 (target first public 2026-02, arXiv v1); [later] after 2026-08.

Population (both topics): EEG or MEG classifiers of the identity or semantic category of words or object concepts, from reading, listening, viewing or concept imagery. Excluded: imagined or overt speech-item classifiers, multi-word text generators, phonetic categorization, perception studies without a classifier, reviews and datasets. Candidates: collection records matching EEG or MEG with concept, category, word-identity or visual-word terms (115 records, 93 unique studies), one more record found by title (Ebrahiminia et al. 2022), and every decoder in the target's reference list; versions merged by real title. Prior population: 20 unique studies, 11 from the collection, 2 from the reference list (Kaneshiro et al. 2015, EEG-ImageNet 2024), and 7 reference-list decoders with no source text in the collection: 4 classified from their arXiv versions (Spampinato 2017, EEG2IMAGE 2023, NICE-EEG 2023, Singh 2024; EEG2IMAGE and Singh 2024 share authors with the target) and 3 unclassified (Carlson 2013, Cichy 2014, ThoughtViz 2018). Reference-list works excluded: imagined or inner speech classifiers (3), sentence generators (4), cross-subject meta-learning for emotion or motor imagery (4), generic architectures, emotion datasets and reading corpora. [Concurrent]: 2 (THINGS-EEG zero-shot decoding; word retrieval from silent-reading EEG); [later]: 2.

**M11 / brain-concept-label-granularity.** Inclusion rule: the population above, labelled by the number of semantic levels classified. The slot holds 234 unique studies slot-filled; 93 unique studies by keyword match (main text). Label levels at the target's time: one level 15 of 17 classified; two or more levels 2 of 17 (Kaneshiro et al. [[3]](#ref-3), EEG-ImageNet [[7]](#ref-7)); 3 unclassified. Read: Kaneshiro et al., EEG-ImageNet, Magnabosco and Hauk [[4]](#ref-4). Known-item recall of this topic: 0 of 9 (see below). No state of the art on the same task.

**M12 / brain-concept-decoding-chance-test.** Inclusion rule: the same population, labelled by a statistical test of accuracy against chance (binomial, permutation, t-test or rank test). The slot holds 6,960 unique studies slot-filled; 93 unique studies by keyword match (main text). Chance test at the target's time: 8 of 14 classified (Suppes 1997, Ling 2019, Keitel 2020, Ebrahiminia 2022, Magnabosco and Hauk 2024, d'Ascoli 2024, Kaneshiro 2015, NICE-EEG 2023); no test found 6 (an imagined conceptual-word study 2017, a naming-category study 2023, EEG-ImageNet, Spampinato 2017, EEG2IMAGE 2023, Singh 2024; EEG-ImageNet's tests compare models with each other); 6 unclassified. Episodes sampled from a semantic hierarchy: 0 of 14. Behind rule: 5 of the 8 read at the deciding passage (Kaneshiro et al., Ling et al. [[5]](#ref-5), Magnabosco and Hauk, d'Ascoli et al. [[6]](#ref-6), NICE-EEG [[2]](#ref-2)); best comparable work NICE-EEG, a deep EEG decoder tested on unseen subjects and unseen concepts. No state of the art on the same task.

Known-item recall of this review's run: 0 of the 9 population decoders in the target's reference list were found by the collection search; all 9 were added from the reference list.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sharma, A., Katti, H., Singh, P., Raman, S., Miyapuram, K. “Hierarchic-EEG2Text: Assessing EEG-To-Text Decoding across Hierarchical Abstraction Levels.” *arXiv preprint*, 2026. arXiv:[2602.20932](https://arxiv.org/abs/2602.20932). Target; arXiv v1, 24 Feb 2026. [wiki: arxiv-2602.20932](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.20932/article.md)
2. <a id="ref-2"></a>Song, Y., Liu, B., Li, X., Shi, N., Wang, Y., Gao, X. “Decoding Natural Images from EEG for Object Recognition.” *International Conference on Learning Representations (ICLR 2024)*, 2024. arXiv:[2308.13234](https://arxiv.org/abs/2308.13234). Prior (arXiv 2308.13234, 2023-08); NICE-EEG, 200-way zero-shot on unseen THINGS-EEG concepts, subject-dependent and subject-independent, shuffled-pair chance check.
3. <a id="ref-3"></a>Kaneshiro, B., Perreau Guimaraes, M., Kim, H., Norcia, A. M., Suppes, P. “A Representational Similarity Analysis of the Dynamics of Object Processing Using Single-Trial EEG Classification.” *PLOS ONE*, 2015, 10(8), e0135697. doi:[10.1371/journal.pone.0135697](https://doi.org/10.1371/journal.pone.0135697). Prior; 6-category and 72-exemplar EEG classification with binomial tests.
4. <a id="ref-4"></a>Magnabosco, F., Hauk, O. “Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG/MEG Source Space.” *eNeuro*, 2024, 11(3), ENEURO.0277-23.2023. doi:[10.1523/ENEURO.0277-23.2023](https://doi.org/10.1523/ENEURO.0277-23.2023). Prior; semantic category and task decoding from EEG/MEG during visual word recognition, cluster-based permutation tests. [wiki: pmc-10913025-eegsem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10913025-eegsem/article.md)
5. <a id="ref-5"></a>Ling, S., Lee, A. C. H., Armstrong, B. C., Nestor, A. “How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction.” *Human Brain Mapping*, 2019, 40(17), 5056-5068. doi:[10.1002/hbm.24757](https://doi.org/10.1002/hbm.24757). Prior; pairwise visual-word classification from EEG with permutation tests. [wiki: pmc-6865374-worddecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6865374-worddecode/article.md)
6. <a id="ref-6"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior; arXiv v1 2412.17829 (2024-12), titled "Decoding individual words from non-invasive brain recordings across 723 participants"; word decoding from EEG and MEG of 723 participants, tested against chance. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md)
7. <a id="ref-7"></a>Zhu, S., Ye, Z., Ai, Q., Liu, Y. “EEG-ImageNet: An Electroencephalogram Dataset and Benchmarks with Image Visual Stimuli of Multi-Granularity Labels.” *arXiv preprint*, 2024. arXiv:[2406.07151](https://arxiv.org/abs/2406.07151). Prior; title of arXiv v1 (later versions retitled CrossPT-EEG); 40 coarse and 40 fine WordNet-grouped image classes, intra-subject benchmarks.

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
- [`components/M11/brain-concept-label-granularity.csv`](../../components/M11/brain-concept-label-granularity.csv): M11 topic "brain-concept-label-granularity", every candidate paper with its decision (234 slot-filled, 93 pattern match, usual design in 11, 3 read in full)
- [`components/M12/brain-concept-decoding-chance-test.csv`](../../components/M12/brain-concept-decoding-chance-test.csv): M12 topic "brain-concept-decoding-chance-test", every candidate paper with its decision (6960 slot-filled, 93 pattern match, usual design in 7, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
