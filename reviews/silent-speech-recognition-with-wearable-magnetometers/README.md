# Silent Speech Recognition with Wearable Magnetometers

Dash, Kittle, Gerrard, Csaky, Gonzalez, Taylor, Llinas, Labanowski, Deka and Yun. bioRxiv preprint, 2025. [doi:10.1101/2025.08.04.668236](https://doi.org/10.1101/2025.08.04.668236)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Per-user recordings, one session; pooled data of the other users for the cross-user model | Per-speaker recordings |  | ● Standard (9 headphone users, 2 necklace users.) |
| M02 Teacher signal | Class labels of the displayed prompts | Class labels |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | Leave-one-user-out model with 1-20 calibration trials per class | Per-user training |  | ● Standard (25.9% without calibration, 86.5% with 20 trials per class (Sec. 2.2).) |
| M04 Use-time act | Prompted, trial-based silent articulation | Prompted isolated items |  | ● Standard (1.5 s trials; overt speech only on the necklace.) |
| M05 Sensing | Magnetometers with no marker on the articulators: 20 two-axis OPMs in headphones (shielded room); 16 single-axis sensors in a necklace (ambient) | Attached EMA coils | 32 of 49 | ▲ Ahead (First silent-speech recognizer from magnetometers without attached magnets or coils; 9 users and a second sensor type. Marker-based results (98.7% on 57 voiced words) are voiced and not comparable.) |
| M06 Decoding | Channel covariance + ridge classifier; compact CNN across users | Hand-crafted features + linear classifier |  | ● Standard (26 linear classifiers screened on the cross-validation folds (Sec. 4.2.4).) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed-set classification.) |
| M08 Output | Command or word class | Class label |  | ● Standard (12 commands; 11 words.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Displayed prompt as label | Prompt as label |  | ● Standard (No check that articulation was silent beyond instruction.) |
| M12 Evaluation | 8-fold cross-validation within user; mean and SD over 9 users | One split per user, mean over users |  | ● Standard (The lead over the cited ExG+IMU result is not tested (Sec. 2.1).) |
| M13 Hardware & limits | Offline; headphone sensors inside a magnetically shielded room | Offline laboratory study |  | ● Standard (No latency or power reported.) |

</details>

## Verdict

On accuracy the headphone system's 85.95% on 12 silent commands (9 users, per-user models, shielded room) [[1]](#ref-1) stood below the best earlier silent closed-vocabulary result, 95.13% on 65 mouthed words over nine speakers with surface EMG [[2]](#ref-2), and about 6 points above the roughly 80% the authors cite for ExG and IMU headphones on the same commands [[3]](#ref-3)<!--calc-->; its standing rests on its sensing class, as the first such recognizer with no magnet or coil on the articulators (Appendix), and no later marker-free result has replaced it. The sensing component (M05) is ahead: none of the 49 earlier speech decoders driven by magnetically sensed articulators works without attached markers (Appendix), and the result repeats over nine users and on a second sensor type in a necklace. The weakest claim is the lead over ExG and IMU headphones: at 20 trials per command the magnetometer system is at about 80%, the cited figure, and neither a matched data amount nor a test of the gap is given. "Generalization across individuals" holds only with calibration (25.9% for an unseen user without it), and the ambient claim rests on the necklace alone, which the methods describe inconsistently.

## Against the field, component by component

### M05 Sensors: magnetometers without articulator markers

**Usual approach:** Magnetic speech decoders have always attached markers: 32 of the 49 earlier decoders track articulograph coils glued to tongue and lips, the other 17 glued or implanted magnets read by magnetometers (Appendix) [[4]](#ref-4), [[5]](#ref-5). The paper senses the muscles themselves: 20 optically pumped magnetometers in headphones, 16 single-axis sensors around the neck.

**State of the art:** No marker-free result exists besides this paper (Appendix). With attached markers, glued magnets gave 98.7% word accuracy on 57 voiced words for one speaker (2010) [[4]](#ref-4), and coils gave 94.31% per speaker on 12 voiced phrases over seven speakers (2014) [[6]](#ref-6). Both are voiced and marker-based, so the gap to 85.95% on silent commands is not like-for-like.

The verdict is ahead by first demonstration. The deciding priors, read, all attach markers: glued pellets [[4]](#ref-4), a tongue tracer [[5]](#ref-5) and coils in 32 studies (Appendix). It repeats: 8 of 9 headphone users exceed 80% (Sec. 2.1), seven of the 20 headphone sensors keep the average above 80% with selection made inside the training folds (Sec. 4.2.4), and the necklace decodes overt speech at 90% and silent speech at about 71% on 11 similar words [[1]](#ref-1). The headphone results come from a shielded room with about 25,000-fold static attenuation (Sec. 4.1.1), and the authors state that ambient headphone use needs further work (Sec. 3.4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Per-user recordings, one session; pooled data of the other users for the cross-user model | Per-speaker recordings | – | standard |
| M02 Training-only supervision | Class labels of the displayed prompts | Class labels | – | standard |
| M03 Training and adaptation | Leave-one-user-out model with 1-20 calibration trials per class | Per-user training | – | standard |
| M04 Use-time action | Prompted, trial-based silent articulation | Prompted isolated items | – | standard |
| M05 Sensors | Magnetometers with no marker on the articulators: 20 two-axis OPMs in headphones (shielded room); 16 single-axis sensors in a necklace (ambient) | Attached EMA coils (32) | – | ahead |
| M06 Processing and decoding | Channel covariance + ridge classifier; compact CNN across users | Hand-crafted features + linear classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Command or word class | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Displayed prompt as label | Prompt as label | – | standard |
| M12 Evaluation | 8-fold cross-validation within user; mean and SD over 9 users | One split per user, mean over users | – | standard |
| M13 Device and cost | Offline; headphone sensors inside a magnetically shielded room | Offline laboratory study | – | standard |

## Where the claims outrun the evidence

- **The lead over ExG and IMU headphones.** The abstract claims the system is "significantly outperforming previously reported state-of-the-art wearable headphones". The 85.95% uses 40 trials per command; at 20 trials the same system is at about 80% (Supplementary Fig. S3), equal to the cited figure [[3]](#ref-3), and the paper does not match the two in trials or recording conditions. No test against the prior's per-user spread is reported (Sec. 2.1). The classifier family was chosen from 26 candidates by mean accuracy on the reporting folds; only its hyperparameters were tuned with nested cross-validation (Sec. 4.2.4). All users are company employees (Sec. 4.1.5).
- **Generalization across users.** Without calibration the cross-user model scores 25.9% on 12 classes (Sec. 2.2; the authors cite placement, head size and the nine-user sample); 20 calibration trials per class bring it to 86.5%. Coil tracking crossed speakers at 95.90% with no labelled target-speaker data, after per-speaker normalization of coil positions [[6]](#ref-6); the target's sensors give no positions to normalize, so here "generalization" means calibration, not transfer.
- **"First proof of concept" for ambient use.** Magnetometers reading glued magnets ran unshielded in 2010 [[4]](#ref-4) and in participants' homes [[5]](#ref-5). What is new is ambient sensing without markers, resting on two users and about 71% silent accuracy (Sec. 2.3). The methods also contradict themselves: "All experiments were conducted inside a magnetically shielded room" (Sec. 4.1.1) against the necklace task "performed in ambient conditions" (Sec. 4.1.4).
- **Rivaling the EMG necklace.** The necklace's per-user 90% overt is near the 92.7% of a classifier pooled over two speakers with ten neck EMG electrodes on 11 vocalized words [[7]](#ref-7), which the paper calls user-dependent (Sec. 1); a silent claim needs the silent 71%, and both sides rest on two people.

## What the field needs next

- M05/M12: the headphone array recorded unshielded, and worn together with ExG+IMU, matched in trials per command, to settle the headphone comparison.
- M03: an across-user alignment of magnetometer signals, the counterpart of coil-position normalization [[6]](#ref-6), tested before calibration.

## Questions for the authors

- Why was the ExG and IMU comparison not run at a matched number of trials per command and in a matched environment, given about 80% at 20 trials (Supplementary Fig. S3)?
- Were the necklace sessions recorded inside or outside the shielded room?
- Are the two necklace users among the nine headphone users, and what chance level do the one-sample tests use?

## Appendix: literature search

M05, magnetometer-speech-sensing. Inclusion rule: speech decoders (word, command, phone or sentence recognition, or speech synthesis) whose test input is measured with magnetic sensors on or near the face, jaw, tongue or neck: attached articulograph coils, attached permanent magnets read by magnetometers, or magnetometers that sense the muscles without a marker. Magnetoencephalography and other brain recordings, acoustic-to-articulatory inversion, talking heads, corpora, tools, reviews and magnetic head or hand tracking are excluded; versions count once. Prior = first public before 2025-02; [concurrent] 2025-02 to 2026-02.

Counts: slot-filled 7,329 unique studies in the collection; keyword matches in titles and component records 352 unique studies, plus 43 records matched in the main text only; every candidate decided: 49 prior unique decoders included (versions merged by real title), no [concurrent] or [later] decoder besides the target, all others excluded (inversion, phonetic analysis, animation, corpora, reviews, brain recordings, other signals, or citing mentions only). Usual design (confirmed): attached articulograph coils 32 of 49; attached permanent magnets read by magnetometers 17 of 49; magnetometers without markers 0 of 49. Main-text keyword matches for magnetomyography over the whole collection: 2 records, the target and a muscle-interface review; 16 records mention mechanomyography, none with magnetometers on speech muscles (the glasses studies use microphones, pressure sensors and piezo films). Recall sample: 30 keyword-matched records drawn at random, each read at the matching passage, no marker-free magnetic decoder among them. Known-item recall 1.0 (2 of 2). Target references: one is a magnetic speech decoder [[5]](#ref-5) (included); the headphone comparator [[3]](#ref-3) is taken at the value the target reports; the remaining cited works (EMG, inertial and acoustic wearables, gesture magnetomyography, methods) fall outside the rule. Read in full: [[4]](#ref-4) (prior, strongest marker-based result), [[6]](#ref-6) (prior, 12-class multi-speaker result), [[5]](#ref-5) (prior); [[2]](#ref-2) read at the matching passage for the silent closed-vocabulary anchor (EMG, outside this population); [[7]](#ref-7) read at the matching passage for the necklace comparison.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Dash, D., Kittle, E., Gerrard, I., Csaky, R., Gonzalez, G., Taylor, D., et al. “Silent Speech Recognition with Wearable Magnetometers.” *bioRxiv*, 2025. doi:[10.1101/2025.08.04.668236](https://doi.org/10.1101/2025.08.04.668236). Target. [wiki: doi-10.1101-2025.08.04.668236](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.04.668236/article.md)
2. <a id="ref-2"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; best earlier silent closed-vocabulary result (65 mouthed words, nine speakers, surface EMG). [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md)
3. <a id="ref-3"></a>Srivastava, T., Winters, R. M., Gable, T., Wang, Y. T., LaScala, T., Tashev, I. J. “Whispering Wearables: Multimodal Approach to Silent Speech Recognition with Head-Worn Devices.” *Proc. International Conference on Multimodal Interaction (ICMI)*, 2024, 214-223. doi:[10.1145/3678957.3685720](https://doi.org/10.1145/3678957.3685720). Prior; ExG and IMU headphones on the same 12 commands, value as reported by the target.
4. <a id="ref-4"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing.” *Proc. Interspeech 2010*, 2010, 246-249. doi:[10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102). Prior; deciding prior for M05 (permanent magnets sensed by magnetometers, unshielded). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing) [wiki: isca-hofe10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10/article.md) [wiki: isca-hofe10-magsense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10-magsense/article.md) [wiki: isca-hofe10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10_interspeech/article.md)
5. <a id="ref-5"></a>Cao, B., Ravi, S., Sebkhi, N., Bhavsar, A., Inan, O. T., Xu, W., et al. “MagTrack: A Wearable Tongue Motion Tracking System for Silent Speech Interfaces.” *Journal of Speech, Language, and Hearing Research*, 2023, 66(8S), 3206-3221. doi:[10.1044/2023_JSLHR-22-00319](https://doi.org/10.1044/2023_JSLHR-22-00319). Prior; deciding prior for M05 (wearable magnet tracking recorded at home). [wiki: doi-10.1044-2023_jslhr-22-00319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1044-2023_jslhr-22-00319/article.md)
6. <a id="ref-6"></a>Wang, J., Samal, A., Green, J. R. “Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition.” *Proc. Interspeech 2014*, 2014, 1179-1183. doi:[10.21437/Interspeech.2014-299](https://doi.org/10.21437/Interspeech.2014-299). Prior; 12-class multi-speaker result from attached articulograph coils, voiced. [wiki: isca-wang14g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14g_interspeech/article.md) [wiki: isca-wang14g-crossspeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14g-crossspeaker/article.md)
7. <a id="ref-7"></a>Wu, P., Kaveh, R., Nautiyal, R., Zhang, C., Guo, A., Kachinthaya, A., et al. “Towards EMG-to-Speech with Necklace Form Factor.” *Proc. Interspeech 2024*, 2024, 402-406. doi:[10.21437/Interspeech.2024-1568](https://doi.org/10.21437/Interspeech.2024-1568). arXiv:[2407.21345](https://arxiv.org/abs/2407.21345). Prior; EMG necklace on 11 words, the authors' comparator for the necklace. [wiki: isca-wu24k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu24k_interspeech/article.md) [wiki: arxiv-2407.21345](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.21345/article.md) [wiki: doi-10.48550-arxiv.2407.21345](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.48550-arxiv.2407.21345/article.md)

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
- [`components/M05/magnetometer-speech-sensing.csv`](../../components/M05/magnetometer-speech-sensing.csv): M05 topic "magnetometer-speech-sensing", every candidate paper with its decision (7329 slot-filled, 352 pattern match, usual design in 32, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
