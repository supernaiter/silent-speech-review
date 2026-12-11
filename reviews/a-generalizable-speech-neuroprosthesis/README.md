# A generalizable speech neuroprosthesis

Zachery M. Fogg, Nicholas S. Card, Maitreyee Wairagkar et al. bioRxiv, 2026. [doi:10.64898/2026.07.23.739430](https://doi.org/10.64898/2026.07.23.739430)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Attempted speech of prompted and self-generated sentences | Attempted speech of prompted sentences |  | ● Standard |
| M02 Teacher signal | Sentence labels converted to 39 phonemes | Phoneme sequences from sentence labels |  | ● Standard |
| M03 Train / calibrate | One decoder trained on six users' labels, per-user input projections | One model per participant (9 of 11 earlier) | 9 of 8,995 | ▲ Ahead (First pooled decoder run closed loop.) |
| M04 Use-time act | Attempted speech, vocalized to silent | Attempted speech |  | ● Standard |
| M05 Sensing | 64-electrode arrays in precentral gyrus, 64-384 channels per user | Intracortical arrays in speech motor cortex |  | ● Standard |
| M06 Decoding | Transformer phoneme encoder, CTC with intermediate CTC | Recurrent or Transformer phoneme encoder with CTC |  | ● Standard (Single-user T12 holdout 7.61%.) |
| M07 Runtime aids | 5-gram CTC beam search, LLM rescoring | n-gram or WFST search with LLM rescoring |  | ● Standard (KenLM pipeline 9.08% vs WFST 8.81% (Fig. S2).) |
| M08 Output | Text, optional text-to-speech | Text |  | ● Standard |
| M09 Confirmation | Closed-loop word display in three users | Closed-loop display |  | ● Standard |
| M10 Correction | Continuous online fine-tuning | Online recalibration |  | ● Standard |
| M11 Eval reference | Prompted Switchboard sentences; confirmed self-generated sentences | Prompted sentences |  | ● Standard |
| M12 Evaluation | Held-out blocks and Brain-to-Text holdouts; 3 seeds | Held-out sessions or benchmark holdout |  | ● Standard (Closed-loop single-user arm re-inferred offline.) |
| M13 Hardware & limits | Six users: ALS or pontine stroke, dysarthria or anarthria | One or two participants |  | ● Standard (Same array type throughout.) |

</details>

## Verdict

On the Brain-to-Text '24 holdout of participant T12 (1,200 sentences), the multi-user decoder's 3.77% word error rate [[1]](#ref-1) is the lowest reported, against the best earlier 5.10% [[2]](#ref-2) and the [concurrent] 5.01% [[3]](#ref-3), but not like-for-like: it also trains on five other users' trials, including sentences of the T12 test set, and without that overlap scores 7.09% (single-user 10.19%) in the authors' own control (Table S6). The change is training (M03), ahead as a first demonstration: one decoder trained jointly on six users' labels beats each user's own decoder for all six, by 30.1% to 73.3% relative, keeps that lead with overlap removed except against T15-Large, and runs closed loop in three users, whereas the nearest earlier design, the same group's pretraining on other users' pooled labels, helped only below 200 of a new user's sentences [[4]](#ref-4), and cross-participant pretraining gained about 20.0% for two users (Sec. 1) [[2]](#ref-2). The adaptation recipe is old, since training a new participant's input layer under a frozen network fitted to another participant was done on ECoG with closed sentence sets [[5]](#ref-5); the held-out user's 6.5% (offline, 95% CI 4.7-8.2) after about 37 minutes against 9.8% online (95% CI 4.1% to 16.0%) after a further 260 sentences over 1.4 hours [[6]](#ref-6) shows shorter calibration, not higher accuracy. The strongest overreach is the sentence "In closed-loop use with three participants, MU models reduced WER by an average of 55.9% relative to SU models" (Sec. 1), although no single-user arm ran in real time, as the authors disclose (Sec. 4.6.1). The few-shot gain is measured only against a 4-block model trained from scratch (87.0% at 90 trials for T21), so an advantage over transfer from one earlier user is not shown.

## Against the field, component by component

### M03 Training and adaptation: one decoder for six users

**Usual approach:** 9 of the 11 earlier text decoders built on the T12 and T15 recordings train one model per participant [[7]](#ref-7) [[6]](#ref-6) [[8]](#ref-8); one pretrains self-supervised across participants and fine-tunes per participant [[2]](#ref-2); one, from the same group, pretrains on source users' pooled labels with per-dataset input layers and fine-tunes on a new user [[4]](#ref-4). None uses one jointly trained model as the final decoder for every training user or runs a multi-user decoder closed loop (Appendix).

**State of the art:** on the T12 holdout, 5.10% (2025) [[2]](#ref-2) was the best earlier result and the [concurrent] LightBeam reports 5.01% (2026) [[3]](#ref-3), both from T12 data alone. The paper's 3.77% is 26% lower<!--calc-->, but its training set holds other users' trials of T12 test sentences (Sec. 4.3); with those removed, and a 12-block model, it is 7.09% (Table S6), above both.

Within the paper both models share each user's trials and test sentences. T17, anarthric from ALS, goes from 65.6% to 23.1%; T15 with his full 278,531-trial dataset gains only 14.3%, a limit the authors state (Sec. 3.5). Multi-user models are deeper (12-24 blocks against 8); single-user models do not gain from depth (Fig. S7), shown on T15-Small and T22 only. The scale is what is new: Levin et al. found no gain beyond 200 own sentences [[4]](#ref-4), while here the benefit holds with each user's full dataset across six users and three seeds. Verdict: ahead as a first demonstration (closed-loop multi-user decoding and full-data gains in six users), not by design, which has priors [[5]](#ref-5) [[9]](#ref-9), nor by a matched benchmark result.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted speech of prompted and self-generated sentences | Attempted speech of prompted sentences | – | standard |
| M02 Training-only supervision | Sentence labels converted to 39 phonemes | Phoneme sequences from sentence labels | – | standard |
| M03 Training and adaptation | One decoder trained on six users' labels, per-user input projections | One model per participant (9 of 11 earlier) (9) | T12 holdout 5.01% ([concurrent], T12 data only) [[3]](#ref-3); here 3.77%, 7.09% without shared sentences | ahead |
| M04 Use-time action | Attempted speech, vocalized to silent | Attempted speech | – | standard |
| M05 Sensors | 64-electrode arrays in precentral gyrus, 64-384 channels per user | Intracortical arrays in speech motor cortex | – | standard |
| M06 Processing and decoding | Transformer phoneme encoder, CTC with intermediate CTC | Recurrent or Transformer phoneme encoder with CTC | – | standard |
| M07 Lexicon and LM | 5-gram CTC beam search, LLM rescoring | n-gram or WFST search with LLM rescoring | – | standard |
| M08 Output | Text, optional text-to-speech | Text | – | standard |
| M09 Confirmation | Closed-loop word display in three users | Closed-loop display | – | standard |
| M10 Correction | Continuous online fine-tuning | Online recalibration | – | standard |
| M11 Reference construction | Prompted Switchboard sentences; confirmed self-generated sentences | Prompted sentences | – | standard |
| M12 Evaluation | Held-out blocks and Brain-to-Text holdouts; 3 seeds | Held-out sessions or benchmark holdout | – | standard |
| M13 Device and cost | Six users: ALS or pontine stroke, dysarthria or anarthria | One or two participants | – | standard |

## Where the claims outrun the evidence

- **Closed-loop comparison.** The 55.9% pairs real-time multi-user accuracy with offline re-inferred single-user accuracy for T21 and T22, and re-infers both arms for T16 after bugs in the real-time code; the authors disclose this (Sec. 4.6.1) and validate it (Table S2), but Sec. 1 calls it closed-loop use.
- **Few-shot baseline.** The comparison is a 4-block single-user model trained from scratch (Sec. 4.6.4). Fine-tuning from one earlier user [[4]](#ref-4) is absent, so 10.2% after 90 trials for T22 shows pooling works, not that it beats simpler transfer. Whether the pretraining pools contain the held-out user's test sentences is not stated.
- **Benchmark placement.** The paper never sets its holdout figures against the benchmark entries, whose labels are hidden from entrants [[2]](#ref-2), and does not say how the holdout was scored (Sec. 4.3).

## What the field needs next

- M03: few-shot adaptation against a decoder fine-tuned from one earlier user at equal trial counts, on a newly implanted user scored online, with test sentences absent from every pretraining set.
- M03 with M12: single-user and multi-user models, trained without other users' copies of test sentences, submitted to the '24 and '25 leaderboards under one language stage.

## Questions for the authors

- How many of the 1,200 T12 holdout sentences occur in other participants' training sets, and how was the holdout scored?
- Which validation set drove checkpoint averaging once the benchmark validation split was merged into training?
- Which post-implant sessions form the few-shot test, and do their test sentences occur in the pretraining pools?

## Appendix: literature search

- **M03 multi-participant-training-on-brain-to-text-benchmark.** Inclusion rule: text decoders trained on the T12 (Willett 2023) and T15 (Card 2024) attempted-speech recordings, any design, online or offline; voice synthesis, cursor control, handwriting and reviews excluded; versions of one study count once; dated against the target's bioRxiv v1 (posted 2026-07-27): prior before 2026-01-27, [concurrent] 2026-01-27 to 2027-01-27; one design label per prior study at its training passage; intracranial decoders the target cites that use other recordings (Makin et al. 2020, ECoG; Singh et al. 2025, sEEG; Spalding et al., micro-ECoG; Jude et al. 2026, participant T17), phoneme-only decoders (POSSM, 2025) and inner-speech studies (Kunz et al. 2025) are excluded from the count. Keyword matches: 19 unique studies (slot-filled 1,526). Population: 11 prior decoders; one model per participant 9; self-supervised pretraining across participants, then per-participant fine-tuning 1; supervised pretraining on source users' pooled labels, then fine-tuning 1 (Levin et al., posted 2026-01-14, same group); one jointly trained model used as the final decoder for every training user 0. Date unresolved and excluded from the counts: 1 (Card et al. 2026). [concurrent] pooled-label decoders: Boccato et al. (2026-03), BrainWhisperer (2026-03), MAS-BIT (2026-11). Tier: confirmed. Read at the training or result passage: [[4]](#ref-4), [[2]](#ref-2), [[8]](#ref-8), [[6]](#ref-6), [[5]](#ref-5), [[9]](#ref-9); state of the art [[3]](#ref-3); [concurrent] [[10]](#ref-10). Known-item recall: 0.71 (5 of 7 T12/T15 decoders cited by the target); 0.18 in the topic table (its own known items).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fogg, Z. M., Card, N. S., Wairagkar, M., Srinivasan, A., Singer-Clark, T., Hou, X., et al. “A generalizable speech neuroprosthesis.” *bioRxiv*, 2026. doi:[10.64898/2026.07.23.739430](https://doi.org/10.64898/2026.07.23.739430). Target. bioRxiv v1 posted 2026-07-27. [wiki: doi-10.64898-2026.07.23.739430](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.07.23.739430/article.md) [wiki: pmc-13483768-speechnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13483768-speechnp/article.md) [wiki: pmc-13483768-gennp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13483768-gennp/article.md)
2. <a id="ref-2"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
3. <a id="ref-3"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses.” *Interspeech*, 2026, 861-865. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lightbeam-an-accurate-and-memory-efficient-ctc-decoder-for-speech-neuroprostheses) [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md)
4. <a id="ref-4"></a>Levin, A. D., Avansino, D. T., Kamdar, F. B., Card, N. S., Wairagkar, M., Jacques, B. G., et al. “Cross-brain transfer of high-performance intracortical speech and handwriting BCIs.” *bioRxiv*, 2026. doi:[10.64898/2026.01.12.699110](https://doi.org/10.64898/2026.01.12.699110). Prior, same group: bioRxiv v1 posted 2026-01-14, more than six months before the target (2026-07-27). [wiki: pmc-12871243-xbrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12871243-xbrain/article.md)
5. <a id="ref-5"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
6. <a id="ref-6"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
7. <a id="ref-7"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
8. <a id="ref-8"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
9. <a id="ref-9"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
10. <a id="ref-10"></a>Boccato, T., Olak, M., Ferrante, M. “Cross-subject decoding of human neural data for speech brain computer interfaces.” *bioRxiv*, 2026. doi:[10.64898/2026.02.27.708564](https://doi.org/10.64898/2026.02.27.708564). bioRxiv v1 posted 2026-03-02. [concurrent] [wiki: doi-10.64898-2026.02.27.708564](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.02.27.708564/article.md) [wiki: doi-10.1088-1741-2552.ae8576](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552.ae8576/article.md)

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
- [`components/M03/multi-participant-training-on-brain-to-text-benchmark.csv`](../../components/M03/multi-participant-training-on-brain-to-text-benchmark.csv): M03 topic "multi-participant-training-on-brain-to-text-benchmark", every candidate paper with its decision (1526 slot-filled, 19 pattern match, usual design in 9, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/) (2026). Below BrainLLM's Narratives score (0.128 vs 0.138 BLEU-1, larger LLM, random split). Atlas region means beat PCA only when PCA lacks warm-up, and an earlier decoder already used them.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
