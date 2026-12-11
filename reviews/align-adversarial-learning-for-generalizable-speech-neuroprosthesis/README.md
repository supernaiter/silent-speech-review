# ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis

Zhang, Li, Sabatini, Aoi, Mishne. UAI 2026, PMLR 337:8006–8025 (first public on arXiv, March 2026). [doi:10.48550/arXiv.2603.18299](https://doi.org/10.48550/arXiv.2603.18299) [arXiv:2603.18299](https://arxiv.org/abs/2603.18299)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted sentences (T12, T15 data) | Cued speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Phoneme CTC | Text-derived labels |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Adversarial session classifier on unlabelled target days; time stretching 1.5-5x | Labelled new-day data, of 5 | 3 of 5 | ▲ Ahead (First test day of the 12-4-7 split: 46.50% vs 60.01% WER for the time-masked Transformer, 5 seeds; first adversarial session classifier among 5 earlier intracortical text decoders; same design earlier in EMG speech recognition (Wand et al. 2018).) |
| M04 Use-time act | Attempted speech | Cued attempted speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Four 64-channel arrays, 256 electrodes | Intracortical arrays |  | ● Standard (Unchanged.) |
| M06 Decoding | Time-masked Transformer (T12); GRU (T15) | GRU or Transformer phoneme encoder |  | ● Standard (Baseline decoders of Feghhi et al. and Willett et al.) |
| M07 Runtime aids | 3-gram, 125,000 words, WFST beam search | n-gram LM, LLM rescoring |  | ● Standard (Settings of the source studies.) |
| M08 Output | Sentence text | Text output |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | None | Correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Benchmark sentence labels | Cued sentence text |  | ● Standard (Unchanged.) |
| M12 Evaluation | Session-level split into source, target, test days; 5 seeds (4 for ablations); tuning on labelled target-day PER | Held-out test sentences |  | ● Standard (Selection uses labelled target-day data; ablation on target days only.) |
| M13 Hardware & limits | Laboratory GPU training; retraining to add target days | Laboratory GPU and CPU |  | ● Standard (Not discussed.) |

</details>

## Verdict

On the first unseen test day of the authors' own 12-4-7 session split of the T12 data, ALIGN [[1]](#ref-1) decodes at 46.50% WER against 60.01% for the time-masked Transformer [[2]](#ref-2) and 65.93% for the GRU [[3]](#ref-3) (5 seeds, no adaptation; Sec. 4.3), a new best on that split; on the two splits said to reproduce Feghhi et al.'s (Sec. 4), where their adaptation scored 26.32-31.74% WER over 8 held-out days [[2]](#ref-2), ALIGN reports only figures. The one changed component, training (M03), is ahead as the first intracortical CTC phoneme decoder with an adversarial session classifier (none of 5 earlier intracortical text decoders, Appendix); the design itself made EMG speech recognition session-independent in 2018 [[4]](#ref-4) and stabilised monkey motor decoders [[5]](#ref-5), [[6]](#ref-6). The strongest confound, disclosed by the authors (Fig. 6), is that model selection and tuning use labelled target-day data (Sec. 4.3), so the pipeline is not the "unsupervised setting on target sessions" of Sec. 5. The ablation crediting the adversarial loss is measured on those target days, not unseen ones, and no other cross-session method is run.

## Against the field, component by component

### M03 Training and adaptation: adversarial session invariance on unlabelled target days

**Usual approach:** of 5 earlier intracortical speech or handwriting text decoders that handle new recording days, 3 deploy labelled recalibration [[7]](#ref-7), [[3]](#ref-3), [[8]](#ref-8) and 2 adapt on language-model pseudo-labels [[9]](#ref-9), [[2]](#ref-2); none trains an encoder against a session classifier (Appendix). ALIGN adds one binary head per source session against all target sessions, behind gradient reversal at an intermediate layer (Sec. 3.2, 4.3; Fig. 2).
**State of the art:** pseudo-label adaptation (2025), 26.32-31.74% WER over the 8 T12 days after 12 training days, against 28.87-66.47% without it (3-gram, 4 seeds) [[2]](#ref-2); these are ALIGN's 12-8-3 target days, with WER only in Figs. 4 and 7. No [later] work reports these splits.

Both sides train on the same labelled source sessions; ALIGN also sees unlabelled target-day data. The 13.51-point drop from 60.01% is 22.5% relative, over nine times the baseline's seed spread of 1.44<!--calc-->, but mixes the adversarial loss and stretching. Table 2 gives 5.65 PER points to the first and 1.40 to the second<!--calc--> (4 seeds), on the target days, which the authors call "adaptation results" (App. C); the adversarial share on unseen days is not measured.

The adaptation result is stronger. Started on the first target day, which uses the same unlabelled data as ALIGN, the adapted Transformer stays worse across splits (Sec. 4.3). Started on the first test day, it rises from 55.68% to above 90% WER from the second test day, while ALIGN stays at 29-33%, 32.23% overall (Sec. 4.3). Feghhi et al.'s adaptation, started right after training, did not collapse [[2]](#ref-2), as the authors' warning on pseudo-labels at high error rates predicts (Sec. 1).

Verdict: ahead by design, as the first adversarial session classifier in an intracortical CTC phoneme decoder (Appendix); the result margin is over the authors' own baseline run, not a published value. The design is not new: the same session classifier on unlabelled target-session data served an EMG speech recognizer with HMM frame targets [[4]](#ref-4), and the authors cite adversarial cross-day alignment of motor decoders (Sec. 1). Temporal stretching (1.5-5x, App. D) follows the up-to-30% stretching used for handwriting [[7]](#ref-7): standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences (T12, T15 data) | Cued speech | – | standard |
| M02 Training-only supervision | Phoneme CTC | Text-derived labels | – | standard |
| M03 Training and adaptation | Adversarial session classifier on unlabelled target days; time stretching 1.5-5x | Labelled new-day data, of 5 (3) | 26.32-31.74% WER, 8 held-out T12 days after 12 training days, pseudo-label adaptation, 3-gram, 4 seeds [[2]](#ref-2) | ahead |
| M04 Use-time action | Attempted speech | Cued attempted speech | – | standard |
| M05 Sensors | Four 64-channel arrays, 256 electrodes | Intracortical arrays | – | standard |
| M06 Processing and decoding | Time-masked Transformer (T12); GRU (T15) | GRU or Transformer phoneme encoder | – | standard |
| M07 Lexicon and LM | 3-gram, 125,000 words, WFST beam search | n-gram LM, LLM rescoring | – | standard |
| M08 Output | Sentence text | Text output | – | standard |
| M09 Confirmation | None | Confirmation step | – | not applicable |
| M10 Correction | None | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark sentence labels | Cued sentence text | – | standard |
| M12 Evaluation | Session-level split into source, target, test days; 5 seeds (4 for ablations); tuning on labelled target-day PER | Held-out test sentences | – | standard |
| M13 Device and cost | Laboratory GPU training; retraining to add target days | Laboratory GPU and CPU | – | standard |

## Where the claims outrun the evidence

- Sec. 5 says the approach "operates in a few-shot, unsupervised setting on target sessions, requiring no phoneme labels during alignment". Alignment is label-free, but labelled target days select and tune the model (Fig. 6; Sec. 4.3); deployment would need such labels or settings that transfer untested.
- Adapted from the first target day, the authors' Transformer baseline "rose sharply on later test sessions" in two of three splits (Sec. 4.3), while Feghhi et al. report 26.32-31.74% with adaptation over 8 held-out days [[2]](#ref-2): a baseline weaker than its source is not ruled out.
- Sec. 4.3 reports "approximately 9% validation PER" on 12-8-3; App. B gives 38.74% against 30.46%, 8.28 points<!--calc-->. The roughly 9 points belong to the test days (52.61% against 43.39%).
- T15 has 4 test sessions in Sec. 4 but 3 in Sec. 4.3 and Table 1, where ALIGN shows 45.40 ± 0.00 over 5 seeds; T15 has no Transformer baseline (Sec. 4.2).
- "Best performance among the evaluated methods" (App. B) leans on transitivity for T15, and the cross-session methods the paper cites [[9]](#ref-9), [[6]](#ref-6) are not run on the same days.

## What the field needs next

1. M03: ALIGN against CORP-style retraining [[9]](#ref-9), Cycle-GAN alignment [[6]](#ref-6) and rolling z-scoring [[3]](#ref-3) on the same unseen days, tuned on source days only.
2. M03: the adversarial and stretching ablations on unseen test days.
3. M03: a streaming variant that aligns each new day as it arrives; as built, adding a day means retraining.

## Questions for the authors

- Were the baselines retrained on each split and tuned with the same budget as ALIGN?
- Which day-specific input layer does the GRU use on unseen test days?
- Do your Transformer runs reproduce Feghhi et al.'s Fig. 2b on the 12-8-3 target days, and which split gives the 29-33% results?
- Does T15 have 3 or 4 test sessions, and why is the 71-day spread 0.00?

## Appendix: literature search

**M03, intracortical-speech-cross-session-adaptation.** Inclusion rule: intracortical decoders of speech or handwriting to phoneme or character sequences in people with paralysis that state how the decoder copes with change across recording days, first public before 2025-09 (target 2026-03; [concurrent] 2025-09 to 2026-09); reviews, perspectives, ECoG, EEG and MEG, cursor or click decoders, voice synthesis, within-session or benchmark-split-only decoders, stability analyses and non-human studies excluded; versions merged. Counts: 1,526 slot-filled (unique studies); 37 keyword matches (unique studies) plus 60 records matched only in the main text; every record has an include or exclude decision. Population: 5 prior studies [[7]](#ref-7), [[3]](#ref-3), [[9]](#ref-9), [[8]](#ref-8), [[2]](#ref-2). Usual design, by deployed scheme: labelled recalibration or supervised updates, 3 of 5 (confirmed); language-model pseudo-labels on unlabelled new-day data, 2 of 5 (also tested offline by [[7]](#ref-7)); adversarial session classifier, 0 of 5; temporal stretching of training data, 1 of 5. Boundary: the population is limited to intracortical decoders trained with sequence-level supervision and no frame labels, the condition the target argues makes porting hard (Sec. 2). Same design outside it: session-independent EMG speech recognition with a domain-adversarial session classifier and HMM frame targets [[4]](#ref-4); monkey motor decoders with continuous outputs [[5]](#ref-5), [[6]](#ref-6). Read: [[2]](#ref-2) Sec. 4.1, 4.3; [[7]](#ref-7) Results, Extended Data Fig. 2; [[3]](#ref-3) Extended Data Fig.; [[9]](#ref-9) Abstract; [[8]](#ref-8) Discussion; [[6]](#ref-6) Abstract; [[4]](#ref-4) Abstract, Sec. 1. No keyword match outside the slot records trains an adversarial session classifier in an intracortical text decoder. Cowan and Linderman 2025, a cited importance-weighting speech decoder from a 2025 workshop, has no source text in the collection and is not counted as prior. Known-item recall 1.0 (4 of 4 cited cross-session decoders in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, Z., Li, S., Sabatini, B. L., Aoi, M., Mishne, G. “ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis.” *Proceedings of the 42nd Conference on Uncertainty in Artificial Intelligence (UAI 2026)*, PMLR 337:8006–8025, 2026. doi:[10.48550/arXiv.2603.18299](https://doi.org/10.48550/arXiv.2603.18299). arXiv:[2603.18299](https://arxiv.org/abs/2603.18299). arXiv v1 (2026-03-18) [wiki: arxiv-2603-18299-align](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-18299-align/article.md) [wiki: arxiv-2603.18299-align](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.18299-align/article.md) [wiki: arxiv-2603.18299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.18299/article.md)
2. <a id="ref-2"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38, 103247-103272. doi:[10.52202/085713-3112](https://doi.org/10.52202/085713-3112). arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). arXiv v2 (2025-11-02); v1 (2025-07-03) gives the first-public numbers [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
3. <a id="ref-3"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
4. <a id="ref-4"></a>Wand, M., Schultz, T., Schmidhuber, J. “Domain-Adversarial Training for Session Independent EMG-based Speech Recognition.” *Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-2318](https://doi.org/10.21437/Interspeech.2018-2318). [wiki: isca-wand18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand18_interspeech/article.md)
5. <a id="ref-5"></a>Farshchian, A., Gallego, J. A., Cohen, J. P., Bengio, Y., Miller, L. E., Solla, S. A. “Adversarial Domain Adaptation for Stable Brain-Machine Interfaces.” *International Conference on Learning Representations (ICLR 2019)*, 2019. arXiv:[1810.00045](https://arxiv.org/abs/1810.00045). cited by the target
6. <a id="ref-6"></a>Ma, X., Rizzoglio, F., Bodkin, K. L., Perreault, E., Miller, L. E., Kennedy, A. “Using adversarial networks to extend brain computer interface decoding accuracy over time.” *eLife*, 2023, 12, e84296. doi:[10.7554/eLife.84296](https://doi.org/10.7554/eLife.84296). [wiki: pmc-10446822-adversarialbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10446822-adversarialbci/article.md)
7. <a id="ref-7"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593, 249–254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md)
8. <a id="ref-8"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
9. <a id="ref-9"></a>Fan, C., Hahn, N., Kamdar, F., Avansino, D., Wilson, G. H., Hochberg, L., et al. “Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication.” *Advances in Neural Information Processing Systems*, 2023, 36, 42258-42270. doi:[10.52202/075280-1831](https://doi.org/10.52202/075280-1831). arXiv:[2311.03611](https://arxiv.org/abs/2311.03611). [wiki: arxiv-2311.03611](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.03611/article.md) [wiki: pmc-11086983-plugplay](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11086983-plugplay/article.md) [wiki: pmc-pmc11086983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11086983/article.md)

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
- [`components/M03/intracortical-speech-cross-session-adaptation.csv`](../../components/M03/intracortical-speech-cross-session-adaptation.csv): M03 topic "intracortical-speech-cross-session-adaptation", every candidate paper with its decision (1526 slot-filled, 37 pattern match, usual design in 3, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.
- [BrainWhisperer: Leveraging large-scale ASR models for neural speech decoding](../brainwhisperer-leveraging-large-scale-asr-models-for-neural-speech-decoding/) (2026). No earlier end-to-end result on Brain-to-Text '25 exists; its 8.7% is the lowest one-model score only against concurrent work. The decoder design has precedents and the cross-dataset gain adds data.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
