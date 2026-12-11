# A Penny for Your Thoughts: Decoding Speech from Inexpensive Brain Signals

Quentin Auster, Kateryna Shapovalenko, Chuang Ma, Demaio Sun. arXiv preprint, 2025. [arXiv:2511.04691](https://arxiv.org/abs/2511.04691)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive listening to an audiobook chapter | Listening datasets |  | ● Standard (Brennan and Hale data.) |
| M02 Teacher signal | wav2vec 2.0 features of the heard audio | Pretrained speech features |  | ● Standard (Taken from the baseline.) |
| M03 Train / calibrate | Pooled 20 listeners; subject layer plus per-listener attention | Pooled, no participant parameters, of 21 | 10 of 8,995 | ● Standard (4 of 21 earlier pool with participant parameters; gains from one run.) |
| M04 Use-time act | Perception only | Perception only |  | ● Standard (No imagined or attempted speech.) |
| M05 Sensing | 62-channel laboratory EEG | Scalp EEG or MEG |  | ● Standard (Cost not measured.) |
| M06 Decoding | Convolutional module; BiLSTM-attention and clamp variants | Convolutional module, no recurrence |  | ● Standard (BiLSTM variant lowered accuracy.) |
| M07 Runtime aids | Closed candidate set, no language model | Closed sets |  | ● Standard (Language model left to future work.) |
| M08 Output | Ranked segments or words | Labels or ranked segments |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline.) |
| M11 Eval reference | 20 of 33 listeners; split unstated | Public dataset splits |  | ✕ Not reported (Subset and split not given.) |
| M12 Evaluation | One run per row; no chance; mixed measures | Chance reported, of 21 | 10 of 8,995 | ▼ Behind (No chance level; no spread for its own measure.) |
| M13 Hardware & limits | Offline, laboratory EEG | Laboratory |  | – Not applicable (Offline study.) |

</details>

## Verdict

On the Brennan listening EEG data the paper [[1]](#ref-1) reports 30.96% for its best proposed change against its own 30.51% baseline on 20 of 33 listeners, in a column that shares no definition with the best earlier result, 25.7 ± 2.9% top-10 among 190 segments with all 33 listeners [[2]](#ref-2), still the reference today. Both changed components are standard: participant-specific parameters appear in 4 of 21 earlier heard-speech decoders (Appendix), and the recurrent variant lowered accuracy to 28.64% (Table 2). The evaluation is behind: no chance level, no spread for its own measure, and gains of 0.15 and 0.45 points against a 2.9-point spread over three runs of the same model on Meta's measure [[2]](#ref-2), so the conclusion in Sec. 8 does not follow. The largest gains, a higher clamp (34.98%) and a subject embedding (38.41%), are settings in the Meta ablation grid the repository ships (ablation_final.py), listed in Sec. 7 but not claimed in the abstract or Sec. 8.

## Against the field, component by component

### M03 Training and adaptation: participant-specific attention

**Usual approach:** of 21 earlier decoders of heard speech from scalp EEG or MEG, 10 pool participants without participant parameters, 5 train per participant, 4 pool with participant-specific layers or embeddings [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), 1 uses one participant and 1 is unresolved (Appendix). The paper adds an attention gate to the subject layer and a spatial attention map per listener (Sec. 4).

**State of the art:** on these data the best result is still 25.7 ± 2.9% top-10 among 190 segments with 33 listeners, 5.3% random baseline (2023, Table 2 of [[2]](#ref-2)); [[6]](#ref-6) reports BLEU on them. [Concurrent] per-subject adapters add 1.18 points top-10 on MEG over three seeds [[7]](#ref-7)<!--calc-->.

The additions move accuracy from 30.51% to 30.66% and 30.96% (Table 2). The baseline learns one matrix per subject (Sec. 2.2 of [[2]](#ref-2)); removing it costs 5.5 points on these data (Table 3)<!--calc-->. A 0.45-point gain from one run does not establish the per-listener map, and no map is shown (Sec. 4). Verdict: standard.

### M06 Processing and decoding: recurrent stage and clamping

**Usual approach:** 3 of the 21 earlier decoders use recurrent layers (Appendix); the baseline module is convolutional with input clamping [[2]](#ref-2), and the released configuration leaves the dual-path RNN off (dual_path: 0, defaults.yaml).

**State of the art:** on these data, still the convolutional module of [[2]](#ref-2) (2023), 25.7 ± 2.9% top-10.

The BiLSTM with attention gives 28.64% against 30.51%; the authors suspect overfitting (Sec. 7). The claim that removing merger dropout hurt (Sec. 7) rests on a row that also changes the clamp and adds a subject embedding (33.27%); [[2]](#ref-2) found no loss without it (26.8 ± 0.7%, Table 3). Verdict: standard.

### M12 Evaluation: one run per variant, mixed measures

**Usual approach:** of the 21 earlier decoders, 10 report a chance level or permutation null, and 1 reports spread over repeated training runs (Appendix).

**State of the art:** on these data [[2]](#ref-2) (2023) reports three runs with spread and a 5.3% random baseline.

On Meta's top-10 measure the same model's spread over three runs on these data is 2.9 points, and 0.2 to 4.4 across its ablations (Tables 2-3 of [[2]](#ref-2)); the paper gives no spread for its own measure, so one-run differences of 0.15 and 0.45 points cannot carry "Two of these enhancements yielded measurable improvements" (Sec. 8)<!--calc-->. The rerun baseline is 4.76 points above the published 25.75%<!--calc-->, called close alignment (Sec. 7). The authors concede that 20 listeners may overfit (Sec. 9). Verdict: behind on chance reporting, by the best comparable work: [[2]](#ref-2) reports chance on these data, as do 10 of 21 earlier studies (Appendix); the paper does not.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening to an audiobook chapter | Listening datasets | – | standard |
| M02 Training-only supervision | wav2vec 2.0 features of the heard audio | Pretrained speech features | – | standard |
| M03 Training and adaptation | Pooled 20 listeners; subject layer plus per-listener attention | Pooled, no participant parameters, of 21 (10) | 25.7% top-10 of 190 segments, Brennan EEG [[2]](#ref-2) | standard |
| M04 Use-time action | Perception only | Perception only | – | standard |
| M05 Sensors | 62-channel laboratory EEG | Scalp EEG or MEG | – | standard |
| M06 Processing and decoding | Convolutional module; BiLSTM-attention and clamp variants | Convolutional module, no recurrence | 25.7% top-10 of 190 segments, Brennan EEG [[2]](#ref-2) | standard |
| M07 Lexicon and LM | Closed candidate set, no language model | Closed sets | – | standard |
| M08 Output | Ranked segments or words | Labels or ranked segments | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | 20 of 33 listeners; split unstated | Public dataset splits | – | not reported |
| M12 Evaluation | One run per row; no chance; mixed measures | Chance reported, of 21 (10) | 25.7 ± 2.9% top-10, three runs, chance 5.3% [[2]](#ref-2) | behind |
| M13 Device and cost | Offline, laboratory EEG | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- **One column, three measures.** Table 2 places Meta's 25.75% under Accuracy (Vocab); in [[2]](#ref-2) it is top-10 accuracy among 190 segments (Sec. 2.6). Sec. 6 defines the column as the share of predicted words found in the target vocabulary; the Meta code in the repository computes a top-10 word measure (wer.py). On these data the same group's uncited earlier decoder predicted mostly frequent words [[8]](#ref-8); a word-membership score credits such output<!--calc-->.
- **Points labelled as WER percentages.** The abstract's "+0.15% WER improvement" is a 0.15-point change in WER Vocab (100 minus Accuracy Vocab, Sec. 6), easily read as WER General, which like Levenshtein distance has no values in Table 2. The README's relative figures of 0.29% and 1.28% do not match the 0.49% and 1.47% implied by Table 2, though 6.13% does<!--calc-->.
- **Listening, not thinking.** Sec. 6 targets interfaces "where users think of words"; all data are passive listening with a 62-channel laboratory cap (Sec. 3).

## What the field needs next

- M12 and M03: three or more seeds per Table 2 row on all 33 listeners, with the top-10 segment measure of [[2]](#ref-2) and chance.
- M03: per-listener attention on held-out listeners with minutes of calibration.
- M06: the clamp and subject-embedding effects repeated with spread.

## Questions for the authors

- Which measure produced the Accuracy (Vocab) column of Table 2?
- Which 20 listeners and split, and which data selected checkpoints?
- Was the baseline LSTM of Table 2 active, given dual_path: 0 in the released configuration?
- Does "Subject Embed Only" keep the subject layer?
- How many runs, with which seeds, stand behind each row?

## Appendix: literature search

M03 perceived-speech-noninvasive-subject-specific-parameters (one population also used for M06 and M12). Inclusion rule: decoders that identify, classify or generate the content of heard natural speech (segments, words, phonemes or sentences; text, mel spectrograms or waveforms) from scalp EEG or MEG; isolated vowel, syllable or phoneme-category perception, auditory attention decoding, envelope tracking without content identification, match-mismatch, imagery, production and reading tasks, intracranial and fMRI recordings, datasets without a decoder, neurophysiology studies and reviews excluded; versions once; prior = first public before 2025-04, [concurrent] 2025-04 to 2026-04.

- Counts: 1,526 slot-filled studies for the training slot; 340 unique studies with keyword matches. Every candidate dated up to 2025 or undated was screened: 20 prior studies included, 11 [concurrent], 13 versions merged, 236 excluded; 136 dated 2026 fall after the prior window. One prior decoder on the same EEG data without a record in the collection is added: [[6]](#ref-6) (pooled, no participant parameters), giving 21. Works the target cites: [[2]](#ref-2) included; Tang et al. 2023 (fMRI), Zhang et al. 2018 (motor imagery) and Caucheteux et al. 2022 (fMRI) excluded.
- Designs among the 21 prior studies (pattern match, unique studies): pooled without participant parameters 10; per-participant models 5; pooled with participant-specific parameters 4; single participant 1; unresolved 1. Usual design: pooled without participant parameters, 10 of 21.
- M06: recurrent layers named at least three times in the main text, 3 of 21 (pattern match, upper bound).
- M12: chance level, random baseline or permutation null, 10 of 21; spread over repeated training runs, 1 of 21 (pattern match).
- Same-group prior: [[8]](#ref-8) (Shapovalenko co-author, same data).
- Read at the matching passage: [[2]](#ref-2) (Tables 1-3, Sec. 2.2, 2.6), [[8]](#ref-8) (Sec. 7.2), [[4]](#ref-4) (Results), [[5]](#ref-5) (Abstract), [[3]](#ref-3) (Abstract), [[7]](#ref-7) [concurrent] (Sec. 7.1, Table 1), [[6]](#ref-6) (Abstract, Table 2).
- Known-item recall: 1.0 (2 of 2: the decoder the target cites and the same-group prior).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Auster, Q., Shapovalenko, K., Ma, C., Sun, D. “A Penny for Your Thoughts: Decoding Speech from Inexpensive Brain Signals.” *arXiv*, 2025. doi:[10.48550/arXiv.2511.04691](https://doi.org/10.48550/arXiv.2511.04691). arXiv:[2511.04691](https://arxiv.org/abs/2511.04691). Target. arXiv v1, 28 Oct 2025; Carnegie Mellon University course project (Fall 2023). [wiki: arxiv-2511.04691](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.04691/article.md)
2. <a id="ref-2"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior. arXiv v1 25 Aug 2022. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
3. <a id="ref-3"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
4. <a id="ref-4"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior. arXiv v1 (11 Dec 2024) titled "Decoding individual words from non-invasive brain recordings across 723 participants". [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
5. <a id="ref-5"></a>Fan, C., Zhang, S., Zhang, J., Pan, Z., Lv, Z. “SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG.” *arXiv*, 2025. arXiv:[2501.10402](https://arxiv.org/abs/2501.10402). Prior. arXiv v1 3 Jan 2025. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ssm2mel-state-space-model-to-reconstruct-mel-spectrogram-from-the-eeg) [wiki: arxiv-2501.10402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.10402/article.md) [wiki: arxiv-2501-10402-ssm2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-10402-ssm2mel/article.md)
6. <a id="ref-6"></a>Li, J., Song, Z., Wang, J., Zhang, M., Liu, H., Zhang, M., et al. “BrainECHO: Semantic Brain Signal Decoding through Vector-Quantized Spectrogram Reconstruction for Whisper-Enhanced Text Generation.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.142](https://doi.org/10.18653/v1/2025.findings-acl.142). arXiv:[2410.14971](https://arxiv.org/abs/2410.14971). Prior. arXiv v1 19 Oct 2024.
7. <a id="ref-7"></a>Klein, T., Minakowski, P., Sager, S., Schotthöfer, S. “Mitigating Subject Dependency in EEG Decoding with Subject-Specific Low-Rank Adapters.” *arXiv*, 2025. arXiv:[2510.08059](https://arxiv.org/abs/2510.08059). Concurrent. arXiv v1 9 Oct 2025. [concurrent] [wiki: arxiv-2510.08059](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.08059/article.md)
8. <a id="ref-8"></a>Chen, T. Y., Chen, Y., Soederhaell, P., Agrawal, S., Shapovalenko, K. “Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation.” *arXiv*, 2025. arXiv:[2501.04359](https://arxiv.org/abs/2501.04359). Prior, same group (Shapovalenko co-author). arXiv v1 8 Jan 2025; v2 29 Dec 2025. [wiki: arxiv-2501.04359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04359/article.md) [wiki: arxiv-2501-04359-augvae](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-04359-augvae/article.md)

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
- [`components/M03/perceived-speech-noninvasive-subject-specific-parameters.csv`](../../components/M03/perceived-speech-noninvasive-subject-specific-parameters.csv): M03 topic "perceived-speech-noninvasive-subject-specific-parameters", every candidate paper with its decision (1526 slot-filled, 340 pattern match, usual design in 10, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.
- [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../brain-to-text-decoding-a-non-invasive-approach-via-typing/) (2025). Executed typing as the decoded action was ahead for MEG/EEG in 2025; keystroke-locked decoding and an n-gram LM are standard, and decoding needs known keystroke times.
- [Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer](../decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer/) (2025). On the 2020 BCI Competition imagined-word set, 54.8% trails earlier per-subject results (66.93%, 82.6%); the brain-region grouping is not shown to help; the word cue is uncontrolled.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
