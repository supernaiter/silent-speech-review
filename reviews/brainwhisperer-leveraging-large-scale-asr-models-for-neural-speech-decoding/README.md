# BrainWhisperer: Leveraging Large-Scale ASR Models for Neural Speech Decoding

Boccato, Olak, Ferrante. arXiv preprint, 2026. [arXiv:2603.13321](https://arxiv.org/abs/2603.13321)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted sentences | Cued attempted speech |  | ● Standard (Benchmark recordings plus Kunz sentences.) |
| M02 Teacher signal | Phoneme CTC; text-token cross-entropy, two-phase step | Phoneme CTC labels |  | ● Standard (Intermediate CTC head as in hybrid ASR.) |
| M03 Train / calibrate | Month/day low-rank projections; pooled Card, Willett, Kunz | One model per participant, 10 prior | 9 of 10 | ● Standard (Gain not label-matched; adds T15 data; ablation without numbers.) |
| M04 Use-time act | Attempted speech | Attempted speech |  | ● Standard (Benchmark task.) |
| M05 Sensing | 256-channel Utah arrays | Intracortical arrays |  | ● Standard (Benchmark recordings.) |
| M06 Decoding | Pretrained Whisper encoder-decoder, windowed attention, phoneme head | Scratch encoder + n-gram/WFST, 10 prior | 7 of 10 | ● Standard (Lowest single-model WER without external LM, against concurrent work only; design has precedents.) |
| M07 Runtime aids | WFST + 5-gram rescoring, or none | External n-gram/WFST language model |  | ● Standard (Precedents for no external LM.) |
| M08 Output | Sentence text | Text output |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Benchmark labels | Cued sentence text |  | ● Standard (Hidden competition labels.) |
| M12 Evaluation | Test and competition split, one run each | Held-out test sentences |  | ● Standard (No seeds; public or private subset not stated.) |
| M13 Hardware & limits | Offline; under 2 GB end-to-end path | Laboratory |  | ● Standard (No hardware named for timings.) |

</details>

## Verdict

No end-to-end result on the T15 recordings predates this paper, so its 8.7% WER on the Brain-to-Text '25 competition split (subset unstated) [[1]](#ref-1) stands only against concurrent work: the lowest for one model with no external language model, 2.36 points under the [concurrent] BIT single model (11.06%; 0.86 points on matched labels) but above BIT's LLM-merged seed ensemble (7.76%), both posted in November 2025 [[2]](#ref-2); today the [later] MAS-BIT reaches 3.606% public and 3.892% private with neither [[3]](#ref-3)<!--calc-->. The decoder (M06) is standard: Whisper decoding of neural signals precedes it in MEG [[4]](#ref-4) and wav2vec 2.0 was fine-tuned on T12 [[5]](#ref-5), neither cited, and the matched lead over BIT is under one point with one run each. Pooled cross-dataset training (M03) is standard: its gain is not label-matched, part of the added data comes from the test participant, and the same authors posted joint Willett and Card training two days earlier [[6]](#ref-6). The phoneme path trails the [concurrent] BIT cascades by 1.1 points or more (5.2% against 4.06% for one model, 1.76% merged) [[2]](#ref-2)<!--calc-->. The ablations said to confirm each component show no numbers (p. 2), so windowed attention and the month/day projections carry no measured effect.

## Against the field, component by component

### M06 Decoding: a pretrained Whisper encoder-decoder on neural tokens

**Usual approach:** 7 of the 10 earlier text decoders on the T12 and T15 recordings, counting the authors' own paper [[6]](#ref-6), train an encoder from scratch with phoneme CTC and an external n-gram or WFST language model [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9); one decodes with a pretrained text language model [[10]](#ref-10), one fine-tunes wav2vec 2.0 with character CTC [[5]](#ref-5), one discarded its speech-model results [[11]](#ref-11). None of the 10 uses a pretrained speech-recognition encoder-decoder that writes text (Appendix); BrainWhisperer keeps Whisper's decoder with LoRA (App. A.3).
**State of the art:** with no external model, the [later] MAS-BIT (2026) at 3.606% ('25 public) [[3]](#ref-3), 5.1 points below the paper's 8.7%<!--calc-->; with any decoder, BIT's merged cascade (2026) at 1.76% [[2]](#ref-2).

Earlier end-to-end decoders used T12 on other splits: Feng et al.'s entry scored 24.69% on the '24 holdout (listed in [[2]](#ref-2)) [[10]](#ref-10), and wav2vec 2.0 reached 30.97% on a test split cut from the training blocks [[5]](#ref-5). Against the label-matched [concurrent] BIT single model (T15 labels plus unlabelled pretraining), the Card-only model leads by 0.86 points (10.2% against 11.06%), one run each<!--calc-->. Verdict: standard. The design has precedents, MEG fed into a modified Whisper with a frozen decoder [[4]](#ref-4) and wav2vec 2.0 transferred to T12 [[5]](#ref-5), and the label-matched lead over the [concurrent] BIT single model is under one point with no seed spread; no prior T15 result allows a matched comparison.

The phoneme head sits at layer 3 (abstract) or 5 of 6 (Methods); window width and projection rank are not given.

### M03 Training: month/day projections and pooled datasets

**Usual approach:** 9 of the 10 earlier decoders on these recordings train one model per participant with day-specific input layers [[7]](#ref-7), [[8]](#ref-8); the one that pools labels across participants is the authors' own paper, posted two days before [[6]](#ref-6) (Appendix). Pooling with a per-subject input layer is established in M/EEG decoding [[12]](#ref-12).
**State of the art:** that same-group joint decoder (2026) lowers Willett WER from 17.4% to 14.5% with Card matched [[6]](#ref-6).

The cross-dataset gain is uneven: competition WER falls from 10.2% to 8.7% end to end and from 5.9% to 5.2% with the 5-gram, test 5-gram WER stays at 5.4%, and PER rises from 8.6% to 9.5% (Table 1). The arms are not label-matched: about 18,000 training trials (p. 2) is at least 1.64 times the 10,948 sentences of the whole '25 dataset [[2]](#ref-2)<!--calc-->. The Kunz set adds 712 sentences from T15 itself [[2]](#ref-2), re-recorded from the same participants [[6]](#ref-6), so the "different subjects" of App. C holds only in part. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences | Cued attempted speech | – | standard |
| M02 Training-only supervision | Phoneme CTC; text-token cross-entropy, two-phase step | Phoneme CTC labels | – | standard |
| M03 Training and adaptation | Month/day low-rank projections; pooled Card, Willett, Kunz | One model per participant, 10 prior (9) | – | standard |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | 256-channel Utah arrays | Intracortical arrays | – | standard |
| M06 Processing and decoding | Pretrained Whisper encoder-decoder, windowed attention, phoneme head | Scratch encoder + n-gram/WFST, 10 prior (7) | 3.606% '25 public, no external LM [[3]](#ref-3) | standard |
| M07 Lexicon and LM | WFST + 5-gram rescoring, or none | External n-gram/WFST language model | 1.76% '25 public, merged cascade [[2]](#ref-2) | standard |
| M08 Output | Sentence text | Text output | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark labels | Cued sentence text | – | standard |
| M12 Evaluation | Test and competition split, one run each | Held-out test sentences | – | standard |
| M13 Device and cost | Offline; under 2 GB end-to-end path | Laboratory | – | standard |

## Where the claims outrun the evidence

- "The best E2E decoding performance ever reached" and "for the first time" below 10% (p. 2) hold only for one model with no external model; Table 1 omits BIT's 7.76% ensemble [[2]](#ref-2) (Appendix).
- "Matches or outperforms prior state-of-the-art decoders" (p. 1) excludes the phoneme path, which the authors place about one point behind BIT (p. 2).
- "Unprecedented generalization" and "remains unexplored" (p. 1) ignore the authors' own joint-training paper [[6]](#ref-6) (Appendix).
- The latency comparison (under 2 GB and 50 ms against 300 GB and 750 ms, p. 2) sets two pipelines against each other with no hardware named.
- Fig. 1 says the end-to-end branch uses beam search; Methods says greedy generation (p. 2).

## What the field needs next

1. M03: Card-only and pooled models with the same number of labelled T15 trials, with and without the Kunz T15 sentences.
2. M06: several seeds per model on both competition subsets, since the lead over one BIT model is under one point.
3. M13: both paths timed on one named device, against a cascade with a small language model.

## Questions for the authors

- Is the competition score from the public or the private subset?
- Where do the RNN 16.0% and BIT 12.2% end-to-end rows of Table 1 come from?
- What are the ablation numbers, and were any Kunz T15 trials recorded in Card test sessions?

## Appendix: literature search

One population serves both topics: sentence text decoders from the intracortical attempted-speech recordings of participants T12 (Brain-to-Text '24) and T15 (Brain-to-Text '25). Prior means first public before 2025-09, plus the authors' own earlier paper; [concurrent] 2025-09 to 2026-09; [later] after 2026-09 (target arXiv v1, 2026-03).

**M06, pretrained-speech-model-in-brain-to-text-benchmark-decoder.** Inclusion rule: sentence text decoders from intracortical attempted-speech recordings of T12 or T15, any decoder, online or offline; voice synthesis, cursor control, handwriting, inner-speech-only decoders and reviews are excluded; versions count once. Ledger counts: 7,345 slot-filled unique studies; 19 pattern match (unique studies), 6 excluded; 9 more added as known items or from citations; 26 included with the target: 9 prior, 1 same-group prior [[6]](#ref-6) (posted two days before the target), 13 [concurrent], 1 [later], 1 date unresolved. Usual design among the 10 prior (confirmed, one label per study): encoder from scratch with phoneme CTC and an external n-gram or WFST model 7; pretrained text language model as decoder 1; pretrained speech-recognition encoder with CTC 1; speech-model encoders with results discarded 1; pretrained speech-recognition encoder-decoder writing text 0. Novelty check, any signal: text search for Whisper, wav2vec 2.0 or HuBERT named with neural signals, 181 further matches; a random sample of 30 read at the matching passage, 2 with a pretrained speech-recognition model decoding neural signals [[4]](#ref-4), [[5]](#ref-5). Read in full: [[3]](#ref-3), [[2]](#ref-2) (state of the art); [[10]](#ref-10), [[5]](#ref-5), [[4]](#ref-4), [[11]](#ref-11) (prior). Known-item recall of the ledger pattern: 0.36 (4 of 11); 16 of the 25 included found by it (0.64).

**M03, multi-participant-training-on-brain-to-text-benchmark.** Inclusion rule: the same population; design compared: one model on labels pooled across participants (participant, session or day input layers) against one model per participant; fine-tuning from another participant counts as pooled. Ledger counts: 1,526 slot-filled unique studies; 19 pattern match (unique studies); 26 included, 10 prior with the same-group paper. Usual design: one model per participant, 9 of 10 prior (confirmed); pooled labels 1 of 10, the same-group paper [[6]](#ref-6); text search of the 9 other prior papers for pooling terms: 2 matches, neither pooled. [Concurrent] cross-participant design: [[2]](#ref-2). Read in full: [[6]](#ref-6) (state of the art; same-group prior), [[12]](#ref-12) (prior), [[2]](#ref-2) ([concurrent]). Known-item recall of the ledger pattern: 0.18 (2 of 11).

**Unchanged slots.** M01, M02, M04, M05 and M07 to M13 carry no audit; their table rows give no count.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Boccato, T., Olak, M., Ferrante, M. “BrainWhisperer: Leveraging large-scale ASR models for neural speech decoding.” *arXiv preprint*, 2026. arXiv:[2603.13321](https://arxiv.org/abs/2603.13321). arXiv v1 [wiki: arxiv-2603.13321](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.13321/article.md)
2. <a id="ref-2"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). arXiv v5; v1 (2025-11) titled "Decoding inner speech with an end-to-end brain-to-text neural interface" [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
3. <a id="ref-3"></a>Zhang, X., He, L., Zhang, Y., Ma, Y., Mesgarani, N. “MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding.” *arXiv preprint*, 2026. arXiv:[2611.29457](https://arxiv.org/abs/2611.29457). arXiv v1 [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mas-bit-a-multi-agent-system-for-end-to-end-brain-to-text-decoding)
4. <a id="ref-4"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode neural signal as speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
5. <a id="ref-5"></a>Fiedler, T., Hermann, L., Müller, F., Cohen, S., Chin, P., Friedrich, T., et al. “Teaching Wav2Vec2 the language of the brain.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2501.09459](https://doi.org/10.48550/arXiv.2501.09459). arXiv:[2501.09459](https://arxiv.org/abs/2501.09459). [wiki: arxiv-2501.09459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.09459/article.md)
6. <a id="ref-6"></a>Boccato, T., Olak, M., Ferrante, M. “Cross-subject decoding of human neural data for speech brain computer interfaces.” *bioRxiv*, 2026. doi:[10.64898/2026.02.27.708564](https://doi.org/10.64898/2026.02.27.708564). same authors; posted 2026-03-02 [concurrent] [wiki: doi-10.64898-2026.02.27.708564](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.02.27.708564/article.md) [wiki: doi-10.1088-1741-2552.ae8576](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552.ae8576/article.md)
7. <a id="ref-7"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031–1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
8. <a id="ref-8"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
9. <a id="ref-9"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
10. <a id="ref-10"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
11. <a id="ref-11"></a>Lamprou, Z., Moshfeghi, Y. “On creating a brain-to-text decoder.” *arXiv preprint*, 2025. arXiv:[2501.06326](https://arxiv.org/abs/2501.06326). [wiki: arxiv-2501.06326](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.06326/article.md)
12. <a id="ref-12"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)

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
- [`components/M06/pretrained-speech-model-in-brain-to-text-benchmark-decoder.csv`](../../components/M06/pretrained-speech-model-in-brain-to-text-benchmark-decoder.csv): M06 topic "pretrained-speech-model-in-brain-to-text-benchmark-decoder", every candidate paper with its decision (7345 slot-filled, 19 pattern match, usual design in 7, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
