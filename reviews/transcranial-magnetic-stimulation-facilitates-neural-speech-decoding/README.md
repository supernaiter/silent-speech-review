# Transcranial Magnetic Stimulation Facilitates Neural Speech Decoding

Lindy Comstock, Vinícius Rezende Carvalho, Claudia Lainscsek, Aria Fallah, Terrence J. Sejnowski. Brain Sciences 14(9):895, 2024. [doi:10.3390/brainsci14090895](https://doi.org/10.3390/brainsci14090895)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Heard CV and VC syllables in white noise, button-press identification | Passive or attentive listening |  | ● Standard (–) |
| M02 Teacher signal | Presented phoneme or category labels | Stimulus labels |  | ● Standard (–) |
| M03 Train / calibrate | One model per participant and TMS condition | Per-participant models |  | ● Standard (–) |
| M04 Use-time act | Listening with paired TMS pulses or control trials, offline | Listening, offline |  | ● Standard (Stimulus-driven task; a BCI needs no external stimulus (Sec. 4).) |
| M05 Sensing | Two TMS pulses over lip or tongue motor cortex before the syllable; 64-channel EEG | Listening only, no stimulation | 21 of 22 | ● Standard (Already in the group's 2021 preprint; gain not shown.) |
| M06 Decoding | DDA coefficients on 20 channel triples, SVD classifier | Linear signal features or templates |  | ● Standard (Same feature family as the group's 2021 preprint.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed set.) |
| M08 Output | Phoneme or category label | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline analysis.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline analysis.) |
| M11 Eval reference | Presented phoneme | Stimulus identity |  | ● Standard (–) |
| M12 Evaluation | Bayes factors on relative accuracy between sites; no absolute accuracy or chance level | Absolute decoding score stated |  | ▼ Behind (Three read earlier decoders state one; no TMS-versus-control test.) |
| M13 Hardware & limits | Laboratory TMS-EEG with neuronavigation | Laboratory recording |  | ● Standard (No sham coil (Sec. 4).) |

</details>

## Verdict

No earlier or later study shares the paper's measure: it reports only Bayes factors for site differences, of which 2 of 14 decoding tests reach 3 (3.166 for alveolar categories, 3.629 for /t/)<!--calc--> [[1]](#ref-1); the group's 2021 preprint reported 70-100% per consonant on six participants as the best of three conditions with channels chosen per participant [[2]](#ref-2), and today bilabial against alveolar place on this paradigm's control trials across listeners reaches 0.518 to 0.522 [[3]](#ref-3). Recording under TMS (M05) is standard: the 2021 preprint used the same two-pulse protocol [[2]](#ref-2), the only one of 22 earlier heard-speech decoders to do so (Appendix), and the new tests do not show a gain. Evaluation (M12) is behind: the three earlier decoders read for this point state an absolute decoding score, while this paper has no test of TMS against control trials (Tables 3-4), which undoes the title's claim that TMS facilitates decoding.

## Against the field, component by component

### M05 Measurement: TMS during the decoded recording

**Usual approach:** 21 of 22 earlier closed-set decoders of heard speech from scalp EEG or MEG record during plain listening (Appendix) [[4]](#ref-4), [[5]](#ref-5); the one exception is the group's 2021 preprint [[2]](#ref-2).

**State of the art:** a 2026 single-author preprint decoding the released data with its own model finds no effect of TMS condition at alpha 0.05 in an exploratory one-way ANOVA of phoneme accuracy (DDA bilabial F = 7.496, p = 0.068), analyses it calls "hypothesis-generating only" [[3]](#ref-3) [later].

Interleaving 40 control with 80 TMS trials per run (Sec. 2.5) gives run-matched relative accuracy. The evidence for a gain is thin: the bilabial category tests give 0.444 to 0.495 (Table 3) and /p/ 0.187 (Table 4). The authors concede that no sham coil was available and the control condition was "objectively easier" (Sec. 4) and that decoding results "were not as pronounced as those for the behavioral task". With the design in the 2021 preprint [[2]](#ref-2) and no shown gain, M05 is standard.

### M12 Evaluation: absolute score and the facilitation test

**Usual approach:** the three earlier heard-speech decoders read for this point state an absolute decoding score: a one-against-all AUC of 0.729 for four vowel stimuli on held-out single trials [[4]](#ref-4), 95.16% for prototypical against ambiguous vowel tokens from ERPs averaged over 100 trials [[5]](#ref-5), and 70-100% per consonant on this paradigm [[2]](#ref-2) (Appendix). This paper states no absolute decoding accuracy, number of classes or chance level in its text, Tables 3-5 or Figs. 5-6, which plot relative accuracy.

**State of the art:** on control trials of the released 2021 cohort, leave-one-subject-out, bilabial against alveolar place reaches 0.518 (ERP) and 0.522 (DDA), chance 0.5 for two classes<!--calc--> [[3]](#ref-3) [later]; five heard vowels reach 21.474% against 20% chance [[6]](#ref-6) [later]. Both are across listeners, unlike the paper's per-participant models, but the place contrast is the paper's own.

Tables 3 and 4 test LipM1 against TongM1 relative accuracy; no test compares TMS with control trials, which is what "facilitates" asserts. Only 2 of the 14 decoding Bayes factors reach 3<!--calc-->, a level the authors themselves call "arbitrary" (Sec. 3.1.1), with no adjustment across tests. The Discussion states that "many, but not all, TMS conditions" exceeded control "in absolute terms" (Sec. 4) without giving the numbers. Three earlier comparable decoders state the score the paper omits; M12 is behind against the best comparable work, and the conclusion that "TMS exerts a task-relevant facilitatory effect on neuronal activity and that neural decoding metrics may serve as an index for psychomotor activity" (Sec. 5) is not supported by these tests.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Heard CV and VC syllables in white noise, button-press identification | Passive or attentive listening | – | standard |
| M02 Training-only supervision | Presented phoneme or category labels | Stimulus labels | – | standard |
| M03 Training and adaptation | One model per participant and TMS condition | Per-participant models | – | standard |
| M04 Use-time action | Listening with paired TMS pulses or control trials, offline | Listening, offline | – | standard |
| M05 Sensors | Two TMS pulses over lip or tongue motor cortex before the syllable; 64-channel EEG | Listening only, no stimulation (21) | No TMS-condition effect at alpha 0.05 in an exploratory ANOVA on the released data [[3]](#ref-3) [later] | standard |
| M06 Processing and decoding | DDA coefficients on 20 channel triples, SVD classifier | Linear signal features or templates | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Phoneme or category label | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Presented phoneme | Stimulus identity | – | standard |
| M12 Evaluation | Bayes factors on relative accuracy between sites; no absolute accuracy or chance level | Absolute decoding score stated | Place of articulation across listeners, control trials: 0.518-0.522, chance 0.5 [[3]](#ref-3) [later] | behind |
| M13 Device and cost | Laboratory TMS-EEG with neuronavigation | Laboratory recording | – | standard |

## Where the claims outrun the evidence

- The regression (Table 5, F(1,135) = 11.51) models decoding accuracy "as a function of the average task accuracy across participants" (Sec. 3.3); task responses exist for 8 participants per year while decoding uses 16 in 2021 (Fig. 2). It relates condition means, not each listener's behaviour to that listener's decoding: not a "causal link" (Abstract).
- The 2021 dissociation is credited to more participants (Sec. 3.2.1), but the white-noise level was also raised in 2021 (Sec. 2.5).
- On this paradigm's released data, binary articulatory decoding "is entirely explained by acoustic onset separability and TMS-target blocking" [[3]](#ref-3) [later]; the paper's category decoding is the same kind of contrast and has no acoustic baseline.
- The paper cites the 2021 preprint only for its DDA parameters (Sec. 2.7), not for its earlier claim of a TMS advantage [[2]](#ref-2), while presenting the present result as its own contribution to the literature (Sec. 4).

## What the field needs next

- M05: a sham coil or vertex stimulation randomized within runs.
- M12: held-out absolute accuracy per condition with a permutation null and an acoustic baseline on the released datasets [[7]](#ref-7); behaviour per participant.

## Questions for the authors

- How many classes does each classifier separate, and what is its chance level?
- What absolute accuracies underlie Figs. 5-6 and the statement of Sec. 4 that many TMS conditions exceeded control?
- Which task accuracy entered the regression for the 2021 participants without task responses?

## Appendix: literature search

One population serves both topics. Inclusion rule: closed-set decoders that identify heard speech (phonemes, syllables, vowels, consonants, words, sentences or segments, including match-mismatch of heard segments) from scalp EEG or MEG, first public before 2025-03-02; imagined, produced, read or typed speech, intracranial or animal recordings, reconstruction scored by correlation, text generation, attention decoding, neurophysiology without a decoder, datasets and reviews excluded; versions merged; works the target cites screened by the same rule. Prior = before 2024-03-02, [concurrent] 2024-03-02 to 2025-03-02. Candidates: 316 unique studies by keyword matches over the recorded method fields, joined with the heard-speech identification topic table and a title search, every candidate decided; 22 prior unique studies.

- M05 heard-speech-eeg-decoding-with-brain-stimulation. Inclusion rule as above. Slot filled for 7329 unique studies; keyword matches 316 unique. Usual design: no brain stimulation during the decoded recording, 21 of 22 prior (confirmed); stimulation in 1 of 22, the group's 2021 preprint [[2]](#ref-2). A main-text search for TMS, tDCS or tACS within 300 characters of decoding or classification over the whole collection returns 133 entries; no other entry first public before 2024-03-02 is a speech decoder recorded under stimulation. Read: [[2]](#ref-2), [[3]](#ref-3).
- M12 heard-speech-eeg-decoder-absolute-score-reported. Inclusion rule as above. Slot filled for 6960 unique studies; keyword matches 316 unique. Absolute decoding score (accuracy or AUC) stated in 3 of 3 prior studies read at the passage that states it; the other 19 of 22 not labelled for this design. Later work read: [[3]](#ref-3). Read: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Comstock, L., Carvalho, V. R., Lainscsek, C., Fallah, A., Sejnowski, T. J. “Transcranial Magnetic Stimulation Facilitates Neural Speech Decoding.” *Brain Sciences*, 2024, 14(9), 895. doi:[10.3390/brainsci14090895](https://doi.org/10.3390/brainsci14090895). Target. [wiki: doi-10.3390-brainsci14090895](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14090895/article.md) [wiki: pmc-11430724-tmsdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11430724-tmsdecode/article.md) [wiki: pmc-11430724-tmsfacil](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11430724-tmsfacil/article.md)
2. <a id="ref-2"></a>Comstock, L., Lainscsek, C., Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J. “Exploratory methods for high-performance EEG speech decoding.” *bioRxiv preprint*, 2021. doi:[10.1101/2021.11.16.468876](https://doi.org/10.1101/2021.11.16.468876). Prior; same group, 2019 cohort of the same paradigm, decoded under TMS. [wiki: doi-10.1101-2021.11.16.468876](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.11.16.468876/article.md)
3. <a id="ref-3"></a>Madishetty, V. “CIPHER: Conformer-based Inference of Phonemes from High-density EEG Representations.” *arXiv preprint*, 2026. arXiv:[2604.02362](https://arxiv.org/abs/2604.02362). Later; ERP and DDA features on the released data of this paradigm. [later] [wiki: arxiv-2604.02362-cipher](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.02362-cipher/article.md) [wiki: arxiv-2604.02362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.02362/article.md)
4. <a id="ref-4"></a>Yi, H. G., Xie, Z., Reetzke, R., Dimakis, A. G., Chandrasekaran, B. “Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach.” *Brain and Behavior*, 2017, 7(6), e00665. doi:[10.1002/brb3.665](https://doi.org/10.1002/brb3.665). Prior; four heard vowel stimuli, single-trial FFR, held-out trials. [wiki: pmc-5474698-voweldecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5474698-voweldecode/article.md)
5. <a id="ref-5"></a>Mahmud, M. S., Yeasin, M., Bidelman, G. M. “Data-driven machine learning models for decoding speech categorization from evoked brain responses.” *bioRxiv preprint*, 2020. doi:[10.1101/2020.08.03.234997](https://doi.org/10.1101/2020.08.03.234997). Prior; heard vowel categories, unseen test data. [wiki: doi-10.1101-2020.08.03.234997-megcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2020.08.03.234997-megcat/article.md) [wiki: pmc-8738965-speechcatdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8738965-speechcatdecode/article.md) [wiki: pmc-pmc8738965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc8738965/article.md)
6. <a id="ref-6"></a>Li, X., Tao, Z. “Leakage-audited benchmarking reveals limited evidence for cross-subject auditory-evoked EEG vowel perception decoding.” *Journal of Neural Engineering*, 2026, 23(5), 056023. doi:[10.1088/1741-2552/aea4f7](https://doi.org/10.1088/1741-2552/aea4f7). Later; leave-one-subject-out benchmark of heard vowels. [later] [wiki: doi-10.1088-1741-2552-aea4f7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aea4f7/article.md)
7. <a id="ref-7"></a>Moreira, J. P. C., Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Lainscsek, C., et al. “An open-access EEG dataset for speech decoding: Exploring the role of articulation and coarticulation.” *bioRxiv preprint*, 2022. doi:[10.1101/2022.11.15.516461](https://doi.org/10.1101/2022.11.15.516461). Prior; the group's open datasets from the paradigm. [wiki: biorxiv-2022.11.15.516461](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2022.11.15.516461/article.md) [wiki: pmc-12174370-eegdataset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12174370-eegdataset/article.md) [wiki: pmc-12174370-opends](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12174370-opends/article.md) [wiki: pmc-pmc12174370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc12174370/article.md)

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
- [`components/M05/heard-speech-eeg-decoding-with-brain-stimulation.csv`](../../components/M05/heard-speech-eeg-decoding-with-brain-stimulation.csv): M05 topic "heard-speech-eeg-decoding-with-brain-stimulation", every candidate paper with its decision (7329 slot-filled, 316 pattern match, usual design in 14, 5 read in full)
- [`components/M12/heard-speech-eeg-decoder-absolute-score-reported.csv`](../../components/M12/heard-speech-eeg-decoder-absolute-score-reported.csv): M12 topic "heard-speech-eeg-decoder-absolute-score-reported", every candidate paper with its decision (6960 slot-filled, 316 pattern match, usual design in 3, 6 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/) (2024). Standard sensor and decoder: one throat strain channel, small CNN. 95.25% on 20 words, with split grouping and production mode unstated, does not show silent, session-independent decoding.
- [Unvoiced: Designing an LLM-assisted Unvoiced User Interface using Earables](../unvoiced-designing-an-llm-assisted-unvoiced-user-interface-using-earables/) (2024). Twin-IMU earable captures jaw motion during unvoiced speech; spectrograms are transcribed by Whisper and gaps filled by GPT-4, giving 93-99% task completion and 0.07-0.14 WER across 19 users.
- [NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models](../nam-to-speech-conversion-with-multitask-enhanced-autoregressive-models/) (2025). Lowest murmur-to-speech error on three of four speakers of two public corpora when published (16.97% vs 20.78% WER), with more training data; the 59.19% headline uses a weakened baseline.
- [Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning](../poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult/) (2025). Sensing, shared model and joint word-plus-identity output are each standard; whisper adds nothing over the 91.4% ultrasonic-only baseline, and impostors are training participants (evaluation behind).
- [Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm](../silent-speech-sentence-recognition-with-six-axis-accelerometers-using-conformer-and-ctc-algorith/) (2025). CTC decoder, concatenated training sentences and six IMUs are standard: CTC silent-phrase decoding predates it; 97.17% is a word ratio on 4 people, split unstated.
- [EchoSpeech: Continuous Silent Speech Recognition on Minimally-obtrusive Eyewear Powered by Acoustic Sensing](../echospeech-continuous-silent-speech-recognition-on-minimally-obtrusive-eyewear-powered-by-acoustic/) (2023). Glasses-mounted inaudible FMCW sonar recognizes silent speech from facial skin echoes: 4.5% WER on 31 commands and 6.1% on connected digits in 12 users, with walking/noise tests and a 73.3 mW demo.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
