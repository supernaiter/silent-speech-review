# Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding

Feghhi, Kaasyap, Hadidi, Kao. NeurIPS 2025 (first public July 2025). [doi:10.52202/085713-3112](https://doi.org/10.52202/085713-3112) [arXiv:2507.02800](https://arxiv.org/abs/2507.02800)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted sentences (benchmark data) | Cued speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Phoneme CTC | Text-derived labels |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Time masking, 20 spans per trial; one-step pseudo-label adaptation | No time masking, of 5 | 4 of 5 | ▲ Ahead (Causal single model 8.54% (v1) vs 11.12% for the authors' causal GRU retrain, 10 seeds each; masking carries the gain.) |
| M04 Use-time act | Attempted speech | Cued attempted speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Two 64-channel arrays, area 6v | Intracortical arrays |  | ● Standard (Unchanged.) |
| M06 Decoding | Causal Transformer, 100 ms patches, 9.4M parameters | GRU encoder, of 5 | 5 of 5 | ▲ Ahead (First Transformer encoder on the benchmark to match the GRU; accuracy level with a masked GRU.) |
| M07 Runtime aids | 3-gram; 5-gram + OPT 6.7B; Llama 3.1 8B merger | n-gram LM, LLM rescoring or merging |  | ● Standard (Benchmark decoder; merger as in the winning entry.) |
| M08 Output | Sentence text, revisable beam | Text output |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Confirmation step |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None | Correction loop |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | Benchmark labels | Cued sentence text |  | ● Standard (Unchanged.) |
| M12 Evaluation | Hidden-label holdout; 10 seeds | Held-out test sentences |  | ● Standard (Held-out days: 4 seeds, no test.) |
| M13 Hardware & limits | 9.4M-parameter network; 3-gram LM about 60 GB | Laboratory GPU and CPU |  | ● Standard (Network cost cut; language model dominates.) |

</details>

## Verdict

At first public the causal time-masked Transformer [[1]](#ref-1) scored 8.54% WER on the Brain-to-Text '24 holdout with the benchmark's 5-gram plus OPT decoder (10-seed mean; 8.18% in v2), level with the best earlier single models, bidirectional GRUs at 8.00% (one run) [[2]](#ref-2) and 8.06% [[3]](#ref-3) (no significant difference, Sec. 4.2), and 2.58 points under the authors' causal GRU retrain<!--calc-->; today the best single model is the [concurrent] BIT, non-causal and pretrained on other recordings, at 6.35% [[4]](#ref-4) (7.877% rerun [[5]](#ref-5)), the best causal one 8.08% with another decoder ([later] [[6]](#ref-6)). The gain comes from training-time masking (M03), ahead on the causal condition: none of the 5 earlier benchmark decoders masks contiguous time spans (Appendix). The causal Transformer (M06) is ahead as the first Transformer encoder to match the GRU here (Appendix), adding a smaller network, not accuracy. DietCORP is argued to be cheaper than CORP [[7]](#ref-7) (Sec. 3.7) but is tested only against no adaptation, offline, on one participant. The "real-time" wording rests on offline replay: no result is closed-loop, and the pseudo-labels need a 3-gram model the authors concede takes about 60 GB (Sec. 5).

## Against the field, component by component

### M03 Training and adaptation: time masking and one-step pseudo-label adaptation

**Usual approach:** 4 of the 5 earlier Brain-to-Text '24 decoders use only the baseline's noise and shift augmentation [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[3]](#ref-3); the fifth masks random input elements [[2]](#ref-2); none masks time spans (Appendix). The paper masks an expected 53.44% of patches. Across days, 29 of 37 earlier online implanted BCIs use supervised recalibration or describe no other scheme (Appendix); DietCORP takes one step per trial on language-model pseudo-labels.
**State of the art:** causal single model, 8.08% with the LightBeam decoder, the same group's [later] masked Transformer (2026) [[6]](#ref-6); with the benchmark decoder no later causal single model is below the paper's v2 8.18%.

Both sides train on the same sentences (8,770 in v1). On the 3-gram test set (v1), masking takes the causal GRU from 15.20% to 12.46%, the Transformer adds a non-significant step to 12.27%: masking carries 2.74 of 2.98 points<!--calc-->. The authors rule out longer training: the unmasked Transformer at 250 epochs reaches 20.17% validation WER against 17.15% (Sec. 4.4). The 2.58-point lead over 11.12% is about 15 times the standard error of the difference<!--calc-->, and the authors report p < 0.001 (v1 Sec. 5.2): ahead by result on a matched causal condition. Single temporal masks in ECoG decoders precede it (Sec. 2).

The evidence for DietCORP is thinner. DietCORP takes one step on 64 masked copies where CORP mixes stored data over up to 200 steps (Sec. 3.7). Over five held-out days WER rises from 22.74% to 32.58% without it and from 21.24% to 22.97% with it (v2 Fig. 2A, 4 seeds), a large effect. Of 4 earlier online BCIs recalibrating from use, only CORP uses language-model pseudo-labels; the speech one fine-tunes on user-confirmed sentences [[11]](#ref-11) (Appendix). DietCORP is run against neither (Sec. 4.3); its days 7 to 30 after training (Fig. 2A) are offline speech replay, CORP's 403 days online handwriting [[7]](#ref-7).

### M06 Decoding: causal Transformer on non-overlapping patches

**Usual approach:** a GRU encoder, 5 of 5 earlier benchmark decoders; 2 tried Transformers and dropped them, one at 39.58% PER against 16.63% for its GRU [[3]](#ref-3), the organisers seeing no benefit [[2]](#ref-2) (Appendix).
**State of the art:** 8.08% with the LightBeam decoder, the same group's [later] causal masked Transformer (2026) [[6]](#ref-6).

Against a masked GRU trained as long it scores 17.15% (10 seeds) against 17.85% (4 seeds) validation WER, untested (Table 4), and is level on test in v1 (12.27% against 12.46%). What it adds is cost: 9.4M against 56.7M parameters, 2.66 against 5.55 GiB (Table 2). Verdict: ahead, a first demonstration that a Transformer encoder reaches GRU accuracy here (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences (benchmark data) | Cued speech | – | standard |
| M02 Training-only supervision | Phoneme CTC | Text-derived labels | – | standard |
| M03 Training and adaptation | Time masking, 20 spans per trial; one-step pseudo-label adaptation | No time masking, of 5 (4) | 8.08% causal single model, LightBeam decoder [[6]](#ref-6) | ahead |
| M04 Use-time action | Attempted speech | Cued attempted speech | – | standard |
| M05 Sensors | Two 64-channel arrays, area 6v | Intracortical arrays | – | standard |
| M06 Processing and decoding | Causal Transformer, 100 ms patches, 9.4M parameters | GRU encoder, of 5 (5) | 8.08% causal, LightBeam decoder [[6]](#ref-6) | ahead |
| M07 Lexicon and LM | 3-gram; 5-gram + OPT 6.7B; Llama 3.1 8B merger | n-gram LM, LLM rescoring or merging | 5.01% '24, noncausal encoder, LightBeam decoder, 10-seed merger [[6]](#ref-6) | standard |
| M08 Output | Sentence text, revisable beam | Text output | – | standard |
| M09 Confirmation | None | Confirmation step | – | not applicable |
| M10 Correction | None | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark labels | Cued sentence text | – | standard |
| M12 Evaluation | Hidden-label holdout; 10 seeds | Held-out test sentences | – | standard |
| M13 Device and cost | 9.4M-parameter network; 3-gram LM about 60 GB | Laboratory GPU and CPU | – | standard |

## Where the claims outrun the evidence

- The abstract places the held-out-day results "in a real-time decoding setting"; they are offline replays with a causal model, with no closed-loop run (Sec. 4.3), and beam-search times exclude logit generation (App. H).
- Sec. 3.7 says pseudo-labelling adds no cost; its 3-gram needs about 60 GB of CPU memory, which the authors concede hampers local devices (Sec. 5); the 1.33 GiB adaptation figure leaves it out (Table 3).
- The cost advantage over CORP is argued (Sec. 3.7) and "expected" (v1 Sec. 5.4), not measured.

## What the field needs next

1. M03: DietCORP against CORP and confirmed-sentence fine-tuning [[11]](#ref-11) on the same held-out days, with a device-sized language model.
2. M06: end-to-end latency and memory, language model included.
3. M03: an unmasked control on a second participant; the masked Transformer on Brain-to-Text '25 has none [[6]](#ref-6).

## Questions for the authors

- Which numbers are final: v1's 8.54%, 12.9M parameters and 600 training epochs, or v2's 8.18%, 9.4M and 250, and what changed?
- BIT [[4]](#ref-4) cites this paper at 7.98%; which run is that? If it is one submitted run, the paper was level with or ahead of the 8.00% one-run entry.
- Blocks of 20-50 sentences are z-scored on their own statistics (Sec. 3.1); how much does that adapt the no-adaptation baseline?
- What does DietCORP give with greedy pseudo-labels and no n-gram model?

## Appendix: literature search

**M03, brain-to-text-benchmark-time-masking.** Inclusion rule: sentence decoders from intracortical recordings scored on the Brain-to-Text '24 or '25 hidden-label holdouts, or the benchmark baseline, first public before 2025-01 (target first public 2025-07; [concurrent] 2025-01 to 2026-01); reviews, non-invasive, synthesis-only and analysis papers excluded, and competition descriptions except for decoders they train and score themselves (the organisers' 8.00% model [[2]](#ref-2)); versions counted once. Counts: 1,526 slot-filled (unique studies); 14 keyword matches (unique studies); 74 candidate records, each with a decision, including every decoder the target cites<!--calc-->. Population: 5 prior decoders [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[3]](#ref-3), [[2]](#ref-2); [[11]](#ref-11) excluded (no holdout score). Usual design: no time masking, 4 of 5 (confirmed); speckled masking 1 of 5; contiguous time masks 0 of 5. Read: [[2]](#ref-2) Sec. 2.3, [[3]](#ref-3) Table 1 (prior); [[6]](#ref-6) Table 2 ([later]); [[4]](#ref-4) Sec. 5.1 ([concurrent]). Known-item recall 1.0 (5 benchmark decoders cited by the target).

**M03, implanted-bci-cross-day-recalibration.** Inclusion rule: primary reports of implanted BCIs used online by people with paralysis for communication or computer control, same window; offline decoding, neuroscience, hardware, reviews and non-human studies excluded; versions merged. Counts: 1,526 slot-filled; 323 keyword matches (unique titles). Prior with text 37: supervised per session or not stated 29 (keyword matches); recalibration from use 4 ([[12]](#ref-12), [[13]](#ref-13), [[7]](#ref-7), [[11]](#ref-11)); fixed decoder 4 (including [[14]](#ref-14), [[15]](#ref-15)); language-model pseudo-labels without user confirmation 1 (handwriting); 7 without source text unclassified. Known-item recall 1.0 (4 implanted BCIs cited by the target).

**M06, brain-to-text-benchmark-encoder-architecture.** Inclusion rule and population as for the first M03 topic. Counts: 7,345 slot-filled; 14 keyword matches (unique studies). Usual design: GRU encoder, 5 of 5 (confirmed); Transformer tried and dropped 2 of 5. Read: [[2]](#ref-2) Sec. 6, [[3]](#ref-3) App. A.5 (prior); [[6]](#ref-6) Table 2 ([later]). Known-item recall 1.0 (5 cited decoders).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38, 103247-103272. doi:[10.52202/085713-3112](https://doi.org/10.52202/085713-3112). arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). arXiv v2 (2025-11-02); v1 (2025-07-03) gives the first-public numbers [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
2. <a id="ref-2"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
3. <a id="ref-3"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-text decoding with context-aware neural representations and large language models.” *arXiv*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
4. <a id="ref-4"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). arXiv v5; v1 (2025-11) titled "Decoding inner speech with an end-to-end brain-to-text neural interface" [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
5. <a id="ref-5"></a>Zhang, X., He, L., Zhang, Y., Ma, Y., Mesgarani, N. “MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding.” *arXiv preprint*, 2026. arXiv:[2611.29457](https://arxiv.org/abs/2611.29457). arXiv v1 [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mas-bit-a-multi-agent-system-for-end-to-end-brain-to-text-decoding)
6. <a id="ref-6"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An accurate and memory-efficient CTC decoder for speech neuroprostheses.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [later] [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md) [wiki: arxiv-2603.14002-lightbeam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002-lightbeam/article.md) [wiki: isca-feghhi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feghhi26_interspeech/article.md)
7. <a id="ref-7"></a>Fan, C., Hahn, N., Kamdar, F., Avansino, D., Wilson, G. H., Hochberg, L., et al. “Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication.” *Advances in Neural Information Processing Systems*, 2023, 36, 42258-42270. doi:[10.52202/075280-1831](https://doi.org/10.52202/075280-1831). arXiv:[2311.03611](https://arxiv.org/abs/2311.03611). [wiki: arxiv-2311.03611](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.03611/article.md) [wiki: pmc-11086983-plugplay](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11086983-plugplay/article.md) [wiki: pmc-pmc11086983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11086983/article.md)
8. <a id="ref-8"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
9. <a id="ref-9"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
10. <a id="ref-10"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A cross-modal approach to silent speech with LLM-enhanced recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
11. <a id="ref-11"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
12. <a id="ref-12"></a>Jarosiewicz, B., Sarma, A. A., Saab, J., Franco, B., Cash, S. S., Eskandar, E. N., et al. “Retrospectively supervised click decoder calibration for self-calibrating point-and-click brain–computer interfaces.” *Journal of Physiology-Paris*, 2016, 110(4), 382-391. doi:[10.1016/j.jphysparis.2017.03.001](https://doi.org/10.1016/j.jphysparis.2017.03.001). [wiki: pmc-5591042-clickcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5591042-clickcal/article.md)
13. <a id="ref-13"></a>Wilson, G. H., Willett, F. R., Stein, E. A., Kamdar, F., Avansino, D. T., Hochberg, L. R., et al. “Long-term unsupervised recalibration of cursor BCIs.” *bioRxiv*, 2023. doi:[10.1101/2023.02.03.527022](https://doi.org/10.1101/2023.02.03.527022). [wiki: pmc-9915729-cursorrecal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9915729-cursorrecal/article.md)
14. <a id="ref-14"></a>Oxley, T. J., Yoo, P. E., Rind, G. S., Ronayne, S. M., Lee, C. M. S., Bird, C., et al. “Motor neuroprosthesis implanted with neurointerventional surgery improves capacity for activities of daily living tasks in severe paralysis: first in-human experience.” *Journal of NeuroInterventional Surgery*, 2021, 13(2), 102-108. doi:[10.1136/neurintsurg-2020-016862](https://doi.org/10.1136/neurintsurg-2020-016862). [wiki: pmc-7848062-neurointerv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7848062-neurointerv/article.md)
15. <a id="ref-15"></a>Candrea, D. N., Shah, S., Luo, S., Angrick, M., Rabbani, Q., Coogan, C., et al. “A click-based electrocorticographic brain-computer interface enables long-term high-performance switch scan spelling.” *Communications Medicine*, 2024, 4(1), 207. doi:[10.1038/s43856-024-00635-3](https://doi.org/10.1038/s43856-024-00635-3). [wiki: pmc-10571601-clickecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10571601-clickecog/article.md)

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
- [`components/M03/brain-to-text-benchmark-time-masking.csv`](../../components/M03/brain-to-text-benchmark-time-masking.csv): M03 topic "brain-to-text-benchmark-time-masking", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M03/implanted-bci-cross-day-recalibration.csv`](../../components/M03/implanted-bci-cross-day-recalibration.csv): M03 topic "implanted-bci-cross-day-recalibration", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/brain-to-text-benchmark-encoder-architecture.csv`](../../components/M06/brain-to-text-benchmark-encoder-architecture.csv): M06 topic "brain-to-text-benchmark-encoder-architecture", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
