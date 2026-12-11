# Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion

Mikihiro Nakagiri, Tomoki Toda, Hideki Kashioka, Kiyohiro Shikano. Interspeech 2006 - ICSLP, 2006. DOI: [10.21437/Interspeech.2006-583](https://doi.org/10.21437/Interspeech.2006-583)

## Verdict

When it appeared, NAM-to-Whisper gave the most intelligible converted murmur on a matched test, 75.85% word correct against 71.77% for the earlier NAM-to-Speech method rerun on the same speaker, sentences and listeners (Table 1) [[1]](#ref-1), [[2]](#ref-2); no later study reports dictation on this corpus, and today's best murmur converter is scored by a speech recognizer instead, 16.97% word error on another corpus [[3]](#ref-3). The changed output, whisper excited by white noise with no F0 estimate, is ahead: the one earlier converter estimated F0 from murmur and called the estimate awful [[2]](#ref-2), and later murmur and EMG systems adopted whisper output [[4]](#ref-4), [[5]](#ref-5). The second change, one model for pooled murmur and body-transmitted whisper, is ahead as a first demonstration but rests on distortion alone, with twice the single-style training data (Sec. 5.1). The claim that conversion between unvoiced voices is "much easier" compares distortions in two target spaces with different analysis and spread, so it is unsupported as stated (Sec. 5.1; Fig. 4). The 4.08-point lead has no significance test<!--calc-->.

## Against the field, component by component

### M08 Output: whispered output instead of voiced speech

**Usual approach:** The one earlier murmur converter estimated F0 and voicing from the murmur and excited a pulse-plus-noise source (1 of 1; Appendix) [[2]](#ref-2). Here the target is the speaker's own whisper and the source white noise (Sec. 3.3).

**State of the art:** The best murmur converter in 2025 returns to voiced output from text-derived and synthetic targets, 16.97% ASR word error on StethoText speaker S01, after its authors found that whisper-based targets "faced generalization challenges across different speakers" [[3]](#ref-3). No shared measure links it to the 2006 corpus.

On the matched test whisper output raised word correct from 71.77% to 75.85%, avoided insertions from voicing errors (Sec. 5.2.1), and was rated as natural as whisper, NAM-to-Speech below raw murmur (Fig. 5). Against each output's ceiling the gap widens: converted whisper keeps 83% of whisper's 91.46%, converted speech 76% of speech's 94.65%<!--calc-->. A constant F0 had done worse than the poor estimate, 80.26% against 84.29% [[2]](#ref-2); noise excitation is what made dropping F0 pay. Of 7 later murmur converters through 2018 classified in the Appendix, 5 output whisper alone or beside speech [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[4]](#ref-4); Tran et al. kept voiced output and improved F0 prediction instead [[9]](#ref-9), [[10]](#ref-10). A [concurrent] same-group paper applied whisper output to laryngectomees' artificial-source speech [[11]](#ref-11), and EMG-to-speech adopted it in 2009 [[5]](#ref-5). Verdict: ahead, by design (no earlier converter or record from any signal outputs whisper; Appendix) and by result on the matched condition. The cost, an output without intonation, is not measured.

### M03 Training: one model for two input speaking styles

**Usual approach:** One model per input style; the earlier converter used murmur only and named other styles as future work (1 of 1; Appendix) [[2]](#ref-2). Here one mixture model is trained on pooled murmur and body-transmitted-whisper pairs (Sec. 4).

**State of the art:** No later converter reports a pooled multi-style model on a shared measure; the closest design, a [concurrent] 2006 recognizer with one HMM set for pooled murmur and audible speech, reached 91.4% word accuracy [[12]](#ref-12).

Fig. 6 puts the pooled models at the distortion of the style-matched ones for both inputs and both targets, while a single-style model loses heavily on the other style. Parity in four input-target cells and the source features (Fig. 7) is the repetition behind the verdict: ahead, the first converter taking two body-conducted styles with one model. The pooled models had double the training data (Sec. 5.1), so this shows no loss from pooling, not a gain, and no listener heard their output.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read-aloud Japanese sentences in four styles, one speaker | Read-aloud parallel sentences | – | standard |
| M02 Training-only supervision | Parallel utterance pairs with the target voice | Parallel recorded target voice | – | standard |
| M03 Training and adaptation | One model trained on pooled murmur and body-transmitted whisper pairs | One input style per model; of 1 prior converter (1) | – | ahead |
| M04 Use-time action | Murmur or whispered production | Murmur production | – | standard |
| M05 Sensors | Soft-silicone murmur microphone behind the ear | Body-conducted murmur microphone | – | standard |
| M06 Processing and decoding | Joint-density mixture mapping with trajectory generation | Frame-synchronous spectral mapping on aligned pairs | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Whispered output: converted spectrum filtering white noise, no F0 | Voiced output with F0 estimated from the murmur; of 1 prior converter (1) | 16.97% ASR word error, StethoText S01, voiced output, 2025 [[3]](#ref-3) | ahead |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Parallel recorded whisper or speech of the same sentences | Parallel recorded target voice | – | standard |
| M12 Evaluation | Listener dictation, opinion scores, mel-cepstral distortion | Listener ratings or transcription | – | standard |
| M13 Device and cost | Offline laboratory recordings | Offline laboratory | – | standard |

## Where the claims outrun the evidence

- "The spectral conversion between unvoiced voices is much easier" (Sec. 5.3) rests on lower distortion toward whisper, but the targets differ in spread (Fig. 4) and analysis, mel-cepstral against STRAIGHT (Sec. 5.1). Fig. 6 even puts murmur closer to speech (7.04 dB) than to whisper (7.37 dB) before conversion, against the Sec. 3.3 statement that whisper is more similar to murmur.
- Model sizes were tuned on the evaluation set (Sec. 5.1); all systems alike, so the ranking likely survives, but Figs. 6-7 are optimistic.
- The abstract's "outperforms" rests on one speaker and ten listeners, untested; the authors themselves offer only a possible cause (Sec. 5.2.1).

## What the field needs next

- M08: whisper against voiced output with text-derived F0 on one corpus, scored by listeners and a recognizer, with prosody-dependent sentences.
- M03: pooled against per-style models at equal data, with listeners and several speakers.
- M12: a selection set apart from the evaluation sentences.

## Questions for the authors

- Which mixture counts and segment lengths were selected per model?
- Did every listener hear the same 50 sentences per condition, and how widely did listeners differ?
- Why is NAM-to-Speech rated below raw murmur here when the 2005 test found it more natural?

## Appendix: literature search

M08, unvoiced-input-converter-output-voicing. Inclusion rule: converters of murmur, whispered or other body-conducted unvoiced speech into audible audio, merged by real title, classified by output voicing; artificial-source input, recognizers, analysis studies, corpora and overviews excluded; synthesizers from non-acoustic signals checked for the same design and excluded from the count. Counts: slot-filled 3,268 unique studies; keyword matches over component text 60 unique studies (pattern match, upper bound); 108 further records from a main-text keyword search for whispered output or noise excitation over the whole collection; every candidate decided. Window: prior before 2006-03, [concurrent] 2006-03 to 2007-03. Prior population: 1 converter [[2]](#ref-2), voiced output with estimated F0 (1 of 1, confirmed). No record first public before 2006-03 outputs whisper; recall sample of 30 decided<!--calc-->. Later, 2007-2018: 7 murmur converters classified, 5 with whisper output, 2 voiced only, 2 unclassified. Known-item recall 0.8 (4 of 5). Read in full: [[2]](#ref-2); at the matching passage: [[3]](#ref-3), [[6]](#ref-6), [[5]](#ref-5), [[11]](#ref-11).

M03, multi-style-input-pooled-conversion-training. Inclusion rule: same population, classified by one model per input style or one model on pooled styles; recognizers that pool modes named as the closest design outside the population; device adaptation and speaker pooling are not style pooling. Prior population: 1 converter, one style per model (1 of 1, confirmed). Read: [[2]](#ref-2); at the matching passage: [[12]](#ref-12).

## References

Numbered by first citation. BibTeX in the same order and keys: [improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion.bib](improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion.bib).

1. <a id="ref-1"></a>Nakagiri, M., Toda, T., Kashioka, H., Shikano, K. “Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion.” *Interspeech 2006 - ICSLP*, 2006, 2270-2273. doi:[10.21437/Interspeech.2006-583](https://doi.org/10.21437/Interspeech.2006-583). [wiki: isca-nakagiri06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakagiri06_interspeech/article.md)
2. <a id="ref-2"></a>Toda, T., Shikano, K. “NAM-to-Speech Conversion with Gaussian Mixture Models.” *Interspeech 2005*, 2005, 1957-1960. doi:[10.21437/Interspeech.2005-611](https://doi.org/10.21437/Interspeech.2005-611). [wiki: isca-toda05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda05_interspeech/article.md)
3. <a id="ref-3"></a>Shah, N., Karande, S., Gandhi, V. “NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models.” *Interspeech 2025*, 2025. doi:[10.21437/Interspeech.2025-1537](https://doi.org/10.21437/Interspeech.2025-1537). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/nam-to-speech-conversion-with-multitask-enhanced-autoregressive-models) [wiki: isca-shah25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah25_interspeech/article.md) [wiki: isca-shah25-nammultitask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah25-nammultitask/article.md)
4. <a id="ref-4"></a>Shah, N., Shah, N. J., Patil, H. A. “Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion.” *Interspeech 2018*, 2018, 3157-3161. doi:[10.21437/Interspeech.2018-1565](https://doi.org/10.21437/Interspeech.2018-1565). [later] [wiki: isca-shah18b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah18b_interspeech/article.md) [wiki: isca-shah18b-gannam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah18b-gannam/article.md)
5. <a id="ref-5"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography Using Voice Transformation Techniques.” *Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthesizing-speech-from-electromyography-using-voice-transformation-techniques) [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
6. <a id="ref-6"></a>Toda, T., Nakamura, K., Sekimoto, H., Shikano, K. “Voice Conversion for Various Types of Body Transmitted Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2009, 3601-3604. doi:[10.1109/ICASSP.2009.4960405](https://doi.org/10.1109/ICASSP.2009.4960405). [later] [wiki: doi-10.1109-icassp.2009.4960405](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2009.4960405/article.md) [wiki: doi-10.1121-1.3384185](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1121-1.3384185/article.md)
7. <a id="ref-7"></a>Moriguchi, T., Toda, T., Sano, M. “A Digital Signal Processor Implementation of Silent/Electrolaryngeal Speech Enhancement Based on Real-Time Statistical Voice Conversion.” *Interspeech 2013*, 2013. doi:[10.21437/Interspeech.2013-670](https://doi.org/10.21437/Interspeech.2013-670). [later] [wiki: isca-moriguchi13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-moriguchi13_interspeech/article.md) [wiki: isca-moriguchi13-elsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-moriguchi13-elsp/article.md) [wiki: oa-W7208329458](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W7208329458/article.md)
8. <a id="ref-8"></a>Tajiri, Y., Tanaka, K., Toda, T. “Non-Audible Murmur Enhancement Based on Statistical Conversion Using Air- and Body-Conductive Microphones in Noisy Environments.” *Interspeech 2015*, 2015. doi:[10.21437/Interspeech.2015-583](https://doi.org/10.21437/Interspeech.2015-583). [later] [wiki: isca-tajiri15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tajiri15_interspeech/article.md) [wiki: isca-tajiri15-namenha](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tajiri15-namenha/article.md) [wiki: doi-10.21437-interspeech.2015-583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2015-583/article.md)
9. <a id="ref-9"></a>Tran, V., Bailly, G., Loevenbruck, H., Toda, T. “Predicting F0 and Voicing from NAM-Captured Whispered Speech.” *Speech Prosody 2008*, 2008. doi:[10.21437/SpeechProsody.2008-25](https://doi.org/10.21437/SpeechProsody.2008-25). [later] [wiki: doi-10.21437-speechprosody.2008-25](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-speechprosody.2008-25/article.md)
10. <a id="ref-10"></a>Tran, V., Bailly, G., Loevenbruck, H., Jutten, C. “Improvement to a NAM Captured Whisper-to-Speech System.” *Interspeech 2008*, 2008, 1465-1468. doi:[10.21437/Interspeech.2008-422](https://doi.org/10.21437/Interspeech.2008-422). [later] [wiki: doi-10.1016-j.specom.2009.11.005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.005/article.md) [wiki: isca-tran08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tran08_interspeech/article.md) [wiki: w-2246823171](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w-2246823171/article.md)
11. <a id="ref-11"></a>Nakamura, K., Toda, T., Saruwatari, H., Shikano, K. “Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech.” *Interspeech 2006 - ICSLP*, 2006. doi:[10.21437/Interspeech.2006-419](https://doi.org/10.21437/Interspeech.2006-419). [concurrent] [wiki: isca-nakamura06b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakamura06b_interspeech/article.md)
12. <a id="ref-12"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor.” *EURASIP Journal on Advances in Signal Processing*, 2007, 2007, 94068. doi:[10.1155/2007/94068](https://doi.org/10.1155/2007/94068). Accepted 30 January 2006; published online September 2006. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor) [wiki: doi-10.1155-2007-94068](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2007-94068/article.md)
