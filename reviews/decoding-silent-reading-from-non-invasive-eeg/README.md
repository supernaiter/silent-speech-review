# Decoding silent reading from non-invasive EEG

Ingo Marquardt, Anthilia Alchanat, Priyanka Jain. arXiv preprint, 2026 (first public August 2026). arXiv: [2608.20186](https://arxiv.org/abs/2608.20186)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 48.7 h of silent RSVP reading from one reader; typography randomized per word | Of 20 prior: ZuCo sentence reading, well under 13 h per reader | 16 of 8,995 | ▲ Ahead (Deepest silent-reading corpus per reader; scaling curve over one decade.) |
| M02 Teacher signal | Llama-3.1-8B hidden states, layer 0 or 20 | Displayed text as target |  | ● Standard (Layer 20 adds preceding-text context.) |
| M03 Train / calibrate | Within-reader run split by 10-gram text clusters | Sentence or run split, many readers |  | ● Standard (Unseen text, not unseen words.) |
| M04 Use-time act | Silent RSVP reading | Silent reading |  | ● Standard (As in training.) |
| M05 Sensing | 19-channel dry EEG, 600 Hz | Research-grade wet EEG or MEG |  | ● Standard (Occipital ablation: -32% within-run.) |
| M06 Decoding | Per-word CNN, optional causal transformer, CLIP loss to LM states | Of 20 prior: text generation from word-level features | 16 of 8,995 | ● Standard (d'Ascoli et al. design; position probes added.) |
| M07 Runtime aids | None at use time | None |  | – Not applicable (Candidate pool supplied.) |
| M08 Output | Ranked candidate words | Generated sentence |  | ● Standard (Retrieval, not generation.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Presented word, case-folded, word-grouped pools of 512 | Stimulus text |  | ● Standard (Repeated words grouped.) |
| M12 Evaluation | Top-10 gain over permutation baseline; context and position probes | BLEU/ROUGE or top-k accuracy |  | ● Standard (Validation also selects epochs.) |
| M13 Hardware & limits | Offline, one reader, dry headset | Offline |  | ● Standard (60-person cohort reserved.) |

</details>

## Verdict

The cleanest result, a 7.5-point top-10 gain over a permutation baseline in 512-trial word-grouped pools (one reader, mean of 144 fits over an optimisation grid, Table 1) [[1]](#ref-1), has no matched earlier or later result; the nearest priors use fixed 250-word vocabularies: up to 37% top-10 on MEG [[2]](#ref-2), and on RSVP reading EEG a [concurrent] reimplementation of that pipeline reaches 15.31% against 4% chance [[3]](#ref-3). Its data design (M01) is ahead for silent reading: 48.7 hours from one reader is about 3.7 times the deepest earlier per-reader reading corpus, ChineseEEG at about 13 hours [[4]](#ref-4)<!--calc-->. Its decoder (M06) is standard: it closely follows the uncited design of [[2]](#ref-2), differing in a causal run-level transformer and contextual language-model targets, while the paper names a five-word classifier its most direct comparison (Sec. 4.2). What it adds is control: position alone supplies 2.7 of the 7.8 within-run points of the contextual-transformer configuration (Table 2). The "open-vocabulary" conclusion outruns a split that holds out text but not words (Sec. 2.1), and the authors concede that visual word form is not separated from meaning (Sec. 4.5).

## Against the field, component by component

### M01 Training-time action: recording volume per reader

**Usual approach:** Sixteen of twenty earlier silent-reading decoders train on ZuCo sentence-reading sessions [[5]](#ref-5); the deepest earlier corpus per reader is ChineseEEG, about 13 hours from each of 10 readers [[4]](#ref-4), used by EEG2TEXT-CN [[6]](#ref-6) (Appendix).

**State of the art:** For silent reading, this paper (2026): one configuration, one fit per data ratio, rises from 5.0 to 10.1 points across a decade of training data, +4.8 points per decade (Table 4). Deeper per-person corpora exist for other tasks: reading aloud, 175 hours [[7]](#ref-7) and a [concurrent] 1,020 hours from three speakers [[8]](#ref-8), and listening, over 50 hours of single-participant MEG in LibriBrain, where more within-subject data also improved decoding [[9]](#ref-9).

Ahead by design, per reader and for silent reading only: none of the twenty earlier silent-reading decoders trains on more than about 13 hours per reader (Appendix), though pooled reading EEG over 295 readers in [[2]](#ref-2) exceeds this corpus in total. Within-subject scaling itself was shown for listening and reading aloud; the reading curve survives the positional control, with position-corrected gain growing +7.2 points per decade under contextual targets and position alone +1.5 (Table 4). Each data ratio is one fit (Sec. 2.10). Per-word typography randomization (Sec. 2.2) answers the fixed-font confound of [[2]](#ref-2) and [[10]](#ref-10), but varies form, not spelling (Sec. 4.5).

### M06 Processing and decoding: contrastive word decoder

**Usual approach:** Sixteen of twenty earlier silent-reading decoders generate text from word-level features [[5]](#ref-5); two classify a closed set [[10]](#ref-10), [[11]](#ref-11); one, d'Ascoli et al., aligns per-word windows contrastively to language-model embeddings through a sentence-level transformer and retrieves words [[2]](#ref-2) (Appendix).

**State of the art:** No study scores this paper's pools. On RSVP reading EEG with d'Ascoli et al.'s 250-word top-10 metric, the [concurrent] reimplementation gives 15.31% (2026) [[3]](#ref-3); their best dataset, on MEG, gives 37% [[2]](#ref-2).

Standard. d'Ascoli et al. had decoded words from RSVP reading EEG and MEG with this architecture, including words absent from training [[2]](#ref-2); the paper credits only Défossez et al. for the objective [[12]](#ref-12). The probes extend the noise-input control Jo et al. applied to reading-EEG text decoders [[13]](#ref-13): they isolate the positional embedding, which supplies 35% of the contextual-transformer within-run gain<!--calc-->, and separate context tracking, 5.9 of 19.8 overall points (Tables 1, 2). With non-contextual targets the transformer lowers within-run gain from 7.5 to 6.2 points (Sec. 3.1). A [concurrent] control finds the same kind of shortcut in d'Ascoli-style joint decoding: a synthetic signal with no brain information reaches 22.0% against 22.3% on real MEG [[14]](#ref-14).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 48.7 h of silent RSVP reading from one reader; typography randomized per word | Of 20 prior: ZuCo sentence reading, well under 13 h per reader (16) | – | ahead |
| M02 Training-only supervision | Llama-3.1-8B hidden states, layer 0 or 20 | Displayed text as target | – | standard |
| M03 Training and adaptation | Within-reader run split by 10-gram text clusters | Sentence or run split, many readers | – | standard |
| M04 Use-time action | Silent RSVP reading | Silent reading | – | standard |
| M05 Sensors | 19-channel dry EEG, 600 Hz | Research-grade wet EEG or MEG | – | standard |
| M06 Processing and decoding | Per-word CNN, optional causal transformer, CLIP loss to LM states | Of 20 prior: text generation from word-level features (16) | – | standard |
| M07 Lexicon and LM | None at use time | None | – | not applicable |
| M08 Output | Ranked candidate words | Generated sentence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Presented word, case-folded, word-grouped pools of 512 | Stimulus text | – | standard |
| M12 Evaluation | Top-10 gain over permutation baseline; context and position probes | BLEU/ROUGE or top-k accuracy | – | standard |
| M13 Device and cost | Offline, one reader, dry headset | Offline | – | standard |

## Where the claims outrun the evidence

- "Open-vocabulary" (Abstract): the split targets "unseen text (but not unseen words)" (Sec. 2.1), so the rare-word gain of 3.2 points (Table 3) is not a held-out-word result; d'Ascoli et al. tested unseen words [[2]](#ref-2).
- Form against meaning: removing O1, O2, T5 and T6 cuts within-run gain by 32% (Table 5), a test the authors call weak (Sec. 3.5); the visual area drives silent-reading decoding in Csaky et al. [[11]](#ref-11).
- Selection: every value is a validation value, and the same metric picks epochs and configurations (Secs. 2.8, 4.6), as the authors state; the 788 positive fits (Sec. 4.1) are grid cells, not seeds (Sec. 2.10).
- One reader: no held-out participant; a 60-person cohort is reserved (Sec. 1.5).

## What the field needs next

- M03: hold out word types and report balanced top-10 over 250 words on the same data [[2]](#ref-2).
- M06: apply a no-brain or position-only control to reading-EEG word decoders under that metric [[3]](#ref-3).
- M01: a second deeply sampled reader and seed-repeated fits at each data ratio.
- M05: the planned listening-transfer test (Sec. 4.4), which removes visual word form.

## Questions for the authors

- Are recording sessions disjoint between training and validation runs?
- What comprehension accuracy did the reader reach, and were runs excluded on it?
- Why is d'Ascoli et al.'s word decoder not discussed?

## Appendix: literature search

Window: prior = first public before 2026-02; [concurrent] 2026-02 to 2027-02 (target first public 2026-08, arXiv v1); [later] after 2027-02. Both topics use one population: studies that decode word or sentence identity (closed set, retrieval or text generation) from scalp EEG, MEG or OPM recorded during silent reading, including decoders the target cites; versions merged. Excluded: reading aloud and other overt speech, imagined or attempted speech, listening-only decoders, datasets without a decoder, category-level neuroscience analyses, spellers and fMRI. Candidates: 22 unique studies by keyword match on scalp EEG, MEG or OPM with reading terms, 317 records naming silent reading or rapid serial visual presentation in the paper itself, 118 index records with reading terms, the target's reference list and the reading-EEG decoders in earlier topic tables; 351 records screened, each included or excluded, unclassified 0. Prior population: 20 unique studies, 12 in the collection (Ling et al. 2019 [[10]](#ref-10), Wang and Ji 2021 [[5]](#ref-5), a cross-subject splitting re-evaluation 2023, Jo et al. 2024 [[13]](#ref-13), EEG2TEXT 2024, d'Ascoli et al. 2024 [[2]](#ref-2), a CTC brain-to-text decoder 2025, El Gedawy et al. 2025, a multimodal brain-to-text decoder 2025, EEG2TEXT-CN 2025 [[6]](#ref-6), Csaky et al. 2025 [[11]](#ref-11), DELTA 2025) and 8 outside it (C-SCL 2023, DeWave 2023, BELT 2023, CET-MAE 2024, ETER 2024, BELT-2 2024, SEE 2024, GLIM 2025). [Concurrent]: 4 reading-EEG text decoders in the collection (2026-03 to 2026-07). Excluded and named: ChineseEEG (dataset) [[4]](#ref-4), Sato et al. 2024 (reading aloud) [[7]](#ref-7), the 1,020-hour production corpus [[8]](#ref-8), LibriBrain (listening) [[9]](#ref-9), Défossez et al. (listening) [[12]](#ref-12), an EEG passage-retrieval study (relevance, not word or sentence identity). [Concurrent] and named: a d'Ascoli-pipeline reimplementation [[3]](#ref-3) and a no-brain timing control [[14]](#ref-14). Same-group priors: 0. Recall sample: 30 passages read at the matching passage, none in the population. Papers read: [[2]](#ref-2) and [[11]](#ref-11) across methods, results and discussion; [[7]](#ref-7), [[10]](#ref-10), [[4]](#ref-4), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9), [[13]](#ref-13), [[3]](#ref-3) and [[14]](#ref-14) at the passages cited.

- M01, silent-reading-decoding-per-reader-data-volume. Inclusion rule: the population above; design compared: silent-reading volume per reader available for training, and whether decoding is reported against training volume. Slot-filled: 3,882 unique studies; keyword match: 22 unique studies. Prior designs (of 20, screened study by study): ZuCo sentence reading, well under 13 h per reader, 16; ChineseEEG, about 13 h per reader, 1 ([[6]](#ref-6)); other sets under 13 h per reader 3 (two sessions [[10]](#ref-10); up to ten one-hour EEG sessions [[11]](#ref-11); one book in RSVP at 300 ms per word [[2]](#ref-2)); 40 h or more from one reader 0. Data scaling by number of participants 1 ([[2]](#ref-2)); data-size analysis within one participant, five words, 1 ([[11]](#ref-11)). State of the art [[7]](#ref-7) (reading aloud, outside the population; for silent reading the target). Known-item recall 0.67 (4 of 6; the other two entered through the target's reference list and earlier topic tables).
- M06, silent-reading-word-decoder-contrastive-lm-target. Inclusion rule: the population above; design compared: the decoding objective, text generation from word-level features (sequence-to-sequence, diffusion or CTC), closed-set classification, keyword classification then retrieval, or contrastive alignment of per-word windows to language-model embeddings with word retrieval; contrastive pretraining that only initialises a text generator counts as text generation. Slot-filled: 7,345 unique studies; keyword match: 22 unique studies. Prior designs (of 20, screened study by study): text generation 16; closed-set classification 2 ([[10]](#ref-10), [[11]](#ref-11)); keyword classification then retrieval 1 (ETER); contrastive word-embedding retrieval with a sentence-level transformer 1 ([[2]](#ref-2), read). State of the art on reading EEG [[3]](#ref-3) ([concurrent]); best dataset, MEG, [[2]](#ref-2). Known-item recall 0.67 (4 of 6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Marquardt, I., Alchanat, A., Jain, P. “Decoding silent reading from non-invasive EEG.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2608.20186](https://doi.org/10.48550/arXiv.2608.20186). arXiv:[2608.20186](https://arxiv.org/abs/2608.20186). Target. arXiv v1, 20 August 2026 (paper dated 18 August 2026). [wiki: arxiv-2608-20186-silentread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608-20186-silentread/article.md) [wiki: arxiv-2608.20186-silentread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.20186-silentread/article.md) [wiki: arxiv-2608.20186](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.20186/article.md)
2. <a id="ref-2"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior; per-word CNN, sentence-level transformer and contrastive alignment to language-model word embeddings, reading and listening M/EEG, 723 participants; not cited by the target. arXiv preprint title: "Decoding individual words from non-invasive brain recordings across 723 participants". [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md)
3. <a id="ref-3"></a>Li, Y., Chen, S., Siok, W. T., Wang, N. “HDND: Hierarchical Dynamic Neural Decoding for Multilingual Word/Character Retrieval from Non-Invasive Brain Recordings.” *arXiv preprint*, 2026. arXiv:[2609.24095](https://arxiv.org/abs/2609.24095). Concurrent; reimplements d'Ascoli et al.'s pipeline on nine datasets including Nieuwland reading EEG. [concurrent] [wiki: arxiv-2609.24095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.24095/article.md) [wiki: arxiv-2609.24095-hdnd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.24095-hdnd/article.md)
4. <a id="ref-4"></a>Mou, X., He, C., Tan, L., Yu, J., Liang, H., Zhang, J., et al. “ChineseEEG: A Chinese Linguistic Corpora EEG Dataset for Semantic Alignment and Neural Decoding.” *Scientific Data*, 2024, 11, 550. doi:[10.1038/s41597-024-03398-7](https://doi.org/10.1038/s41597-024-03398-7). Prior; silent-reading EEG corpus, about 13 h per reader. [wiki: doi-10.1038-s41597-024-03398-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-024-03398-7/article.md) [wiki: pmc-11137001-chineseeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11137001-chineseeeg/article.md)
5. <a id="ref-5"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; sequence-to-sequence text generation from ZuCo word-level EEG features. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
6. <a id="ref-6"></a>Lu, J. T., Chiang, J., Chen, C., Tung, A. N., Hu, H. W., Cheng, Y. C. “EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG.” *arXiv preprint*, 2025. arXiv:[2506.00854](https://arxiv.org/abs/2506.00854). Prior; sentence generation from ChineseEEG reading EEG. [wiki: arxiv-2506.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.00854/article.md)
7. <a id="ref-7"></a>Sato, M., Tomeoka, K., Horiguchi, I., Arulkumaran, K., Kanai, R., Sasai, S. “Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2407.07595](https://doi.org/10.48550/arXiv.2407.07595). arXiv:[2407.07595](https://arxiv.org/abs/2407.07595). Prior; 175 h of EEG from one participant reading aloud, log-linear data scaling. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data) [wiki: arxiv-2407.07595](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.07595/article.md)
8. <a id="ref-8"></a>Sato, M., Horiguchi, I., Inoue, M., Tomeoka, K., Hatakeyama, E., Kita, Y., et al. “A 1000-hour EEG-EMG-audio dataset of Japanese speech production.” *arXiv preprint*, 2026. arXiv:[2606.01264](https://arxiv.org/abs/2606.01264). Concurrent; 1,020 hours of EEG, EMG and audio from three speakers, overt and covert speech. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-1000-hour-eeg-emg-audio-dataset-of-japanese-speech-production) [wiki: arxiv-2606.01264](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.01264/article.md)
9. <a id="ref-9"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *arXiv preprint*, 2025. arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). Prior; over 50 h of listening MEG from one participant, within-subject data scaling. [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)
10. <a id="ref-10"></a>Ling, S., Lee, A. C. H., Armstrong, B. C., Nestor, A. “How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction.” *Human Brain Mapping*, 2019, 40(17), 5056-5068. doi:[10.1002/hbm.24757](https://doi.org/10.1002/hbm.24757). Prior; closed-set visual word decoding from EEG, one font. [wiki: pmc-6865374-worddecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6865374-worddecode/article.md)
11. <a id="ref-11"></a>Csaky, R., van Es, M. W. J., Parker Jones, O., Woolrich, M. “Towards decoding inner speech from EEG and MEG.” *bioRxiv*, 2025. doi:[10.1101/2025.10.13.682161](https://doi.org/10.1101/2025.10.13.682161). Prior; silent reading of 5 words from EEG, MEG and OPM, 30-40% against 20% chance. [wiki: doi-10.1101-2025.10.13.682161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.10.13.682161/article.md)
12. <a id="ref-12"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; contrastive alignment of M/EEG to speech representations, listening. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
13. <a id="ref-13"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior; noise-input control for ZuCo EEG-to-text models. [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md)
14. <a id="ref-14"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). Concurrent; synthetic no-brain signal reproduces the joint word decoder's accuracy. [concurrent] [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)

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
- [`components/M01/silent-reading-decoding-per-reader-data-volume.csv`](../../components/M01/silent-reading-decoding-per-reader-data-volume.csv): M01 topic "silent-reading-decoding-per-reader-data-volume", every candidate paper with its decision (3882 slot-filled, 22 pattern match, usual design in 16, 7 read in full)
- [`components/M06/silent-reading-word-decoder-contrastive-lm-target.csv`](../../components/M06/silent-reading-word-decoder-contrastive-lm-target.csv): M06 topic "silent-reading-word-decoder-contrastive-lm-target", every candidate paper with its decision (7345 slot-filled, 22 pattern match, usual design in 16, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
