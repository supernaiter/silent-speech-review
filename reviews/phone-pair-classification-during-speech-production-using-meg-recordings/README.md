# Phone Pair Classification During Speech Production Using MEG Recordings

de Zuazo, Navas, Saratxaga, Bourguignon, Molinaro · IberSPEECH 2024, pp. 76-80 · 2024 · [doi:10.21437/IberSPEECH.2024-16](https://doi.org/10.21437/IberSPEECH.2024-16)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Spanish narratives read aloud, 18 healthy adults | Overt speech by healthy speakers |  | ● Standard (About 5 min of production per participant.) |
| M02 Teacher signal | Forced-aligned phone labels from own audio | Labels from paired audio |  | ● Standard (Transcripts and alignments inspected manually.) |
| M03 Train / calibrate | Per participant and phone pair | Per participant |  | ● Standard (No pooling across participants.) |
| M04 Use-time act | Overt reading; listening and playback as contrasts | Overt speech, offline |  | ● Standard (Listening and playback near chance.) |
| M05 Sensing | 306-channel MEG, 204 gradiometers used | Whole-head MEG gradiometers |  | ● Standard (Magnetometers alone 4.1 points lower.) |
| M06 Decoding | Elastic Net, SVM and LDA on 300 ms epochs | Neural network only (of 20 prior) | 11 of 20 | ● Standard (Classical-only design used by 6 of 20 earlier decoders.) |
| M07 Runtime aids | None | None |  | – Not applicable (No lexicon or language model.) |
| M08 Output | Binary decisions between 10 phones | Phrase or word classes |  | ● Standard (Balanced pairs, chance 50%.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Microphone audio aligned via MISC channel | Simultaneous audio |  | ● Standard (Two-step correlation alignment.) |
| M12 Evaluation | Low-pass and wavelet filtering only; 5-fold CV over epochs | No control beyond removal (of 21 prior) | 16 of 21 | ▼ Behind (No EMG, EOG, articulator tracking or pre-onset window.) |
| M13 Hardware & limits | Laboratory MEG, healthy adults | Laboratory study |  | – Not applicable (Offline laboratory study.) |

</details>

## Verdict

The headline 76.3% mean accuracy for telling apart pairs of 10 Spanish phones from read-aloud MEG [[1]](#ref-1) had no earlier result on a shared measure (the closest earlier MEG work decoded which of two vowels would be produced [[2]](#ref-2)), and today the same group's extension, on 17 of the same 18 participants and pairs of 15 phones, reports a similar 76.6% [[3]](#ref-3) ([concurrent]). The decoder (M06) is standard: 6 of 20 classified earlier articulated-speech EEG or MEG decoders used classical models only and 2 had compared classical and neural decoders on the same data [[4]](#ref-4) (Appendix). The evaluation (M12) is behind the best comparable work: 5 of 21 classified earlier decoders control for muscle or movement contamination, 2 of them in ways that carry over to continuous reading, such as articulator tracking [[5]](#ref-5) (Appendix), while this paper only filters, records no EMG or articulator movement, and decodes a window ending 200 ms after phone onset. Without that control, the claim of "the utility of MEG signals in enhancing BCIs for speech production" (Sec. 4) does not follow, since a user without articulation produces no articulator artefact, and the suggested motor-planning source of the lead over listening stays untested; the authors name the myographic alternative themselves (Sec. 4). The significance claims for sub-point ablation differences rest on Wilcoxon tests that pool folds, phone pairs and participants.

## Against the field, component by component

### M06 Decoder: classical linear models on flattened epochs

**Usual approach:** Of 20 classified articulated-speech EEG or MEG decoders first public before 2024-05, 11 use a neural network only, 6 a classical decoder only, 2 compare both on the same data (Appendix). The paper is in the classical-only group, chosen "due to the limited data size" (Sec. 2.6).

**State of the art:** In 2025, on 17 of the same participants with 15 phones, the Elastic Net reaches 76.6% against 74.9% for the best network, with a CNN at 65.9% [[3]](#ref-3) ([concurrent]); the linear choice holds on these data.

Classical and neural decoders had already been ranked on spoken-phrase MEG with seven decoders [[4]](#ref-4), so the ranking is not new. The preprocessing ablation is weaker than the text says: dropping the wavelet step costs 1.1 points<!--calc--> (76.3% to 75.2%, Table 2), not the stated "2%", and the magnetometer swap 4.1 points<!--calc-->, not "around 5%" (Sec. 3.2). Verdict: standard.

### M12 Evaluation: no control for articulator contamination

**Usual approach:** Of 21 classified earlier decoders, 16 have no control beyond artefact removal; 3 decode a window that closes before articulation, 1 reports an EMG-only decoder and 1 tests contamination directly (Appendix). The paper is in the removal group: filtering only (Secs. 2.3-2.4), no EMG, EOG or articulator recording (Sec. 2), epochs to 200 ms after phone onset (Sec. 2.5). The 3 pre-onset designs [[2]](#ref-2) control isolated, cued productions; in continuous reading the window before a phone holds the preceding phones' articulation, so only 2 controls carry over (Appendix).

**State of the art:** In 2024 Sato et al. trained a separate word decoder on ocular and lip EMG alone and showed that the EEG decoder relies on different periods [[6]](#ref-6) ([concurrent]); in 2026, mouthed words decoded from around-ear EEG orthogonalized against facial EMG reach 24.5%, below the 26.9% of EMG alone [[7]](#ref-7) ([later]).

Production beats listening by 25.1 points<!--calc--> (76.3% against 51.2%, Table 3), and even the worst production pair (60.14%, Sec. 3.4) lies above the listening mean. The kept 0.2-31 Hz band does not exclude slow jaw and tongue fields: on 17 of these participants delta alone gives 71.56%, 96.7% of the all-band accuracy, while gamma and high gamma sit near chance [[3]](#ref-3) ([concurrent]); a movement-tracking MEG study saw movement noise only above 50 Hz, but for speech against rest, not phone identity [[5]](#ref-5). The authors concede that "it remains uncertain whether we are decoding solely from neural signals" (Sec. 4). Verdict: behind the best comparable work, with 5 of 21 earlier decoders holding a control this paper lacks (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Spanish narratives read aloud, 18 healthy adults | Overt speech by healthy speakers | – | standard |
| M02 Training-only supervision | Forced-aligned phone labels from own audio | Labels from paired audio | – | standard |
| M03 Training and adaptation | Per participant and phone pair | Per participant | – | standard |
| M04 Use-time action | Overt reading; listening and playback as contrasts | Overt speech, offline | – | standard |
| M05 Sensors | 306-channel MEG, 204 gradiometers used | Whole-head MEG gradiometers | – | standard |
| M06 Processing and decoding | Elastic Net, SVM and LDA on 300 ms epochs | Neural network only (of 20 prior) (11) | 76.6% Elastic Net vs 74.9% best network, 17 of the same participants, 15 phones, 2025 [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Binary decisions between 10 phones | Phrase or word classes | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Microphone audio aligned via MISC channel | Simultaneous audio | – | standard |
| M12 Evaluation | Low-pass and wavelet filtering only; 5-fold CV over epochs | No control beyond removal (of 21 prior) (16) | – | behind |
| M13 Device and cost | Laboratory MEG, healthy adults | Laboratory study | – | not applicable |

## Where the claims outrun the evidence

- The Elastic Net against SVM test gives W = 2.1·10^6 (Sec. 3.1), which needs at least about 2,050 paired observations<!--calc-->; with pairing by folds (Sec. 2.7), the unit is a fold of one phone pair in one participant. On that basis a 0.6-point drop<!--calc--> from adding magnetometers (76.3% to 75.7%, Table 2) is called significant, and "the statistical significance of all modifications" (Sec. 3.2) overstates what 18 participants show. No statistic is reported for removing the wavelets at all, and dropping decimation (75.1%) costs 1.2 points<!--calc-->, more than the wavelets, so the stated order of impacts is also wrong.

## What the field needs next

- M12: phone pairs decoded from an EMG, EOG or articulography reference channel alone, and from MEG orthogonalized against it, as in [[6]](#ref-6) and [[7]](#ref-7).
- M04: listening and production compared at equal phone counts, plus silent reading of the same texts, to split the production lead into motor output and planning.

## Questions for the authors

- What is the paired unit of each Wilcoxon test, and how many pairs enter it?
- Are the z-score statistics (Sec. 2.6) computed on training folds only?
- Were temporally overlapping epochs of neighbouring phones kept in the same fold?

## Appendix: literature search

Prior means first public before 2024-05; [concurrent] 2024-05 to 2025-05; [later] after. One population serves both topics: 24 decoders of speech content or speech activity from scalp EEG or MEG recorded while the participant articulates (overt, read-aloud or mouthed), first public before 2024-05. It is the 20-decoder population of the M12 topic table (cut-off 2024-01) plus 1 decoder first public 2024-01 to 2024-04 re-decided from that table's candidates [[5]](#ref-5), and 2 articulated-speech MEG decoders the target cites that are not in the collection (Dash et al., GlobalSIP 2018 and EMBC 2019), and one earlier continuous-speech EEG decoder of audition, imagination and production (Sharon et al., IEEE Access 2020), all three unclassified. Excluded: the remaining 2024 candidates (perception, attention, imagined-only, clinical or review studies, or first public 2024-05 or later, among them [[6]](#ref-6), 2024-05-09). Works the target cites that fall outside: intracranial decoders (Anumanchipalli 2019, Livezey 2019, Herff 2015, Moses 2019), a listening dataset [[8]](#ref-8), and the source study of the recordings (Bourguignon 2020, cortical tracking without a decoder). Versions merged. Known-item recall 1.0 (1 of 1 articulated-speech decoder the target cites that is in the collection: Dash 2018, Brain Informatics).

- M12, articulated-speech-noninvasive-muscle-artifact-control. Inclusion rule: population members classified by the control for muscle or movement contamination: none stated; artefact removal only; decoding window before articulation; EMG-only decoder as a modality comparison; contamination test (decoder on the muscle or ocular reference, or articulator tracking with cross-frequency decoding). Counts: 6,960 unique studies slot-filled for M12; 407 unique studies keyword matches in the main text (candidate source). Over the 24: none stated 11, artefact removal only 5, window before articulation 3, EMG-only decoder 1, contamination test 1, unclassified 3; the table count is 16 of 21 classified; 2 of the 5 controls carry over to continuous speech. Read: [[2]](#ref-2), [[5]](#ref-5); state of the art [[6]](#ref-6) ([concurrent]) and [[7]](#ref-7) ([later]).
- M06, articulated-speech-noninvasive-decoder-family. Inclusion rule: population members classified by decoder family: classical decoder only (linear, kernel, Bayesian or regression); neural network only (shallow networks included); classical and neural decoders compared on the same data; both on different sub-tasks. Counts: 6,960 unique studies slot-filled for M12 and 407 unique studies keyword matches (the M12 candidate source). Over the 24: neural network only 11, classical only 6, compared on the same data 2, different sub-tasks 1, unclassified 4. Read: [[4]](#ref-4); state of the art [[3]](#ref-3) ([concurrent]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>de Zuazo, X., Navas, E., Saratxaga, I., Bourguignon, M., Molinaro, N. “Phone Pair Classification During Speech Production Using MEG Recordings.” *IberSPEECH 2024*, 2024, 76-80. doi:[10.21437/IberSPEECH.2024-16](https://doi.org/10.21437/IberSPEECH.2024-16). Target. [wiki: iber24-megphone](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iber24-megphone/article.md)
2. <a id="ref-2"></a>Voigtlaender, V. A., Sandhaeger, F., Hawellek, D. J., Hage, S. R., Siegel, M. “Neural representations of the content and production of human vocalization.” *Proceedings of the National Academy of Sciences*, 2023, 120(23), e2219310120. doi:[10.1073/pnas.2219310120](https://doi.org/10.1073/pnas.2219310120). Prior; MEG, two vowels produced overtly or covertly, content read out before speech onset; not cited by the target. [wiki: pmc-10265962-meg-vocalize](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10265962-meg-vocalize/article.md) [wiki: doi-10.1073-pnas.2219310120](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1073-pnas.2219310120/article.md) [wiki: doi-10.1101-2022.09.30.510259-vocalmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.30.510259-vocalmeg/article.md)
3. <a id="ref-3"></a>de Zuazo, X., Navas, E., Saratxaga, I., Bourguignon, M., Molinaro, N. “Decoding Phone Pairs from MEG Signals Across Speech Modalities.” *Computer Speech & Language*, 2026, 99, 101939. doi:[10.1016/j.csl.2026.101939](https://doi.org/10.1016/j.csl.2026.101939). arXiv:[2505.15355](https://arxiv.org/abs/2505.15355). Concurrent; same group, 17 of the same 18 participants, extended to 15 phones, neural decoders and a band analysis. [concurrent] [wiki: arxiv-2505.15355](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.15355/article.md)
4. <a id="ref-4"></a>Dash, D., Ferrari, P., Hernandez, A., Heitzman, D., Austin, S. G., Wang, J. “Neural Speech Decoding for Amyotrophic Lateral Sclerosis.” *Interspeech 2020*, 2020, 2782-2786. doi:[10.21437/Interspeech.2020-3071](https://doi.org/10.21437/Interspeech.2020-3071). Prior; MEG, spoken and imagined phrases, band-power features, seven decoders; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-speech-decoding-for-amyotrophic-lateral-sclerosis) [wiki: isca-dash20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dash20_interspeech/article.md)
5. <a id="ref-5"></a>Anastasopoulou, I., Cheyne, D. O., van Lieshout, P., Johnson, B. W. “Decoding kinematic information from beta-band motor rhythms of speech motor cortex: a methodological/analytic approach using concurrent speech movement tracking and magnetoencephalography.” *Frontiers in Human Neuroscience*, 2024, 18, 1305058. doi:[10.3389/fnhum.2024.1305058](https://doi.org/10.3389/fnhum.2024.1305058). Prior; MEG with concurrent articulator tracking, speech-versus-rest decoding; not cited by the target. [wiki: pmc-11027130-betakinem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11027130-betakinem/article.md) [wiki: pmc-11027130-betakin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11027130-betakin/article.md)
6. <a id="ref-6"></a>Sato, M., Kabe, Y., Nobe, S., Yoshida, A., Inoue, M., Shimizu, M., et al. “Delineating neural contributions to electroencephalogram-based speech decoding.” *bioRxiv*, 2024. doi:[10.1101/2024.05.09.591996](https://doi.org/10.1101/2024.05.09.591996). Concurrent (2024-05-09); EEG with EOG and lip EMG, overt and covert words; not cited by the target. [concurrent] [wiki: doi-10.1101-2024.05.09.591996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.05.09.591996/article.md)
7. <a id="ref-7"></a>Inoue, M., Hatakeyama, E., Kita, Y., Sasai, S. “Large-scale training data enhances silent speech decoding with around-ear EEG.” *Journal of Neural Engineering*, 2026, 23(2), 026027. doi:[10.1088/1741-2552/ae54d0](https://doi.org/10.1088/1741-2552/ae54d0). Later; mouthed words from around-ear EEG with facial EMG orthogonalization. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-training-data-enhances-silent-speech-decoding-with-around-ear-eeg) [wiki: doi-10.1088-1741-2552-ae54d0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae54d0/article.md)
8. <a id="ref-8"></a>Gwilliams, L., Flick, G., Marantz, A., Pylkkänen, L., Poeppel, D., King, J. “Introducing MEG-MASC a high-quality magneto-encephalography dataset for evaluating natural speech processing.” *Scientific Data*, 2023, 10, 862. doi:[10.1038/s41597-023-02752-5](https://doi.org/10.1038/s41597-023-02752-5). Prior; listening MEG dataset with linear phoneme-level decoding; cited by the target as [7]. [wiki: pmc-10695966-megmasz](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10695966-megmasz/article.md)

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
- [`components/M06/articulated-speech-noninvasive-decoder-family.csv`](../../components/M06/articulated-speech-noninvasive-decoder-family.csv): M06 topic "articulated-speech-noninvasive-decoder-family", every candidate paper with its decision (6960 slot-filled, 407 pattern match, usual design in 11, 3 read in full)
- [`components/M12/articulated-speech-noninvasive-muscle-artifact-control.csv`](../../components/M12/articulated-speech-noninvasive-muscle-artifact-control.csv): M12 topic "articulated-speech-noninvasive-muscle-artifact-control", every candidate paper with its decision (6960 slot-filled, 407 pattern match, usual design in 11, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](../an-accurate-and-rapidly-calibrating-speech-neuroprosthesis/) (2024). Lowest online large-vocabulary error of any speech neuroprosthesis, then and now: 2.5% WER, with 248 h of home use, in one participant. Rapid calibration is a cross-study claim.
- [Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models](../brain-to-text-decoding-with-context-aware-neural-representations-and-large-language-models/) (2024). Best Brain-to-Text '24 result when posted (5.77% word error vs 8.93%), now passed (5.01%). Diphone outputs help; most of the lead comes from an LLM merging ten decoders, an earlier idea.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
