# Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin

Yoshitaka Nakajima, Hideki Kashioka, Kiyohiro Shikano, Nick Campbell. Proc. IEEE ICASSP 2003, pp. 708-711, 2003. [doi:10.1109/ICASSP.2003.1200069](https://doi.org/10.1109/ICASSP.2003.1200069)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | One speaker, 525 sentences read four times | Read sentences |  | ● Standard (2,100 training files (Sec. 4.5).) |
| M02 Teacher signal | Transcript label files | Transcript labels |  | ● Standard (Label preparation not described.) |
| M03 Train / calibrate | Monophones re-estimated on 2,100 NAM files | Model trained from scratch (1 prior with a stated method) |  | ● Standard (No unadapted baseline in the paper.) |
| M04 Use-time act | Non-audible murmur | Whisper, air microphone (2 prior) |  | ● Standard (2 of 2 prior; [concurrent] EMG mimed vowels.) |
| M05 Sensing | Stethoscopic microphone behind the ear | None before 2002-10 (Appendix) |  | ● Standard (Site found by trial and error; one speaker.) |
| M06 Decoding | Monophone HMM, Julius | HMM recognizer |  | ● Standard (Toolkit lineage.) |
| M07 Runtime aids | Toolkit 20K trigram LM | Toolkit LM |  | ● Standard (Unchanged.) |
| M08 Output | Text | Text |  | ● Standard (Sending text to other terminals proposed, not tested.) |
| M09 Confirmation | Offline | None |  | – Not applicable (Offline test.) |
| M10 Correction | Offline | None |  | – Not applicable (Offline test.) |
| M11 Eval reference | Read text; test sentences not listed | Prompt text |  | ● Standard (Overlap with training text not stated.) |
| M12 Evaluation | 3 conditions, no level, no air baseline | None before 2002-10 (Appendix) |  | ● Standard (No ledger study tests a conducted sensor in noise before 2002-10.) |
| M13 Hardware & limits | Hand-made skin microphone | Skin-contact microphone |  | ● Standard (Cost, privacy and accessibility claimed, not measured.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05), the speaking mode (M04) and the model transfer (M03); all three are standard, because one male speaker supplied training and test data and nothing is repeated. None of the ledger studies before 2002-10 uses a conducted sensor (Appendix), but multisensor word recognition in high noise dates to 1986 [[2]](#ref-2); the earlier whisper recognizers [[3]](#ref-3), [[4]](#ref-4) and the 1986 work are not cited. The main overreach is noise immunity: the text says music and TV news "did not affect" recognition (§6), while Table 1 shows word error rising from 6.67% to 10.83%, with no noise level and no air-microphone baseline. The 93.33% in quiet sits between the group's later 350-utterance MLLR+MAP results for the stethoscopic (88.9%) and silicone (93.9%) microphones [later] [[5]](#ref-5), which used other initial models and test sentences (inference).

## Against the field, component by component

### M05 Sensors: conducted microphone behind the ear

**Usual approach:** none of 82 ledger studies of conducted-sensor recognition (pattern match, unique studies) is first public before 2002-10 (Appendix); the [concurrent] Graciarena et al. combined a throat microphone with a standard one [[6]](#ref-6), and multisensor input was used for word recognition in 1986 [[2]](#ref-2). The paper uses the conducted channel alone (inference).

**State of the art:** 93.9% word accuracy, speaker-dependent 20K dictation, silicone NAM microphone, one male speaker, 350 adaptation and 48 test utterances, 2005 [[5]](#ref-5); 88.9% with the stethoscopic microphone.

The site was found by trial and error on vowel and consonant power (§4.4); at the parotid, consonants were hardly recognized (§4.3), and no accuracy per site is reported. The authors expect the best position to vary with head shape (§6). The 5-point gap between builds (inference) shows the build matters. Verdict standard: new, but one speaker.

### M04 Use-time action: non-audible murmur

**Usual approach:** whisper through an air microphone in both prior unvoiced-speech recognizers (pattern match, Appendix); the closer one reaches 74% word correct in 20,000-word dictation, speaker-independent, 4 test speakers [[4]](#ref-4).

**State of the art:** murmur dictation at 93.9%, speaker-dependent, one speaker, 2005 [[5]](#ref-5).

Comparing one speaker-dependent speaker (word accuracy) with four speaker-independent speakers (word correct) says nothing about murmur versus whisper; the authors concede the whisper–NAM boundary is hard to define (§4.1). Verdict standard.

### M03 Training: re-estimating ordinary-speech models

**Usual approach:** the only prior study with a stated method trained a whisper model from scratch on 4,000 sentences from 80 speakers, after a normal-speech model gave 27% [[4]](#ref-4) (pattern match, Appendix); the paper re-estimates male-speech monophones on 2,100 NAM files of one speaker (§4.5).

**State of the art:** MLLR+MAP from 3,000-state PTM models with 350 utterances, 93.9%, 2005 [[5]](#ref-5).

The paper gives no result for the unmodified model on NAM (§6). On 72 NAM test utterances the [later] ASRU paper of the group reports -0.81% for unadapted PTM models, 71.09% for monophone MLLR with 200 utterances and 88.62% for PTM MLLR with 350 [[7]](#ref-7), against 90.83% here from 2,100 files: retraining wins against the same model type only (inference). Verdict standard.

### M12 Evaluation: noise without level or baseline

**Usual approach:** no ledger study tests a conducted sensor in noise before 2002-10 (Appendix); a throat-microphone study later reported a standard-microphone baseline [later] [[8]](#ref-8).

**State of the art:** for murmur dictation, noise played at 50 and 60 dBA: 83.7% clean, 66.9% and 53.3% averaged over four noises, silicone microphone, one female speaker, 100 adaptation utterances, 2006 [later] [[9]](#ref-9).

Levels are given only as "the volume which we usually enjoy" (§6). Accuracy falls from 93.33% to 90.00% and 89.17% (Table 1), a 50% and 62% relative rise in word error (inference). With audible speech under TV news, the group's NAM microphone lost 0.6 points and a close-talking microphone 2.7, word error +48% relative [later] [[10]](#ref-10) (inference): the sensor rejects TV noise for audible speech, murmur here does not. Verdict standard: noise is present but uncalibrated.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One speaker, 525 sentences read four times | Read sentences | – | standard |
| M02 Training-only supervision | Transcript label files | Transcript labels | – | standard |
| M03 Training and adaptation | Monophones re-estimated on 2,100 NAM files | Model trained from scratch (1 prior with a stated method) | 93.9%, MLLR+MAP, 350 utterances, 2005 [[5]](#ref-5) | standard |
| M04 Use-time action | Non-audible murmur | Whisper, air microphone (2 prior) | 93.9%, SD 20K murmur dictation, 2005 [[5]](#ref-5) | standard |
| M05 Sensors | Stethoscopic microphone behind the ear | None before 2002-10 (Appendix) | 93.9% silicone, 88.9% stethoscopic microphone, 2005 [[5]](#ref-5) | standard |
| M06 Processing and decoding | Monophone HMM, Julius | HMM recognizer | – | standard |
| M07 Lexicon and LM | Toolkit 20K trigram LM | Toolkit LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Read text; test sentences not listed | Prompt text | – | standard |
| M12 Evaluation | 3 conditions, no level, no air baseline | None before 2002-10 (Appendix) | 83.7% to 53.3% at 60 dBA, silicone microphone, 2007 [[9]](#ref-9) | standard |
| M13 Device and cost | Hand-made skin microphone | Skin-contact microphone | – | standard |

## Where the claims outrun the evidence

- "Did not affect the NAM recognition rates" (§6) contradicts Table 1, and the microphone's insensitivity to external noise (§4.3) is not measured; the authors say they are still testing noise types (§6).
- Parity with voiced speech (§7) rests on the toolkit's published accuracy (§6).
- "Above 90% accuracy" (§6) holds for the 90.83% average; TV news gives 89.17% and sentence error is 50.00% even in quiet (Table 1).
- The test is open only in recording (§6): same speaker, and the overlap of the 24 sentences with the ATR training list is not given.
- Low cost, keyboard replacement, privacy and use by vocally handicapped people (§7) are not measured (M13).

## What the field needs next

- M05: accuracy per site, same speakers and sentences.
- M12: NAM and close-talking channels recorded together at calibrated levels.
- M03: unadapted, MLLR and re-estimated models at matched data, several speakers.
- M04: whisper and murmur of the same sentences through one sensor.

## Questions for the authors

- What were the music and TV-news levels?
- Are the 24 test sentences (Mainichi newspaper sentences in the journal version [[11]](#ref-11)) absent from the training text?
- What did the re-estimated models score on NAM before?

## Appendix: literature search

Setting: recognizers of whisper, murmur or mimed speech from any signal, and of speech from skin-, bone- or tissue-conducted sensors, as in the published topic tables. Prior = first public before 2002-10 (target 2003-04); [concurrent] = 2002-10 to 2003-10; [later] = after 2003-10. The target, its Eurospeech 2003 report [[12]](#ref-12) and the journal version [[11]](#ref-11) report one experiment. Works described through their citations: [[3]](#ref-3) in [[4]](#ref-4), a recognizer by its title, task and method not stated in the citing text; [[6]](#ref-6) in [[8]](#ref-8); [[2]](#ref-2) by its bibliographic record.

- M05 body-conducted-sensor-speech-recognition. Inclusion rule: recognizers whose test input is a skin-, bone- or tissue-conducted sensor, any speaking mode; design = body site. Ledger: slot-filled 7,329; pattern match 82 unique studies. Dated: prior 0; [concurrent] 1 (throat plus standard microphone). Read: [[7]](#ref-7), [[5]](#ref-5), [[12]](#ref-12). Known-item recall 1.0.
- M04 unvoiced-speech-recognition. Inclusion rule: recognizers of whisper, murmur or mimed speech from any signal; design = speaking mode and task scale. Ledger: slot-filled 5,595; pattern match 506 unique studies. Dated: prior 2 (whisper, air microphone); [concurrent] 1 (EMG mimed vowels). Read: [[4]](#ref-4), [[13]](#ref-13), [[10]](#ref-10). Known-item recall 1.0.
- M03 normal-speech-model-transfer-to-unvoiced-or-body-conducted-input. Inclusion rule: recognizers for whispered, murmured or body-conducted speech that retrain, adapt or train from scratch; design = transfer method and data amount. Ledger: slot-filled 1,526; pattern match 155 unique studies. Dated: prior 1 with a stated method (from scratch); [[3]](#ref-3): method not stated in the citing text. Read: [[4]](#ref-4), [[7]](#ref-7), [later] [[14]](#ref-14). Known-item recall 0.83.
- M12 body-conducted-sensor-noise-test-protocol. Inclusion rule: conducted-sensor studies; design = noise physically present or added digitally. Ledger: slot-filled 6,960; pattern match 123 unique studies; mention counts: physically present 44, digital 15. Dated: prior 0. Read: [[8]](#ref-8), [[10]](#ref-10), [[9]](#ref-9), [[11]](#ref-11). Known-item recall 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin.” *Proc. IEEE ICASSP 2003*, 2003, V, 708-711. doi:[10.1109/ICASSP.2003.1200069](https://doi.org/10.1109/ICASSP.2003.1200069). Target. [wiki: doi-10.1109-icassp.2003.1200069](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2003.1200069/article.md)
2. <a id="ref-2"></a>Roucos, S., Viswanathan, V., Henry, C., Schwartz, R. “Word Recognition Using Multisensor Speech Input in High Ambient Noise.” *Proc. IEEE ICASSP '86*, 1986, 737-740. doi:[10.1109/ICASSP.1986.1169208](https://doi.org/10.1109/ICASSP.1986.1169208). Prior; multisensor word recognition in noise, uncited by the target.
3. <a id="ref-3"></a>Itoh, T., Takeda, K., Itakura, F. “Acoustic Analysis and Recognition of Whispered Speech.” *Proc. IEEE ASRU 2001*, 2001, 429-432. doi:[10.1109/ASRU.2001.1034676](https://doi.org/10.1109/ASRU.2001.1034676). Prior; whisper recognizer, described through its citation in Tatara et al. 2002.
4. <a id="ref-4"></a>Tatara, K., Ito, T., Zolfaghari, P., Takeda, K., Itakura, F. “Experiments on Recognition of Lavalier Microphone Speech and Whispered Speech in Real World Environments.” *Proc. ICSLP 2002*, 2002, 653-656. doi:[10.21437/ICSLP.2002-215](https://doi.org/10.21437/ICSLP.2002-215). Prior; whispered-speech 20K dictation with an air microphone. [wiki: isca-tatara02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tatara02_icslp/article.md)
5. <a id="ref-5"></a>Heracleous, P., Nakajima, Y., Saruwatari, H., Shikano, K. “A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy.” *Proc. Joint sOc-EUSAI Conference 2005*, 2005. <https://naist.repo.nii.ac.jp/records/4824> Same group; first report of 93.9% (silicone) and 88.9% (stethoscopic); state of the art for M03, M04 and M05. [later] [wiki: naist-4824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4824/article.md)
6. <a id="ref-6"></a>Graciarena, M., Franco, H., Sonmez, K., Bratt, H. “Combining Standard and Throat Microphones for Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2003, 10(3), 72-74. doi:[10.1109/LSP.2003.808549](https://doi.org/10.1109/LSP.2003.808549). Throat plus standard microphone; described through its citation in the 2004 follow-up. [concurrent]
7. <a id="ref-7"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *Proc. IEEE ASRU 2003*, 2003, 73-76. doi:[10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406). Same group; unadapted baseline, monophone and PTM MLLR on NAM. [later] [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)
8. <a id="ref-8"></a>Graciarena, M., Franco, H., Myers, G., Cowan, C., Cesari, F., Abrash, V. “Combination of Standard and Throat Microphones for Robust Speech Recognition in Highly Noisy Environments.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004. doi:[10.21437/Interspeech.2004-302](https://doi.org/10.21437/Interspeech.2004-302). Throat plus standard microphone in noise, with a standard-microphone baseline. [later] [wiki: isca-graciarena04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-graciarena04_interspeech/article.md)
9. <a id="ref-9"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor.” *EURASIP Journal on Advances in Signal Processing*, 2007, 94068. doi:[10.1155/2007/94068](https://doi.org/10.1155/2007/94068). Same group; stethoscopic versus silicone microphone; noise played at 50 and 60 dBA. [later] [wiki: eurasip2007-heracleous-tissue-conductive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/eurasip2007-heracleous-tissue-conductive/article.md) [wiki: doi-10.1155-2007-94068](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2007-94068/article.md)
10. <a id="ref-10"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Audible (Normal) Speech and Inaudible Murmur Recognition Using NAM Microphone.” *Proc. EUSIPCO 2004*, 2004. <https://naist.repo.nii.ac.jp/records/4544> Same group; close-talking versus NAM microphone for audible speech in noise. [later] [wiki: naist-4544](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4544/article.md)
11. <a id="ref-11"></a>Nakajima, Y., Kashioka, H., Campbell, N., Shikano, K. “Non-Audible Murmur (NAM) Recognition.” *IEICE Transactions on Information and Systems*, 2006, E89-D(1), 1-8. doi:[10.1093/ietisy/e89-d.1.1](https://doi.org/10.1093/ietisy/e89-d.1.1). Journal version of the same experiment (Japanese original 2004-09); names the Mainichi test sentences. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-nam-recognition) [wiki: doi-10.1093-ietisy-e89-d.1.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1093-ietisy-e89-d.1.1/article.md) [wiki: ieice-e89d-nakajima-nam-2006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice-e89d-nakajima-nam-2006/article.md) [wiki: ieice2004-nakajima-nam-recognition](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice2004-nakajima-nam-recognition/article.md)
12. <a id="ref-12"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Non-Audible Murmur Recognition.” *Proc. Eurospeech 2003*, 2003, 2601-2604. doi:[10.21437/Eurospeech.2003-717](https://doi.org/10.21437/Eurospeech.2003-717). Same group; reports the same experiment as the target and counts as one study with it. [concurrent] [wiki: isca-nakajima03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakajima03_eurospeech/article.md)
13. <a id="ref-13"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech Recognition Using EMG; Mime Speech Recognition.” *Proc. Eurospeech 2003*, 2003, 2717-2720. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). EMG recognition of mimed vowels. [concurrent] [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
14. <a id="ref-14"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004, 1469-1472. doi:[10.21437/Interspeech.2004-559](https://doi.org/10.21437/Interspeech.2004-559). Same group; MLLR from normal-speech versus NAM-retrained initial models. [later] [wiki: isca-heracleous04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04_interspeech/article.md)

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
- [`components/M03/normal-speech-model-transfer-to-unvoiced-or-body-conducted-input.csv`](../../components/M03/normal-speech-model-transfer-to-unvoiced-or-body-conducted-input.csv): M03 topic "normal-speech-model-transfer-to-unvoiced-or-body-conducted-input", every candidate paper with its decision (1526 slot-filled, 155 pattern match, usual design in 2, 6 read in full)
- [`components/M04/unvoiced-speech-recognition.csv`](../../components/M04/unvoiced-speech-recognition.csv): M04 topic "unvoiced-speech-recognition", every candidate paper with its decision (5595 slot-filled, 506 pattern match, usual design in 3, 5 read in full)
- [`components/M05/body-conducted-sensor-speech-recognition.csv`](../../components/M05/body-conducted-sensor-speech-recognition.csv): M05 topic "body-conducted-sensor-speech-recognition", every candidate paper with its decision (7329 slot-filled, 82 pattern match, usual design in 2, 6 read in full)
- [`components/M12/body-conducted-sensor-noise-test-protocol.csv`](../../components/M12/body-conducted-sensor-noise-test-protocol.csv): M12 topic "body-conducted-sensor-noise-test-protocol", every candidate paper with its decision (6960 slot-filled, 123 pattern match, usual design in 44, 3 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Non-Audible Murmur (NAM) Recognition](../non-audible-murmur-nam-recognition/) (2006). Sensor, murmur mode and HMM retraining (M05, M04, M03) are the authors' 2003 design, standard for lack of repetition; noise robustness lacks levels and an air baseline.
- [End-to-End Silent Speech Recognition with Acoustic Sensing](../end-to-end-silent-speech-recognition-with-acoustic-sensing/) (2021). Standard on sensing and decoding: phone-sonar phase features and an attention decoder work on 54 mouthed sentences of 29 words; the cross-user claim rests on tuning data that include the test users.
- [EarCommand: "Hearing" Your Silent Speech Commands In Ear](../earcommand-hearing-your-silent-speech-commands-in-ear/) (2022). Earphone SSI senses ear-canal deformation with inaudible in-ear echoes to recognize silently mouthed commands; abstract reports 10.02% WER on 32 word commands and 12.33% on 25 sentence commands.
- [EchoSpeech: Continuous Silent Speech Recognition on Minimally-obtrusive Eyewear Powered by Acoustic Sensing](../echospeech-continuous-silent-speech-recognition-on-minimally-obtrusive-eyewear-powered-by-acoustic/) (2023). Glasses-mounted inaudible FMCW sonar recognizes silent speech from facial skin echoes: 4.5% WER on 31 commands and 6.1% on connected digits in 12 users, with walking/noise tests and a 73.3 mW demo.
- [WESPER: Zero-shot and Realtime Whisper to Normal Voice Conversion for Whisper-based Speech Interactions](../wesper-zero-shot-and-realtime-whisper-to-normal-voice-conversion-for-whisper-based-speech-interactions/) (2023). WESPER trains a whisper-to-normal converter with no paired data (M02, ahead); its unit route (M06) is untested against baselines, and its ASR gain trails a recognizer fine-tuned on labelled whisper.
- [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/) (2024). Standard sensor (M05) and decoder (M06): one throat strain channel, small CNN. 95.25% on 20 words, with split grouping and production mode unstated, does not show silent, session-independent decoding.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
