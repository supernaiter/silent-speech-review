# MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data

de Zuazo, Verbeni, Navas, Saratxaga, Bourguignon, Molinaro. Proc. Interspeech 2026, 1212-1217. [arXiv:2602.18253](https://arxiv.org/abs/2602.18253)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | L i s t e n i n g ,   o w n - v o i c e   p l a y b a c k   a n d   r e a d i n g   a l o u d | One task per detector |  | ● Standard (Three tasks from an earlier MEG study; pretraining on audiobook listening.) |
| M02 Teacher signal | V o i c e - a c t i v i t y   l a b e l s ;   s o f t   t a r g e t s   b y   s p e e c h   f r a c t i o n | Speech/non-speech labels from audio |  | ● Standard (Labels from aligned audio, as in LibriBrain.) |
| M03 Train / calibrate | S u p e r v i s e d   p r e t r a i n i n g   o n   o n e   d e e p   E n g l i s h   l i s t e n e r ;   a b o u t   5   m i n   p e r   t a s k   f i n e - t u n i n g ;   s i x   c r o s s - t a s k   p a i r s | Within-participant, within-mode training | 27 of 33 | ● Standard (Pretraining for MEG speech detection and cross-mode detector transfer both came earlier.) |
| M04 Use-time act | P e r c e p t i o n   a n d   o v e r t   p r o d u c t i o n | Overt or attempted speech |  | ● Standard (No attempted or imagined speech; production-trained detectors not tested for false positives.) |
| M05 Sensing | 3 0 6 - c h a n n e l   M E G ,   2 5 0   H z | MEG or intracranial arrays |  | ● Standard (Same system model as LibriBrain, different lab.) |
| M06 Decoding | M E G C o n f o r m e r   o n   0 . 5   s   r a w   w i n d o w s | Per-study classifiers |  | ● Standard (Taken from the authors' concurrent MEGConformer.) |
| M07 Runtime aids | N o n e | None |  | – Not applicable (Binary detection, no language model.) |
| M08 Output | S p e e c h   o r   s i l e n c e   p e r   w i n d o w | Speech or silence states |  | ● Standard (Binary output.) |
| M09 Confirmation | N o n e | None |  | – Not applicable (Offline.) |
| M10 Correction | N o n e | None |  | – Not applicable (Offline.) |
| M11 Eval reference | P r i v a t e   1 8 - s p e a k e r   S p a n i s h   d a t a ;   r a n d o m   7 0 / 1 5 / 1 5   f r a m e   s p l i t | Within-recording splits |  | ● Standard (Data not public; split mixes neighbouring windows.) |
| M12 Evaluation | W i l c o x o n   t e s t s   a g a i n s t   a n   u n s t a t e d   c h a n c e   l e v e l ;   m e t r i c   n a m e s   a n d   c o l u m n   v a l u e s   d i s a g r e e | Chance level stated per metric |  | ✕ Not reported (No chance level or label-prior baseline; read as speech-class F1, most perception and cross-task values sit below an all-speech output.) |
| M13 Hardware & limits | O f f l i n e | Offline |  | – Not applicable (No online or clinical test.) |

</details>

## Verdict

On its private 18-speaker Spanish data no earlier result exists, so the pretrained model's listening scores [[1]](#ref-1) (79.0% accuracy, 87.7 F1, 68.7 AUC, Table 1) have no shared measure at publication or today; the nearest earlier result, self-supervised MEG-to-MEG pretraining for listening speech detection, reached ROC AUC 0.705 against 0.539 for a supervised linear model on another dataset [[2]](#ref-2). The changed component, pretraining plus cross-task transfer (M03), is standard: that study and 4 of 33 earlier neural speech detectors that crossed speech modes (Appendix) leave novelty only for MEG transfer "spanning perception and production" (Abstract). The abstract's "1-4%" in-task gains are unlabelled relative changes: 0.6 to 2.8 accuracy points in Table 1<!--calc-->. The evaluation (M12) is the weak point: read as speech-class F1, as the numbers imply, 15 of the 16 perception and cross-task F1 values in Tables 1-3 sit below what an always-"speech" output would score<!--calc-->. Only AUC, 54.0 to 61.6 across task pairs (Tables 2-3), shows cross-task signal, so "reliable cross-task decoding between perception and production" (Abstract) is not established.

## Against the field, component by component

### M03 Training: MEG-to-MEG pretraining and cross-task transfer

**Usual approach:** 27 of 33 earlier neural speech detectors train and test within one participant and one speech mode (Appendix), as NeuroVAD did in MEG [[3]](#ref-3). The paper pretrains on one English listener and fine-tunes on about 5 minutes per task per speaker (Sec. 3.1).

**State of the art:** Since 2024, self-supervised pretraining on other people's MEG gives listening speech detection a ROC AUC of 0.705 on Armeni with a frozen backbone, linear probe and smoothing, against 0.539 for a supervised linear model [[2]](#ref-2); not comparable with fully trained models on other data.

Sec. 2 says transfer learning "has not been demonstrated for MEG-based speech decoding"; LibriBrain, the pretraining dataset, cites that study as "cross-dataset pre-training" [[4]](#ref-4), and the paper's own reference list includes a MEG speech decoder using transfer learning (Dash et al. 2019, References). Cross-mode detector transfer is older: across overt, mouthed and imagined speech in sEEG [[5]](#ref-5), from perceived to imagined speech in ECoG [[6]](#ref-6), and production-trained ECoG detectors run during listening [[7]](#ref-7). None of the 4 earlier MEG detectors paired perception and production (Appendix): a known design on a new signal. In-task gains are 2.8, 0.9 and 0.6 accuracy points for listening, playback and production<!--calc-->, the latter two not significant (p = 0.163, 0.304); the authors themselves note that reliable gains "emerged primarily in cross-task decoding" (Sec. 5), where gains reach 4.6 points<!--calc-->. Verdict: standard.

### M12 Evaluation: chance level, metric and split

**Usual approach:** Chance stated per metric; the closest MEG precedent, LibriBrain, adds a random baseline that follows the label frequencies: F1 0.8989 against 0.7848, balanced accuracy 0.7082 against 0.4990, 10 seeds [[4]](#ref-4). The paper tests "against chance" (Sec. 4.2) without giving the level, although speech fills 74.8% to 78.6% of frames (Sec. 3.1).

**State of the art:** LibriBrain (2025): 0.8644 AUROC against 0.5000 for its random baseline [[4]](#ref-4).

The methods name "F1-macro, balanced accuracy, and AUC-macro" (Sec. 3.3), but with 78.6% speech frames and 76.2 in the Accu. column of Table 1, macro F1 is bounded near 81 whichever accuracy is meant, so the numbers imply speech-class F1<!--calc-->. An always-"speech" output then scores 88.0 F1 on listening, 85.6 on playback and 86.1 on production frames<!--calc-->. Only production in-task (89.7, 90.3) and pretrained listen-to-playback (86.5) clear that level in Tables 1-3. The frame-level random split (Sec. 3.3) also favours in-task models, whose neighbouring windows fall in training and test. Verdict: not reported; AUC, independent of the label prior, alone stays above 50, so "above chance" stands while the claim of reliable cross-task decoding does not.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening, own-voice playback and reading aloud | One task per detector | – | standard |
| M02 Training-only supervision | Voice-activity labels; soft targets by speech fraction | Speech/non-speech labels from audio | – | standard |
| M03 Training and adaptation | Supervised pretraining on one deep English listener; about 5 min per task fine-tuning; six cross-task pairs | Within-participant, within-mode training (27) | – | standard |
| M04 Use-time action | Perception and overt production | Overt or attempted speech | – | standard |
| M05 Sensors | 306-channel MEG, 250 Hz | MEG or intracranial arrays | – | standard |
| M06 Processing and decoding | MEGConformer on 0.5 s raw windows | Per-study classifiers | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech or silence per window | Speech or silence states | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Private 18-speaker Spanish data; random 70/15/15 frame split | Within-recording splits | – | standard |
| M12 Evaluation | Wilcoxon tests against an unstated chance level; metric names and column values disagree | Chance level stated per metric | – | not reported |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- "This study presents the first successful application of transfer learning to a MEG speech decoding task (speech detection)" (Sec. 1) is contradicted by MEG-to-MEG pretraining for speech detection in 2024 [[2]](#ref-2), which the paper does not cite; the abstract's narrower claim, qualified by "spanning perception and production", stands (Appendix).
- "Transfer learning yields consistent improvements" (Abstract) and "consistently improved in-task performance" (Sec. 5) are stronger than the tables: playback AUC falls from 67.7 to 67.2 and listen-to-production AUC from 57.9 to 57.3 (Tables 1, 3); the authors' own Sec. 4.1 says "nearly all".
- The authors attribute the asymmetry to "auditory self-monitoring" (Sec. 4.3). If production-trained detectors decode listening through that auditory component, a BCI built on them will false-alarm on heard speech, as production-trained ECoG detectors do [[7]](#ref-7), and lose that cue in users who cannot speak aloud.

## What the field needs next

- M12: label prior, balanced accuracy and an all-speech baseline for every task, with contiguous-block splits.
- M03: a curve over fine-tuning minutes, against self-supervised multi-subject pretraining [[2]](#ref-2).
- M04: false alarms of production-trained detectors during listening.

## Questions for the authors

- Which metric does each column of Tables 1-3 report?
- Against what chance level were the tests run?

## Appendix: literature search

- M03 neural-speech-detector-transfer. Inclusion rule: detectors that decide speech present versus absent over time from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical), any speech mode; topic-table population re-dated to the target: prior = first public before 2025-08-20, [concurrent] 2025-08-20 to 2026-08-20, [later] after. Added Jayalath et al. 2024 [[2]](#ref-2), named in the LibriBrain introduction and not in the collection; every work the target cites was screened, and MEG word, phone or image decoders that use transfer without detecting speech were excluded. Designs compared: within-participant, within-mode training only; transfer across speech modes; testing on participants absent from training or pretraining elsewhere. Slot-filled 1,526 unique studies; keyword matches 22 unique studies. Prior population 40 (33 classified, 7 without source text unclassified). Within-participant, within-mode only: 27 of 33. Across speech modes: 4 of 33 (Soroush et al. 2022 [[5]](#ref-5), de Borman et al. 2024 [[6]](#ref-6), Bras et al. 2024, Silva et al. 2025 [[7]](#ref-7)). Unseen participants or pretraining elsewhere: 3 of 33 (Sharon and Murthy 2020 [[8]](#ref-8), de Borman et al. 2024, Jayalath et al. 2024). MEG detectors: 4 of 33 (NeuroVAD [[3]](#ref-3), Jayalath et al. 2024, LibriBrain [[4]](#ref-4), PNPL competition 2025), none crossing perception and production. Read at the matching passage: [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3). Known-item recall 1.0 (2 of 2 earlier speech detectors the target cites).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>de Zuazo, X., Verbeni, V., Navas, E., Saratxaga, I., Bourguignon, M., Molinaro, N. “MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data.” *Proc. Interspeech 2026*, 2026, 1212-1217. doi:[10.48550/arXiv.2602.18253](https://doi.org/10.48550/arXiv.2602.18253). arXiv:[2602.18253](https://arxiv.org/abs/2602.18253). Target; arXiv v1 (2026-02-20); Proc. Interspeech 2026, pp. 1212-1217. [wiki: arxiv-2602.18253](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.18253/article.md)
2. <a id="ref-2"></a>Jayalath, D., Landau, G., Shillingford, B., Woolrich, M., Parker Jones, O. “The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning.” *Proc. 42nd International Conference on Machine Learning (ICML 2025)*, 2025. doi:[10.48550/arXiv.2406.04328](https://doi.org/10.48550/arXiv.2406.04328). arXiv:[2406.04328](https://arxiv.org/abs/2406.04328). Prior; arXiv v1 2024-06-06; values from the ICML 2025 version (arXiv v4).
3. <a id="ref-3"></a>Dash, D., Ferrari, P., Dutta, S., Wang, J. “NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals.” *Sensors*, 2020, 20(8), 2248. doi:[10.3390/s20082248](https://doi.org/10.3390/s20082248). [wiki: pmc-7218843-neurovad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7218843-neurovad/article.md) [wiki: doi-10.3390-s20082248](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20082248/article.md)
4. <a id="ref-4"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *NeurIPS 2025 Datasets and Benchmarks Track*, 2025. doi:[10.48550/arXiv.2506.02098](https://doi.org/10.48550/arXiv.2506.02098). arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)
5. <a id="ref-5"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *bioRxiv*, 2022. doi:[10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829). Prior; journal version NeuroImage 2023. [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
6. <a id="ref-6"></a>de Borman, A., Wittevrongel, B., Dauwe, I., Carrette, E., Meurs, A., Van Roost, D., et al. “Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects.” *Communications Biology*, 2024, 7, 818. doi:[10.1038/s42003-024-06518-6](https://doi.org/10.1038/s42003-024-06518-6). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-event-detection-from-electrocorticography-and-its-transfer-between-speech-modes-and) [wiki: doi-10.1038-s42003-024-06518-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-024-06518-6/article.md) [wiki: pmc-11226700-ecogevent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-ecogevent/article.md) [wiki: pmc-11226700-imagineddetect](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-imagineddetect/article.md)
7. <a id="ref-7"></a>Silva, A. B., Liu, J. R., Anderson, V. R., Kurtz-Miott, C. M., Hallinan, I. P., Littlejohn, K. T., et al. “Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding.” *Journal of Neural Engineering*, 2025, 22(4), 046039. doi:[10.1088/1741-2552/adf50e](https://doi.org/10.1088/1741-2552/adf50e). Prior; medRxiv preprint 2025-04. [wiki: pmc-12337102-sharedmotor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12337102-sharedmotor/article.md) [wiki: pmc-12337102-sharedpercept](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12337102-sharedpercept/article.md) [wiki: doi-10.1088-1741-2552-adf50e](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-adf50e/article.md) [wiki: doi-10.1088-1741-2552.adf50e](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552.adf50e/article.md) [wiki: doi-10.1101-2025.04.24.25326368](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.04.24.25326368/article.md)
8. <a id="ref-8"></a>Sharon, R. A., Murthy, H. A. “The "Sound of Silence" in EEG -- Cognitive Voice Activity Detection.” *Proc. Interspeech 2020*, 2020, 2767-2771. doi:[10.21437/Interspeech.2020-2383](https://doi.org/10.21437/Interspeech.2020-2383). arXiv:[2010.05497](https://arxiv.org/abs/2010.05497). [wiki: isca-sharon20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharon20_interspeech/article.md) [wiki: arxiv-2010.05497](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.05497/article.md)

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
- [`components/M03/neural-speech-detector-transfer.csv`](../../components/M03/neural-speech-detector-transfer.csv): M03 topic "neural-speech-detector-transfer", every candidate paper with its decision (1526 slot-filled, 22 pattern match, usual design in 15, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
