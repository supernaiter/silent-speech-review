# A tissue-conductive acoustic sensor applied in speech recognition for privacy

Panikos Heracleous, Yoshitaka Nakajima, Hiroshi Saruwatari, Kiyohiro Shikano. Joint sOc-EUSAI Conference 2005, Grenoble, October 2005, pp. 93-97. [doi:10.1145/1107548.1107577](https://doi.org/10.1145/1107548.1107577)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read murmur sentences, one speaker per experiment | Read sentences, one speaker |  | ● Standard (One speaker per experiment.) |
| M02 Teacher signal | Sentence transcripts, supervised adaptation | Transcript labels |  | ● Standard (–) |
| M03 Train / calibrate | Iterative MLLR+MAP; MLLR only for the Lombard test | Adaptation of normal-speech models |  | ● Standard (Authors' 2003 scheme.) |
| M04 Use-time act | Non-audible murmur; murmur under headphone noise at test | One speaking mode |  | ● Standard (Lombard murmur for testing only.) |
| M05 Sensing | Soft-silicone and stethoscopic NAM microphones | Stethoscopic NAM microphone | 5 of 7,329 | ● Standard (One-speaker comparison.) |
| M06 Decoding | Tied-mixture HMMs in Julius; keyword spotter with 43 garbage models | Whole-utterance recognition | 13 of 7,345 | ● Standard (New for murmur but shown once, one speaker, 42 test utterances; first reported in Interspeech 2005.) |
| M07 Runtime aids | 20k newspaper trigram; 25-keyword grammar | Toolkit language model |  | ● Standard (–) |
| M08 Output | Text; keyword hypotheses | Text |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Read prompt text | Prompt text |  | ● Standard (–) |
| M12 Evaluation | Superimposed and live noise, headphone Lombard test, no air microphone | Noise tested (9 of 13); air-microphone reference in the same noise | 4 of 6,960 | ▼ Behind (No air-microphone reference; Lombard comparison unmatched.) |
| M13 Hardware & limits | Skin microphone behind the ear | Skin-contact microphone |  | ● Standard (–) |

</details>

## Verdict

The paper's 93.9% word accuracy on speaker-dependent 20k-word Japanese murmur dictation (silicon NAM microphone, one male speaker, 48 test utterances) [[1]](#ref-1) was level with the best earlier result, 93.5% with a stethoscopic NAM microphone on 24 test utterances [[2]](#ref-2), and no later recognizer in the Appendix population reports more in this condition. Every experiment in it was first reported five weeks earlier, word for word, in the authors' two Interspeech 2005 papers [[3]](#ref-3) [[4]](#ref-4) [concurrent], which it does not cite. Keyword spotting on murmur (M06) appears in none of 13 earlier recognizers (Appendix), but it is shown once, on one speaker and 42 utterances, so it is standard; the sensor comparison (M05) is standard too, since soft-silicone NAM recognition dates from February 2005 [[5]](#ref-5). The noise protocol (M12) is behind: the Conclusions call murmur "less sensitive to environmental noises" (Sec. 5), yet no air microphone records the same noise, unlike 4 earlier recognizers (Appendix). With office noise in both tests, the live and headphone Lombard losses are close at 50 dBA (18.3% against 19.5% relative) but not at 60 dBA (43.8% against 29.4%)<!--calc-->, from different models (Sec. 3), so "decreased almost equally" holds only at the lower level.

## Against the field, component by component

### M06 Processing and decoding: keyword spotting on murmur

**Usual approach:** none of 11 earlier body-conducted recognizers and neither of the 2 whisper recognizers in the population spots keywords; all decode whole utterances, from NAM dictation [[2]](#ref-2) [[6]](#ref-6) to throat-microphone soft whisper [[7]](#ref-7) (Appendix). The paper spots 25 keywords in murmur with 43 garbage models (Sec. 4), the filler design of Rose and Paul [[8]](#ref-8).

**State of the art:** the paper's 85.6% figure of merit, 2005, is still the only murmur value (Appendix); the nearest later system, a 2010 throat-microphone command recognizer [[9]](#ref-9) [later], has no filler model.

The test has 18 keyword and 24 non-keyword utterances from one speaker, and the 82.5% equal rate needs a word insertion penalty tuned on unnamed data (Sec. 4). Verdict standard: new, but shown once with no repetition, and first reported in Sec. 3 of [[3]](#ref-3) [concurrent].

### M12 Evaluation: noise test protocol

**Usual approach:** 9 of 13 earlier recognizers test in noise; the stronger practice, an air microphone recorded in the same noise as the conducted sensor, appears in 4 [[10]](#ref-10) [[11]](#ref-11) [[12]](#ref-12) [[5]](#ref-5) (Appendix). The paper adds a headphone Lombard test but no air microphone.

**State of the art:** for murmur, Takenae 2005 [[5]](#ref-5) (prior, same laboratory) recorded NAM and close-talking microphones at once in the same four noises at 50-70 dBA: the NAM microphone led by 3.2 points at 60 dBA and 21.2 at 70 dBA.

At 60 dBA superimposed office noise costs 2.8 points and live office noise 36.7<!--calc--> (Secs. 2.2-2.3); the authors themselves limit robustness to simulated noise (Abstract). Their Conclusions still call murmur "less sensitive to environmental noises" (Sec. 5), a comparison with air microphones left unmeasured. Verdict behind: the best of the 4 earlier works with an air-microphone reference is Takenae's [[5]](#ref-5), which also traced the murmur loss to the Lombard effect. The headphone test (24 utterances per level) is new among the 13 earlier recognizers (Appendix), but its models are adapted on 50 utterances by MLLR alone, not the 100-utterance models of the live test (Sec. 3).

### M05 Sensors: soft-silicone NAM microphone

**Usual approach:** 5 of 11 earlier body-conducted recognizers use the stethoscopic NAM microphone [[6]](#ref-6) [[2]](#ref-2), 1 the soft-silicone type [[5]](#ref-5), 4 a throat microphone and 1 an earplug (Appendix).

**State of the art:** 93.9%, 2005, the paper's own result, first reported in [[3]](#ref-3) [concurrent].

On the same 350 adaptation and 48 test utterances the silicon microphone reaches 93.9% against 88.9% (Sec. 2.1), 45% fewer word errors<!--calc-->, on one speaker. Verdict standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read murmur sentences, one speaker per experiment | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | Sentence transcripts, supervised adaptation | Transcript labels | – | standard |
| M03 Training and adaptation | Iterative MLLR+MAP; MLLR only for the Lombard test | Adaptation of normal-speech models | – | standard |
| M04 Use-time action | Non-audible murmur; murmur under headphone noise at test | One speaking mode | – | standard |
| M05 Sensors | Soft-silicone and stethoscopic NAM microphones | Stethoscopic NAM microphone (5) | 93.9%, SD 20k murmur dictation (this experiment) | standard |
| M06 Processing and decoding | Tied-mixture HMMs in Julius; keyword spotter with 43 garbage models | Whole-utterance recognition (13) | – | standard |
| M07 Lexicon and LM | 20k newspaper trigram; 25-keyword grammar | Toolkit language model | – | standard |
| M08 Output | Text; keyword hypotheses | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Read prompt text | Prompt text | – | standard |
| M12 Evaluation | Superimposed and live noise, headphone Lombard test, no air microphone | Noise tested (9 of 13); air-microphone reference in the same noise (4) | – | behind |
| M13 Device and cost | Skin microphone behind the ear | Skin-contact microphone | – | standard |

## Where the claims outrun the evidence

- Noise sensitivity (Sec. 5). No experiment compares an air microphone; live noise gives 53.3% on average at 60 dBA (Sec. 2.3); Takenae made the comparison [[5]](#ref-5).
- Lombard equality (Sec. 3). The two tests start from 83.7% and 67.3% with different models; the equality holds only at 50 dBA (Verdict).
- Privacy (Abstract). The authors themselves show Lombard murmur becoming like normal speech (Sec. 3; Fig. 12), as Takenae had [[5]](#ref-5), yet no listening test checks that bystanders cannot hear it.
- Repeated results. All results appeared in [[3]](#ref-3) and [[4]](#ref-4), unmarked; the 60 dBA office-noise value is 47% here (Sec. 2.3) and 46.5% there.

## What the field needs next

- M12: murmur through a NAM and an air microphone at once in calibrated live noise, on several speakers.
- M12: a headphone Lombard test with the same models and training data as the live-noise test.
- M06: murmur keyword spotting on several speakers, with the insertion penalty set on held-out data.

## Questions for the authors

- Was the Lombard test set recorded by the same speaker as the live-noise set, and why were its models adapted on 50 utterances with MLLR only?
- On which data was the word insertion penalty tuned (Sec. 4)?
- What does a close-talking microphone score on the same live-noise murmur?

## Appendix: literature search

Population (all topics): the published 39-candidate population of the M05 sensor topic below, with the target and its Interspeech and SPECOM 2005 companion reports split into separate rows (41 rows, every one decided). Dated against first public 2005-10: prior before 2005-04, [concurrent] 2005-04 to 2006-04, [later] after. Included: 13 prior recognizers (11 with a body-conducted sensor, 2 whisper through air microphones), 4 [concurrent], 13 [later]; 10 excluded (enhancement, conversion, speaker recognition, mode classification, a one-page abstract, a compiling thesis, EMG). Graciarena 2003 [[10]](#ref-10), Itoh 2001 and Strand 2003 have no record in the collection and are labelled from the citing papers. Inclusion rule for the population: speech recognizers with text output whose test input is a skin-, bone- or tissue-conducted acoustic sensor in any speaking mode, or an acoustic recording of whisper or murmur, plus every recognizer the target cites.

- M06 keyword-spotting-on-body-conducted-or-unvoiced-speech. The keyword and dictation experiments date from 2005-09 [[3]](#ref-3); dated from 2005-09, Jou's March 2005 whisper recognizer becomes [concurrent] and keyword spotting stays at 0 of 12 prior. Inclusion rule: the population above, labelled by decoding task (keyword spotting with filler or garbage models versus whole-utterance recognition; a closed command grammar without filler models is not keyword spotting). Slot-filled 7,345 unique studies; pattern match 39 candidates; prior 13, keyword spotting 0 of 13. Collection-wide main-text keyword scan for keyword or word spotting together with murmur, whisper, throat, bone-, body- or tissue-conducted or NAM terms: 44 studies, all decided; only the target, its Interspeech 2005 report and Cai 2010 [[9]](#ref-9) are body-conducted keyword systems. Deciding priors read: [[2]](#ref-2), [[7]](#ref-7), [[5]](#ref-5), [[11]](#ref-11).
- M12 body-conducted-sensor-noise-test-protocol (topic table). Inclusion rule: published rule kept (123 unique studies, pattern match); for this review each of the 13 prior recognizers is labelled: noise tested 9, quiet only 3, not described 1; air microphone in the same noise as the conducted sensor 4; added and recorded noise side by side 2; headphone Lombard test 0. Read: [[5]](#ref-5), [[12]](#ref-12), [[11]](#ref-11), and [[4]](#ref-4) [concurrent]. Known-item recall over the target's cited recognizers 4 of 4; the table's earlier seed set gave 0.75.
- M05 murmur-dictation-body-conducted-sensor-type (topic table). Inclusion rule: published rule kept, classified by sensor at test. Slot-filled 7,329 unique studies; pattern match 39 candidates; prior body-conducted 11: stethoscopic NAM 5, soft-silicone NAM 1, throat 2, throat with standard microphone 2, earplug with standard microphone 1. Read: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3) [concurrent].

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heracleous, P., Nakajima, Y., Saruwatari, H., Shikano, K. “A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy.” *Proc. Joint sOc-EUSAI Conference 2005 (Smart Objects and Ambient Intelligence)*, 2005, 93-97. doi:[10.1145/1107548.1107577](https://doi.org/10.1145/1107548.1107577). Target. [wiki: doi-10.1145-1107548.1107577](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-1107548.1107577/article.md) [wiki: naist-4824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4824/article.md)
2. <a id="ref-2"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1469-1472. doi:[10.21437/Interspeech.2004-559](https://doi.org/10.21437/Interspeech.2004-559). Same group; 93.5% stethoscopic NAM dictation. [wiki: isca-heracleous04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04_interspeech/article.md) [wiki: isca-heracleous04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04-interspeech/article.md)
3. <a id="ref-3"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Applications of NAM Microphones in Speech Recognition for Privacy in Human-Machine Communication.” *Proc. INTERSPEECH 2005*, 2005, 3041-3044. doi:[10.21437/Interspeech.2005-149](https://doi.org/10.21437/Interspeech.2005-149). Same authors; earlier report (2005-09) of the dictation and keyword-spotting experiments copied in the target. [concurrent] [wiki: isca-heracleous05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous05_interspeech/article.md)
4. <a id="ref-4"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Investigating the Role of the Lombard Reflex in Non-Audible Murmur (NAM) Recognition.” *Proc. INTERSPEECH 2005*, 2005, 2649-2652. doi:[10.21437/Interspeech.2005-251](https://doi.org/10.21437/Interspeech.2005-251). Same authors; earlier report (2005-09) of the noise and Lombard experiments copied in the target. [concurrent] [wiki: isca-heracleous05b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous05b_interspeech/article.md)
5. <a id="ref-5"></a>Takenae, K. “Non-Audible Murmur (NAM) Recognition in Noisy Environments.” *Master's thesis NAIST-IS-MT0351077, Nara Institute of Science and Technology*, 2005. <https://naist.repo.nii.ac.jp/record/5876/files/2005_1006.pdf> Same laboratory; NAM versus close-talking microphone in live noise. [wiki: naist-msc2005-takenae-nam-noise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-msc2005-takenae-nam-noise/article.md)
6. <a id="ref-6"></a>Nakajima, Y., Kashioka, H., Campbell, N., Shikano, K. “Non-Audible Murmur (NAM) Recognition.” *IEICE Transactions on Information and Systems*, 2006, E89-D(1), 1-8. doi:[10.1093/ietisy/e89-d.1.1](https://doi.org/10.1093/ietisy/e89-d.1.1). Same group; stethoscopic NAM dictation; Japanese 2004 and English 2006 versions merged. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-nam-recognition) [wiki: doi-10.1093-ietisy-e89-d.1.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1093-ietisy-e89-d.1.1/article.md) [wiki: ieice-e89d-nakajima-nam-2006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice-e89d-nakajima-nam-2006/article.md) [wiki: ieice2004-nakajima-nam-recognition](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice2004-nakajima-nam-recognition/article.md)
7. <a id="ref-7"></a>Jou, S., Schultz, T., Waibel, A. “Adaptation for Soft Whisper Recognition Using a Throat Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1493-1496. doi:[10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565). Prior; throat-microphone soft whisper recognition of read sentences. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone) [wiki: isca-jou04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04_interspeech/article.md)
8. <a id="ref-8"></a>Rose, R. C., Paul, D. B. “A Hidden Markov Model Based Keyword Recognition System.” *Proc. IEEE ICASSP 1990*, 1990, 129-132. doi:[10.1109/ICASSP.1990.115555](https://doi.org/10.1109/ICASSP.1990.115555). Prior, outside the population (normal speech); filler-model keyword spotting, cited by the target.
9. <a id="ref-9"></a>Cai, J., Marini, S., Malarme, P., Grenez, F., Schoentgen, J. “An Analytic Modeling Approach to Enhancing Throat Microphone Speech Commands for Keyword Spotting.” *Proc. INTERSPEECH 2010*, 2010, 989-992. doi:[10.21437/Interspeech.2010-329](https://doi.org/10.21437/Interspeech.2010-329). Later; throat-microphone command recognition aimed at keyword spotting. [later] [wiki: isca-cai10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai10_interspeech/article.md) [wiki: isca-cai10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai10/article.md)
10. <a id="ref-10"></a>Graciarena, M., Franco, H., Sonmez, K., Bratt, H. “Combining Standard and Throat Microphones for Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2003, 10(3), 72-74. doi:[10.1109/LSP.2003.808549](https://doi.org/10.1109/LSP.2003.808549). Prior; labelled from its description in Graciarena 2004 and the target reference list.
11. <a id="ref-11"></a>Graciarena, M., Franco, H., Myers, G., Cowan, C., Cesari, F., Abrash, V. “Combination of Standard and Throat Microphones for Robust Speech Recognition in Highly Noisy Environments.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 809-812. doi:[10.21437/Interspeech.2004-302](https://doi.org/10.21437/Interspeech.2004-302). Prior; throat plus standard microphone, added and recorded noise. [wiki: isca-graciarena04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-graciarena04_interspeech/article.md)
12. <a id="ref-12"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone.” *Proc. EUSIPCO 2004*, 2004, 329-332. <https://naist.repo.nii.ac.jp/records/4544> Same group; close-talking microphone baseline in TV-news and music noise. [wiki: naist-4544](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4544/article.md)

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
- [`components/M05/murmur-dictation-body-conducted-sensor-type.csv`](../../components/M05/murmur-dictation-body-conducted-sensor-type.csv): M05 topic "murmur-dictation-body-conducted-sensor-type", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/keyword-spotting-on-body-conducted-or-unvoiced-speech.csv`](../../components/M06/keyword-spotting-on-body-conducted-or-unvoiced-speech.csv): M06 topic "keyword-spotting-on-body-conducted-or-unvoiced-speech", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/body-conducted-sensor-noise-test-protocol.csv`](../../components/M12/body-conducted-sensor-noise-test-protocol.csv): M12 topic "body-conducted-sensor-noise-test-protocol", every candidate paper with its decision (6960 slot-filled, 123 pattern match, usual design in 44, 3 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [NAM Interface Communication: Development and evaluation of flesh conduction voice sensors as the basis](../nam-interface-communication-development-and-evaluation-of-flesh-conduction-voice-sensors-as-the-basi/) (2005). Level with the best earlier murmur dictation result (94.8% against 93.33%, one speaker, unrepeated); the soft-silicone sensor and its gain were already reported by the author in July 2004.
- [Remodeling of the Sensor for Non-Audible Murmur (NAM)](../remodeling-of-the-sensor-for-non-audible-murmur-nam/) (2005). Level with the best earlier murmur dictation result (about 92.5% against 93.5% in 2004, one speaker); the soft-silicone sensor was in a 2005 thesis; noise robustness is untested.
- [Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion](../improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion/) (2006). Best on its own matched test when published (75.85% vs 71.77% word correct) by outputting whisper instead of voiced speech; one speaker, lead untested.
- [Non-Audible Murmur (NAM) Recognition](../non-audible-murmur-nam-recognition/) (2006). Sensor, murmur mode and HMM retraining are the authors' 2003 design, standard for lack of repetition; noise robustness lacks levels and an air baseline.
- [Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech](../speaking-aid-system-for-total-laryngectomees-using-voice-conversion-of-body-transmitted-artificial-s/) (2006). First machine recognition and conversion of speech made with a very weak artificial voice source (64.7% dictation accuracy, one simulated speaker); naturalness claimed without listeners.
- [Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone](../audible-normal-speech-and-inaudible-murmur-recognition-using-nam-microphone/) (2004). First system to recognize both audible speech and murmur from one skin microphone (92.1%, 2004), never re-tested by another group; its noise advantage over a close-talking microphone is confounded.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
