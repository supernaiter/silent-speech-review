# Visual Words for Automatic Lip-Reading

Ahmad Basheer Hassanat. PhD thesis, University of Buckingham, December 2009. arXiv: [1409.6689](https://arxiv.org/abs/1409.6689) (posted 2014). DOI: [10.48550/arXiv.1409.6689](https://doi.org/10.48550/arXiv.1409.6689)

## Verdict

On its own corpus of 30 English words from 26 speakers the thesis reports 76.38% speaker-dependent and 32.51% speaker-independent word accuracy [[1]](#ref-1); no other system was tested on that corpus, so there is no shared measure. The nearest public isolated-word benchmark now stands at 93.2% over 500 words [[2]](#ref-2) [later]. Both changed components are standard: whole-word units were already usual (26 of 44 earlier recognisers, Appendix) and nearest-neighbour matching is an old minority choice. The claim of "more than twice" the visemic accuracy (76% against 32%, Sec. 6.7) does not hold as stated: the 76.38% merges the look-alike words of each group into one class (Table 6.6), the same system scores 68% over all 30 words (Table 6.5), and the viseme baseline decodes words from viseme labels that are right 21% of the time (Sec. 6.7.1). The language-model gains of 16 and 20 points come from a rule that uses the test word's category (Sec. 6.4), flagged as a simulation in Sec. 8.3 but not in the Sec. 6.9 summary. What stands is the session effect: 66% within a session against 45% across sessions with the same matcher (Tables 6.5, 6.7).

## Against the field, component by component

### M08 Output: whole-word units

**Usual approach:** Of 44 earlier lip-reading recognisers that state their word unit, 26 give each word, digit, letter or phrase its own model, template or class [[3]](#ref-3) [[4]](#ref-4); 18 build words from phone, viseme or articulatory units, 4 of them from visemes [[5]](#ref-5) (Appendix).

**State of the art:** The best closed-vocabulary result found is a whole-word classifier: 93.2% top-1 over 500 LRW words in 2024, 95.0% with word boundaries, the nearer condition to pre-cut words [[2]](#ref-2) [later]; another corpus, so no gap can be stated.

The unit is tested only against the thesis's own baseline, a 3-state HMM per viseme whose decoded string feeds a second word HMM (Sec. 6.7.1); earlier viseme systems kept viseme models inside one decoder [[5]](#ref-5) [[6]](#ref-6), so the baseline is weaker than its sources. The look-alike result (94.07% group accuracy with the test word held out, Table 6.15) repeats Yu et al. 2006, who found that a nearest-group-centre rule separates visual word groups but not the words inside a group [[7]](#ref-7). Verdict standard.

### M06 Processing: hand-crafted signatures, nearest-neighbour matching

**Usual approach:** 39 of the same 44 recognisers score words with HMMs or HMM hybrids (34 plain HMMs); 1 uses nearest-neighbour assignment [[7]](#ref-7) (Appendix), and the thesis itself traces whole-word matching with dynamic time warping to 1984 (Sec. 2.3.1).

**State of the art:** The 2024 LRW figures come from a trained Transformer [[2]](#ref-2) [later]; no matched value exists.

The weighted rule beats plain nearest neighbour by 1 point, 68% against 67% (Table 6.5). The eight feature weights were set from accuracies on 10 subjects of the test database (Sec. 5.1.2, Table 5.2), so the fused score is tuned on test speakers. Verdict standard.

### M07 Use-time lexicon: closed vocabulary only

**Usual approach:** 27 of the 44 recognisers use the closed vocabulary alone; 7, all connected or continuous decoders, add a grammar or language model fixed before testing [[8]](#ref-8) [[6]](#ref-6); 10 do not say (Appendix).

**State of the art:** Isolated-word benchmarks in 2024 score the classifier alone [[2]](#ref-2) [later].

The headline figures use the 30-word vocabulary alone. The category rule (Sec. 6.4) is a side experiment the authors label a simulation (Sec. 8.3); see the claims below. Verdict standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Words aloud: 30 words, 5 repetitions, 2 sessions, 26 speakers | Speech produced for recording | – | standard |
| M02 Training-only supervision | Word labels; word boundaries from the audio track | Word labels | – | standard |
| M03 Training and adaptation | Stored examples; feature weights from 10 subjects of the same data | Trained recogniser per word | – | standard |
| M04 Use-time action | Normal speech aloud, isolated words | Normal speech | – | standard |
| M05 Sensors | HD camera, frontal, colour lip localisation | Frontal camera | – | standard |
| M06 Processing and decoding | Eight hand-crafted features, weighted nearest neighbour | HMM or HMM hybrid, 39 of 44 earlier (39) | 93.2% LRW, 500 words; 95.0% with word boundaries [[2]](#ref-2) | standard |
| M07 Lexicon and LM | Closed 30-word vocabulary; category rule only as a labelled simulation | Closed vocabulary only, 27 of 44 (27) | – | standard |
| M08 Output | Whole-word classes ("visual words") | Whole-word units, 26 of 44 earlier (26) | 93.2% LRW, 500 words; 95.0% with word boundaries [[2]](#ref-2) | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Word boundaries from audio, edited manually | Pre-segmented isolated words | – | standard |
| M12 Evaluation | Leave-one-out within speaker, cross-session, held-out speaker | Held-out speakers or sessions | – | standard |
| M13 Device and cost | Offline PC software | Offline | – | standard |

## Where the claims outrun the evidence

- Unequal label sets: Table 6.14 sets the merged look-alike figure (Table 6.6) against 30 separate words for visemes, scored by leaving out viseme examples (Sec. 6.7.1).
- Test-set selection: Table 6.6 and Table 6.8 take each speaker's best k (1 to 9), so 32.51% is an upper bound.
- Oracle language model: the category rule picks a 5- or 10-way subset with the answer's label (Sec. 6.4), so the gains in Tables 6.7 and 6.8 measure that oracle; Sec. 6.9 reports them as language-model results.
- Inconsistency: the speaker-independent figure against visemes is 33% in Table 6.14 but 30% in Sec. 6.9, and Sec. 6.9 pairs the DTW baseline (32.51%) with the ED result under the rule (52.82%; DTW gives 52.41%, Table 6.8).
- Speaker or session: the claim that lip reading is speaker-dependent (Sec. 1.4) rests on same-session tests, which the authors concede may be biased (Sec. 6.4); across sessions the score drops by a third, from 66% to 45% with the same DTW matcher on 25 speakers (Tables 6.5, 6.7)<!--calc-->.
- Human comparison: "significantly better than the human perception" (Sec. 6.6) uses 53% from 4 readers on 9 digits (Table 6.9).
- Segmentation: word boundaries come from the audio (Sec. 6.1).

## What the field needs next

- M08: whole-word against viseme units with all else fixed, on a public corpus.
- M12: cross-session and held-out-speaker scores with k and weights fixed on training data.
- M07: a category prior learned without test labels, beside the unconstrained score.

## Questions for the authors

- What is the Table 6.14 speaker-dependent figure with look-alike words kept apart?
- Which k and weights do training speakers alone select, and with what results?
- Are the speaker-independent results unchanged when the weights are recomputed without the held-out speaker?

## Appendix: literature search

M08, topic isolated-word-lipreading-recognition-unit. Inclusion rule: machine lip-reading recognisers (visual-only or audio-visual) with a recognition result from lip or face video, taken from the decided 371-candidate population of the M06 topic table below (keyword matches, merged by real title), re-dated against December 2009 (prior before 2009-06, [concurrent] 2009-06 to 2010-06), plus 10 prior recognisers that this topic's own keyword run (612 unique studies, pattern match) found outside that table, plus the lip-reading decoders the target cites. One label per prior recogniser for its word unit and one for any use-time vocabulary constraint; versions counted once. Population: 77 prior recognisers with source text; 44 state a word unit: whole-word units 26 (confirmed), sub-word units 18 (viseme units 4); unit not stated 21; no word recogniser 12. Vocabulary constraint among the 44: lexicon, grammar or language model fixed before testing 7, none 27, not stated 10, constraint using the test label 0. Decoders cited by the target with no source text in the collection: 22 prior, listed unlabelled. [concurrent]: 5 recognisers, among them Zhao et al. 2009 (LBP-TOP); date unresolved: 9. Read at the deciding passages: [[3]](#ref-3), [[5]](#ref-5), [[7]](#ref-7), [[4]](#ref-4), [[8]](#ref-8), [[6]](#ref-6); state of the art [[2]](#ref-2). Known-item recall of the keyword run: 1.0 (7 of 7).

M06, topic word-lipreading-visual-front-end-pre-lrw (topic table, 371 candidates, 120 prior recognisers with source text at its own 2016 cut-off; usual design there hand-crafted features with an HMM, SVM or template classifier, 101 of 120, keyword matches). Inclusion rule for this review: the same 44 labelled recognisers as M08, labelled by the classifier that scores a test word: HMM 34, hybrid neural-network/HMM 4, SVM/HMM 1, nearest-neighbour templates 1, other 4 (diffusion network, time-delay network, multilayer perceptron, fuzzy rules); confirmed.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hassanat, A. B. “Visual Words for Automatic Lip-Reading.” *PhD thesis, Department of Applied Computing, University of Buckingham*, 2009. doi:[10.48550/arXiv.1409.6689](https://doi.org/10.48550/arXiv.1409.6689). arXiv:[1409.6689](https://arxiv.org/abs/1409.6689). Target. Thesis dated December 2009; arXiv v1 posted September 2014. [wiki: arxiv-1409.6689](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1409.6689/article.md)
2. <a id="ref-2"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024. doi:[10.48550/arXiv.2406.12233](https://doi.org/10.48550/arXiv.2406.12233). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
3. <a id="ref-3"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *Proceedings of the 4th International Conference on Spoken Language Processing (ICSLP 96)*, 1996. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
4. <a id="ref-4"></a>Lucey, P., Sridharan, S., Dean, D. “Continuous Pose-Invariant Lipreading.” *Interspeech 2008*, 2008. doi:[10.21437/Interspeech.2008-664](https://doi.org/10.21437/Interspeech.2008-664). [wiki: isca-lucey08-poseinv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08-poseinv/article.md) [wiki: isca-lucey08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_interspeech/article.md)
5. <a id="ref-5"></a>André-Obrecht, R., Jacob, B., Parlangeau, N. “Audio visual speech recognition and segmental master slave HMM.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/andreobrecht97_avsp.html> [wiki: isca-andreobrecht97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-andreobrecht97_avsp/article.md)
6. <a id="ref-6"></a>Wiggers, P., Wojdel, J. C., Rothkrantz, L. J. M. “Medium vocabulary continuous audio-visual speech recognition.” *7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002. doi:[10.21437/ICSLP.2002-433](https://doi.org/10.21437/ICSLP.2002-433). [wiki: isca-wiggers02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wiggers02_icslp/article.md)
7. <a id="ref-7"></a>Yu, D., Ghita, O., Sutherland, A., Whelan, P. F. “Dictionary-Based Lip Reading Classification.” *China-Ireland International Conference on Information and Communications Technologies (CIICT 2006)*, 2006. <http://doras.dcu.ie/313/1/ciict_2006.pdf> [wiki: w1496682132-dcu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w1496682132-dcu/article.md)
8. <a id="ref-8"></a>Barker, J., Shao, X. “Audio-Visual Speech Fragment Decoding.” *International Conference on Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/barker07_avsp.html> [wiki: isca-barker07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07_avsp/article.md)
