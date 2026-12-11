# Silent Speech Recognition with Wearable Magnetometers

Dash, Kittle, Gerrard, Csaky, Gonzalez, Taylor, Llinas, Labanowski, Deka and Yun. bioRxiv preprint, 2025. [doi:10.1101/2025.08.04.668236](https://doi.org/10.1101/2025.08.04.668236)

## Verdict

As the first silent-speech recognizer that uses magnetometers with no magnet or coil on the articulators (Appendix), the headphone system's 85.95% on 12 silent commands (9 users, per-user models, shielded room) [[1]](#ref-1) sits about 6 points above the roughly 80% the authors cite for ExG and IMU headphones on the same commands [[2]](#ref-2)<!--calc-->, but below the 94.31% that attached articulograph coils reached on 12 voiced phrases in 2014 [[3]](#ref-3); no later marker-free result has replaced it. The sensing component (M05) is ahead: none of the 49 earlier speech decoders driven by magnetically sensed articulators works without attached markers (Appendix), and the result repeats over nine users and on a second sensor type in a necklace; the cross-user model (M03), classifiers and evaluation are standard. The weakest claim is the lead over ExG and IMU headphones: at 20 trials per command the magnetometer system is at about 80%, the cited figure, and neither the prior's data amount nor a test of the gap is given. "Generalization across individuals" holds only with calibration (25.9% for an unseen user without it), and the ambient claim rests on the necklace alone.

## Against the field, component by component

### M05 Sensors: magnetometers without articulator markers

**Usual approach:** Magnetic speech decoders have always attached something to the articulators: 32 of the 49 earlier decoders track wired articulograph coils glued to the tongue and lips, and the other 17 glue or implant permanent magnets read by magnetometers (Appendix) [[4]](#ref-4), [[5]](#ref-5). The paper drops the marker and senses the speech muscles themselves, with 20 optically pumped magnetometers in headphones and 16 single-axis sensors around the neck.

**State of the art:** On a matched 12-class vocabulary, attached coils gave 94.31% per speaker and 95.90% across seven speakers after shape normalization, on phrases spoken aloud (2014) [[3]](#ref-3). The paper's 85.95% on silent commands is the only marker-free value (Appendix), 8.4 points lower<!--calc-->, with silent rather than voiced articulation on its side, so the gap is not a like-for-like deficit.

The verdict is ahead by first demonstration. The deciding priors were read: Hofe et al. glue pellets to the lips and tongue [[4]](#ref-4), MagTrack tracks a tongue tracer [[5]](#ref-5), and the 32 coil studies all attach sensors (Appendix). It repeats: 8 of 9 headphone users exceed 80% (Sec. 2.1), seven of the 20 headphone sensors keep the average above 80% (Fig. 2C), and the necklace decodes overt speech at 90% and silent speech at about 71% on 11 similar words [[1]](#ref-1). The headphone results come from a shielded room with about 25,000-fold static attenuation (Sec. 4.1.3); the authors state that ambient headphone use still needs placement, interference and signal-processing work (Sec. 3.4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Per-user recordings, one session; pooled data of the other users for the cross-user model | Per-speaker recordings | – | standard |
| M02 Training-only supervision | Class labels of the displayed prompts | Class labels | – | standard |
| M03 Training and adaptation | Leave-one-user-out model with 1-20 calibration trials per class | Per-user training; cross-user tests rare | – | standard |
| M04 Use-time action | Prompted, trial-based silent articulation | Prompted isolated items | – | standard |
| M05 Sensors | Magnetometers with no marker on the articulators: 20 two-axis OPMs in headphones (shielded room); 16 single-axis sensors in a necklace (ambient) | Attached EMA coils (32) | 94.31% on 12 voiced phrases with attached EMA coils [[3]](#ref-3); no marker-free result besides this paper | ahead |
| M06 Processing and decoding | Channel covariance + ridge classifier; compact CNN across users | Hand-crafted features + linear classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Command or word class | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Displayed prompt as label | Prompt as label | – | standard |
| M12 Evaluation | 8-fold cross-validation within user; mean and SD over 9 users | One split per user, mean over users | – | standard |
| M13 Device and cost | Offline; headphone sensors inside a magnetically shielded room | Offline laboratory study | – | standard |

## Where the claims outrun the evidence

- **The lead over ExG and IMU headphones.** The abstract claims the system is "significantly outperforming previously reported state-of-the-art wearable headphones". The 85.95% uses 40 trials per command; at 20 trials the same system is at about 80% (Supplementary Fig. S3), equal to the cited figure [[2]](#ref-2), and the prior's trial count and recording conditions are not given. No test against the prior's per-user spread is reported (Sec. 2.1), and the classifier was chosen from 26 candidates by mean accuracy on the same cross-validation that reports the result (Sec. 4.2.4).
- **Generalization across users.** Without calibration the cross-user model scores 25.9% on 12 classes (Sec. 2.2), which the authors attribute to sensor placement, head size and the nine-user sample; 20 calibration trials per class bring it to 86.5%. Coil tracking crossed speakers at 95.90% with no target-speaker data once articulator shapes were normalized [[3]](#ref-3), so "generalization" here means calibration, not transfer.
- **"First proof of concept" for ambient use.** Magnetometers reading glued magnets ran unshielded in 2010, with the earth's field removed in software [[4]](#ref-4), and MagTrack recorded in participants' homes [[5]](#ref-5). What is new is ambient sensing without markers, resting on two users and about 71% silent accuracy (Sec. 2.3).
- **Rivaling the EMG necklace.** The necklace's 90% overt is near the 92.7% of ten neck EMG electrodes on 11 vocalized words [[6]](#ref-6), but a silent-speech claim needs the silent 71%, and both sides rest on two people.

## What the field needs next

- M05: the headphone array recorded unshielded on the same 12 commands and users, to show what the shielding contributed.
- M05/M12: magnetometers and ExG+IMU worn together, matched in trials per command, to settle the headphone comparison.
- M03: an across-user normalization of sensor positions, as done for coils [[3]](#ref-3), tested before calibration.

## Questions for the authors

- How many trials per command, and what environment, did the cited ExG and IMU result use?
- Were the onset window and the classifier chosen on folds that later report accuracy?
- What is the chance level used for the one-sample tests, and are the necklace and headphone participants the same people?
- Were folds split by time within the session or at random across trials?

## Appendix: literature search

M05, magnetometer-speech-sensing. Inclusion rule: speech decoders (word, command, phone or sentence recognition, or speech synthesis) whose test input is measured with magnetic sensors on or near the face, jaw, tongue or neck: attached articulograph coils, attached permanent magnets read by magnetometers, or magnetometers that sense the muscles without a marker. Magnetoencephalography and other brain recordings, acoustic-to-articulatory inversion, talking heads, corpora, tools, reviews and magnetic head or hand tracking are excluded; versions count once. Prior = first public before 2025-02; [concurrent] 2025-02 to 2026-02.

Counts: slot-filled 7,329 unique studies in the collection; keyword matches in titles and component records 352 unique studies, plus 43 records matched in the main text only; every candidate decided: 49 prior unique decoders included (versions merged by real title), no [concurrent] or [later] decoder besides the target, all others excluded (inversion, phonetic analysis, animation, corpora, reviews, brain recordings, other signals, or citing mentions only). Usual design (confirmed): attached articulograph coils 32 of 49; attached permanent magnets read by magnetometers 17 of 49; magnetometers without markers 0 of 49. Main-text keyword matches for magnetomyography over the whole collection: 2 records, the target and a muscle-interface review; 16 records mention mechanomyography, none with magnetometers on speech muscles (the glasses studies use microphones, pressure sensors and piezo films). Recall sample: 30 keyword-matched records drawn at random, each read at the matching passage, no marker-free magnetic decoder among them. Known-item recall 1.0 (2 of 2). Target references: one is a magnetic speech decoder [[5]](#ref-5) (included); the headphone comparator [[2]](#ref-2) has no record in the collection, so its value is the one the target reports; the remaining cited works (EMG, inertial and acoustic wearables, gesture magnetomyography, methods) fall outside the rule. Read in full: [[4]](#ref-4) (prior), [[3]](#ref-3) (prior, best 12-class result), [[5]](#ref-5) (prior); [[6]](#ref-6) read at the matching passage for the necklace comparison.

## References

Numbered by first citation. BibTeX in the same order and keys: [silent-speech-recognition-with-wearable-magnetometers.bib](silent-speech-recognition-with-wearable-magnetometers.bib).

1. <a id="ref-1"></a>Dash, D., Kittle, E., Gerrard, I., Csaky, R., Gonzalez, G., Taylor, D., et al. “Silent Speech Recognition with Wearable Magnetometers.” *bioRxiv*, 2025. doi:[10.1101/2025.08.04.668236](https://doi.org/10.1101/2025.08.04.668236). Target. [wiki: doi-10.1101-2025.08.04.668236](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.04.668236/article.md)
2. <a id="ref-2"></a>Srivastava, T., Winters, R. M., Gable, T., Wang, Y. T., LaScala, T., Tashev, I. J. “Whispering Wearables: Multimodal Approach to Silent Speech Recognition with Head-Worn Devices.” *Proc. International Conference on Multimodal Interaction (ICMI)*, 2024, 214-223. doi:[10.1145/3678957.3685720](https://doi.org/10.1145/3678957.3685720). Prior; ExG and IMU headphones on the same 12 commands, value as reported by the target.
3. <a id="ref-3"></a>Wang, J., Samal, A., Green, J. R. “Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition.” *Proc. Interspeech 2014*, 2014, 1179-1183. doi:[10.21437/Interspeech.2014-299](https://doi.org/10.21437/Interspeech.2014-299). Prior; best 12-class result from magnetically tracked articulators. [wiki: isca-wang14g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14g_interspeech/article.md) [wiki: isca-wang14g-crossspeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14g-crossspeaker/article.md)
4. <a id="ref-4"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing.” *Proc. Interspeech 2010*, 2010, 246-249. doi:[10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102). Prior; deciding prior for M05 (permanent magnets sensed by magnetometers, unshielded). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing) [wiki: isca-hofe10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10/article.md) [wiki: isca-hofe10-magsense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10-magsense/article.md) [wiki: isca-hofe10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10_interspeech/article.md)
5. <a id="ref-5"></a>Cao, B., Ravi, S., Sebkhi, N., Bhavsar, A., Inan, O. T., Xu, W., et al. “MagTrack: A Wearable Tongue Motion Tracking System for Silent Speech Interfaces.” *Journal of Speech, Language, and Hearing Research*, 2023, 66(8S), 3206-3221. doi:[10.1044/2023_JSLHR-22-00319](https://doi.org/10.1044/2023_JSLHR-22-00319). Prior; deciding prior for M05 (wearable magnet tracking recorded at home). [wiki: doi-10.1044-2023_jslhr-22-00319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1044-2023_jslhr-22-00319/article.md)
6. <a id="ref-6"></a>Wu, P., Kaveh, R., Nautiyal, R., Zhang, C., Guo, A., Kachinthaya, A., et al. “Towards EMG-to-Speech with a Necklace Form Factor.” *Proc. Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-1568](https://doi.org/10.21437/Interspeech.2024-1568). arXiv:[2407.21345](https://arxiv.org/abs/2407.21345). Prior; EMG necklace on 11 words, the authors' comparator for the necklace. [wiki: isca-wu24k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu24k_interspeech/article.md) [wiki: arxiv-2407.21345](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.21345/article.md) [wiki: doi-10.48550-arxiv.2407.21345](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.48550-arxiv.2407.21345/article.md)
