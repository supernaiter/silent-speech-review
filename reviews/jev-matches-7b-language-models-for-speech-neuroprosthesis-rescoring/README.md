# Jev Matches 7B Language Models for Speech-Neuroprosthesis Rescoring

Cinà. arXiv preprint, 2026. [arXiv:2609.33538](https://arxiv.org/abs/2609.33538)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted sentences (T15) | Cued attempted speech |  | ● Standard (Benchmark recordings.) |
| M02 Teacher signal | Phoneme CTC labels (released network) | Phoneme CTC labels |  | ● Standard (Released recurrent network.) |
| M03 Train / calibrate | No training; rescorers untuned | Per-participant decoder training |  | ● Standard (Rescorers untuned.) |
| M04 Use-time act | Attempted speech | Attempted speech |  | ● Standard (Benchmark task.) |
| M05 Sensing | 256 intracortical electrodes | Intracortical arrays |  | ● Standard (Benchmark recordings.) |
| M06 Decoding | Released RNN, 3-gram WFST, 100-best | Phoneme RNN with n-gram WFST |  | ● Standard (3-gram lists, not the published 5-gram.) |
| M07 Runtime aids | One typed call to a hosted model | Generative merge of several decoders' outputs, of 11 prior | 5 of 11 | ● Standard (New format; level with OPT-6.7b on 3-gram lists.) |
| M08 Output | Sentence text | Text output |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Benchmark labels; own 419/978 split | Cued sentence text |  | ● Standard (Overlap of 83 test sentences reported.) |
| M12 Evaluation | Paired bootstrap, Holm; post hoc margin | Corpus WER with intervals |  | ● Standard (Margin set after results.) |
| M13 Hardware & limits | Money cost and latency of the stage reported | No money cost for the language stage, of 10 prior | 10 of 10 | ● Standard (Cost reported; slower than a local GPU.) |

</details>

## Verdict

Jev's 7.46% word error at the published decoder weight (6.93% re-tuned) has no shared measure with prior work: on the paper's own 978-sentence half of the T15 validation split and 3-gram lists, its OPT-6.7b arm gives 7.80% (7.20%) with paired 95% intervals including zero (Table 2) [[1]](#ref-1); the prior published value for the same released network with the 5-gram stage is 6.67% on the hidden '25 public holdout [[2]](#ref-2) (7.00% private [[3]](#ref-3)), and LightBeam now reports a 10-seed mean of 2.36% on the private holdout [[3]](#ref-3). The language-model component (M07) is standard: earlier benchmark systems merge several decoders' outputs with one generative LLM call [[4]](#ref-4), [[2]](#ref-2), none selects from one decoder's n-best list (Appendix), and this new format only matches OPT-6.7b, on one participant. Deployment (M13) is standard: hosted LLM calls as the language stage predate it [[5]](#ref-5); the new money-cost accounting favours Jev only against an idle dedicated GPU, at 282 ms against 27 ms latency (Table 4). The strongest overreach is "matches": the 0.20-point margin was fixed after the results (Sec. 4), and at the published setting neither 7B rescorer separates from no rescoring (Holm p = 0.070, Table 1).

## Against the field, component by component

### M07 Language model: one typed call instead of per-candidate scoring

**Usual approach:** after the n-gram pass, 5 of 11 prior benchmark studies merge the top outputs of 10 to 29 decoders with one generative LLM call, hosted GPT-3.5 or GPT-4 in 4 [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4), [[2]](#ref-2) and a local Llama 3.1 8B in 1 [[7]](#ref-7); 3 score each candidate with a local open model [[8]](#ref-8), [[6]](#ref-6), [[4]](#ref-4); none passes one decoder's n-best list to a model that only selects (Appendix). Jev does, interpolating its label distribution with the decoder's score (Sec. 3).
**State of the art:** LightBeam (2026) reaches 2.36% on the '25 private holdout with LLM merging of 10 seed candidates [[3]](#ref-3) [concurrent]; on the paper's own lists only its own arms exist (Table 1).

The claim that general language models handle lists badly (Sec. 1) is shown for two open models of 6.7B and 7B parameters (Table 3). The closest list-selection precedent is not cited: LISA gave hosted GPT-3.5 the top 10 beams of one silent-EMG model and lowered validation word error from 20.6% to 18.0% [[5]](#ref-5); with a chain-of-reasoning prompt, 3% of its answers broke the format, and keeping them pushed word error above 30% [[5]](#ref-5), the failure a closed-set output rules out. Alone, Jev picks the exact sentence in 67.9% of lists, against 68.0% for the decoder's top candidate, and picks that candidate in 72% (Table 3); its gain comes from the interpolation and the 26.6% of departures that hit the truth. Verdict: standard: the component is new, but its effect is level with OPT-6.7b on one participant and one set of 3-gram lists, short of the repetition an ahead verdict needs.

### M13 Deployment: price and latency of the rescoring stage

**Usual approach:** 4 of the 11 prior benchmark studies already call a hosted LLM as the language stage [[5]](#ref-5), [[4]](#ref-4), but none of the 10 with text reports that stage's cost in money (Appendix); Feghhi et al. report encoder memory and FLOPs only [[7]](#ref-7).
**State of the art:** LightBeam (2026) measures RAM, VRAM and real-time factor of the published 5-gram and OPT stage and cuts its RAM from about 320 GB to about 10 GB [[3]](#ref-3) [concurrent].

The paper gives $0.069 per thousand sentences and a median 62 ms at the provider (Sec. 5.3). The comparison arm is a dedicated on-demand cloud L40S at $1.82 per hour ($43.68 per day, Table 4); fully used it costs $0.029 per thousand and wins above 43% utilisation (Sec. 5.3), and no quantised 7B on user-owned hardware is measured. Latency is about ten times the local median<!--calc-->; the authors concede the privacy and network dependence (Sec. 5.4). Verdict: standard; the money-cost accounting is new here (Appendix), but it favours the hosted call only at one user's volume and goes against it on latency.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences (T15) | Cued attempted speech | – | standard |
| M02 Training-only supervision | Phoneme CTC labels (released network) | Phoneme CTC labels | – | standard |
| M03 Training and adaptation | No training; rescorers untuned | Per-participant decoder training | – | standard |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | 256 intracortical electrodes | Intracortical arrays | – | standard |
| M06 Processing and decoding | Released RNN, 3-gram WFST, 100-best | Phoneme RNN with n-gram WFST | – | standard |
| M07 Lexicon and LM | One typed call to a hosted model | Generative merge of several decoders' outputs, of 11 prior (5) | – | standard |
| M08 Output | Sentence text | Text output | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark labels; own 419/978 split | Cued sentence text | – | standard |
| M12 Evaluation | Paired bootstrap, Holm; post hoc margin | Corpus WER with intervals | – | standard |
| M13 Device and cost | Money cost and latency of the stage reported | No money cost for the language stage, of 10 prior (10) | – | standard |

## Where the claims outrun the evidence

- "Ahead in all four comparisons" (abstract) describes point estimates; one reaches p < 0.05 and fails correction (adjusted p = 0.076, Sec. 5.1). At the published setting the post hoc margin is 69% of OPT-6.7b's own non-significant gain (0.20 of 0.29 points, Table 1)<!--calc-->; only the re-tuned protocol, where it is 22% of a 0.89-point gain<!--calc-->, is informative.
- Sec. 5.2 says the open models' answers track label position. For Qwen2.5-7B and OPT-6.7b, with 28% and 35% of answers on label A (Table 3), position bias does not explain the failure; Laya's 69% on A fits it. With no shuffled-order control on this decoder (Sec. 2, Table 3), the two explanations stay unseparated.

## What the field needs next

1. M07: an open typed-decision model of known size (the authors' next step, Sec. 6), with shuffled candidate order, against OPT-6.7b on the published 5-gram lists, T12, T15 and the '25 hidden holdout.
2. M13: both arms on the same footing, a quantised 7B on user-owned hardware against the hosted call, with first-pass memory included [[3]](#ref-3).

## Questions for the authors

- Does Jev's lead over OPT-6.7b survive on the published 5-gram lists?
- What is the equivalence result with a margin fixed in advance as a fraction of the 7B rescorer's gain?
- Your repository reports a pre-registered T12 replication (two of four comparisons within the margin, the other two with point estimates of +0.10 and +0.08 against Jev) and a training-text overlap of 107 rather than 83; will these appear in a revised version?

## Appendix: literature search

7,388 unique studies indexed. One population serves both topics: text decoders from the Brain-to-Text benchmark recordings (T12, '24 data; T15, '25 data). Counts: 19 keyword matches (unique studies); 25 included after known items were added and versions merged by title (11 prior, 12 [concurrent], 1 date unresolved, the target); 17 of the 25 found by the keyword pattern. Excluded: voice synthesis, cursor control, a handwriting decoder of another participant, EEG and fMRI decoders, inner-speech recordings, error-signal analyses, reviews. Chronology is judged by first-public month: prior means before 2026-03; [concurrent] means 2026-03 to 2027-03. Designs are labelled per study; a study counts under every design it names. Known-item recall of the keyword pattern: 0.88 (7 of 8 known items).

**M07, brain-to-text-n-best-rescoring-model.** Inclusion rule: the population above; design compared: the model applied after the n-gram first pass and how it reads the candidates. Counts: 119 slot-filled unique studies; 19 keyword matches (unique studies). Among the 11 prior studies (8 classified): one generative LLM call merging the outputs of several decoders 5 (hosted GPT-3.5 or GPT-4 4, local Llama 3.1 8B 1); per-candidate local open model 3; LLM as end-to-end decoder 1; n-gram only 1; unclassified 3 (offline language model not named; language stage not described; text unavailable). Selection from one decoder's n-best list by a model that only selects, including a typed decision interpolated with the first-pass score: 0 of 11. No study in the population reports on the target's cached lists or its 419/978 split. Known-item recall: 0.88. Read: [[3]](#ref-3) (state of the art); [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4), [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8) (prior).

**M13, brain-to-text-language-stage-cost-and-latency.** Inclusion rule: the same population; design compared: the language stage's cost reported in money, memory or per-call latency (measured), main text. Counts: 6,075 slot-filled unique studies; 19 keyword matches (unique studies); 817 further papers pairing a cost or latency term with a language-model term, of which those naming the benchmark recordings were merged into the population above. Among the 11 prior: no money cost and no per-call latency for the language stage 10 of 10 available as text (encoder compute only 1, qualitative remark 1); 1 not available as text. Hosted LLM call as the language stage: 4 of 11. Known-item recall: 0.88. Read: [[3]](#ref-3) (state of the art); [[5]](#ref-5), [[4]](#ref-4), [[7]](#ref-7) (prior).

**Unchanged slots.** M01 to M06 and M08 to M12 carry no audit; their table rows give no count.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cinà, G. “Jev matches 7B language models for speech-neuroprosthesis rescoring.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.33538](https://doi.org/10.48550/arXiv.2609.33538). arXiv:[2609.33538](https://arxiv.org/abs/2609.33538). arXiv v1 [wiki: arxiv-2609-33538-jevres](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-33538-jevres/article.md) [wiki: arxiv-2609.33538](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.33538/article.md)
2. <a id="ref-2"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
3. <a id="ref-3"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An accurate and memory-efficient CTC decoder for speech neuroprostheses.” *Interspeech 2026*, 2026, 861-865. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [concurrent] [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md) [wiki: arxiv-2603.14002-lightbeam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002-lightbeam/article.md) [wiki: isca-feghhi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feghhi26_interspeech/article.md)
4. <a id="ref-4"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
5. <a id="ref-5"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A cross-modal approach to silent speech with LLM-enhanced recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
6. <a id="ref-6"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-text decoding with context-aware neural representations and large language models.” *arXiv preprint*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
7. <a id="ref-7"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
8. <a id="ref-8"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)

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
- [`components/M07/brain-to-text-n-best-rescoring-model.csv`](../../components/M07/brain-to-text-n-best-rescoring-model.csv): M07 topic "brain-to-text-n-best-rescoring-model", every candidate paper with its decision (119 slot-filled, 19 pattern match, usual design in 5, 7 read in full)
- [`components/M13/brain-to-text-language-stage-cost-and-latency.csv`](../../components/M13/brain-to-text-language-stage-cost-and-latency.csv): M13 topic "brain-to-text-language-stage-cost-and-latency", every candidate paper with its decision (6075 slot-filled, 19 pattern match, usual design in 10, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
