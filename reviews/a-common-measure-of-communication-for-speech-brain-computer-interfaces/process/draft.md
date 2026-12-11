# A Common Measure of Communication for Speech Brain-Computer Interfaces

Dulhan Jayalath, Benjamin Ballyk, Oiwi Parker Jones. arXiv preprint, 2026. [arXiv:2609.02887](https://arxiv.org/abs/2609.02887)

## Verdict

At first public the paper introduced a speech-decoding score that weights decoded information by the share of an external word distribution the vocabulary covers, which none of 10 earlier decoders reporting an information or coverage score does (Appendix), the closest being 13.9 bits within distractors [[1]](#ref-1) and 48% coverage at 50 words [[2]](#ref-2); on the new scale Card 2024 leads at 9.156 bits, 93.7% of broad spoken-English word entropy [[3]](#ref-3), [[4]](#ref-4), unchanged today and reused by the same group's [concurrent] LibriBrain100 [[5]](#ref-5). Both changed components are ahead: the evaluation by design, the vocabulary rule by design and result, beating the frequency ranking of [[6]](#ref-6) by up to 16.3% relative held-out accuracy over five seeds (Sec. 5.3). The strongest gap is a missing baseline: the test score counts out-of-vocabulary words as errors, and the direct selector for it, coverage times validation per-word accuracy, was not run (Fig. 6). Between Card and Willett [[7]](#ref-7), who share the 125,000-word lexicon, the ranking restates word error rates<!--calc-->. The vocabulary result rests on one MEG participant, and "across three speech domains" reports peaks that shrink as the vocabulary grows (Sec. 5.3).

## Against the field, component by component

### M12 Evaluation: coverage-weighted information per intended word

**Usual approach:** of 10 earlier speech decoders reporting an information or coverage score (Appendix), 7 give a transfer rate over their closed class set, such as 3.0 bits/s for ECoG word identification [[8]](#ref-8); 1 uses mutual information from the full confusion matrix [[9]](#ref-9); 1 counts bits against distractors [[1]](#ref-1); 1 plots coverage against vocabulary size [[2]](#ref-2). The paper multiplies in-vocabulary mutual information by the reference mass the vocabulary covers (Sec. 3).

**State of the art:** before this paper, 13.9 bits per fMRI volume for open text (2024, [[1]](#ref-1)), measured within a distractor set. Today the measure is the paper's own, with Card 2024 at 9.156 bits per intended word (Table 2).

The same group had shown 48% coverage at 50 words, 68% at 250, and lower accuracy for larger sets [[2]](#ref-2). Joining them into one per-word quantity is the step none of the 10 took (Appendix), and it changes rankings: Moses isolated-word decoding and LibriBrain100 tie under broad speech (2.4% against 2.43%) but separate under the AAC reference (16.5% against 7.34%, Sec. 5.2). Verdict: ahead, by design, applied to 10 systems under four references (Table 2).

### M07 Use-time vocabulary: selection on validation decoding scores

**Usual approach:** of 37 earlier brain decoders with a fixed word set (Appendix), 21 take it from the stimuli or task, 7 curate it for a use case such as caregiving [[10]](#ref-10), 4 rank by frequency [[6]](#ref-6), [[11]](#ref-11), 1 designs it for phonetic distinguishability [[12]](#ref-12) and 4 do not say; 0 of 37 score words on measured decoding results. The paper cuts a 250-word pool by OVMI on validation data (App. G).

**State of the art:** frequency ranking was the practice on these MEG data in 2025 [[2]](#ref-2); the paper's rule beats it by peaks of 15.4%, 16.3% and 8.4% relative held-out accuracy on TIMIT, Podcasts and Sherlock (Sec. 5.3), with no later result.

The comparison is matched: the same five decoders score all 250 candidates once and only the selected columns change (App. G), so the gain belongs to selection; each size has paired permutation tests with Holm correction. The nearest earlier designs aim at coverage without decoding results, 10 frequent syllables covering about 25.9% of characters [[11]](#ref-11), or at distinguishability without coverage [[12]](#ref-12). Verdict: ahead, by design and by result, bounded to one participant.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening (MEG); published attempted-speech results | Taken from source datasets | – | standard |
| M02 Training-only supervision | T5 word embeddings | Pretrained embeddings | – | standard |
| M03 Training and adaptation | Five seeds, one participant | Within-participant training | – | standard |
| M04 Use-time action | Perception only | Perception only | – | standard |
| M05 Sensors | MEG | MEG or EEG | – | standard |
| M06 Processing and decoding | d'Ascoli contrastive decoder | Contrastive word retrieval | – | standard |
| M07 Lexicon and LM | 250-word pool cut by OVMI on validation data | Stimulus- or task-defined set, of 37 (21) | – | ahead |
| M08 Output | One word per trial | Word label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Unigram corpus references (four) | Corpus word frequencies | – | standard |
| M12 Evaluation | Coverage-weighted information per word | Closed-set transfer rate, of 10 (7) | – | ahead |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- **The direct baseline is missing.** Fig. 6 counts out-of-vocabulary words as errors, so its score is coverage times in-vocabulary accuracy summed over the chosen words<!--calc-->. Frequency selection uses coverage only, validation-accuracy selection decoding only (Fig. 6 caption); ranking words by the product optimises the test score directly and was not run. The gain shows that combining the two helps, not that OVMI's information term is needed.
- **"Across three speech domains" means peaks.** The 15.4%, 16.3% and 8.4% are maxima over vocabulary size, shrinking at larger sizes as the authors note (Sec. 5.3); absolute accuracies appear only in Fig. 6, whose axis tops at 15%, and all come from subject 0 (App. G).
- **Table 2 mixes estimation bases.** Invasive rows turn published word error rates into P = 1 - WER, with coverage from the CMU dictionary (App. F.2, F.5); non-invasive rows are the authors' retrained decoders over three seeds (Table 2 caption). With V and coverage shared, Card and Willett differ only through P = 0.975 against 0.762 (App. F.2)<!--calc-->.
- **Scope, as the authors state.** Lexical, not contextual information; perceived-speech decoding is not a communication interface (Sec. 6).
- **Seed labels disagree.** Five seeds were trained (Fig. 6 caption), yet the fallback estimator was used for "Sherlock seeds 0, 3, and 5" (App. G).

## What the field needs next

- M07: add a coverage-times-accuracy selector and more participants, including attempted speech.
- M12: report per-word accuracies or confusion matrices with each vocabulary, and release the 125,000-word lexicons, so OVMI needs no symmetric-channel assumption.

## Questions for the authors

- At which vocabulary sizes do the peaks occur, at what absolute accuracy?
- Were the seeds indexed 0-4 or 1-5, given "seeds 0, 3, and 5"?
- Does an OVMI-selected vocabulary keep its gain on other participants?

## Appendix: literature search

M12 speech-decoding-information-and-coverage-measure. Inclusion rule: studies that decode speech content (phonemes, syllables, words, sentences, text or speech audio) from any recorded signal during attempted, imagined, overt or perceived speech and report, for their own decoder, an information-theoretic score (transfer rate, bits per trial, word or second, mutual information, channel capacity) or a lexical-coverage measure; transfer rates quoted only for earlier systems, attention decoding, selection spellers, typing, handwriting, cursor and motor BCIs, reviews and datasets without a decoder excluded; versions once; prior = first public before 2026-03, [concurrent] 2026-03 to 2027-03.

- Counts: 6,960 slot-filled studies for the evaluation slot; 36 unique studies with keyword matches in the study records and 366 records with main-text keyword matches (transfer rate, bits per unit, lexical or vocabulary coverage, out-of-vocabulary). Every candidate was decided: 10 prior studies included, 396 excluded (versions, [concurrent], first public in 2026 with month unresolved, non-speech BCIs, reviews, background mentions).
- Designs among the 10 (labelled per study from keyword-matched passages, unique studies): transfer rate over a closed class set 7; mutual information from the full confusion matrix 1; bits against distractors for open text 1; text coverage by vocabulary size without an information term 1; coverage-weighted information 0.
- [Concurrent]: [[5]](#ref-5) (same group) reports OVMI.
- Read at the matching passage: [[1]](#ref-1) (Sec. 2.2, 3), [[2]](#ref-2) (Sec. 3, App. E), [[9]](#ref-9) (Methods), [[8]](#ref-8) (Results), [[5]](#ref-5) (Fig. 15).
- Known-item recall: 0.75 (3 of 4 cited information or coverage measures found by keywords; [[1]](#ref-1) added from the target's citations).

M07 neural-word-decoder-vocabulary-selection. Inclusion rule: decoders of words or sentences from brain recordings whose own experiment restricts output to a fixed word set at use time, labelled by how the set was built; open-vocabulary text or acoustic output, phoneme or character output, word sets named only for earlier work, handwriting and typing decoders, listener-test vocabularies and reviews excluded; versions once; same window.

- Counts: 119 slot-filled studies for the use-time lexicon slot; 127 unique studies with keyword matches in the study records and 331 records with main-text keyword matches (N-word vocabulary, closed vocabulary, most frequent words). Every candidate was decided: 37 prior studies included, 433 excluded.
- Designs among the 37 (labelled per study from keyword-matched passages, unique studies): stimulus- or task-defined 21; curated for a use case 7; frequency-ranked 4; phonetically designed for distinguishability 1; not stated 4; selected on validation decoding scores 0. A main-text search of the whole collection, all signals, for vocabulary selection by decodability, confusability or measured accuracy found no earlier selection on decoding results; its one earlier match designs words phonetically [[12]](#ref-12).
- Read at the matching passage: [[2]](#ref-2) (App. E), [[6]](#ref-6) (Results), [[10]](#ref-10) (Methods), [[11]](#ref-11) (Methods), [[12]](#ref-12) (Methods).
- Known-item recall: 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-common-measure-of-communication-for-speech-brain-computer-interfaces.bib](a-common-measure-of-communication-for-speech-brain-computer-interfaces.bib).

1. <a id="ref-1"></a>Antonello, R. J., Sarma, N., Tang, J., Song, J., Huth, A. G. “How Many Bytes Can You Take Out Of Brain-To-Text Decoding?.” *arXiv*, 2024. doi:[10.48550/arXiv.2405.14055](https://doi.org/10.48550/arXiv.2405.14055). arXiv:[2405.14055](https://arxiv.org/abs/2405.14055). Prior. [wiki: arxiv-2405.14055](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.14055/article.md)
2. <a id="ref-2"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv*, 2025. doi:[10.48550/arXiv.2505.13446](https://doi.org/10.48550/arXiv.2505.13446). arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
3. <a id="ref-3"></a>Jayalath, D., Ballyk, B., Parker Jones, O. “A Common Measure of Communication for Speech Brain-Computer Interfaces.” *arXiv*, 2026. doi:[10.48550/arXiv.2609.02887](https://doi.org/10.48550/arXiv.2609.02887). arXiv:[2609.02887](https://arxiv.org/abs/2609.02887). Target. arXiv v1, 2 Sep 2026. [concurrent] [wiki: arxiv-2609-02887-commbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-02887-commbci/article.md) [wiki: arxiv-2609.02887](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.02887/article.md)
4. <a id="ref-4"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609–618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
5. <a id="ref-5"></a>Mantegna, F., Jayalath, D., Elvers, G., Kim, T. “LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale.” *arXiv*, 2026. doi:[10.48550/arXiv.2608.25204](https://doi.org/10.48550/arXiv.2608.25204). arXiv:[2608.25204](https://arxiv.org/abs/2608.25204). Concurrent; same group [concurrent] [wiki: arxiv-2608.25204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.25204/article.md)
6. <a id="ref-6"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H. J., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior. arXiv 2412.17829 (Dec 2024). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md)
7. <a id="ref-7"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031–1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Prior. bioRxiv Jan 2023. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
8. <a id="ref-8"></a>Mugler, E. M., Patton, J. L., Flint, R. D., Wright, Z. A., Schuele, S. U., Rosenow, J., et al. “Direct classification of all American English phonemes using signals from functional speech motor cortex.” *Journal of Neural Engineering*, 2014, 11(3), 035015. doi:[10.1088/1741-2560/11/3/035015](https://doi.org/10.1088/1741-2560/11/3/035015). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/direct-classification-of-all-american-english-phonemes-using-signals-from-functional-speech-motor-co) [wiki: pmc-4097188-mugler](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4097188-mugler/article.md)
9. <a id="ref-9"></a>Livezey, J. A., Bouchard, K. E., Chang, E. F. “Deep learning as a tool for neural data analysis: Speech classification and cross-frequency coupling in human sensorimotor cortex.” *PLoS Computational Biology*, 2019, 15(9), e1007091. doi:[10.1371/journal.pcbi.1007091](https://doi.org/10.1371/journal.pcbi.1007091). Prior. [wiki: pmc-6762206-dlspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6762206-dlspeech/article.md)
10. <a id="ref-10"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217–227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md)
11. <a id="ref-11"></a>Zhang, D., Wang, Z., Qian, Y., Zhao, Z., Liu, Y., Hao, X., et al. “A brain-to-text framework of decoding natural tonal sentences.” *bioRxiv*, 2024. doi:[10.1101/2024.03.16.585337](https://doi.org/10.1101/2024.03.16.585337). Prior. [wiki: doi-10.1101-2024.03.16.585337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.03.16.585337/article.md)
12. <a id="ref-12"></a>Kunz, E. M., Krasa, B. A., Kamdar, F., Avansino, D. T., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). Prior. bioRxiv 10.1101/2024.10.04.616375 (Oct 2024) [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md)
