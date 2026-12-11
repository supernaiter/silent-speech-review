# Brain-inspired cascaded EEG speech decoding with conformal calibration and adaptive exit: simulation validation and five-stage real-data assessment

Chen. Research Square (preprint), 2026. [doi:10.21203/rs.3.rs-11134147/v1](https://doi.org/10.21203/rs.3.rs-11134147/v1)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to 30 Spanish sentences | Listening to continuous speech |  | ● Standard (Perception only; the dataset's covert-rehearsal epochs are not decoded.) |
| M02 Teacher signal | Stimulus Hilbert envelope; listen-versus-rest square wave | Stimulus envelope |  | ● Standard (The square wave marks task state, not speech content.) |
| M03 Train / calibrate | Per-subject ridge and MLP tiers; 10% calibration segment; online factor update | Per-subject backward decoder |  | ● Standard (The online update needs the true envelope at each step (Eq. 3).) |
| M04 Use-time act | Listening epochs of 4-5 s sentences, 3 subjects | Listening to speech |  | ● Standard (No production or covert condition decoded.) |
| M05 Sensing | 16 of 64 EEG channels at 128 Hz (14 in stage 6) | Scalp EEG |  | ● Standard (56 subjects available; 3 used in the main stages.) |
| M06 Decoding | Ridge decoder plus two MLP residual tiers on band powers (2 Hz resolution); 2-50 Hz temporal TRF in stage 6 | Linear backward decoder on time-lagged time-domain EEG |  | ● Standard (Deployable form is the linear TRF; the MLP cascade loses to it (Sec. 3.6); band-power input carries no time-locked structure (Sec. 3.3).) |
| M07 Runtime aids | None | None |  | – Not applicable (No lexicon or language model.) |
| M08 Output | Quantile error bound scaled by a split-conformal factor, gating a three-tier exit; online adaptive recalibration | Threshold on a decoder confidence score | 5 of 8,995 | ▲ Ahead (None of 5 earlier gated neural decoders calibrates conformally or recalibrates online; the update needs the true signal (Eq. 3).) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Hilbert envelope of the stimulus audio aligned to perception onsets | Stimulus envelope |  | ● Standard (Audio aligned to event onsets.) |
| M12 Evaluation | Per-subject temporal split 50/10/40 with 5 s buffers; Pearson r and coverage; group tests on 9-11 of 56 | Per-subject cross-validation, Pearson r against a null |  | ● Standard (No null or run spread for square-wave r values.) |
| M13 Hardware & limits | Offline; 38% energy saving in simulation only | Offline analysis |  | ● Standard (No real-data or on-device compute.) |

</details>

## Verdict

The envelope result [[1]](#ref-1) has no shared measure, since earlier decoders on these recordings classify perceived sentences [[2]](#ref-2) or generate them (48.92% accuracy, mixed-subject) [[3]](#ref-3), and no individual tracks the envelope: the largest value, |r| = 0.194 (sub-009, negative), is attributed to segment-level desynchronization (Sec. 3.3), a raw-pipeline value of similar size vanishes after a 2 Hz high-pass (Sec. 3.7.1), and time-locked tracking is only a group effect with every individual r below 0.03 (Table 4). The conformal exit (M08) is ahead by design: none of 5 earlier neural decoders that gate output on confidence calibrates the gate conformally or recalibrates it online (Appendix), but its online update needs the true signal at every step (Eq. 3), which produced or imagined speech, the framing of Sec. 1, does not supply. The decoder (M06) is standard: the MLP cascade loses to the linear baseline, leaving the usual linear TRF as the deployable form (Sec. 3.6). Coverage of 85.0% held equally on listen-versus-rest labels and a motor-imagery control (Table 2), so it tests calibration, not decoding. The claim that the framework "is validated both in simulation and real-EEG scenarios" (Abstract) overstates a record of 7-29% static coverage before and 0.1-98.3% after block repair, then 99.1% and 99.7% against an 85% target with one subject at 0.1% (Sec. 3.3, Table 3).

## Against the field, component by component

### M08 Output gating: conformal error bound and adaptive exit

**Usual approach:** all 5 earlier decoders in the screened population that gate output on confidence threshold a posterior or score (Appendix): dynamic stopping on fused language-model and EEG posteriors [[4]](#ref-4), [[5]](#ref-5) or on an auditory-ERP word classifier [[6]](#ref-6), one score stream [[7]](#ref-7), and calibrated ensemble confidence with abstention for overt-speech EEG [[8]](#ref-8). None of the 5 calibrates its threshold conformally or updates it online (Appendix). [Concurrent] work keeps decoder uncertainty apart from the language prior [[9]](#ref-9).

**State of the art:** no neural speech decoder reports coverage of a continuous error bound. With EMG, static inductive conformal prediction gave silent-speech classifiers regions "with a guaranteed error rate" in 2020 [[10]](#ref-10); the paper cites no calibrated speech decoder (References).

The static factor drifts six-fold across subjects (0.83 to 4.98, Sec. 3.4). The update needs |y_t − ŷ_t| at every step (Eq. 3), as any adaptive conformal update does; listening supplies it, produced or imagined speech does not. Because exit requires κ·ê ≤ ε (Sec. 2.2), the larger κ behind 99% coverage implies fewer exits at the same ε; no exit rate under recalibration is given (Table 3), and exit rates drift from 19.9% to 96.4% at fixed parameters (F4). The author concedes the over-coverage (Sec. 4.2). Verdict: ahead by design, within those limits.

### M06 Decoder: cascade on band-power features

**Usual approach:** a linear backward (stimulus-reconstruction) decoder on time-lagged time-domain EEG fitted per subject [[11]](#ref-11); network decoders since 2022 keep time-domain input [[12]](#ref-12), [[13]](#ref-13).

**State of the art:** on other recordings, subject-specific VLAAI models (2023) reach a median r of 0.25 [[12]](#ref-12). Here the stage-6 temporal TRF is null at group level (t = −0.810, p = 0.444, 0 of 9), and temporal CCA is significant only at group level (t = 5.24, p = 0.0004) with every individual r below 0.03 (Table 4).

The paper's band-power input (Sec. 2.4) carries no time-locked structure by the author's own tests: the lag scan is flat (Sec. 3.3) and band-power CCA is a segment-level false positive (F12). The stage-6 chain follows the dataset's official pipeline, with the 2 Hz high-pass given as "the cure for drift artifact" (Sec. 3.7.2). The cascade does not help (−0.177 against −0.207 for the linear baseline, sub-009, Sec. 3.6), and the author's deployable profile is the linear TRF. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to 30 Spanish sentences | Listening to continuous speech | – | standard |
| M02 Training-only supervision | Stimulus Hilbert envelope; listen-versus-rest square wave | Stimulus envelope | – | standard |
| M03 Training and adaptation | Per-subject ridge and MLP tiers; 10% calibration segment; online factor update | Per-subject backward decoder | – | standard |
| M04 Use-time action | Listening epochs of 4-5 s sentences, 3 subjects | Listening to speech | – | standard |
| M05 Sensors | 16 of 64 EEG channels at 128 Hz (14 in stage 6) | Scalp EEG | – | standard |
| M06 Processing and decoding | Ridge decoder plus two MLP residual tiers on band powers (2 Hz resolution); 2-50 Hz temporal TRF in stage 6 | Linear backward decoder on time-lagged time-domain EEG | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Quantile error bound scaled by a split-conformal factor, gating a three-tier exit; online adaptive recalibration | Threshold on a decoder confidence score (5) | – | ahead |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Hilbert envelope of the stimulus audio aligned to perception onsets | Stimulus envelope | – | standard |
| M12 Evaluation | Per-subject temporal split 50/10/40 with 5 s buffers; Pearson r and coverage; group tests on 9-11 of 56 | Per-subject cross-validation, Pearson r against a null | – | standard |
| M13 Device and cost | Offline; 38% energy saving in simulation only | Offline analysis | – | standard |

## Where the claims outrun the evidence

- Two explanations for sub-009 conflict: Sec. 3.3 reads its |r| = 0.194 as ERD, while Sec. 3.7.1 (F10a) shows that a value of similar size from an unfiltered pipeline is slow drift. The stage-3 pipeline has no high-pass (Sec. 2.4), and its value is not re-tested after one.
- The 85.0% coverage streak (Sec. 3.2) is identical for speech perception and the motor-imagery "task-mismatch control" (Table 2); split-conformal coverage holds for any predictor on exchangeable data.
- The 38% energy reduction is simulated (Sec. 3.1); no real-data compute is reported.
- Stage-6 group tests use 9-11 of 56 subjects, a rolling sample (Sec. 2.5).

## What the field needs next

- M08: online recalibration without true targets at use time, scored by coverage, exit rate and compute together.
- M06: a time-domain linear backward decoder on all 56 subjects, as in [[11]](#ref-11), [[13]](#ref-13).
- M12: coverage and exit gains against a shuffled-label decoder, with a permutation null.
- M04: the same calibration on the dataset's covert-rehearsal epochs.

## Questions for the authors

- What exit rate and compute saving did ACI produce for sub-009 and sub-002?
- Does the stage-3 sub-009 correlation survive the 2 Hz high-pass?

## Appendix: literature search

- Earlier decoders on the same recordings: perceived-sentence classification [[2]](#ref-2); sentence generation [[3]](#ref-3); neither reports envelope correlation or coverage.
- Window: target first public 2026-09 (Research Square v1, posted 2026-09-25); prior before 2026-03; [concurrent] 2026-03 to 2027-03; [later] after 2027-03.
- M06, eeg-speech-envelope-decoder-architecture (topic table, appended). Inclusion rule: decoders that reconstruct the speech envelope (or relate continuous speech features to EEG) from scalp or ear EEG recorded during listening: linear backward decoders and CCA, nonlinear network reconstruction, and network match/mismatch models; attention decoding counts when it works through envelope reconstruction; MEG, forward-only neurophysiology, reviews, toolboxes, intracranial recordings and production tasks excluded; versions merged. Counts in the topic table: 7,345 unique studies slot-filled; 165 unique studies by pattern match. Design labels per study for the 33 decoders first public before 2022-03: linear backward decoder or CCA 27, nonlinear network reconstruction 3, networks taking EEG and speech 3 (tier: pattern match, screened per study). Candidates first public from 2022-03 to 2026-03 carry no design labels in the topic table (181 records without a decision), so no count is given at the target's time. Time-domain input in the decoders compared: [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13). State of the art: subject-specific VLAAI, median r 0.25 on another dataset [[12]](#ref-12) (prior). Known-item recall of the topic table: 1.0 (6 of 6).
- M08, neural-decoder-confidence-gated-output (topic table, appended). Inclusion rule: language or communication decoders driven by a neural recording (EEG, MEG, ECoG, intracortical, fMRI, fNIRS) that accept, withhold, stop or expand their output according to a confidence or uncertainty score (dynamic stopping, confidence thresholds, abstention, prediction sets, conformal calibration); event detection thresholds, statistical thresholds, motor and neurofeedback tasks, reviews and future-work mentions excluded; perception decoders count when they gate their output on confidence, as here; versions counted once. Under this boundary the 158 excluded records were screened again: 1 added (auditory-ERP word decoder with dynamic stopping [[6]](#ref-6)), 1 [concurrent] mention, 0 unclassified (3 records without source text are not neural decoders). Counts in the topic table: 3,268 unique studies slot-filled; 6 unique studies by pattern match plus 160 further records by keyword matches in the main text. Design labels per study for the 5 prior decoders: threshold on a fused posterior 2 [[4]](#ref-4), [[5]](#ref-5), threshold on one score stream 2 [[6]](#ref-6), [[7]](#ref-7), calibrated ensemble confidence with abstention 1 [[8]](#ref-8); conformal calibration 0 of 5; online recalibration of the threshold 0 of 5 (tier: confirmed). [Concurrent]: 3 (co-control of decoder uncertainty and language prior; an SSVEP speller threshold; confidence-aware trie decoding); date unresolved: 2. Keyword scan of the whole collection for conformal prediction, inference or calibration: the target and two EMG silent-speech classifiers with static conformal prediction (Zhang 2020 [[10]](#ref-10); a 2021 Bi-LSTM conformal predictor); adaptive conformal inference appears in no other decoder. Known-item recall in this run: 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chen, D. “Brain-inspired cascaded EEG speech decoding with conformal calibration and adaptive exit: simulation validation and five-stage real-data assessment.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-11134147/v1](https://doi.org/10.21203/rs.3.rs-11134147/v1). Target. Preprint v1. [wiki: doi-10.21203-rs.3.rs-11134147-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-11134147-v1/article.md) [wiki: doi-10.21203-rs.3.rs-11134147v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-11134147v1/article.md)
2. <a id="ref-2"></a>Valle, C., Mendez-Orellana, C., Herff, C., Rodriguez-Fernandez, M. “Identification of perceived sentences using deep neural networks in EEG.” *Journal of Neural Engineering*, 2024, 21(5). doi:[10.1088/1741-2552/ad88a3](https://doi.org/10.1088/1741-2552/ad88a3). Prior; the dataset owners' decoder.
3. <a id="ref-3"></a>Rastogi, S., Dadwal, H., Modi, K., Bedi, J., Singh, J. “Towards Sentence Level Imagined Speech Generation from EEG signals.” *Proc. Interspeech 2025*, 2025, 5558-5562. doi:[10.21437/Interspeech.2025-2752](https://doi.org/10.21437/Interspeech.2025-2752). Prior. [wiki: isca-rastogi25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rastogi25_interspeech/article.md) [wiki: isca-rastogi25-imagsent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rastogi25-imagsent/article.md)
4. <a id="ref-4"></a>Oken, B. S., Orhan, U., Roark, B., Erdogmus, D., Fowler, A., Mooney, A., et al. “Brain-Computer Interface With Language Model-Electroencephalography Fusion for Locked-In Syndrome.” *Neurorehabilitation and Neural Repair*, 2014, 28(4), 387-394. doi:[10.1177/1545968313516867](https://doi.org/10.1177/1545968313516867). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-computer-interface-with-language-model-electroencephalography-fusion-for-locked-in-syndrome) [wiki: pmc-3989447-rsvpkbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3989447-rsvpkbci/article.md)
5. <a id="ref-5"></a>Chandravadia, N., Pendekanti, S., Roberts, D., Tran, R., Panchavati, S., Arnold, C., et al. “Comparing P300 flashing paradigms in online typing with language models.” *PLOS ONE*, 2025, 20(2), e0303390. doi:[10.1371/journal.pone.0303390](https://doi.org/10.1371/journal.pone.0303390). Prior. [wiki: pmc-11790102-p300lm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11790102-p300lm/article.md)
6. <a id="ref-6"></a>Musso, M., Hübner, D., Schwarzkopf, S., Bernodusson, M., LeVan, P., Weiller, C., et al. “Aphasia recovery by language training using a brain-computer interface: a proof-of-concept study.” *Brain Communications*, 2022. doi:[10.1093/braincomms/fcac008](https://doi.org/10.1093/braincomms/fcac008). Prior. [wiki: pmc-8846581-aphasiabci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8846581-aphasiabci/article.md)
7. <a id="ref-7"></a>Li, J., Chen, J., Shen, F., Yang, J., Li, J., Yuan, Z., et al. “Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2601.20447](https://doi.org/10.48550/arXiv.2601.20447). arXiv:[2601.20447](https://arxiv.org/abs/2601.20447). Prior. [wiki: arxiv-2601.20447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.20447/article.md)
8. <a id="ref-8"></a>Kim, S., Ko, B., Lee, S. “Confidence-Aware Neural Decoding of Overt Speech from EEG: Toward Robust Brain-Computer Interfaces.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2511.07890](https://doi.org/10.48550/arXiv.2511.07890). arXiv:[2511.07890](https://arxiv.org/abs/2511.07890). Prior; later in the 2026 14th International Conference on Brain-Computer Interface, doi:10.1109/BCI69045.2026.11435059.
9. <a id="ref-9"></a>Huang, J., Narasimha, S. M., Patel, A. N., Sristi, R. D., Mishne, G., Gilja, V. “Probabilistic Co-Control in Brain-Computer Interfaces: Uncertainty as a Control Signal in Brain-to-Text Decoding.” *bioRxiv*, 2026. doi:[10.64898/2026.04.02.715749](https://doi.org/10.64898/2026.04.02.715749). Concurrent. [concurrent] [wiki: doi-10.64898-2026.04.02.715749-cocontrol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.04.02.715749-cocontrol/article.md)
10. <a id="ref-10"></a>Zhang, M., Wang, Y., Zhang, W., Yang, M., Luo, Z., Li, G. “Inductive conformal prediction for silent speech recognition.” *Journal of Neural Engineering*, 2020, 17(6), 066019. doi:[10.1088/1741-2552/ab7ba0](https://doi.org/10.1088/1741-2552/ab7ba0). Prior; surface EMG.
11. <a id="ref-11"></a>Vanthornhout, J., Decruy, L., Wouters, J., Simon, J. Z., Francart, T. “Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope.” *Journal of the Association for Research in Otolaryngology*, 2018, 19(2), 181-191. doi:[10.1007/s10162-018-0654-z](https://doi.org/10.1007/s10162-018-0654-z). Prior. [wiki: pmc-5878153-entrainment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5878153-entrainment/article.md)
12. <a id="ref-12"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13, 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; bioRxiv 10.1101/2022.09.28.509945 first. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
13. <a id="ref-13"></a>Liu, R., Liu, C., Cui, D., Zhang, H., Xu, X., Duan, Y., et al. “ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals.” *Trends in Hearing*, 2024, 28. doi:[10.1177/23312165241282872](https://doi.org/10.1177/23312165241282872). Prior. [wiki: doi-10.1177-23312165241282872](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1177-23312165241282872/article.md) [wiki: pmc-11489951-adt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt/article.md) [wiki: pmc-11489951-adt-envelope](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt-envelope/article.md)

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
- [`components/M06/eeg-speech-envelope-decoder-architecture.csv`](../../components/M06/eeg-speech-envelope-decoder-architecture.csv): M06 topic "eeg-speech-envelope-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 27, 6 read in full)
- [`components/M08/neural-decoder-confidence-gated-output.csv`](../../components/M08/neural-decoder-confidence-gated-output.csv): M08 topic "neural-decoder-confidence-gated-output", every candidate paper with its decision (3268 slot-filled, 6 pattern match, usual design in 3, 4 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces: Regionally Distributed Sensor Placement Strategy Considering Articulatory Dynamics](../efficient-sensor-configuration-for-accelerometer-based-silent-speech-interfaces/) (2026). No matched result exists for its 92.30% on 100 silent words with five face and neck accelerometers; the subset search is standard and its five-sensor coverage test is confounded.
- [Evaluating the Intelligibility-Articulatory Fidelity Trade-Off in Speaker-Dependent Articulatory Copy Synthesis](../evaluating-the-intelligibility-articulatory-fidelity-trade-off-in-speaker-dependent-articulatory-cop/) (2026). Decoder acoustic loss and joint WER/EMA scoring are standard; best EMA r 0.291 matches the reimplemented baseline 0.289, and the trade-off rests on one seed.
- [Interpretable MEG Decoding of Perceived Speech: Cortical Sources and the Stimulus Features That Drive Retrieval](../interpretable-meg-decoding-of-perceived-speech-cortical-sources-and-the-stimulus-features-that-d/) (2026). No shared measure: 39.75% top-1 among 1,005 MEG-MASC windows vs a prior 41.3% on another bank. First source-mapped deep front end for this task; which speech features it uses stays unranked.
- [NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction](../nasovoce/) (2026). No shared measure with earlier whisper wearables: about 14% whispered word error at 0 dB SNR, but noise was added to the microphone only, so robustness in real noise is unmeasured.
- [Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise](../soft-multiaxial-strain-mapping-interface-with-ai-driven-decoding-for-silent-speech-in-noise/) (2026). A camera-tracked strain choker reaches 85.8% on 26 words, below earlier wearables (95.25% on 20, 97.4% on 93); its subject-independent split cannot be reproduced from the paper.
- [SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces](../sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces/) (2026). First open-vocabulary silent speech result from acoustic-sensing glasses (26.3% WER, one speaker); the same test set now reaches 14.9% with a language model and ensembling.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
