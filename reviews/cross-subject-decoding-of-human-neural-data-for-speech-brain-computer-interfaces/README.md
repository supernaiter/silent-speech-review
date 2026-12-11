# Cross-subject decoding of human neural data for speech brain computer interfaces

Boccato, Olak, Ferrante. Journal of Neural Engineering, 2026. [doi:10.1088/1741-2552/ae8576](https://doi.org/10.1088/1741-2552/ae8576)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted sentences; Kunz subset | Cued attempted speech |  | ● Standard (Benchmark recordings plus a Kunz subset.) |
| M02 Teacher signal | Phoneme CTC at three depths | Phoneme CTC labels |  | ● Standard (Auxiliary weight 0.3.) |
| M03 Train / calibrate | Pooled Willett and Card labels; day and participant affine layers | One model per participant, 9 prior | 9 of 9 | ▲ Ahead (First pooled intracortical sentence decoder; gain confounded with hidden size.) |
| M04 Use-time act | Attempted speech | Attempted speech |  | ● Standard (Benchmark task.) |
| M05 Sensing | Utah arrays; 128 (T12, area 6v) and 256 (T15) channels | Intracortical arrays |  | ● Standard (Area 44 channels dropped for T12.) |
| M06 Decoding | GRU with intermediate CTC heads fed back | Single final CTC loss, 9 prior | 9 of 9 | ● Standard (Design known in lip reading since 2023.) |
| M07 Runtime aids | 5-gram WFST, OPT-125M rescoring | 5-gram with large-LM rescoring |  | ● Standard (Smaller rescorer than the benchmark OPT 6.7B.) |
| M08 Output | Sentence text | Text output |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Benchmark sentence labels | Cued sentence text |  | ● Standard (Hidden competition labels.) |
| M12 Evaluation | Official splits; five seeds for the CTC comparison | Held-out test sentences |  | ● Standard (Willett competition baseline 11.06% matches a reproduced causal GRU, not the organisers 9.7%.) |
| M13 Hardware & limits | Offline, no hardware stated | Laboratory |  | ● Standard (No latency or device reported.) |

</details>

## Verdict

On the Brain-to-Text '24 competition holdout the pooled model scores 10.3% WER (Table 2, unchanged from the first preprint) [[1]](#ref-1), behind both the best earlier entry (5.8%) and the organisers' own baseline (9.7%) [[2]](#ref-2); on the '25 holdout its 5.9% edges a single causal RNN with 5-gram decoding (6.67%) but not the [concurrent] organisers' ensemble (3.09%) [[3]](#ref-3), and today the best results stand at 5.01% on '24 [[4]](#ref-4) and 1.76% on '25 [[3]](#ref-3). Pooling labelled attempted-speech data from two intracortical participants in one sentence decoder (M03) is ahead as a first demonstration: none of the 9 earlier decoders on these recordings pools participants (Appendix), and the closest earlier sentence decoder transferred ECoG layers between participants on closed sets of 30-50 sentences [[5]](#ref-5). The hierarchical CTC with feedback (M06) is standard: lip-reading models fed intermediate CTC predictions back into later layers for the same stated reason in 2023 [[6]](#ref-6), [[7]](#ref-7), and the paper cites neither. The pooled gain is not isolated from a larger hidden size, as the authors concede (Sec. 3.1), and its Willett competition baseline (11.06%) matches a reproduced causal GRU (11.12%) [[8]](#ref-8), not the organisers' 9.7%.

## Against the field, component by component

### M03 Training: one decoder for two intracortical participants

**Usual approach:** 9 of the 9 earlier sentence decoders on the T12 and T15 recordings train one model per participant (one per dataset in one case), with day-specific input layers inside that participant [[9]](#ref-9), [[10]](#ref-10) (Appendix). The paper adds participant-specific affine layers to one shared stack.
**State of the art:** the [concurrent] multi-user decoder of Fogg et al. (2026), trained on six intracortical participants, reports over 50% lower relative WER than single-user models [[11]](#ref-11).

Pretraining on another participant lowered WER by about 17% for an ECoG sentence decoder on closed sets [[5]](#ref-5); per-subject input matrices pool MEG and EEG listeners [[12]](#ref-12); cross-patient alignment beat patient-specific μECoG phoneme classifiers (0.31 against 0.24) [[13]](#ref-13). None decodes open-vocabulary sentences from Utah arrays; cross-participant intracortical work is [concurrent], on these recordings [[3]](#ref-3) and on other BrainGate users [[14]](#ref-14), [[11]](#ref-11). Verdict: ahead, as the first pooled open-vocabulary sentence decoder across intracortical participants (Appendix). Willett test WER falls from 17.4% to 14.54%, but the pooled arm also has d = 2048 against 512 or 1024 in the baselines (Table 1) and about 1.9 times the labelled trials (8,800 plus 8,072)<!--calc-->. The fraction study is cleaner (43.1% against 47.8% PER at 10% of Willett, Table 8), yet its 100% single-dataset rows equal the Table 2 baselines (19.7, 10.2), so those controls may not share the new architecture. Levin et al. found transfer helped only below 200 target sentences [[14]](#ref-14).

### M06 Decoding: intermediate CTC heads fed back into the GRU stack

**Usual approach:** 9 of the 9 earlier decoders on these recordings place one CTC loss on the last GRU layer (Appendix); the first-place '24 entry added a diphone head (Sec. 1).
**State of the art:** on the '24 holdout, the [concurrent] LightBeam (2026) reaches 5.01% WER with a single final CTC and ten seed models merged by a language model [[4]](#ref-4).

Across signals, 4 earlier speech decoders put CTC losses on intermediate layers and 2 of them feed the predictions back, both in lip reading [[6]](#ref-6), [[7]](#ref-7) (Appendix). Burchi and Timofte state the same aim, relaxing the conditional independence of CTC, crediting acoustic ASR for it, so the "novel hierarchical loss function" (Sec. 1) transfers a known design to neural data. Over five seeds PER falls from 18.05% to 15.08% on Willett and from 9.68% to 9.15% on Card (Table 10), both beyond the seed spread. It does not reach words on Willett, where test WER is 14.54% with and without it (Table 2). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences; Kunz subset | Cued attempted speech | – | standard |
| M02 Training-only supervision | Phoneme CTC at three depths | Phoneme CTC labels | – | standard |
| M03 Training and adaptation | Pooled Willett and Card labels; day and participant affine layers | One model per participant, 9 prior (9) | over 50% lower relative WER, six-user model [[11]](#ref-11) | ahead |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | Utah arrays; 128 (T12, area 6v) and 256 (T15) channels | Intracortical arrays | – | standard |
| M06 Processing and decoding | GRU with intermediate CTC heads fed back | Single final CTC loss, 9 prior (9) | 5.01% WER '24 holdout, seed models merged [[4]](#ref-4) | standard |
| M07 Lexicon and LM | 5-gram WFST, OPT-125M rescoring | 5-gram with large-LM rescoring | 1.76% WER '25 public, merged cascade [[3]](#ref-3) | standard |
| M08 Output | Sentence text | Text output | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark sentence labels | Cued sentence text | – | standard |
| M12 Evaluation | Official splits; five seeds for the CTC comparison | Held-out test sentences | – | standard |
| M13 Device and cost | Offline, no hardware stated | Laboratory | – | standard |

## Where the claims outrun the evidence

- "Matches or outperforms within-subject baselines" (Abstract) holds on '24 against the listed 11.06%, which matches a ten-seed reproduction of the causal benchmark GRU (11.12%) [[8]](#ref-8), while the pooled model has bidirectional layers (Sec. 2.2); it fails against the organisers' 9.7% [[2]](#ref-2). The pooled arm also rescores with OPT-125M (Sec. 2.3), not OPT 6.7B [[8]](#ref-8).
- Sec. 3.1 reports a relative WER reduction from hierarchical CTC on Willett; Table 2 gives 14.54% for both.
- Sec. 3.3 says scratch models struggle more than pretrained ones on sentences, but for Kunz T12 the scratch model reaches 16.5% sentence PER against 24.7% fine-tuned and 32.3% linear-only (Table 3).
- The weight 0.3 comes from a sweep whose best values are the headline 9.1% and 16.1% PER (Table 7).
- The new-subject test rests on 23 and 28 test words (Table 5); the authors call it a stability check (Sec. 4).

## What the field needs next

1. M03: single-participant and pooled models with one architecture and hidden size, at full and reduced target data.
2. M07: competition scores rerun with the benchmark's 5-gram plus OPT 6.7B decoding for both arms.
3. M06: intermediate CTC with and without the feedback projection.

## Questions for the authors

- Is the 11.06% Willett competition baseline your own causal-GRU rerun, and which '25 leaderboard subset gives 5.9%?
- Were the Willett-only and Card-only rows of Tables 8-9 trained with the d = 2048 hierarchical model?
- On which data were λ and the reported best checkpoints selected?

## Appendix: literature search

One population serves both topics: sentence text decoders from the intracortical attempted-speech recordings of T12 (Brain-to-Text '24) and T15 (Brain-to-Text '25). Target first public 2026-03 (bioRxiv v1, posted 2026-03-02): prior before 2025-09, [concurrent] 2025-09 to 2026-09, [later] after 2026-09.

**M03, multi-participant-training-on-brain-to-text-benchmark.** Inclusion rule: sentence decoders from the T12 or T15 recordings; design compared: one model on labels pooled across participants (participant-, session- or day-specific input layers) against one model per participant; fine-tuning from another participant counts as pooled; versions count once. Counts: 1,526 slot-filled unique studies; 19 pattern match (unique studies). Usual design among the 9 prior (confirmed, one label per study): one model per participant 9 (one per dataset for Lamprou 2025); pooled labels 0; every candidate decided, 0 unclassified; Kunz et al. 2025 excluded (inner-speech recording set, decoders per participant array). [Concurrent] cross-participant designs: [[3]](#ref-3), [[14]](#ref-14), [[11]](#ref-11); same-group BrainWhisperer (2026-03). Deciding priors read, any signal: [[5]](#ref-5) (ECoG sentences, cross-participant pretraining), [[12]](#ref-12) (MEG/EEG, per-subject matrix), [[13]](#ref-13) (μECoG, CCA alignment). Known-item recall of the topic keyword pattern: 0.2 (1 of 5) for the studies named here; 0.18 (2 of 11) over the topic's earlier known items.

**M06, intermediate-ctc-with-prediction-feedback.** Inclusion rule: speech decoders from video, biosignal or neural input (audio-visual recognisers included), any signal, trained with CTC and with CTC losses on intermediate layers; labels: with feedback of intermediate predictions, without; an auxiliary CTC only at a hybrid encoder output, analysis papers and tools excluded; versions merged by title. Counts: 7,345 slot-filled unique studies; 9 pattern match (unique studies) plus 25 keyword matches in the main text; every candidate decided, 0 unclassified. Prior with the design: 4 unique studies, 2 with feedback [[6]](#ref-6), [[7]](#ref-7), 2 without; [concurrent]: 1 without feedback [[11]](#ref-11). Usual design among the 9 prior T12/T15 decoders (confirmed): one CTC loss at the final layer 9; keyword search of their main texts for intermediate, auxiliary, hierarchical or self-conditioned CTC: 0 matches. Read in full or at the method passage: [[6]](#ref-6), [[7]](#ref-7) (prior); [[4]](#ref-4) (state of the art). Known-item recall: 1.0 (2 of 2).

**Unchanged slots.** M01, M02, M04, M05 and M07 to M13 carry no audit; their table rows give no count.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Boccato, T., Olak, M., Ferrante, M. “Cross-subject decoding of human neural data for speech brain computer interfaces.” *Journal of Neural Engineering*, 2026, 23, 046018. doi:[10.1088/1741-2552/ae8576](https://doi.org/10.1088/1741-2552/ae8576). bioRxiv v1 doi:10.64898/2026.02.27.708564, posted 2026-03-02 [wiki: doi-10.1088-1741-2552.ae8576](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552.ae8576/article.md) [wiki: doi-10.64898-2026.02.27.708564](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.02.27.708564/article.md)
2. <a id="ref-2"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons Learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). Brain-to-Text Benchmark '24 report [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
3. <a id="ref-3"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). arXiv v5; v1 (2025-11) titled "Decoding inner speech with an end-to-end brain-to-text neural interface" [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
4. <a id="ref-4"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses.” *Interspeech*, 2026, 861-865. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lightbeam-an-accurate-and-memory-efficient-ctc-decoder-for-speech-neuroprostheses) [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md)
5. <a id="ref-5"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
6. <a id="ref-6"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md) [wiki: cvf-burchi23-avec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-burchi23-avec/article.md)
7. <a id="ref-7"></a>Li, S., Lei, C., Ma, B., Zhang, B., Pan, F. “The GUA-Speech system description for CNVSRC Challenge 2023.” *arXiv preprint*, 2023. arXiv:[2312.07254](https://arxiv.org/abs/2312.07254). [wiki: arxiv-2312.07254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.07254/article.md)
8. <a id="ref-8"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38, 103247-103272. doi:[10.52202/085713-3112](https://doi.org/10.52202/085713-3112). arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). arXiv v2 (2025-11) table [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
9. <a id="ref-9"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031–1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
10. <a id="ref-10"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
11. <a id="ref-11"></a>Fogg, Z. M., Card, N. S., Wairagkar, M., Srinivasan, A., Singer-Clark, T., Hou, X., et al. “A generalizable speech neuroprosthesis.” *bioRxiv*, 2026. doi:[10.64898/2026.07.23.739430](https://doi.org/10.64898/2026.07.23.739430). [concurrent] [wiki: doi-10.64898-2026.07.23.739430](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.07.23.739430/article.md) [wiki: pmc-13483768-speechnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13483768-speechnp/article.md) [wiki: pmc-13483768-gennp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13483768-gennp/article.md)
12. <a id="ref-12"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
13. <a id="ref-13"></a>Spalding, Z., Duraivel, S., Rahimpour, S., Wang, C., Barth, K., Schmitz, C., et al. “Shared latent representations of speech production for cross-patient speech decoding.” *bioRxiv*, 2025. doi:[10.1101/2025.08.21.671516](https://doi.org/10.1101/2025.08.21.671516). [wiki: doi-10.1101-2025.08.21.671516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.21.671516/article.md)
14. <a id="ref-14"></a>Levin, A. D., Avansino, D. T., Kamdar, F. B., Card, N. S., Wairagkar, M., Jacques, B. G., et al. “Cross-brain transfer of high-performance intracortical speech and handwriting BCIs.” *bioRxiv preprint*, 2026. doi:[10.64898/2026.01.12.699110](https://doi.org/10.64898/2026.01.12.699110). [concurrent] [wiki: pmc-12871243-xbrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12871243-xbrain/article.md)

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
- [`components/M06/intermediate-ctc-with-prediction-feedback.csv`](../../components/M06/intermediate-ctc-with-prediction-feedback.csv): M06 topic "intermediate-ctc-with-prediction-feedback", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/) (2026). Below BrainLLM's Narratives score (0.128 vs 0.138 BLEU-1, larger LLM, random split). Atlas region means beat PCA only when PCA lacks warm-up, and an earlier decoder already used them.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
