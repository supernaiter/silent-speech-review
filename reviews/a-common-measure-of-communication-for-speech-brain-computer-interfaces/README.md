# A Common Measure of Communication for Speech Brain-Computer Interfaces

Dulhan Jayalath, Benjamin Ballyk, Oiwi Parker Jones. arXiv preprint, 2026. [arXiv:2609.02887](https://arxiv.org/abs/2609.02887)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening (MEG); published attempted-speech results | Taken from source datasets |  | ● Standard |
| M02 Teacher signal | T5 word embeddings | Pretrained embeddings |  | ● Standard |
| M03 Train / calibrate | Five seeds, one participant | Within-participant training |  | ● Standard |
| M04 Use-time act | Perception only | Perception only |  | ● Standard |
| M05 Sensing | MEG | MEG or EEG |  | ● Standard |
| M06 Decoding | d'Ascoli contrastive decoder | Contrastive word retrieval |  | ● Standard |
| M07 Runtime aids | 250-word pool cut by OVMI on validation data | Stimulus- or task-defined set, of 35 | 20 of 35 | ▲ Ahead (0 of 35 select on decoding scores.) |
| M08 Output | One word per trial | Word label |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Unigram corpus references (four) | Corpus word frequencies |  | ● Standard |
| M12 Evaluation | Coverage-weighted information per word | Closed-set transfer rate, of 10 | 7 of 10 | ▲ Ahead (0 of 10 weight by coverage.) |
| M13 Hardware & limits | Offline | Offline |  | – Not applicable |

</details>

## Verdict

The paper [[1]](#ref-1) introduced a score that weights decoded information by the share of an external word distribution the vocabulary covers, which none of 10 earlier speech decoders reporting an information or coverage score does (Appendix); no earlier measure shares its unit of bits per intended word, so there is no prior best on this scale, and on it Card 2024 leads at 9.156 bits, 93.7% of broad spoken-English word entropy [[2]](#ref-2), unchanged today and already reported by three same-group [concurrent] papers [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5). Both changed components are ahead: the evaluation by design, the vocabulary rule by design and result, beating the frequency ranking of [[6]](#ref-6) by up to 16.3% relative held-out accuracy over five seeds (Sec. 5.3). The largest threat is [concurrent]: the same group shows that the d'Ascoli decoder, used here for the selection experiment and for two non-invasive rows, reaches 22.0% on LibriBrain100 subject 0 from window overlap alone against 22.3% on MEG [[5]](#ref-5), so neither the selection gain nor those rows is yet separated from word-timing cues. Selection also lacks its direct baseline, coverage times validation accuracy (Fig. 6). Between Card and Willett [[7]](#ref-7), who share the 125,000-word lexicon, the ranking restates word error rates<!--calc-->.

## Against the field, component by component

### M12 Evaluation: coverage-weighted information per intended word

**Usual approach:** of 10 earlier speech decoders reporting an information or coverage score (Appendix), 7 give a transfer rate over their closed class set, such as a projected 3.0 bits/s for a hypothetical ECoG word-identification BCI [[8]](#ref-8); 1 uses mutual information from the full confusion matrix [[9]](#ref-9); 1 counts bits against distractors [[10]](#ref-10); 1 plots coverage against vocabulary size [[11]](#ref-11). The nearest design outside speech decoding, a frequency-weighted prior for P300 spellers [[12]](#ref-12), cited by the paper (Sec. 2), also has no coverage term.

**State of the art:** no earlier measure is in bits per intended word against a reference distribution; Antonello's 13.9 bits per fMRI volume within distractors [[10]](#ref-10) is a different unit. Today Card 2024 leads at 9.156 bits (Table 2); a shortcut-free MEG decoder reaches 1.23% of SUBTLEX-UK entropy from one observation per word [[5]](#ref-5).

The same group had shown 48% coverage at 50 words and lower accuracy for larger sets [[11]](#ref-11). Joining them into one per-word quantity is the step none of the 10 took (Appendix), and it changes rankings: Moses isolated-word decoding and LibriBrain100 tie under broad speech (2.4% against 2.43%) but separate under the AAC reference (16.5% against 7.34%, Sec. 5.2). Verdict: ahead, by design, shown on 10 systems and four references (Table 2).

### M07 Use-time vocabulary: selection on validation decoding scores

**Usual approach:** of 35 earlier brain decoders with a fixed word set (Appendix), 20 take it from the stimuli or task, 7 curate it for a use case such as caregiving [[13]](#ref-13), 3 rank by frequency [[6]](#ref-6), 1 designs it for phonetic distinguishability [[14]](#ref-14) and 4 do not say; 0 of 35 score words on measured decoding results. The paper cuts a 250-word pool by OVMI on validation data (App. G).

**State of the art:** frequency ranking was the practice on these MEG data in 2025 [[11]](#ref-11); the paper's rule beats it by peaks of 15.4%, 16.3% and 8.4% relative held-out accuracy on TIMIT, Podcasts and Sherlock (Sec. 5.3), with no later result.

The same five decoders score all 250 candidates once and only the selected columns change (App. G), so the gain belongs to selection for this decoder; each size has paired permutation tests with Holm correction. The nearest earlier designs aim at coverage without decoding results [[15]](#ref-15) or at distinguishability without coverage [[14]](#ref-14). Verdict: ahead, by design and by result, bounded to one participant and one decoder.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening (MEG); published attempted-speech results | Taken from source datasets | – | standard |
| M02 Training-only supervision | T5 word embeddings | Pretrained embeddings | – | standard |
| M03 Training and adaptation | Five seeds, one participant | Within-participant training | – | standard |
| M04 Use-time action | Perception only | Perception only | – | standard |
| M05 Sensors | MEG | MEG or EEG | – | standard |
| M06 Processing and decoding | d'Ascoli contrastive decoder | Contrastive word retrieval | – | standard |
| M07 Lexicon and LM | 250-word pool cut by OVMI on validation data | Stimulus- or task-defined set, of 35 (20) | – | ahead |
| M08 Output | One word per trial | Word label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Unigram corpus references (four) | Corpus word frequencies | – | standard |
| M12 Evaluation | Coverage-weighted information per word | Closed-set transfer rate, of 10 (7) | – | ahead |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- **Timing may drive the selection gain.** If the decoder of App. G encodes overlapping windows jointly, as the d'Ascoli design does, word durations alone give it 22.0% against 22.3% with MEG on the same subject [[5]](#ref-5); selecting words on validation scores may then favour distinctive durations rather than neural decodability. The paper does not state the decoding mode.
- **The direct baseline is missing.** Fig. 6 counts out-of-vocabulary words as errors, so its score is the test coverage of the chosen words times their frequency-weighted in-vocabulary accuracy<!--calc-->. Of the selectors, frequency uses coverage only and validation accuracy decoding only (Fig. 6 caption); the product was not tried.
- **"Across three speech domains" means peaks** that shrink at larger sizes, as the authors note (Sec. 5.3), all from subject 0 (App. G).
- **Table 2 mixes estimation bases.** Four invasive rows use P = 1 - WER and two use isolated-word accuracy; the 125,000-word rows take coverage from the CMU dictionary (App. F.2, F.5). Three non-invasive rows are the authors' retrained decoders over three seeds, and Tang is converted from published WER (Sec. 5.1, Table 2 caption).
- **Scope, as the authors state:** lexical information only; perceived-speech decoding is no communication interface (Sec. 6).

## What the field needs next

- M07: repeat Fig. 6 with an isolated-window decoder, add a coverage-times-accuracy selector and more participants.
- M12: report per-word accuracies or confusion matrices with each vocabulary and release the 125,000-word lexicons.

## Questions for the authors

- Does the selection decoder encode word windows jointly or in isolation?
- At which vocabulary sizes do the peaks occur, at what absolute accuracy?
- Five seeds were trained (Fig. 6 caption), yet App. G names "Sherlock seeds 0, 3, and 5": which indices were used?

## Appendix: literature search

M12 speech-decoding-information-and-coverage-measure. Inclusion rule: studies that decode speech content (phonemes, syllables, words, sentences, text or speech audio) from any recorded signal during attempted, imagined, overt or perceived speech and report, for their own decoder, an information-theoretic score (transfer rate, bits per trial, word or second, mutual information, channel capacity) or a lexical-coverage measure; transfer rates quoted only for earlier systems, attention decoding, selection spellers, typing, handwriting, cursor and motor BCIs, reviews and datasets without a decoder excluded; versions once; prior = first public before 2026-03, [concurrent] 2026-03 to 2027-03.

- Counts: 6,960 slot-filled studies for the evaluation slot; 36 unique studies with keyword matches in the study records and 366 records with main-text keyword matches (transfer rate, bits per unit, lexical or vocabulary coverage, out-of-vocabulary). Every candidate was decided: 10 prior studies included, 396 excluded (versions, [concurrent], first public in 2026 with month unresolved, non-speech BCIs, reviews, background mentions).
- Designs among the 10 (labelled per study from keyword-matched passages, unique studies): transfer rate over a closed class set 7; mutual information from the full confusion matrix 1; bits against distractors for open text 1; text coverage by vocabulary size without an information term 1; coverage-weighted information 0.
- [Concurrent], same group, reporting OVMI: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5).
- Read at the matching passage: [[10]](#ref-10) (Sec. 2.2, 3), [[11]](#ref-11) (Sec. 3, App. E), [[9]](#ref-9) (Methods), [[8]](#ref-8) (Results), [[3]](#ref-3) (Fig. 15), [[4]](#ref-4) (Sec. 3), [[5]](#ref-5) (Sec. 2, Table 8).
- Known-item recall: 0.75 (3 of 4 cited information or coverage measures found by keywords; [[10]](#ref-10) added from the target's citations).

M07 neural-word-decoder-vocabulary-selection. Inclusion rule: decoders of words or sentences from brain recordings (the setting of the paper's selection experiment; the absence claim is bounded by the all-signal search below) whose own experiment restricts output to a fixed word set at use time, labelled by how the set was built; open-vocabulary text or acoustic output, phoneme, syllable or character output (so [[15]](#ref-15) is excluded), word sets named only for earlier work, handwriting and typing decoders, listener-test vocabularies and reviews excluded; versions once; same window.

- Counts: 119 slot-filled studies for the use-time lexicon slot; 127 unique studies with keyword matches in the study records and 331 records with main-text keyword matches (N-word vocabulary, closed vocabulary, most frequent words). Every candidate was decided: 35 prior studies included, 435 excluded (versions merged, including a preprint and journal report of one study).
- Designs among the 35 (labelled per study from keyword-matched passages, unique studies): stimulus- or task-defined 20; curated for a use case 7; frequency-ranked 3; phonetically designed for distinguishability 1; not stated 4; selected on validation decoding scores 0. A main-text search of the whole collection, all signals, for vocabulary selection by decodability, confusability or measured accuracy found no earlier selection on decoding results; its one earlier match designs words phonetically [[14]](#ref-14).
- Read at the matching passage: [[11]](#ref-11) (App. E), [[6]](#ref-6) (Results), [[13]](#ref-13) (Methods), [[15]](#ref-15) (Methods), [[14]](#ref-14) (Methods), [[5]](#ref-5) [concurrent] (Sec. 2).
- Known-item recall: 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jayalath, D., Ballyk, B., Parker Jones, O. “A Common Measure of Communication for Speech Brain-Computer Interfaces.” *arXiv*, 2026. doi:[10.48550/arXiv.2609.02887](https://doi.org/10.48550/arXiv.2609.02887). arXiv:[2609.02887](https://arxiv.org/abs/2609.02887). Target. arXiv v1, 2 Sep 2026. [wiki: arxiv-2609-02887-commbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-02887-commbci/article.md) [wiki: arxiv-2609.02887](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.02887/article.md)
2. <a id="ref-2"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609–618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
3. <a id="ref-3"></a>Mantegna, F., Jayalath, D., Elvers, G., Kim, T., et al. “LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale.” *arXiv*, 2026. doi:[10.48550/arXiv.2608.25204](https://doi.org/10.48550/arXiv.2608.25204). arXiv:[2608.25204](https://arxiv.org/abs/2608.25204). Concurrent; same group [concurrent] [wiki: arxiv-2608.25204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.25204/article.md)
4. <a id="ref-4"></a>Mantegna, F., Elvers, G., Jayalath, D., et al. “The 2026 PNPL Competition: Word Classification and Efficient Cross-Subject Generalisation in LibriBrain100.” *arXiv*, 2026. doi:[10.48550/arXiv.2609.03231](https://doi.org/10.48550/arXiv.2609.03231). arXiv:[2609.03231](https://arxiv.org/abs/2609.03231). Concurrent; same group. [concurrent] [wiki: arxiv-2609.03231](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.03231/article.md) [wiki: arxiv-2609-03231-pnpl26](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-03231-pnpl26/article.md)
5. <a id="ref-5"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv*, 2026. doi:[10.48550/arXiv.2609.40359](https://doi.org/10.48550/arXiv.2609.40359). arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). Concurrent; same group. [concurrent] [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)
6. <a id="ref-6"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H. J., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior. arXiv 2412.17829 (Dec 2024), preprint title "Decoding individual words from non-invasive brain recordings across 723 participants". [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md)
7. <a id="ref-7"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031–1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Prior. bioRxiv Jan 2023. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
8. <a id="ref-8"></a>Mugler, E. M., Patton, J. L., Flint, R. D., Wright, Z. A., Schuele, S. U., Rosenow, J., et al. “Direct classification of all American English phonemes using signals from functional speech motor cortex.” *Journal of Neural Engineering*, 2014, 11(3), 035015. doi:[10.1088/1741-2560/11/3/035015](https://doi.org/10.1088/1741-2560/11/3/035015). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/direct-classification-of-all-american-english-phonemes-using-signals-from-functional-speech-motor-co) [wiki: pmc-4097188-mugler](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4097188-mugler/article.md)
9. <a id="ref-9"></a>Livezey, J. A., Bouchard, K. E., Chang, E. F. “Deep learning as a tool for neural data analysis: Speech classification and cross-frequency coupling in human sensorimotor cortex.” *PLoS Computational Biology*, 2019, 15(9), e1007091. doi:[10.1371/journal.pcbi.1007091](https://doi.org/10.1371/journal.pcbi.1007091). Prior. [wiki: pmc-6762206-dlspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6762206-dlspeech/article.md)
10. <a id="ref-10"></a>Antonello, R. J., Sarma, N., Tang, J., Song, J., Huth, A. G. “How Many Bytes Can You Take Out Of Brain-To-Text Decoding?.” *arXiv*, 2024. doi:[10.48550/arXiv.2405.14055](https://doi.org/10.48550/arXiv.2405.14055). arXiv:[2405.14055](https://arxiv.org/abs/2405.14055). Prior. [wiki: arxiv-2405.14055](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.14055/article.md)
11. <a id="ref-11"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv*, 2025. doi:[10.48550/arXiv.2505.13446](https://doi.org/10.48550/arXiv.2505.13446). arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
12. <a id="ref-12"></a>Speier, W., Arnold, C. W., Pouratian, N. “Evaluating true BCI communication rate through mutual information and language models.” *PLoS ONE*, 2013, 8(10), e78432. doi:[10.1371/journal.pone.0078432](https://doi.org/10.1371/journal.pone.0078432). Prior; P300 speller, cited by the target (Sec. 2).
13. <a id="ref-13"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217–227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md)
14. <a id="ref-14"></a>Kunz, E. M., Abramovich Krasa, B., Kamdar, F., Avansino, D. T., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). Prior. bioRxiv 10.1101/2024.10.04.616375 (Oct 2024) [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md)
15. <a id="ref-15"></a>Zhang, D., Wang, Z., Qian, Y., Zhao, Z., Liu, Y., Hao, X., et al. “A brain-to-text framework of decoding natural tonal sentences.” *bioRxiv*, 2024. doi:[10.1101/2024.03.16.585337](https://doi.org/10.1101/2024.03.16.585337). Prior. [wiki: doi-10.1101-2024.03.16.585337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.03.16.585337/article.md)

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
- [`components/M07/neural-word-decoder-vocabulary-selection.csv`](../../components/M07/neural-word-decoder-vocabulary-selection.csv): M07 topic "neural-word-decoder-vocabulary-selection", every candidate paper with its decision (119 slot-filled, 127 pattern match, usual design in 21, 5 read in full)
- [`components/M12/speech-decoding-information-and-coverage-measure.csv`](../../components/M12/speech-decoding-information-and-coverage-measure.csv): M12 topic "speech-decoding-information-and-coverage-measure", every candidate paper with its decision (6960 slot-filled, 36 pattern match, usual design in 7, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.
- [BrainWhisperer: Leveraging large-scale ASR models for neural speech decoding](../brainwhisperer-leveraging-large-scale-asr-models-for-neural-speech-decoding/) (2026). No earlier end-to-end result on Brain-to-Text '25 exists; its 8.7% is the lowest one-model score only against concurrent work. The decoder design has precedents and the cross-dataset gain adds data.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
