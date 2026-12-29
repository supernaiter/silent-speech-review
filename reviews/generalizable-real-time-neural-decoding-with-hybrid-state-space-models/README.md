# Generalizable, real-time neural decoding with hybrid state-space models

Ryoo, Krishna, Mao, Azabou, Dyer, Perich, Lajoie. NeurIPS 2025. [arXiv:2506.05320](https://arxiv.org/abs/2506.05320)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted sentences (T12, 24 sessions) | Cued attempted sentences |  | ● Standard (Public recordings.) |
| M02 Teacher signal | Phoneme CTC labels | Phoneme CTC labels |  | ● Standard (From sentence text.) |
| M03 Train / calibrate | Spike-count reconstruction phase, then CTC; same participant only | Supervised training on the participant's sentences, of 4 prior | 4 of 8,995 | ● Standard (No single-phase result; robust without noise augmentation.) |
| M04 Use-time act | Attempted speech | Attempted speech |  | ● Standard (Same task as the source study.) |
| M05 Sensing | Four 64-channel arrays; spike counts (v1), plus spike band power (v2) | Threshold crossings plus spike band power |  | ● Standard (Fewer input features in v1.) |
| M06 Decoding | Per-bin attention tokenizer feeding a causal GRU | GRU over overlapping windows, of 4 prior | 4 of 8,995 | ● Standard (Gain shown only against an in-house GRU.) |
| M07 Runtime aids | None (phoneme output scored) | n-gram decoding with language-model rescoring |  | – Not applicable (Phoneme-level study.) |
| M08 Output | Phoneme sequence | Phoneme sequence scored before the language model, then sentence text |  | ● Standard (PER only.) |
| M09 Confirmation | None (offline) | Confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Benchmark labels; evaluation split not stated | Benchmark validation or holdout split |  | ✕ Not reported (Split, sentence count and days not given.) |
| M12 Evaluation | Mean of 3 seeds, SD below 0.1% (v2); baselines untuned | Mean over seeds |  | ● Standard (Only POSSM's schedule swept; no test for speech.) |
| M13 Hardware & limits | 32M parameters (causal); latency measured on reaching only | Parameter counts, rarely latency |  | ● Standard (No speech latency.) |

</details>

## Verdict

At first public (June 2025) the causal POSSM decoder [[1]](#ref-1) reached 27.32% phoneme error on T12 attempted speech from threshold-crossing counts alone, a condition with no earlier phoneme error figure; with both feature types the same 2023 causal GRU gave 19.7% online and 17.0% offline on test sentences near the training data [[2]](#ref-2), and POSSM (v2) gives 19.80%, 2.8 points behind the offline figure<!--calc-->, while the best now is the [concurrent] BIT at 14.39%, bidirectional and pretrained on other humans and monkeys [[3]](#ref-3). This review judges the speech decoder; generalization and latency are tested on reaching and handwriting (Sec. 3.1, 3.2). The encoder (M06) is standard: none of the 4 earlier decoders on these recordings uses a per-bin attention tokenizer or a state-space backbone (Appendix), but its only measured gain is over an in-house GRU that scores 21.74% with both feature types, 4.74 points above the 2023 offline figure<!--calc-->. Training (M03) is standard: the reconstruction phase has no single-phase control. The strongest overreach is the abstract's "In all of these tasks" POSSM is "comparable to state-of-the-art Transformers, at a fraction of the inference cost": for speech no Transformer is run and no inference time is given (Sec. 3.3, App. B.5), and the best Transformer encoder on these recordings is 5.41 points lower [[3]](#ref-3)<!--calc-->.

## Against the field, component by component

### M06 Processing and decoding: per-bin attention tokenizer feeding a GRU

**Usual approach:** a GRU over overlapping windows of binned features, 4 of 4 earlier decoders on the T12 recordings [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6); one dropped a Transformer at 39.58% against 16.63% PER [[6]](#ref-6); none uses a per-bin attention tokenizer or a state-space backbone (Appendix). POSSM attends within each 20 ms bin instead (App. B.5).
**State of the art:** the [concurrent] BIT (2025), 14.39% validation PER, bidirectional Transformer, both feature types [[3]](#ref-3); POSSM's best bidirectional figure (spike counts) is 25.80% (Table 7).

The in-house lead is consistent: 2.74 points causal, 2.06 bidirectional, 1.94 with both feature types<!--calc-->, means of 3 seeds with SDs below 0.1% (v2, Tables 3, 7). It is a lead over a retrain, not the field's GRU: the [concurrent] BIT reports the benchmark RNN at 18.67% validation PER [[3]](#ref-3), below POSSM's 19.80%. With thresholded spikes alone BIT's bidirectional encoder reaches 21.35% in an ablation that matches, we infer, its unpretrained variant [[3]](#ref-3), 4.45 points below POSSM-BiGRU<!--calc-->. The backbone is a GRU: POSSM's Mamba and S4D baselines trail it (32.19%, 35.99%, Table 3), whereas a tuned deep state-space model matched the GRU's phoneme error in the [concurrent] benchmark report [[7]](#ref-7). It saves size, 32M against 55M parameters (App. B.5); the [concurrent] causal Transformer needs 9.4M [[8]](#ref-8). Verdict: standard; the front end is new (Appendix), but nothing places it above a tuned GRU (Table 3).

### M03 Training and adaptation: reconstruction phase and noise augmentation

**Usual approach:** 4 of 4 earlier decoders train the encoder only on the participant's own labelled sentences with noise augmentation [[2]](#ref-2), [[6]](#ref-6), one with supervised pre-training [[5]](#ref-5); none uses a reconstruction phase or other recordings (Appendix). POSSM adds spike-count reconstruction on the same recordings; its monkey pretraining is used for handwriting, not speech (Sec. 3.3).
**State of the art:** in the [concurrent] BIT (2025), pretraining on other humans gives 15.95% and adding monkeys 14.39% [[3]](#ref-3), a 1.56-point gain<!--calc-->.

The two-phase procedure "yielded the best results" (Sec. 3.3), with no single-phase number. Without noise the GRU falls to 39.16%, POSSM only to 29.70% (Table 3), a large effect; tokenizer and reconstruction phase are not separated. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences (T12, 24 sessions) | Cued attempted sentences | – | standard |
| M02 Training-only supervision | Phoneme CTC labels | Phoneme CTC labels | – | standard |
| M03 Training and adaptation | Spike-count reconstruction phase, then CTC; same participant only | Supervised training on the participant's sentences, of 4 prior (4) | BIT, pretrained on human and monkey recordings, 14.39% PER [[3]](#ref-3) | standard |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | Four 64-channel arrays; spike counts (v1), plus spike band power (v2) | Threshold crossings plus spike band power | – | standard |
| M06 Processing and decoding | Per-bin attention tokenizer feeding a causal GRU | GRU over overlapping windows, of 4 prior (4) | BIT, bidirectional Transformer, 14.39% PER [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None (phoneme output scored) | n-gram decoding with language-model rescoring | – | not applicable |
| M08 Output | Phoneme sequence | Phoneme sequence scored before the language model, then sentence text | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark labels; evaluation split not stated | Benchmark validation or holdout split | – | not reported |
| M12 Evaluation | Mean of 3 seeds, SD below 0.1% (v2); baselines untuned | Mean over seeds | – | standard |
| M13 Device and cost | 32M parameters (causal); latency measured on reaching only | Parameter counts, rarely latency | – | standard |

## Where the claims outrun the evidence

- "POSSM achieved a significant improvement over all other baselines" (Sec. 3.3) has no test for speech; the SDs (Table 3) make the in-house ranking safe, but only POSSM's learning-rate schedule was tuned (App. C.3) and the GRU retrain underperforms published figures, so no lead over the field follows.
- The cross-species claim, qualified "to our knowledge" by the authors (Sec. 5), rests on handwriting classification: 97.37% against 95.82% from scratch, a 1.55-point gain<!--calc--> inside the session SD of 3.41 (Table 2), significant by paired test; no speech decoder is pretrained (Sec. 3.3). Its "state-of-the-art" rests on a PCA-KNN reimplementation at 81.36% (Table 2); the source reported 94.1% offline with another window and class set [[9]](#ref-9).
- The two-feature rows (19.80%) appear only in v2, called "preliminary" (Sec. 3.3); that threshold crossings alone decode worse was shown in 2023 (ED Fig. 5c) [[2]](#ref-2).

## What the field needs next

1. M06: POSSM against the published GRU, both feature types, on the benchmark holdout with word error.
2. M03: the causal speech encoder pretrained on other participants and monkeys, against BIT's 1.56-point gain [[3]](#ref-3)<!--calc-->, with a CTC-only control.

## Questions for the authors

- Which partition and sessions give the Table 3 phoneme error rates?
- Why does the retrained GRU with both feature types score 21.74% when the same architecture reported 17.0% offline and 19.7% online?

## Appendix: literature search

7,388 unique studies indexed. One population serves both topics: phoneme or sentence decoders trained and scored on the T12 attempted-speech recordings (Willett et al. 2023; Brain-to-Text '24 data). Counts: 29 keyword matches (unique studies); 33 further records found by the same terms in paper text; 77 candidate records (41 unique titles), each with a decision<!--calc-->. Included: 4 prior [[2]](#ref-2) (two records merged), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6); 3 [concurrent] [[7]](#ref-7), [[8]](#ref-8), [[3]](#ref-3); the target. Excluded: 44 records first public in 2026<!--calc-->, other participants, inner-speech-only and error-signal analyses, voice synthesis, lip reading, EEG, reviews. Chronology by first-public month: prior before 2024-12; [concurrent] 2024-12 to 2025-12. Designs are labelled per study from the passages read. Known-item recall: 1.0 (3 of 3 decoders the target cites).

**M06, intracortical-attempted-speech-phoneme-encoder.** Inclusion rule: the population above; design compared: encoder backbone (GRU, Transformer, state-space), causal or bidirectional, input front end (overlapping windows flattened into the recurrent input, or a per-bin attention tokenizer). Counts: 7,345 slot-filled unique studies; 29 keyword matches (unique studies). Among the 4 prior: GRU over overlapping windows 4 of 4 (confirmed); causal 1, bidirectional or not stated 3; Transformer tried and dropped 1; per-bin attention tokenizer 0 of 4; state-space backbone 0 of 4. Read: [[2]](#ref-2) Table 1 and ED Fig. 5c, [[6]](#ref-6) Tables 1 and 6, [[5]](#ref-5) Sec. 3.2, [[4]](#ref-4) Sec. 5 (prior); [[7]](#ref-7) Sec. 2.1 ([concurrent]); [[3]](#ref-3) Tables 3 and 4 ([concurrent], state of the art).

**M03, intracortical-attempted-speech-encoder-training.** Inclusion rule: the same population; design compared: supervised training on the participant's labelled sentences only, a self-supervised reconstruction phase on the same recordings, or pretraining on other participants or species; noise augmentation. Counts: 1,526 slot-filled unique studies; 29 keyword matches (unique studies). Among the 4 prior: supervised training on the participant's sentences only 4 of 4 (confirmed), including supervised pre-training of the feature extractor on the same sentences 1; reconstruction phase 0 of 4; other participants or species 0 of 4. Read: [[5]](#ref-5) Sec. 3.2, [[2]](#ref-2) Fig. 2, [[6]](#ref-6) App. A.6 (prior); [[3]](#ref-3) Table 4 ([concurrent], state of the art).

**Other slots.** M01, M02, M04, M05 and M07 to M13 carry no audit; their table rows give no count.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ryoo, A. H., Krishna, N. H., Mao, X., Azabou, M., Dyer, E. L., Perich, M. G., et al. “Generalizable, real-time neural decoding with hybrid state-space models.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38, 57572-57599. doi:[10.52202/085713-1725](https://doi.org/10.52202/085713-1725). arXiv:[2506.05320](https://arxiv.org/abs/2506.05320). arXiv v2 (2025-11-07); v1 (2025-06-05) gives the first-public numbers [wiki: arxiv-2506.05320](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.05320/article.md)
2. <a id="ref-2"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). bioRxiv preprint 2023-01 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
3. <a id="ref-3"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
4. <a id="ref-4"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A cross-modal approach to silent speech with LLM-enhanced recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
5. <a id="ref-5"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
6. <a id="ref-6"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-text decoding with context-aware neural representations and large language models.” *arXiv preprint*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
7. <a id="ref-7"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [concurrent] [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
8. <a id="ref-8"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38, 103247-103272. doi:[10.52202/085713-3112](https://doi.org/10.52202/085713-3112). arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
9. <a id="ref-9"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). bioRxiv preprint 2020-07 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md)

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
- [`components/M03/intracortical-attempted-speech-encoder-training.csv`](../../components/M03/intracortical-attempted-speech-encoder-training.csv): M03 topic "intracortical-attempted-speech-encoder-training", every candidate paper with its decision (1526 slot-filled, 29 pattern match, usual design in 4, 4 read in full)
- [`components/M06/intracortical-attempted-speech-phoneme-encoder.csv`](../../components/M06/intracortical-attempted-speech-phoneme-encoder.csv): M06 topic "intracortical-attempted-speech-phoneme-encoder", every candidate paper with its decision (7345 slot-filled, 29 pattern match, usual design in 4, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
