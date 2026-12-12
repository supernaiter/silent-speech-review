# Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion

Mikihiro Nakagiri, Tomoki Toda, Hideki Kashioka, Kiyohiro Shikano. Interspeech 2006 - ICSLP, 2006. DOI: [10.21437/Interspeech.2006-583](https://doi.org/10.21437/Interspeech.2006-583)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read-aloud Japanese sentences in four styles, one speaker | Read-aloud parallel sentences |  | ● Standard (149 utterances per style.) |
| M02 Teacher signal | Parallel utterance pairs with the target voice | Parallel recorded target voice |  | ● Standard (No text or phone labels.) |
| M03 Train / calibrate | One model trained on pooled murmur and body-transmitted whisper pairs | One input style per model; of 1 prior converter | 1 of 1 | ● Standard (Twice the training data, distortion only; switching alternative untested.) |
| M04 Use-time act | Murmur or whispered production | Murmur production |  | ● Standard (Two speaking styles as input.) |
| M05 Sensing | Soft-silicone murmur microphone behind the ear | Body-conducted murmur microphone |  | ● Standard (Same sensor as the group's recognizers.) |
| M06 Decoding | Joint-density mixture mapping with trajectory generation | Frame-synchronous spectral mapping on aligned pairs |  | ● Standard (Taken from the 2005 converter.) |
| M07 Runtime aids | None | None |  | – Not applicable (Acoustic output only.) |
| M08 Output | Whispered output: converted spectrum filtering white noise, no F0 | Voiced output with F0 or pitch estimated from the input; of 2 prior converters | 2 of 2 | ▲ Ahead (75.85% against 71.77% word correct, untested; naturalness gap beyond 95% intervals.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Parallel recorded whisper or speech of the same sentences | Parallel recorded target voice |  | ● Standard (Same speaker as the input.) |
| M12 Evaluation | Listener dictation, opinion scores, mel-cepstral distortion | Listener ratings or transcription |  | ● Standard (Model sizes tuned on the evaluation set.) |
| M13 Hardware & limits | Offline laboratory recordings | Offline laboratory |  | ● Standard (No real-time system.) |

</details>

## Verdict

When it appeared, NAM-to-Whisper was best on its own matched comparison, 75.85% word correct against 71.77% for the group's updated NAM-to-Speech (mixed excitation, three mixture models) on the same speaker, sentences and listeners (Table 1) [[1]](#ref-1), [[2]](#ref-2); no earlier result exists on this speaker and the lead is untested, while today's best murmur converter is scored by a recognizer, 16.97% word error on another corpus [[3]](#ref-3) [later]. The changed output, whisper excited by white noise with no F0 estimate, is ahead by design: both earlier converters of unvoiced input produced voiced speech, one from murmur with an F0 estimate its authors called awful [[2]](#ref-2), [[4]](#ref-4). The second change, one model for pooled murmur and body-transmitted whisper, is standard: it rests on distortion alone, with twice the single-style training data (Sec. 5.1), and is not compared with switching between style-matched models, the alternative the authors name (Sec. 4). The claim that unvoiced-to-unvoiced conversion is "much easier" compares distortions across two target spaces and is unsupported (Sec. 5.1; Fig. 4).

## Against the field, component by component

### M08 Output: whispered output instead of voiced speech

**Usual approach:** Both earlier converters of unvoiced input produced voiced speech (2 of 2; Appendix): the murmur converter estimated F0 and voicing and excited a pulse-plus-noise source [[2]](#ref-2), and whisper reconstruction estimated pitch [[4]](#ref-4). Here the target is the speaker's own whisper and the source white noise (Sec. 3.3).

**State of the art:** The best murmur converter in 2025 outputs voiced speech from text-derived and synthetic targets, 16.97% ASR word error on StethoText S01; its authors found whisper-based targets "faced generalization challenges across different speakers" [[3]](#ref-3). No shared measure links it to the 2006 corpus; the [later] 2024-2025 murmur converters output voiced speech [[5]](#ref-5), [[3]](#ref-3).

On the matched test whisper output raised word correct from 71.77% to 75.85%, avoided insertions from voicing errors (Sec. 5.2.1), and was rated as natural as whisper, NAM-to-Speech below raw murmur, a gap beyond the 95% intervals (Fig. 5). Against each output's ceiling the gap widens: converted whisper keeps 83% of whisper's 91.46%, converted speech 76% of speech's 94.65%<!--calc-->. A constant F0 had done worse than the poor estimate, 80.26% against 84.29% on another speaker [[2]](#ref-2); removing voicing decisions is the likely reason dropping F0 paid here, though target and excitation are not separated. Verdict: ahead by design (no earlier converter or record from any signal outputs whisper; Appendix). The repetition is two listener panels on one speaker, ten for dictation and five for opinion scores; the intelligibility lead itself is untested. [Later] uptake stayed mostly in the group: of 6 later murmur converters through 2018 (Appendix), 4 output whisper, 3 from the group [[6]](#ref-6), [[7]](#ref-7) and one independent [[8]](#ref-8); Tran et al. kept voiced output [[9]](#ref-9), [[10]](#ref-10); EMG-to-speech adopted whisper in 2009 [[11]](#ref-11). The cost, an output without intonation, is not measured.

### M03 Training: one model for two input speaking styles

**Usual approach:** One model per input style; the earlier murmur converter used murmur only and named other styles as future work (1 of 1; Appendix) [[2]](#ref-2). Here one mixture model is trained on pooled murmur and body-transmitted-whisper pairs (Sec. 4).

**State of the art:** No later converter reports a pooled multi-style model on a shared measure. In recognition the group accepted murmur and audible speech in one system; a [concurrent] 2006 paper reports GMM-based switching at 92.1% and one pooled HMM set at 91.4% word accuracy [[12]](#ref-12).

Fig. 6 puts the pooled models at the distortion of the style-matched ones, while a single-style model loses heavily on the other style. The four cells share one speaker, one split and model sizes tuned on the test sentences, the pooled models had double the data (Sec. 5.1), and no listener heard them: no loss from pooling, not a gain. Switching, the authors' other option (Sec. 4), is not tested. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read-aloud Japanese sentences in four styles, one speaker | Read-aloud parallel sentences | – | standard |
| M02 Training-only supervision | Parallel utterance pairs with the target voice | Parallel recorded target voice | – | standard |
| M03 Training and adaptation | One model trained on pooled murmur and body-transmitted whisper pairs | One input style per model; of 1 prior converter (1) | – | standard |
| M04 Use-time action | Murmur or whispered production | Murmur production | – | standard |
| M05 Sensors | Soft-silicone murmur microphone behind the ear | Body-conducted murmur microphone | – | standard |
| M06 Processing and decoding | Joint-density mixture mapping with trajectory generation | Frame-synchronous spectral mapping on aligned pairs | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Whispered output: converted spectrum filtering white noise, no F0 | Voiced output with F0 or pitch estimated from the input; of 2 prior converters (2) | – | ahead |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Parallel recorded whisper or speech of the same sentences | Parallel recorded target voice | – | standard |
| M12 Evaluation | Listener dictation, opinion scores, mel-cepstral distortion | Listener ratings or transcription | – | standard |
| M13 Device and cost | Offline laboratory recordings | Offline laboratory | – | standard |

## Where the claims outrun the evidence

- "The spectral conversion between unvoiced voices is much easier" (Sec. 5.3) rests on lower distortion toward whisper, but the targets differ in spread (Fig. 4) and analysis, mel-cepstral against STRAIGHT (Sec. 5.1).
- Model sizes were tuned on the evaluation set (Sec. 5.1), so Figs. 6-7 are optimistic.
- The abstract's "outperforms" rests on one speaker and ten listeners, untested; the authors themselves offer only a possible cause (Sec. 5.2.1).

## What the field needs next

- M08: whisper against voiced output with text-derived F0 on one corpus, scored by listeners and a recognizer, with prosody-dependent sentences.
- M03: pooled models against switching between style-matched models at equal data, with listeners and several speakers.
- M12: a selection set apart from the evaluation sentences.

## Questions for the authors

- Which mixture counts and segment lengths were selected per model, and how does a style detector with matched models compare with the pooled model?
- Did every listener hear the same 50 sentences per condition, and how widely did listeners differ?
- Why is NAM-to-Speech rated below raw murmur here when the 2005 test found it more natural?

## Appendix: literature search

M08, unvoiced-input-converter-output-voicing. Inclusion rule: converters of murmur, whispered or other body-conducted unvoiced speech into audible audio, merged by real title, classified by output voicing; artificial-source input, recognizers, analysis studies, corpora and overviews excluded; synthesizers from non-acoustic signals checked for the same design and excluded from the count. Counts: slot-filled 3,268 unique studies; keyword matches over component text 60 unique studies (pattern match, upper bound); 108 further records from a main-text keyword search for whispered output or noise excitation over the whole collection; every candidate decided. Window: prior before 2006-03, [concurrent] 2006-03 to 2007-03. Prior population: 2 converters, both voiced output with estimated F0 or pitch (2 of 2): [[2]](#ref-2) read; [[4]](#ref-4) labelled from the account by McLoughlin et al. [[13]](#ref-13). No record first public before 2006-03 outputs whisper; recall sample of 30 decided<!--calc-->. Later, 2007-2018: 6 murmur converters classified, 4 with whisper output (3 same group), 2 voiced only, 2 unclassified; the group's 2009 overview [[14]](#ref-14) restates this paper's results and is not counted. Known-item recall 0.8 (4 of 5). Read in full: [[2]](#ref-2); at the matching passage: [[3]](#ref-3), [[14]](#ref-14), [[11]](#ref-11), [[15]](#ref-15).

M03, multi-style-input-pooled-conversion-training. Inclusion rule: same population, classified by one model per input style or one model on pooled styles; recognizers that pool modes named as the closest design outside the population; device adaptation and speaker pooling are not style pooling. Prior population: 1 converter, one style per model (1 of 1, confirmed). Read: [[2]](#ref-2); at the matching passage: [[12]](#ref-12).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Nakagiri, M., Toda, T., Kashioka, H., Shikano, K. “Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion.” *Interspeech 2006 - ICSLP*, 2006, 2270-2273. doi:[10.21437/Interspeech.2006-583](https://doi.org/10.21437/Interspeech.2006-583). [wiki: isca-nakagiri06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakagiri06_interspeech/article.md)
2. <a id="ref-2"></a>Toda, T., Shikano, K. “NAM-to-Speech Conversion with Gaussian Mixture Models.” *Interspeech 2005*, 2005, 1957-1960. doi:[10.21437/Interspeech.2005-611](https://doi.org/10.21437/Interspeech.2005-611). [wiki: isca-toda05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda05_interspeech/article.md)
3. <a id="ref-3"></a>Shah, N., Karande, S., Gandhi, V. “NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models.” *Interspeech 2025*, 2025, 5608-5612. doi:[10.21437/Interspeech.2025-1537](https://doi.org/10.21437/Interspeech.2025-1537). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/nam-to-speech-conversion-with-multitask-enhanced-autoregressive-models) [wiki: isca-shah25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah25_interspeech/article.md) [wiki: isca-shah25-nammultitask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah25-nammultitask/article.md)
4. <a id="ref-4"></a>Morris, R. W., Clements, M. A. “Reconstruction of Speech from Whispers.” *Medical Engineering & Physics*, 2002, 24(7), 515-520. doi:[10.1016/S1350-4533(02)00060-7](https://doi.org/10.1016/S1350-4533(02)00060-7). Design as reported by McLoughlin et al. 2013.
5. <a id="ref-5"></a>Shah, N., Karande, S., Gandhi, V. “Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models.” *Interspeech 2024*, 2024, 2470-2474. doi:[10.21437/Interspeech.2024-672](https://doi.org/10.21437/Interspeech.2024-672). arXiv:[2407.18541](https://arxiv.org/abs/2407.18541). [later] [wiki: arxiv-2407.18541](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.18541/article.md) [wiki: isca-shah24-namssl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah24-namssl/article.md)
6. <a id="ref-6"></a>Moriguchi, T., Toda, T., Sano, M., Sato, H., Neubig, G., Sakti, S., et al. “A Digital Signal Processor Implementation of Silent/Electrolaryngeal Speech Enhancement Based on Real-Time Statistical Voice Conversion.” *Interspeech 2013*, 2013, 3072-3076. doi:[10.21437/Interspeech.2013-670](https://doi.org/10.21437/Interspeech.2013-670). [later] [wiki: isca-moriguchi13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-moriguchi13_interspeech/article.md) [wiki: isca-moriguchi13-elsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-moriguchi13-elsp/article.md) [wiki: oa-W7208329458](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W7208329458/article.md)
7. <a id="ref-7"></a>Tajiri, Y., Tanaka, K., Toda, T., Neubig, G., Sakti, S., Nakamura, S. “Non-Audible Murmur Enhancement Based on Statistical Conversion Using Air- and Body-Conductive Microphones in Noisy Environments.” *Interspeech 2015*, 2015, 2769-2773. doi:[10.21437/Interspeech.2015-583](https://doi.org/10.21437/Interspeech.2015-583). [later] [wiki: isca-tajiri15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tajiri15_interspeech/article.md) [wiki: isca-tajiri15-namenha](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tajiri15-namenha/article.md) [wiki: doi-10.21437-interspeech.2015-583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2015-583/article.md)
8. <a id="ref-8"></a>Shah, N., Shah, N. J., Patil, H. A. “Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion.” *Interspeech 2018*, 2018, 3157-3161. doi:[10.21437/Interspeech.2018-1565](https://doi.org/10.21437/Interspeech.2018-1565). [later] [wiki: isca-shah18b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah18b_interspeech/article.md) [wiki: isca-shah18b-gannam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah18b-gannam/article.md)
9. <a id="ref-9"></a>Tran, V., Bailly, G., Loevenbruck, H., Toda, T. “Predicting F0 and Voicing from NAM-Captured Whispered Speech.” *Speech Prosody 2008*, 2008, 107-110. doi:[10.21437/SpeechProsody.2008-25](https://doi.org/10.21437/SpeechProsody.2008-25). [later] [wiki: doi-10.21437-speechprosody.2008-25](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-speechprosody.2008-25/article.md)
10. <a id="ref-10"></a>Tran, V., Bailly, G., Loevenbruck, H., Jutten, C. “Improvement to a NAM Captured Whisper-to-Speech System.” *Interspeech 2008*, 2008, 1465-1468. doi:[10.21437/Interspeech.2008-422](https://doi.org/10.21437/Interspeech.2008-422). [later] [wiki: doi-10.1016-j.specom.2009.11.005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.005/article.md) [wiki: isca-tran08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tran08_interspeech/article.md) [wiki: w-2246823171](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w-2246823171/article.md)
11. <a id="ref-11"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography Using Voice Transformation Techniques.” *Interspeech 2009*, 2009, 652-655. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthesizing-speech-from-electromyography-using-voice-transformation-techniques) [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
12. <a id="ref-12"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor.” *EURASIP Journal on Advances in Signal Processing*, 2007, 2007, 94068. doi:[10.1155/2007/94068](https://doi.org/10.1155/2007/94068). Accepted 30 January 2006; published online September 2006. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor) [wiki: doi-10.1155-2007-94068](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2007-94068/article.md)
13. <a id="ref-13"></a>McLoughlin, I. V., Li, J., Song, Y. “Reconstruction of Continuous Voiced Speech from Whispers.” *Interspeech 2013*, 2013, 1022-1026. doi:[10.21437/Interspeech.2013-111](https://doi.org/10.21437/Interspeech.2013-111). [later] [wiki: isca-mcloughlin13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-mcloughlin13_interspeech/article.md)
14. <a id="ref-14"></a>Toda, T., Nakamura, K., Sekimoto, H., Shikano, K. “Voice Conversion for Various Types of Body Transmitted Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2009, 3601-3604. doi:[10.1109/ICASSP.2009.4960405](https://doi.org/10.1109/ICASSP.2009.4960405). [later] [wiki: doi-10.1109-icassp.2009.4960405](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2009.4960405/article.md) [wiki: doi-10.1121-1.3384185](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1121-1.3384185/article.md)
15. <a id="ref-15"></a>Nakamura, K., Toda, T., Saruwatari, H., Shikano, K. “Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech.” *Interspeech 2006 - ICSLP*, 2006. doi:[10.21437/Interspeech.2006-419](https://doi.org/10.21437/Interspeech.2006-419). [concurrent] [wiki: isca-nakamura06b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakamura06b_interspeech/article.md)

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
- [`components/M03/multi-style-input-pooled-conversion-training.csv`](../../components/M03/multi-style-input-pooled-conversion-training.csv): M03 topic "multi-style-input-pooled-conversion-training", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M08/unvoiced-input-converter-output-voicing.csv`](../../components/M08/unvoiced-input-converter-output-voicing.csv): M08 topic "unvoiced-input-converter-output-voicing", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Non-Audible Murmur (NAM) Recognition](../non-audible-murmur-nam-recognition/) (2006). Sensor, murmur mode and HMM retraining are the authors' 2003 design, standard for lack of repetition; noise robustness lacks levels and an air baseline.
- [Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech](../speaking-aid-system-for-total-laryngectomees-using-voice-conversion-of-body-transmitted-artificial-s/) (2006). First machine recognition and conversion of speech made with a very weak artificial voice source (64.7% dictation accuracy, one simulated speaker); naturalness claimed without listeners.
- [Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor](../unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor/) (2007). Level with the best murmur dictation result when published (93.9%, one talker), but it repeats the authors' 2005 experiment; noise robustness is untested for murmur.
- [A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy](../a-tissue-conductive-acoustic-sensor-applied-in-speech-recognition-for-privacy/) (2005). Level with the best murmur dictation result of its time (93.9%, one talker); its murmur keyword spotter is new but shown once and reported a month earlier; no air microphone is tested in noise.
- [NAM Interface Communication: Development and evaluation of flesh conduction voice sensors as the basis](../nam-interface-communication-development-and-evaluation-of-flesh-conduction-voice-sensors-as-the-basi/) (2005). Level with the best earlier murmur dictation result (94.8% against 93.33%, one speaker, unrepeated); the soft-silicone sensor and its gain were already reported by the author in July 2004.
- [Remodeling of the Sensor for Non-Audible Murmur (NAM)](../remodeling-of-the-sensor-for-non-audible-murmur-nam/) (2005). Level with the best earlier murmur dictation result (about 92.5% against 93.5% in 2004, one speaker); the soft-silicone sensor was in a 2005 thesis; noise robustness is untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
