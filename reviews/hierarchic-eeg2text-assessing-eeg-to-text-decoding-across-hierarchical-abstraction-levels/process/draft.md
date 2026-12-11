# Hierarchic-EEG2Text: Assessing EEG-To-Text Decoding across Hierarchical Abstraction Levels

Anupam Sharma, Harish Katti, Prajwal Singh, Shanmuganathan Raman, Krishna Miyapuram. arXiv preprint, 2026. arXiv: [2602.20932](https://arxiv.org/abs/2602.20932)

## Verdict

Hierarchic-EEG2Text sets a new measure, not a new best: its best result on unseen subjects and words, 3.53 ± 6.0 normalized accuracy points in 2-way WordNet episodes for pretrained CBraMod (Table 1) [[1]](#ref-1), about 51.8% raw<!--calc-->, has no earlier or later result on the same task, while earlier within-subject EEG concept decoding reaches 81.63% on 8-way fine-grained image categories [[2]](#ref-2) and 61–80% in pairwise visual-word classification [[3]](#ref-3). Of the two changed components, the WordNet label hierarchy (M11) is standard, since category-plus-exemplar EEG decoding already existed [[4]](#ref-4), and the hierarchy-aware episodes (M12) are behind, since 7 of 10 classified earlier EEG and MEG word or concept classifiers test accuracy against chance and this paper does not (Appendix). The claim that EEG "does encode information at higher levels of semantic abstraction" (Sec. 1) is unsupported: every 2-way mean in Table 1 lies within one standard deviation of zero<!--calc-->, and node and episode counts are not reported (Sec. 4.3). The strongest confound is the size or animacy judgment ltpFR participants made on the decoded objects (Appendix A), a task signal EEG/MEG decodes early [[5]](#ref-5). What stands is the authors' negative result: flat 1,126-class word classification does not generalize (Table 3).

## Against the field, component by component

### M11 Reference construction: WordNet label hierarchy

**Usual approach:** Of 13 classified earlier EEG and MEG classifiers of word or concept identity, 11 classify at one label level, such as the semantic category of visual words [[5]](#ref-5) or word identity [[3]](#ref-3), [[6]](#ref-6); 2 classify at two levels, 6 categories and 72 exemplars [[4]](#ref-4) and 40 coarse classes plus five 8-way WordNet groups [[2]](#ref-2) (Appendix). This paper samples episodes under WordNet nodes and re-labels at L−2 to L−4 (Sec. 5.2.2).

**State of the art:** The strongest multi-level EEG result remains EEG-ImageNet (2024), within subject on viewed images: 53.39% on 40 coarse classes and 81.63% over the 8-way fine tasks (MLP, Table 2) [[2]](#ref-2); no study reports several WordNet levels under this protocol (Appendix).

The hierarchy is deeper, 75 test concepts against EEG-ImageNet's 5 (Sec. 3), but the direction is known: EEG-ImageNet found coarse 8-way tasks easier than fine ones [[2]](#ref-2). Here the coarse advantage holds only for 2-way episodes, as the authors state (Sec. 7). The L−4 gain is confounded twice: about 25% of test classes overlap training classes after pruning, which the authors report (Sec. 5.2.2), and a merged class pools several words' samples, so its support set fills more of the cap in Eq. 2<!--calc-->. Standard.

### M12 Evaluation: hierarchy-aware episodes without a chance test

**Usual approach:** 7 of 10 classified earlier EEG and MEG word or concept classifiers test accuracy against chance (Appendix): a binomial null [[4]](#ref-4), per-participant permutation [[3]](#ref-3), cluster-based permutation [[5]](#ref-5), one-sided t-tests [[6]](#ref-6). This paper reports mean ± standard deviation across nodes (Secs. 4.3-4.4) and no test.

**State of the art:** None on this benchmark (Appendix); the largest earlier word decoder, d'Ascoli et al. (arXiv 2024), 723 participants under EEG or MEG, tests every dataset against chance [[6]](#ref-6).

The protocol is strict (disjoint subjects and words, Sec. 5.1), but its reporting cannot separate signal from chance: all 12 two-way means in Table 1 lie within one standard deviation of zero, only three 6- and 10-way baseline means exceed one (NICE-EEG 1.18 ± 1.1; pretrained CBraMod 2.04 ± 1.4, 1.54 ± 1.0)<!--calc-->, and without node counts no standard error can be formed (Sec. 4.3). The untrained CBraMod baseline scores exactly 0.00 ± 0.0 in all six cells (Tables 1-2), as a classifier returning one class would<!--calc-->. The authors aim "to analyze relative trends" (Sec. 5.2.2); trends between near-chance conditions need the same test. Behind, against the best comparable work [[6]](#ref-6): this undoes the conclusion of "hierarchical representations in EEG" (Sec. 7).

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
| M11 Reference construction | WordNet graph; L−2 to L−4 pruned labels | One label level (11 of 13 classified) (11) | – | standard |
| M12 Evaluation | WordNet episodes; mean ± SD over nodes; no chance test | Test against chance (7 of 10 classified) (7) | – | behind |
| M13 Device and cost | Offline, public dataset | Offline | – | not applicable |

## Where the claims outrun the evidence

- Episodic against flat evaluation (Sec. 7): Table 3 is a 1,126-class task on a split of unstated subject grouping (Sec. 5.3), NICE-EEG scoring 53.24 on training and 0.01 on test; it differs from the episodes in class count, data and split, so the contrast is not evidence about representations.
- Pretraining over meta-learning (Sec. 7): first-order MAML with pretrained CBraMod gives 0.04, −0.04 and −0.03 (Table 1) under one hyperparameter setting (Table 5); the advantage is over learners that stayed at chance.
- Task confound: training data and the seen-subject test (Table 2) come from ltpFR, where 12 of 16 trials per session carry size or animacy judgments (Appendix A)<!--calc-->; task is decodable from EEG/MEG from 50 to 100 ms after a word [[5]](#ref-5), so a judgment signal could pass for category.

## What the field needs next

- M12: report node and episode counts and test each level against a label-permutation null, as Ling et al. do [[3]](#ref-3).
- M11: compare WordNet groupings with random groupings of equal size, without overlapping classes.
- M01: evaluate separately on ltpFR trials without a judgment.

## Questions for the authors

- How many nodes and episodes enter each cell of Tables 1-2 and Fig. 3, and is any cell above chance under a permutation test?
- Why does the untrained CBraMod baseline give exactly 0.00 ± 0.0?
- Does the 1-s window include the response to the size or animacy judgment?
- Is the Table 3 split grouped by subject?

## Appendix: literature search

Window (by month): prior = first public before 2025-08; [concurrent] 2025-08 to 2026-08 (target first public 2026-02, arXiv v1); [later] after 2026-08.

Population (both topics): EEG or MEG classifiers of the identity or semantic category of words or object concepts, from reading, listening, viewing or concept imagery. Excluded: imagined or overt speech-item classifiers, multi-word text generators, phonetic categorization, perception studies without a classifier, reviews and datasets. Candidates: collection records matching EEG or MEG with concept, category, word-identity or visual-word terms (115 records, 93 unique studies), one more record found by title (Ebrahiminia et al. 2022), and every decoder in the target's reference list; versions merged by real title. Prior population: 20 unique studies, 11 from the collection, 2 from the reference list (Kaneshiro et al. 2015, EEG-ImageNet 2024), and 7 reference-list decoders with no source text in the collection, left unclassified (Carlson 2013, Cichy 2014, Spampinato 2017, ThoughtViz 2018, EEG2IMAGE 2023, NICE-EEG 2023, Singh 2024; EEG2IMAGE and Singh 2024 share authors with the target). Reference-list works excluded: imagined or inner speech classifiers (3), sentence generators (4), cross-subject meta-learning for emotion or motor imagery (4), generic architectures, emotion datasets and reading corpora. [Concurrent]: 2 (THINGS-EEG zero-shot decoding; word retrieval from silent-reading EEG); [later]: 2.

**M11 / brain-concept-label-granularity.** Inclusion rule: the population above, labelled by the number of semantic levels classified. The slot holds 234 unique studies slot-filled; 93 unique studies by keyword match (main text). Label levels at the target's time: one level 11 of 13 classified; two or more levels 2 of 13 (Kaneshiro et al. [[4]](#ref-4), EEG-ImageNet [[2]](#ref-2)); 7 unclassified. Read: Kaneshiro et al., EEG-ImageNet, Magnabosco and Hauk [[5]](#ref-5). Known-item recall of this topic: 0 of 9 (see below). No state of the art on the same task.

**M12 / brain-concept-decoding-chance-test.** Inclusion rule: the same population, labelled by a statistical test of accuracy against chance (binomial, permutation, t-test or rank test). The slot holds 6,960 unique studies slot-filled; 93 unique studies by keyword match (main text). Chance test at the target's time: 7 of 10 classified (Suppes 1997, Ling 2019, Keitel 2020, Ebrahiminia 2022, Magnabosco and Hauk 2024, d'Ascoli 2024, Kaneshiro 2015); no test found 3 (an imagined conceptual-word study 2017, a naming-category study 2023, EEG-ImageNet, whose tests compare models with each other); 10 unclassified. Behind rule: 4 of the 7 read at the deciding passage (Kaneshiro et al., Ling et al. [[3]](#ref-3), Magnabosco and Hauk, d'Ascoli et al. [[6]](#ref-6)); best comparable work d'Ascoli et al. No state of the art on the same task.

Known-item recall of this review's run: 0 of the 9 population decoders in the target's reference list were found by the collection search; all 9 were added from the reference list.

## References

Numbered by first citation. BibTeX in the same order and keys: [hierarchic-eeg2text-assessing-eeg-to-text-decoding-across-hierarchical-abstraction-levels.bib](hierarchic-eeg2text-assessing-eeg-to-text-decoding-across-hierarchical-abstraction-levels.bib).

1. <a id="ref-1"></a>Sharma, A., Katti, H., Singh, P., Raman, S., Miyapuram, K. “Hierarchic-EEG2Text: Assessing EEG-To-Text Decoding across Hierarchical Abstraction Levels.” *arXiv preprint*, 2026. arXiv:[2602.20932](https://arxiv.org/abs/2602.20932). Target; arXiv v1, 24 Feb 2026. [wiki: arxiv-2602.20932](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.20932/article.md)
2. <a id="ref-2"></a>Zhu, S., Ye, Z., Ai, Q., Liu, Y. “EEG-ImageNet: An Electroencephalogram Dataset and Benchmarks with Image Visual Stimuli of Multi-Granularity Labels.” *arXiv preprint*, 2024. arXiv:[2406.07151](https://arxiv.org/abs/2406.07151). Prior; title of arXiv v1 (later versions retitled CrossPT-EEG); 40 coarse and 40 fine WordNet-grouped image classes, intra-subject benchmarks.
3. <a id="ref-3"></a>Ling, S., Lee, A. C. H., Armstrong, B. C., Nestor, A. “How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction.” *Human Brain Mapping*, 2019, 40(17), 5056-5068. doi:[10.1002/hbm.24757](https://doi.org/10.1002/hbm.24757). Prior; pairwise visual-word classification from EEG with permutation tests. [wiki: pmc-6865374-worddecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6865374-worddecode/article.md)
4. <a id="ref-4"></a>Kaneshiro, B., Perreau Guimaraes, M., Kim, H., Norcia, A. M., Suppes, P. “A Representational Similarity Analysis of the Dynamics of Object Processing Using Single-Trial EEG Classification.” *PLOS ONE*, 2015, 10(8), e0135697. doi:[10.1371/journal.pone.0135697](https://doi.org/10.1371/journal.pone.0135697). Prior; 6-category and 72-exemplar EEG classification with binomial tests.
5. <a id="ref-5"></a>Magnabosco, F., Hauk, O. “Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG/MEG Source Space.” *eNeuro*, 2024, 11(3), ENEURO.0277-23.2023. doi:[10.1523/ENEURO.0277-23.2023](https://doi.org/10.1523/ENEURO.0277-23.2023). Prior; semantic category and task decoding from EEG/MEG during visual word recognition, cluster-based permutation tests. [wiki: pmc-10913025-eegsem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10913025-eegsem/article.md)
6. <a id="ref-6"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior (arXiv 2412.17829, 2024-12); word decoding from EEG and MEG of 723 participants, tested against chance. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md)
