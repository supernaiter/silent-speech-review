# Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor

Panikos Heracleous, Tomomi Kaino, Hiroshi Saruwatari, Kiyohiro Shikano. EURASIP Journal on Advances in Signal Processing, Volume 2007, Article ID 94068 (published online September 2006). [doi:10.1155/2007/94068](https://doi.org/10.1155/2007/94068)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read murmur sentences, one speaker per experiment | Read sentences, one speaker |  | ● Standard (One speaker per experiment.) |
| M02 Teacher signal | Sentence transcripts, supervised adaptation | Transcript labels |  | ● Standard (Transcript creation not described.) |
| M03 Train / calibrate | Iterative MLLR+MAP; Lombard-level and common models | Training in quiet only | 12 of 1,526 | ● Standard (Lombard training new for murmur; one speaker, four times the control data.) |
| M04 Use-time act | GMM, parallel or combined audible and murmur models | One speaking mode | 15 of 5,595 | ● Standard (GMM and parallel methods from 2004.) |
| M05 Sensing | Silicone and stethoscopic NAM microphones | Group NAM microphone | 9 of 7,329 | ● Standard (Silicone sensor published in 2005.) |
| M06 Decoding | Tied-mixture HMMs (3,000 states), MFCC, Julius | HMM recognizer |  | ● Standard (Toolkit decoder.) |
| M07 Runtime aids | 20k vocabulary, newspaper trigram | Toolkit language model |  | ● Standard (Perplexity 87.1.) |
| M08 Output | Text | Text |  | ● Standard (Word accuracy.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Read sentence text, study-collected | Prompt text |  | ● Standard (Utterance lists not given.) |
| M12 Evaluation | 24-48 test utterances, live noise, no repeated runs | Small speaker-dependent tests |  | ● Standard (Live noise undercuts the robustness claim.) |
| M13 Hardware & limits | Skin microphone behind the ear | Skin-contact microphone |  | ● Standard (No cost or wear data.) |

</details>

## Verdict

Published in September 2006, the paper's 93.9% word accuracy on 20k-word Japanese murmur dictation (one male speaker, 48 test utterances, silicon NAM microphone) [[1]](#ref-1) was level with the best, because it is the same experiment the authors reported in September 2005 [[2]](#ref-2) and again in October 2005 [[3]](#ref-3); it stood 0.4 points above their stethoscopic 93.5% on 24 test utterances [[4]](#ref-4)<!--calc-->; no later recognizer in the Appendix population beats it in this condition. All three changed components are standard: the silicon sensor (M05) and the two best ways of switching between audible speech and murmur (M04) were published in 2004-2005 [[5]](#ref-5), [[6]](#ref-6), and the one design new for murmur, training on Lombard speech (M03), is shown on one talker with four times the data of its control. The strongest overreach is the abstract's claim of noise robustness, which is untested for murmur: live noise lowers accuracy from 83.7% to 53.3% at 60 dBA, a 36% relative loss<!--calc-->, with no conventional microphone under the same noise. Each experiment is speaker-dependent on a single talker with 24-48 test utterances, as the authors concede (Sec. 5, Sec. 7).

## Against the field, component by component

### M03 Training: Lombard-condition training

**Usual approach:** 12 of 16 earlier recognizers of body-conducted or unvoiced speech train or adapt on speech recorded in quiet and 3 add noise digitally [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9); none trains on speech produced while the talker hears noise (Appendix). The group had proposed adapting to Lombard conditions only as future work [[10]](#ref-10). For normal speech, multi-style training with Lombard speech dates from 1987 [[11]](#ref-11).

**State of the art:** no later recognizer in the population trains on Lombard murmur (Appendix); in 2011 NAM training moved to clean data from many speakers, tested on 41 speakers [[12]](#ref-12) [later].

The common multi-level model averages 74.9% over the 50, 60 and 70 dBA Lombard tests, against a mean of 67.8% for the matched models of Table 2<!--calc-->. The sides are not matched: the common model trains on four sets of 50 utterances, each matched model on one. The authors concede the gain "has the same effect" as more adaptation data (Sec. 4.2), and at 70 dBA the common model is below the matched one (69.9% against 72.9%, Fig. 14, Table 2). Verdict standard: new for murmur, but shown once, on one speaker and 24 test utterances per level.

### M04 Use-time action: audible speech and murmur in one recognizer

**Usual approach:** 15 of 16 earlier recognizers accept one speaking mode (Appendix); the exception is the group's EUSIPCO 2004 system, which already selects between audible and murmur models with a GMM or runs two recognizers in parallel, both at 92.1% [[6]](#ref-6).

**State of the art:** 92.1% average word accuracy over audible and murmur test utterances, 2004 [[6]](#ref-6).

The paper repeats both methods at 92.1% (Sec. 6.1-6.2) and adds a combined model set at 91.4% (Sec. 6.3), 0.7 points lower<!--calc--> on 24 murmur and 30 audible test utterances from unnamed speakers. Verdict standard.

### M05 Sensors: soft-silicone NAM microphone

**Usual approach:** 9 of 14 earlier body-conducted recognizers use the group's NAM microphone behind the ear, 5 stethoscopic and 4 soft-silicone; 4 use a throat microphone [[13]](#ref-13), [[8]](#ref-8) and 1 an earplug (Appendix). Soft-silicone NAM recognition dates from February 2005 [[9]](#ref-9), its gain over the stethoscopic type from September 2005 [[5]](#ref-5).

**State of the art:** 93.9%, 2005 [[2]](#ref-2), the result this paper repeats.

On one speaker and the same 350 adaptation and 48 test utterances, the silicon sensor reaches 93.9% against 88.9% for the stethoscope (Sec. 3.1), 45% fewer word errors<!--calc-->: a matched comparison, but one speaker. Live noise, unlike superimposed noise, lowers accuracy (Sec. 3.1-3.2), which the authors attribute to the Lombard reflex (Sec. 4). Verdict standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read murmur sentences, one speaker per experiment | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | Sentence transcripts, supervised adaptation | Transcript labels | – | standard |
| M03 Training and adaptation | Iterative MLLR+MAP; Lombard-level and common models | Training in quiet only (12) | – | standard |
| M04 Use-time action | GMM, parallel or combined audible and murmur models | One speaking mode (15) | 92.1% average, audible plus murmur [[6]](#ref-6) | standard |
| M05 Sensors | Silicone and stethoscopic NAM microphones | Group NAM microphone (9) | 93.9%, SD 20k murmur dictation [[3]](#ref-3) | standard |
| M06 Processing and decoding | Tied-mixture HMMs (3,000 states), MFCC, Julius | HMM recognizer | – | standard |
| M07 Lexicon and LM | 20k vocabulary, newspaper trigram | Toolkit language model | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Read sentence text, study-collected | Prompt text | – | standard |
| M12 Evaluation | 24-48 test utterances, live noise, no repeated runs | Small speaker-dependent tests | – | standard |
| M13 Device and cost | Skin microphone behind the ear | Skin-contact microphone | – | standard |

## Where the claims outrun the evidence

- Noise robustness (Abstract). For murmur the claim is untested: with live noise the four-noise average falls from 83.7% to 53.3% (Sec. 3.2), and the authors' caveat that this needs further investigation (Sec. 3.2) is missing from the abstract. No conventional microphone records murmur under the same noise; Takenae found the NAM microphone ahead of a close-talking one at 60 and 70 dBA [[9]](#ref-9).
- Audible speech through the NAM microphone (Table 3, first published in 2004 [[6]](#ref-6)). The NAM model is adapted with 350 utterances, four MLLR iterations and 128 classes; the close-talking model with 100 utterances, one iteration and 32 classes, tuned "after conducting several experiments to select the optimal ones" with no held-out set named (Sec. 5). The 1.5- and 1.0-point leads under TV news and music<!--calc--> compare unequal adaptation on 72 utterances with no stated split by condition.
- Inconsistency (Sec. 4). The clean 50-utterance model scores 67.3% in Sec. 4.1 and 82.7% in Sec. 4.2.
- Repeated results. The 93.9% and 88.9% results, the live-noise numbers, the Sec. 4.1 Lombard test, Table 3 and the GMM and parallel results appeared in 2004-2005 [[2]](#ref-2), [[10]](#ref-10), [[6]](#ref-6), unmarked as such.

## What the field needs next

- M03: Lombard training on several speakers against a matched model with equal data.
- M05: murmur through NAM and close-talking microphones at once, in calibrated live noise.
- M04: mode switching within a session, on unseen speakers.

## Questions for the authors

- Which speakers recorded the integration test set of Sec. 6 and the audible-speech test of Sec. 5?
- What does a matched Lombard model score with as many training utterances as the common model?

## Appendix: literature search

Population (all topics): 39 candidate studies after merging versions by real title and reports of one experiment, every one decided; 16 prior recognizers included (14 with a body-conducted sensor; the Interspeech, sOc-EUSAI and SPECOM 2005 reports of one experiment count once), 1 [concurrent], 12 [later], 10 excluded (enhancement, conversion, speaker recognition, mode classification, a one-page abstract, a compiling thesis, and EMG mime recognition as a non-acoustic signal). Prior = first public before 2006-03 (target published online 2006-09); [concurrent] = 2006-03 to 2007-03. Graciarena 2003 [[7]](#ref-7), Itoh 2001 and Strand 2003 have no record in the collection and are decided on the citing papers' descriptions. Inclusion rule for the population: speech recognizers with text output whose test input is a skin-, bone- or tissue-conducted acoustic sensor in any speaking mode, or an acoustic recording of whisper or murmur, plus every recognizer the target cites.

- M05 murmur-dictation-body-conducted-sensor-type. Inclusion rule: the population above, body-conducted sensors only, classified by sensor. Slot-filled 7,329 unique studies; pattern match 39 candidates; prior 14: stethoscopic NAM 5, soft-silicone NAM 4, throat microphone 2, throat with standard microphone 2, earplug 1. Read: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4), [[14]](#ref-14), [[12]](#ref-12).
- M04 audible-and-murmur-mode-integration. Inclusion rule: the population above, classified by whether one system accepts audible and unvoiced input at test. Slot-filled 5,595; pattern match 39; prior 16: one mode 15, both modes 1 [[6]](#ref-6). Main-text keyword scan for audible or normal speech beside murmur or whisper over the collection, every prior hit decided. Read: [[6]](#ref-6).
- M03 lombard-condition-training-for-murmur-recognition. Inclusion rule: the population above, classified by the speaking condition of the training data. Slot-filled 1,526; pattern match 39; prior 16: quiet only 12, digitally added noise 3, not described 1, Lombard speech 0. Main-text keyword scan for "Lombard" over the collection and a synonym check (multi-style, stressed speech, noisy or superimposed-noise training) over all 16 prior studies, every hit decided. Outside the population: [[11]](#ref-11). Read: [[10]](#ref-10), [[9]](#ref-9), [[12]](#ref-12).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor.” *EURASIP Journal on Advances in Signal Processing*, 2007, 94068. doi:[10.1155/2007/94068](https://doi.org/10.1155/2007/94068). Target. Published online 27 September 2006 in Volume 2007. [wiki: doi-10.1155-2007-94068](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2007-94068/article.md) [wiki: eurasip2007-heracleous-tissue-conductive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/eurasip2007-heracleous-tissue-conductive/article.md)
2. <a id="ref-2"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Applications of NAM Microphones in Speech Recognition for Privacy in Human-Machine Communication.” *Proc. INTERSPEECH 2005*, 2005, 3041-3044. doi:[10.21437/Interspeech.2005-149](https://doi.org/10.21437/Interspeech.2005-149). Same group; first report of the 93.9% silicon-NAM result repeated in the target. [wiki: isca-heracleous05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous05_interspeech/article.md)
3. <a id="ref-3"></a>Heracleous, P., Nakajima, Y., Saruwatari, H., Shikano, K. “A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy.” *Proc. Joint sOc-EUSAI Conference 2005*, 2005, 93-97. doi:[10.1145/1107548.1107577](https://doi.org/10.1145/1107548.1107577). Same group; a further report of the experiment first published in [[2]](#ref-2). [wiki: naist-4824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4824/article.md) [wiki: doi-10.1145-1107548.1107577](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-1107548.1107577/article.md)
4. <a id="ref-4"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1469-1472. doi:[10.21437/Interspeech.2004-559](https://doi.org/10.21437/Interspeech.2004-559). Same group; 93.5% stethoscopic NAM dictation. [wiki: isca-heracleous04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04_interspeech/article.md) [wiki: isca-heracleous04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04-interspeech/article.md)
5. <a id="ref-5"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Remodeling of the Sensor for Non-Audible Murmur (NAM).” *Proc. INTERSPEECH 2005*, 2005, 389-392. doi:[10.21437/Interspeech.2005-215](https://doi.org/10.21437/Interspeech.2005-215). Soft-silicone NAM microphones with recognition results. [wiki: doi-10.21437-interspeech.2005-215](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2005-215/article.md) [wiki: isca-nakajima05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakajima05_interspeech/article.md)
6. <a id="ref-6"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone.” *Proc. EUSIPCO 2004*, 2004, 329-332. <https://naist.repo.nii.ac.jp/records/4544> Same group; GMM and parallel integration of audible speech and murmur. [wiki: naist-4544](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4544/article.md)
7. <a id="ref-7"></a>Graciarena, M., Franco, H., Sonmez, K., Bratt, H. “Combining Standard and Throat Microphones for Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2003, 10(3), 72-74. doi:[10.1109/LSP.2003.808549](https://doi.org/10.1109/LSP.2003.808549). Prior; decided on its description in [[8]](#ref-8) and the target reference list.
8. <a id="ref-8"></a>Graciarena, M., Franco, H., Myers, G., Cowan, C., Cesari, F., Abrash, V. “Combination of Standard and Throat Microphones for Robust Speech Recognition in Highly Noisy Environments.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 809-812. doi:[10.21437/Interspeech.2004-302](https://doi.org/10.21437/Interspeech.2004-302). Prior; throat plus standard microphone in noise. [wiki: isca-graciarena04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-graciarena04_interspeech/article.md)
9. <a id="ref-9"></a>Takenae, K. “Non-Audible Murmur (NAM) Recognition in Noisy Environments.” *Master's thesis NAIST-IS-MT0351077, Nara Institute of Science and Technology*, 2005. <https://naist.repo.nii.ac.jp/record/5876/files/2005_1006.pdf> Same laboratory; NAM versus close-talking microphone in noise. [wiki: naist-msc2005-takenae-nam-noise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-msc2005-takenae-nam-noise/article.md)
10. <a id="ref-10"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Investigating the Role of the Lombard Reflex in Non-Audible Murmur (NAM) Recognition.” *Proc. INTERSPEECH 2005*, 2005, 2649-2652. doi:[10.21437/Interspeech.2005-251](https://doi.org/10.21437/Interspeech.2005-251). Same group; Lombard murmur used for testing only. [wiki: isca-heracleous05b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous05b_interspeech/article.md)
11. <a id="ref-11"></a>Lippmann, R. P., Martin, E. A., Paul, D. B. “Multi-Style Training for Robust Isolated-Word Speech Recognition.” *Proc. IEEE ICASSP 1987*, 1987, 705-708. doi:[10.1109/ICASSP.1987.1169544](https://doi.org/10.1109/ICASSP.1987.1169544). Prior, outside the population (normal speech); training on several talking styles including Lombard speech.
12. <a id="ref-12"></a>Babani, D., Toda, T., Saruwatari, H., Shikano, K. “Acoustic Model Training for Non-Audible Murmur Recognition Using Transformed Normal Speech Data.” *Proc. IEEE ICASSP 2011*, 2011, 5224-5227. doi:[10.1109/ICASSP.2011.5947535](https://doi.org/10.1109/ICASSP.2011.5947535). Later; multi-speaker NAM recognition. [later] [wiki: icassp2011-babani-transformed-nam-sat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2011-babani-transformed-nam-sat/article.md) [wiki: oa-W2270281106](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2270281106/article.md) [wiki: naist-babani-nam-sat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-babani-nam-sat/article.md)
13. <a id="ref-13"></a>Jou, S., Schultz, T., Waibel, A. “Adaptation for Soft Whisper Recognition Using a Throat Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1493-1496. doi:[10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565). Prior; throat-microphone soft whisper recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone) [wiki: isca-jou04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04_interspeech/article.md)
14. <a id="ref-14"></a>Nakajima, Y., Kashioka, H., Campbell, N., Shikano, K. “Non-Audible Murmur (NAM) Recognition.” *IEICE Transactions on Information and Systems*, 2006, E89-D(1), 1-8. doi:[10.1093/ietisy/e89-d.1.1](https://doi.org/10.1093/ietisy/e89-d.1.1). Same group; 93.3% stethoscopic NAM dictation; Japanese 2004 and English 2006 versions merged. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-nam-recognition) [wiki: doi-10.1093-ietisy-e89-d.1.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1093-ietisy-e89-d.1.1/article.md) [wiki: ieice-e89d-nakajima-nam-2006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice-e89d-nakajima-nam-2006/article.md) [wiki: ieice2004-nakajima-nam-recognition](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice2004-nakajima-nam-recognition/article.md)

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
- [`components/M03/lombard-condition-training-for-murmur-recognition.csv`](../../components/M03/lombard-condition-training-for-murmur-recognition.csv): M03 topic "lombard-condition-training-for-murmur-recognition", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M04/audible-and-murmur-mode-integration.csv`](../../components/M04/audible-and-murmur-mode-integration.csv): M04 topic "audible-and-murmur-mode-integration", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M05/murmur-dictation-body-conducted-sensor-type.csv`](../../components/M05/murmur-dictation-body-conducted-sensor-type.csv): M05 topic "murmur-dictation-body-conducted-sensor-type", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Predicting F0 and voicing from NAM-captured whispered speech](../predicting-f0-and-voicing-from-nam-captured-whispered-speech/) (2008). No comparable prior figure: 6.8% vs 9.2% voicing error against the authors' re-run baseline, one speaker, split unstated; a trained voicing classifier, but the F0 gain is mostly on training data.
- [Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion](../improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion/) (2006). Best on its own matched test when published (75.85% vs 71.77% word correct) by outputting whisper instead of voiced speech; one speaker, lead untested.
- [Non-Audible Murmur (NAM) Recognition](../non-audible-murmur-nam-recognition/) (2006). Sensor, murmur mode and HMM retraining are the authors' 2003 design, standard for lack of repetition; noise robustness lacks levels and an air baseline.
- [Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech](../speaking-aid-system-for-total-laryngectomees-using-voice-conversion-of-body-transmitted-artificial-s/) (2006). First machine recognition and conversion of speech made with a very weak artificial voice source (64.7% dictation accuracy, one simulated speaker); naturalness claimed without listeners.
- [A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy](../a-tissue-conductive-acoustic-sensor-applied-in-speech-recognition-for-privacy/) (2005). Level with the best murmur dictation result of its time (93.9%, one talker); its murmur keyword spotter is new but shown once and reported a month earlier; no air microphone is tested in noise.
- [NAM Interface Communication: Development and evaluation of flesh conduction voice sensors as the basis](../nam-interface-communication-development-and-evaluation-of-flesh-conduction-voice-sensors-as-the-basi/) (2005). Level with the best earlier murmur dictation result (94.8% against 93.33%, one speaker, unrepeated); the soft-silicone sensor and its gain were already reported by the author in July 2004.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
