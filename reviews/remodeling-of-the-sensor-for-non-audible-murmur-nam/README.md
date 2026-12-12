# Remodeling of the Sensor for Non-Audible Murmur (NAM)

Yoshitaka Nakajima, Hideki Kashioka, Kiyohiro Shikano, Nick Campbell. Proc. INTERSPEECH 2005, Lisbon, 2005. doi:[10.21437/Interspeech.2005-215](https://doi.org/10.21437/Interspeech.2005-215)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read sentences in murmur and normal speech, one male speaker | Read sentences, one speaker |  | ● Standard (One speaker for every recognition result.) |
| M02 Teacher signal | Sentence transcripts for supervised adaptation | Transcript labels |  | ● Standard (–) |
| M03 Train / calibrate | Ten passes of 128-class MLLR from a normal-speech model, 400 sentences | Adaptation of normal-speech models |  | ● Standard (The group's 2003 recipe; same as the 2005 thesis.) |
| M04 Use-time act | Murmur and body-transmitted normal speech, recognized separately | One speaking mode per recognizer |  | ● Standard (–) |
| M05 Sensing | Three soft-silicone NAM microphone builds against the stethoscopic one | Stethoscopic NAM microphone | 5 of 7,329 | ● Standard (Soft-silicone build used in a prior thesis at the same accuracy level.) |
| M06 Decoding | Tied-mixture HMMs, Julius 3.4 | HMM decoder |  | ● Standard (–) |
| M07 Runtime aids | 20k-word dictionary and newspaper language model | Toolkit language model |  | ● Standard (–) |
| M08 Output | Word sequence | Text |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Read prompts as references; listeners transcribe unprocessed recordings | Read prompts |  | ● Standard (–) |
| M12 Evaluation | Word accuracy on 24 sentences per microphone; 12-listener hearing test; noise as waveforms only | One test set, no repeated runs |  | ● Standard (No recognition in noise; significance test not named.) |
| M13 Hardware & limits | Sensor attached to the skin below and behind the earlobe; one build overloads on normal speech | Skin-attached sensor |  | ● Standard (OCWSS overloads on normal speech (Sec. 4).) |

</details>

## Verdict

At publication the best soft-silicone build reached about 92.5% word accuracy on speaker-dependent 20k-word Japanese murmur dictation after ten adaptation passes, with a peak of about 93% (Fig. 7) [[1]](#ref-1), level with the best prior result, 93.5% from the same group's stethoscopic microphone with iterative MAP adaptation, 710 adaptation utterances and initial models retrained on 1,800 murmur utterances [[2]](#ref-2); today the best figure on this task is still 93.9%, from the same laboratory [[3]](#ref-3). The one changed component is the sensor, and it is standard: soft silicone in contact with the condenser electrode was described in a February 2005 thesis from the same laboratory [[4]](#ref-4), which reached 90.5% with the same adaptation recipe and a quarter of the adaptation data <!--calc-->. What the paper adds is a published side-by-side of soft-silicone and stethoscopic builds on one speaker and one recipe, a gain of roughly 3 to 5.5 points after ten passes <!--calc-->, which the concurrent same-laboratory comparison, 88.9% against 93.9% with a different recipe [[3]](#ref-3), agrees with. The strongest overreach is the conclusion that the interface is robust to noisy environments (Sec. 6): the paper reports no recognition result in noise (Sections 3-5), and its only noise evidence is the waveform in Figure 6.

## Against the field, component by component

### M05 Sensors: body-conducted microphone build

**Usual approach:** before March 2005, 5 of 10 recognizers with a body-conducted sensor used the stethoscopic NAM microphone [[5]](#ref-5), [[2]](#ref-2); the rest used throat microphones, an earplug, or the soft-silicone build of one thesis [[4]](#ref-4) (Appendix). The paper replaces the air pocket with soft silicone in three builds (Sec. 2).

**State of the art:** 93.9% word accuracy (2005) with the silicon microphone against 88.9% with the stethoscopic one, one male speaker, 350 adaptation and 48 test utterances [[3]](#ref-3) [concurrent]; no later speaker-dependent 20k-word murmur dictation result in the Appendix population is higher.

Within the paper the gain is consistent: all three soft-silicone builds beat the stethoscopic build at every adaptation pass, from about 69% against 74-85.5% after one pass to about 87% against 90-92.5% after ten (Fig. 7) (Sec. 4). The amounts are matched (400 adaptation and 24 test sentences per microphone, one speaker; Sec. 4), but the paper does not say whether the microphones were recorded in one session or whether the test text is shared (Secs. 2-4).

Against prior work the gain shrinks. Iterative MLLR from a normal-speech tied-mixture model, the paper's recipe, gave the stethoscopic microphone 88.62% with 350 utterances [[5]](#ref-5) and 90.3% with 710 utterances [[2]](#ref-2), and gave the soft-silicone microphone 90.5% with 100 sentences [[4]](#ref-4). The paper's best build is about 2.2 points above the best stethoscopic value under this recipe <!--calc--> and about one point below the 93.5% that MAP-based adaptation already reached [[2]](#ref-2) <!--calc-->. Neither margin exceeds the 3.3-point gap between this paper's stethoscopic result (about 87%) and the same microphone under the same kind of recipe in [[2]](#ref-2) (90.3%) <!--calc-->, and the design was in use before (Appendix): standard. The paper's value is a measurement of the change against the old build (Fig. 7), which the thesis does not report.

The authors concede that flesh-conducted accuracy stays below the air-conducted contrast and that one build saturated on normal speech (Sec. 4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences in murmur and normal speech, one male speaker | Read sentences, one speaker | – | standard |
| M02 Training-only supervision | Sentence transcripts for supervised adaptation | Transcript labels | – | standard |
| M03 Training and adaptation | Ten passes of 128-class MLLR from a normal-speech model, 400 sentences | Adaptation of normal-speech models | – | standard |
| M04 Use-time action | Murmur and body-transmitted normal speech, recognized separately | One speaking mode per recognizer | – | standard |
| M05 Sensors | Three soft-silicone NAM microphone builds against the stethoscopic one | Stethoscopic NAM microphone (5) | 93.9%, speaker-dependent 20k murmur dictation, silicon NAM [[3]](#ref-3) | standard |
| M06 Processing and decoding | Tied-mixture HMMs, Julius 3.4 | HMM decoder | – | standard |
| M07 Lexicon and LM | 20k-word dictionary and newspaper language model | Toolkit language model | – | standard |
| M08 Output | Word sequence | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Read prompts as references; listeners transcribe unprocessed recordings | Read prompts | – | standard |
| M12 Evaluation | Word accuracy on 24 sentences per microphone; 12-listener hearing test; noise as waveforms only | One test set, no repeated runs | – | standard |
| M13 Device and cost | Sensor attached to the skin below and behind the earlobe; one build overloads on normal speech | Skin-attached sensor | – | standard |

## Where the claims outrun the evidence

- Noise robustness. The conclusion presents the interface as "robust to noisy environments" (Sec. 6). The only noise evidence, in Figure 6, is a waveform with repeated TSP sounds, plus frame-power differences of 5.98 dB and 10.18 dB between channels with no noise played (Sec. 3). The same laboratory had already tested recognition with noise played in the room at 50, 60 and 70 dBA [[4]](#ref-4), and the concurrent report with recorded office noise at the same levels [[3]](#ref-3). The same sentence of the conclusion also says the authors present signal-processing algorithms (Sec. 6); the paper presents none.
- Build choice. The paper gives no basis for choosing among the three builds; their order changes from pass to pass (Fig. 7).
- Hearing test. Differences are called significant (Sec. 5, Fig. 9) with 12 listeners, but no test is named. The authors themselves report that NAM nonsense words were "hardly caught" (Sec. 5).

## What the field needs next

- M05: record the stethoscopic and soft-silicone microphones simultaneously on several speakers.
- M05: measure each build's frequency response on a tissue phantom, since the bandwidth claim (Sec. 2) rests on spectra alone (Figs. 3 and 4).
- M12: test recognition with noise physically present, beside a close-talking microphone in the same noise.
- M03: repeat the comparison with the stronger adaptation recipe.

## Questions for the authors

- Were the four microphones recorded in one session, and were the 24 test sentences the same text for each?
- How many words do the 24 test sentences contain?
- Which statistical test supports the significance marks in Figs. 9 and 10?
- Was the soft-silicone build shown publicly before the February 2005 thesis, for example in the group's 2004 reports?

## Appendix: literature search

- M05 murmur-dictation-body-conducted-sensor-type (topic table). Inclusion rule: speech recognizers with text output whose test input is a skin-, bone- or tissue-conducted acoustic sensor, or an acoustic recording of whisper or murmur, plus every recognizer the target cites; non-acoustic recognizers, enhancement, conversion, speaker recognition and mode classification excluded; classified by the body-conducted sensor at test. Slot-filled 7,329 unique studies; pattern match 39 candidates, every one decided, widened by a title scan of the whole collection (136 further records: 14 later recognizers included, 122 excluded, none prior or [concurrent] included). Dated against first public 2005-09: prior before 2005-03, [concurrent] 2005-03 to 2006-03. Prior included 12 (two air-microphone whisper recognizers); prior body-conducted 10: stethoscopic NAM 5, soft-silicone NAM 1, throat 1, throat with standard microphone 2, earplug with standard microphone 1. [Concurrent] included 3. Known-item recall over the recognizers the target cites: 5 of 5. The thesis [[4]](#ref-4) is dated by its submission date, 3 February 2005. Read: [[4]](#ref-4), [[2]](#ref-2), [[5]](#ref-5), and [[3]](#ref-3) [concurrent].

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Remodeling of the Sensor for Non-Audible Murmur (NAM).” *Proc. INTERSPEECH 2005*, 2005, 389-392. doi:[10.21437/Interspeech.2005-215](https://doi.org/10.21437/Interspeech.2005-215). Target. [wiki: doi-10.21437-interspeech.2005-215](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2005-215/article.md) [wiki: isca-nakajima05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakajima05_interspeech/article.md)
2. <a id="ref-2"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1469-1472. doi:[10.21437/Interspeech.2004-559](https://doi.org/10.21437/Interspeech.2004-559). Same group; stethoscopic NAM dictation, 90.3% (iterative MLLR) and 93.5% (iterative MAP). Target ref. [5]. [wiki: isca-heracleous04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04_interspeech/article.md) [wiki: isca-heracleous04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04-interspeech/article.md)
3. <a id="ref-3"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Applications of NAM Microphones in Speech Recognition for Privacy in Human-Machine Communication.” *Proc. INTERSPEECH 2005*, 2005, 3041-3044. doi:[10.21437/Interspeech.2005-149](https://doi.org/10.21437/Interspeech.2005-149). Same laboratory, same conference; silicon 93.9% against stethoscope 88.9%, and murmur recognition with recorded office noise at 50, 60 and 70 dBA. [concurrent] [wiki: isca-heracleous05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous05_interspeech/article.md)
4. <a id="ref-4"></a>Takenae, K. “Non-Audible Murmur (NAM) Recognition in Noisy Environments.” *Master's thesis NAIST-IS-MT0351077, Nara Institute of Science and Technology*, 2005. <https://naist.repo.nii.ac.jp/record/5876/files/2005_1006.pdf> Same laboratory; soft-silicone NAM microphone, 90.5% in a quiet room with the same adaptation recipe. [wiki: naist-msc2005-takenae-nam-noise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-msc2005-takenae-nam-noise/article.md)
5. <a id="ref-5"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *Proc. IEEE ASRU 2003*, 2003, 73-76. doi:[10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406). Same group; iterative MLLR for stethoscopic NAM, 88.62%. Target ref. [3]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a) [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)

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


## More reviews in Acoustic, whisper & wearable motion sensors

- [A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy](../a-tissue-conductive-acoustic-sensor-applied-in-speech-recognition-for-privacy/) (2005). Level with the best murmur dictation result of its time (93.9%, one talker); its murmur keyword spotter is new but shown once and reported a month earlier; no air microphone is tested in noise.
- [NAM Interface Communication: Development and evaluation of flesh conduction voice sensors as the basis](../nam-interface-communication-development-and-evaluation-of-flesh-conduction-voice-sensors-as-the-basi/) (2005). Level with the best earlier murmur dictation result (94.8% against 93.33%, one speaker, unrepeated); the soft-silicone sensor and its gain were already reported by the author in July 2004.
- [Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion](../improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion/) (2006). Best on its own matched test when published (75.85% vs 71.77% word correct) by outputting whisper instead of voiced speech; one speaker, lead untested.
- [Non-Audible Murmur (NAM) Recognition](../non-audible-murmur-nam-recognition/) (2006). Sensor, murmur mode and HMM retraining are the authors' 2003 design, standard for lack of repetition; noise robustness lacks levels and an air baseline.
- [Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech](../speaking-aid-system-for-total-laryngectomees-using-voice-conversion-of-body-transmitted-artificial-s/) (2006). First machine recognition and conversion of speech made with a very weak artificial voice source (64.7% dictation accuracy, one simulated speaker); naturalness claimed without listeners.
- [Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone](../audible-normal-speech-and-inaudible-murmur-recognition-using-nam-microphone/) (2004). First system to recognize both audible speech and murmur from one skin microphone (92.1%, 2004), never re-tested by another group; its noise advantage over a close-talking microphone is confounded.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
