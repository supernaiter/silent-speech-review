# Neural Spelling: A Spell-Based BCI System for Language Neural Decoding

Jiang X, Zhou J, Duan Y, Zhao Z, Chang Y-C, Do T, Lin C-T. IEEE Transactions on Biomedical Engineering, 2026. [doi:10.1109/TBME.2026.3691322](https://doi.org/10.1109/TBME.2026.3691322) · [arXiv:2501.17489](https://arxiv.org/abs/2501.17489)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued letter writing | Cued trials |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Pen trajectory, contrastive, training only | Kinematics recorded with EEG |  | ● Standard (Plus 5.87 points Top-1; kinematics recorded earlier.) |
| M03 Train / calibrate | Per participant | Within participant |  | ● Standard (Split not stated.) |
| M04 Use-time act | 26 written letters, random order | Partial letter set, of 4 | 2 of 4 | ● Standard (All 26 letters and random order existed; below the earlier best.) |
| M05 Sensing | 64-channel EEG | Scalp EEG |  | ● Standard (Unchanged.) |
| M06 Decoding | CNN plus trajectory contrastive loss | Network on EEG |  | ● Standard (Unchanged CNN; gain comes from the training-only trajectory.) |
| M07 Runtime aids | BART fine-tuned on sampled confusions | Per-step probabilities to LM, of 6 examined | 6 of 6 | ● Standard (Gain unconfirmed; not compared with per-step coupling.) |
| M08 Output | Sentence text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | None |  | – Not applicable (Offline, as the authors state.) |
| M10 Correction | Offline | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Cued letter; story text | Cue as label |  | ● Standard (Unchanged.) |
| M12 Evaluation | Simulated letter strings | Decoded recordings, of 6 examined | 6 of 6 | ▼ Behind (Undoes the sentence claim.) |
| M13 Hardware & limits | Offline, cost not given | Offline |  | ● Standard (Not part of the claims.) |

</details>

## Verdict

At first public (January 2025) its 33.10% Top-1 over 26 letters written with a stylus in random order [[1]](#ref-1) was below the prior 44.04% for 26 air-written letters [[2]](#ref-2) (31 vs 64 channels, 10 vs 28 participants, 10-fold vs unstated split); no later executed-writing result exists, and higher 26-letter numbers come from imagery, 95.2% [[3]](#ref-3) and [later] 89.83% with each letter recorded as one continuous run [[4]](#ref-4). The recording protocol (M04) is standard: executed writing of all 26 letters [[2]](#ref-2) and random order [[5]](#ref-5) both existed, and the claim to be first with all 26 letters is wrong. The training-only pen trajectory (M02) is standard, after kinematics recorded for letter decoding [[5]](#ref-5), and adds 5.87 Top-1 points (Table II).<!--calc--> The language stage (M07) is standard: a fine-tuned BART rewrites a sampled letter string, where 6 of 6 earlier decoders examined pass per-step probabilities (Appendix). The evaluation (M12) is behind and undoes the sentence claim: CER 38.94% and WER 46.68% come from letter strings sampled from averaged confusions (§IV-A2b), not from sentences anyone wrote. The letter result rests on prefrontal gamma power during overt writing without muscle controls (§V-D), locked to pen-down, where eye and shoulder movement carry letter information [concurrent] [[6]](#ref-6).

## Against the field, component by component

### M04 Task and paradigm: all 26 letters, written in random order

**Usual approach:** A handwritten partial letter set, 2 of 4 earlier scalp EEG letter decoders (Appendix): "HELLO, WORLD!" [[7]](#ref-7) or ten shuffled letters [[5]](#ref-5); of the full-alphabet two, one air-writes 100 sets of 26 prompted letters [[2]](#ref-2), one imagines them [[3]](#ref-3). Here 28 participants write 26 letters with a stylus, 25 times each, in an order randomized per participant (§V-A, V-C).

**State of the art:** 44.04% over 26 air-written letters, 10-fold (2023) [[2]](#ref-2); with imagery, 95.2% (2021) [[3]](#ref-3) and, [later] (2025), about 20% in random order, chance 3.85% [[8]](#ref-8).

Standard: executed writing of all 26 letters existed [[2]](#ref-2), shuffled letter order is routine [[5]](#ref-5), and the result is below the earlier 44.04%.

### M07 Language model: a fine-tuned corrector fed sampled letters

**Usual approach:** Per-step decoder probabilities into the language model, 6 of 6 earlier decoders examined (Appendix): Bayesian fusion [[9]](#ref-9), 4-gram beam search [[10]](#ref-10), GPT-2 rescoring [[11]](#ref-11), the same group's sEEG decoder [[12]](#ref-12). Here BART is fine-tuned on text with characters swapped for Top-K confusions, noise rising by stage (§IV-A2c-d).

**State of the art:** On decoded intracortical handwriting, an offline bigram model gives 0.89% CER and 3.4% WER (2021) [[13]](#ref-13); no scalp EEG letter decoder has one.

The curriculum gain (BART-large WER 53.54% to 46.68%, Table III) rests on rows that Table IV repeats under the space ablation, so it is unconfirmed. It departs from all 6 examined decoders (Appendix) but is never compared with per-step coupling or tested on decoded sentences, and discards per-letter confidence: standard, not supported well enough to call.

### M12 Evaluation: sentences that were never decoded

**Usual approach:** Error rates on sentences decoded from recordings of those sentences, 6 of 6 earlier decoders examined (Appendix), e.g. copy typing [[13]](#ref-13). Here each letter of 1,320 test story plots (§V-F1) is sampled from that letter's averaged Top-K distribution (Eq. 6).

**State of the art:** Sentences spelled in real time from ECoG reach a median 6.13% CER (2022) [[11]](#ref-11); the paper's 38.94% is not comparable, as no sentence was written.

Behind against the best comparable work [[11]](#ref-11) [[13]](#ref-13) (6 earlier works meet the condition). Averaging each letter's samples drops trial variation, and participant differences if pooled (Eq. 6), so the tables measure a language model's tolerance to a fixed confusion matrix, not "accurate sentence reconstruction across users" (Abstract). The fine-tuning corpus is not named and all 1,320 stories are test items (§V-F1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued letter writing | Cued trials | – | standard |
| M02 Training-only supervision | Pen trajectory, contrastive, training only | Kinematics recorded with EEG | – | standard |
| M03 Training and adaptation | Per participant | Within participant | – | standard |
| M04 Use-time action | 26 written letters, random order | Partial letter set, of 4 (2) | – | standard |
| M05 Sensors | 64-channel EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | CNN plus trajectory contrastive loss | Network on EEG | – | standard |
| M07 Lexicon and LM | BART fine-tuned on sampled confusions | Per-step probabilities to LM, of 6 examined (6) | – | standard |
| M08 Output | Sentence text | Text | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Cued letter; story text | Cue as label | – | standard |
| M12 Evaluation | Simulated letter strings | Decoded recordings, of 6 examined (6) | – | behind |
| M13 Device and cost | Offline, cost not given | Offline | – | standard |

## Where the claims outrun the evidence

- The claim to be "the first to collect and analyze" EEG handwriting of all 26 letters (§I) is contradicted by its own citation [[2]](#ref-2) (Appendix).
- The Abstract names EEGNet and CNN-RNN baselines, which Table II does not contain (§V-E1).
- Gamma (30-70 Hz) and prefrontal electrodes carry the accuracy (§V-E2), with only ocular components removed (§V-D); with onset known, five frontal and temporal electrodes reach about 24% on NeuroAiR's data and one eye component 85.6% on Pei and Ouyang's task [concurrent] [[6]](#ref-6).
- Epochs start 1 s before pen-down (§V-D) and may hold the end of the 2000 ms letter cue (§V-C) and the eye movements it draws; letter identity is visible in EEG while a letter is viewed [[14]](#ref-14).
- Tables III and IV give identical BART-large rows for curriculum and spaces off/on (§V-F2, §V-G2), Table V's default BART-base row repeats one of them, and default BART-base WER reads 113.22% (Table III), 76.22% (Table IV) and 53.54% (Table V).

## What the field needs next

- M12: decode sentences participants write, with fine-tuning text held apart, and report CER and WER per participant.
- M04: separate cue from movement, control muscle and eye activity, then test imagery, as the authors plan (§IX).
- M07: feed the corrector per-letter probabilities and compare it with n-gram beam search on the same decoded strings.

## Questions for the authors

- How were each participant's 650 trials split, with how many folds and seeds?
- Which texts fine-tuned BART, and how were they kept apart from the 1,320 test stories?
- Was the cue on screen in the second before pen-down, and what accuracy remains after pen-down alone?
- Is Eq. 6 averaged per participant or pooled, and what is the unit of the paired tests "across subject-sessions" (§V-E1)?

## Appendix: literature search

Dating: target first public 2025-01 (arXiv 2501.17489 v1); prior before 2024-07, [concurrent] 2024-07 to 2025-07, [later] after 2025-07.

**M04, eeg-handwritten-letter-paradigm.** Inclusion rule: decoders that classify letters or characters from scalp EEG while a person writes them (tablet, paper or air) or imagines them, first public before 2024-07; design compared: the letter set and the class order during recording. Intracortical and ECoG handwriting decoders, speech imagery of letters, perception of displayed letters, fMRI, data sets without a decoder and reviews are excluded; versions count once. Counts: 5,595 slot-filled (unique studies); pattern match 38 unique studies plus 17 further records with main-text matches only, each with a decision; 4 decoders added from the target's references or by citation search. Population: 4 prior decoders [[7]](#ref-7) [[5]](#ref-5) [[2]](#ref-2) [[3]](#ref-3); [concurrent] [[6]](#ref-6); [later] [[8]](#ref-8) [[4]](#ref-4) and two further 2025-2026 studies. Usual design: a handwritten partial letter set, 2 of 4 (confirmed); all 26 letters 2 of 4 (one executed air-writing, one imagery); random order stated 1 of 4. Read: [[2]](#ref-2) §II-A and Abstract (prior), [[5]](#ref-5) Experimental Paradigm, [[7]](#ref-7) and [[3]](#ref-3) Abstracts (prior). Known-item recall: 1.0 (3 of 3 seeds).

**M07, neural-spelling-sentence-language-correction.** Inclusion rule: neural decoders (intracortical, ECoG, sEEG, scalp EEG, MEG) that decode letter, character or syllable sequences and turn them into sentences with a language model, first public before 2024-07; design compared: per-step probabilities into beam search, fusion or rescoring, versus a generative model fine-tuned on synthetic decoder errors. Selection interfaces with word completion only, word- or phoneme-level speech decoders, non-neural signals, reviews and data sets are excluded; versions count once. Counts: 119 slot-filled (unique studies); pattern match 159 unique studies, each with a decision. Population: 6 prior decoders [[9]](#ref-9) [[10]](#ref-10) [[13]](#ref-13) [[11]](#ref-11) [[15]](#ref-15) [[12]](#ref-12). Usual design: per-step probabilities into the language model, 6 of 6 (confirmed); fine-tuned generative corrector, 0 of 6. Read: each at the passage stating the coupling (prior); [[13]](#ref-13) Results (state of the art). Known-item recall: 1.0 (2 of 2 seeds).

**M12, neural-spelling-sentence-evaluation-source.** Inclusion rule: the M07 population; design compared: sentence error rates on sequences decoded from recordings of the sentences, versus strings simulated from confusion statistics. Counts: as M07 (119 slot-filled; pattern match 159 unique studies). Usual design: decoded from recordings, 6 of 6 (confirmed). Read: [[13]](#ref-13) Results, [[9]](#ref-9) Abstract, [[15]](#ref-15) Fig. 2, [[12]](#ref-12) Abstract, [[14]](#ref-14) Abstract (prior); [[11]](#ref-11) Abstract (state of the art). Known-item recall: 1.0 (2 of 2 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jiang, X., Zhou, J., Duan, Y., Zhao, Z., Chang, Y., Do, T., et al. “Neural Spelling: A Spell-Based BCI System for Language Neural Decoding.” *IEEE Transactions on Biomedical Engineering*, 2026. doi:[10.1109/TBME.2026.3691322](https://doi.org/10.1109/TBME.2026.3691322). arXiv:[2501.17489](https://arxiv.org/abs/2501.17489). First public as arXiv 2501.17489 v1 (2025-01-29) [wiki: doi-10.1109-tbme.2026.3691322](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tbme.2026.3691322/article.md)
2. <a id="ref-2"></a>Tripathi, A., Gupta, A., Prathosh, A. P., Muthukrishnan, S. P., Kumar, L. “NeuroAiR: Deep Learning Framework for Airwriting Recognition From Scalp-Recorded Neural Signals.” *IEEE Transactions on Instrumentation and Measurement*, 2024, 73, 1-13. doi:[10.1109/TIM.2024.3381720](https://doi.org/10.1109/TIM.2024.3381720). arXiv:[2308.03555](https://arxiv.org/abs/2308.03555). First public as arXiv 2308.03555 v1 (2023-08)
3. <a id="ref-3"></a>Ullah, S., Halim, Z. “Imagined character recognition through EEG signals using deep convolutional neural network.” *Medical & Biological Engineering & Computing*, 2021, 59(5), 1167-1183. doi:[10.1007/s11517-021-02368-0](https://doi.org/10.1007/s11517-021-02368-0).
4. <a id="ref-4"></a>Sen, O., Soni, R., Virmani, D., Parekh, A., Lehman, P., Jena, S., et al. “A low-latency neural inference framework for real-time handwriting recognition from EEG signals on an edge device.” *Scientific Reports*, 2025, 15, 41040. doi:[10.1038/s41598-025-24972-y](https://doi.org/10.1038/s41598-025-24972-y). arXiv:[2510.19832](https://arxiv.org/abs/2510.19832). First public as arXiv 2510.19832 v1 (2025-10-07) [later] [wiki: doi-10.1038-s41598-025-24972-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-24972-y/article.md) [wiki: arxiv-2510.19832](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.19832/article.md) [wiki: pmc-12635066-eeg-handwrite](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-eeg-handwrite/article.md) [wiki: pmc-12635066-eeghandw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-eeghandw/article.md) [wiki: pmc-12635066-lowlat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-lowlat/article.md)
5. <a id="ref-5"></a>Crell, M. R., Müller-Putz, G. R. “Handwritten character classification from EEG through continuous kinematic decoding.” *Computers in Biology and Medicine*, 2024, 182, 109132. doi:[10.1016/j.compbiomed.2024.109132](https://doi.org/10.1016/j.compbiomed.2024.109132). First public as bioRxiv 10.1101/2024.04.26.591369 (2024-04)
6. <a id="ref-6"></a>Ravishankar, S., Zajzon, N., de Sa, V. “Decoding Imagined Handwriting from EEG.” *arXiv preprint*, 2025. arXiv:[2503.11202](https://arxiv.org/abs/2503.11202). [concurrent]
7. <a id="ref-7"></a>Pei, L., Ouyang, G. “Online recognition of handwritten characters from scalp-recorded brain activities during handwriting.” *Journal of Neural Engineering*, 2021, 18(4), 046070. doi:[10.1088/1741-2552/ac01a0](https://doi.org/10.1088/1741-2552/ac01a0).
8. <a id="ref-8"></a>Yang, H., Ouyang, G. “Handwriting Imagery EEG Classification based on Convolutional Neural Networks.” *arXiv preprint*, 2025. arXiv:[2509.03111](https://arxiv.org/abs/2509.03111). [later] [wiki: arxiv-2509.03111](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.03111/article.md)
9. <a id="ref-9"></a>Oken, B. S., Orhan, U., Roark, B., Erdogmus, D., Fowler, A., Mooney, A., et al. “Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome.” *Neurorehabilitation and Neural Repair*, 2014, 28(4), 387-394. doi:[10.1177/1545968313516867](https://doi.org/10.1177/1545968313516867). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-computer-interface-with-language-model-electroencephalography-fusion-for-locked-in-syndrome) [wiki: pmc-3989447-rsvpkbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3989447-rsvpkbci/article.md)
10. <a id="ref-10"></a>Sun, P., Anumanchipalli, G. K., Chang, E. F. “Brain2Char: a deep architecture for decoding text from brain recordings.” *Journal of Neural Engineering*, 2020, 17(6), 066015. doi:[10.1088/1741-2552/abc742](https://doi.org/10.1088/1741-2552/abc742). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings) [wiki: doi-10.1088-1741-2552-abc742](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abc742/article.md)
11. <a id="ref-11"></a>Metzger, S. L., Liu, J. R., Moses, D. A., Dougherty, M. E., Seaton, M. P., Littlejohn, K. T., et al. “Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis.” *Nature Communications*, 2022, 13, 6510. doi:[10.1038/s41467-022-33611-3](https://doi.org/10.1038/s41467-022-33611-3). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa) [wiki: doi-10.1038-s41467-022-33611-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33611-3/article.md) [wiki: pmc-9643551-bravospell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospell/article.md) [wiki: pmc-9643551-bravospelling](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospelling/article.md)
12. <a id="ref-12"></a>Feng, C., Cao, L., Wu, D., Zhang, E., Wang, T., Jiang, X., et al. “Acoustic inspired brain-to-sentence decoder for logosyllabic language.” *bioRxiv preprint*, 2023. doi:[10.1101/2023.11.05.562313](https://doi.org/10.1101/2023.11.05.562313). [wiki: doi-10.1101-2023.11.05.562313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.11.05.562313/article.md)
13. <a id="ref-13"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md)
14. <a id="ref-14"></a>Wang, Y., Wang, P., Yu, Y. “Decoding English Alphabet Letters Using EEG Phase Information.” *Frontiers in Neuroscience*, 2018, 12, 62. doi:[10.3389/fnins.2018.00062](https://doi.org/10.3389/fnins.2018.00062). [wiki: pmc-5808334-alphaegg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5808334-alphaegg/article.md)
15. <a id="ref-15"></a>Fan, C., Hahn, N., Kamdar, F., Avansino, D., Wilson, G. H., Hochberg, L., et al. “Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication.” *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 2023. arXiv:[2311.03611](https://arxiv.org/abs/2311.03611). [wiki: arxiv-2311.03611](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.03611/article.md) [wiki: pmc-pmc11086983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11086983/article.md)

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
- [`components/M04/eeg-handwritten-letter-paradigm.csv`](../../components/M04/eeg-handwritten-letter-paradigm.csv): M04 topic "eeg-handwritten-letter-paradigm", every candidate paper with its decision (5595 slot-filled, 38 pattern match, usual design in 2, 5 read in full)
- [`components/M07/neural-spelling-sentence-language-correction.csv`](../../components/M07/neural-spelling-sentence-language-correction.csv): M07 topic "neural-spelling-sentence-language-correction", every candidate paper with its decision (119 slot-filled, 159 pattern match, usual design in 6, 6 read in full)
- [`components/M12/neural-spelling-sentence-evaluation-source.csv`](../../components/M12/neural-spelling-sentence-evaluation-source.csv): M12 topic "neural-spelling-sentence-evaluation-source", every candidate paper with its decision (119 slot-filled, 159 pattern match, usual design in 6, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
