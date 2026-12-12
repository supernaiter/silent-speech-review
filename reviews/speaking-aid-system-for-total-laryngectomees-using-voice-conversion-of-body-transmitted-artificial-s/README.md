# Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech

Keigo Nakamura, Tomoki Toda, Hiroshi Saruwatari, Kiyohiro Shikano. Interspeech 2006 - ICSLP, 2006. DOI: [10.21437/Interspeech.2006-419](https://doi.org/10.21437/Interspeech.2006-419)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read newspaper sentences, one simulated speaker | Read-aloud sentences |  | ● Standard (Non-disabled speaker holding breath.) |
| M02 Teacher signal | Transcripts; own whisper as conversion target | Transcripts or parallel target voice |  | ● Standard (50 sentences.) |
| M03 Train / calibrate | Iterative MLLR from an air-speech model, 50 sentences | Adapt a normal-speech model to the body-conducted input |  | ● Standard (Recipe of the group's murmur recognizer.) |
| M04 Use-time act | Articulation over an external source, breath held | Electrolarynx speech |  | ● Standard (Simulated, not a laryngectomee.) |
| M05 Sensing | Weak 100 Hz pulse source with tissue microphone pickup, decoded by machine | Audible source left radiating (5 of 6); one weak-source design judged by listeners only | 5 of 6 | ▲ Ahead (First machine recognition and conversion of weak-source speech; source design from Sakaguchi and Hosoi.) |
| M06 Decoding | Mixture spectral conversion; HMM recognizer | Mixture spectral conversion |  | ● Standard (Settings copied from murmur work.) |
| M07 Runtime aids | 20K-word trigram | Large-vocabulary trigram dictation |  | ● Standard (Newspaper dictation.) |
| M08 Output | Converted whisper and text | Voiced output from earlier converters |  | ● Standard (Whisper target from concurrent group work.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Same speaker's whisper | Parallel recorded target voice |  | ● Standard (No listener reference.) |
| M12 Evaluation | Word accuracy and distortion, 20 sentences | Word accuracy for recognizers; listener tests for converters |  | ● Standard (No listening test; start value 2.4 vs 6.4.) |
| M13 Hardware & limits | Offline laboratory | Offline laboratory |  | ● Standard (Radiated level not measured.) |

</details>

## Verdict

When it appeared, this was the first machine recognition and statistical conversion of speech excited by a very weak external source, at 64.7% word accuracy in 20K-word dictation for one simulated speaker (Table 1) [[1]](#ref-1), with no earlier decoding result on this input (Appendix); murmur dictation with the same iterative adaptation had reached 88.62% with 350 adaptation utterances [[2]](#ref-2) and 90.3% with 710 [[3]](#ref-3), against 50 here, and later papers on this input report conversion and articulation tests, not dictation [[4]](#ref-4), [[5]](#ref-5). The changed component, a weak 100 Hz pulse source picked up through the neck tissue, is ahead only as a first demonstration of machine decoding: the source and a neck contact pickup already existed at Nara Medical University for listener use (Appendix) [[6]](#ref-6), an earlier design this paper does not cite. Recognition, conversion and adaptation are the group's murmur tools, taken over unchanged [[7]](#ref-7), [[2]](#ref-2), and whisper output follows [concurrent] group work [[8]](#ref-8). The strongest overreach is the abstract's "more natural voice", resting on a 1.7 dB drop in mel-cepstral distortion with no listener, for a non-disabled speaker holding his breath; the paper also gives two starting word accuracies, 2.4% (Table 1) and 6.4% (Sec. 5)<!--calc-->. The source's inaudibility to bystanders is asserted in the abstract, not measured (Sec. 3.1; Fig. 5).

## Against the field, component by component

### M05 Sensors: weak excitation with tissue pickup

**Usual approach:** Five of 6 earlier artificial-source designs (2 in the searched collection, 4 known from accounts in [[9]](#ref-9), [[10]](#ref-10) and [[6]](#ref-6); Appendix) keep an audible source radiating: Espy-Wilson et al. cancelled the leaked noise in the recording with a reference microphone and an adaptive filter after shielding gave "only a marginal reduction" [[9]](#ref-9); others control pitch [[11]](#ref-11). The sixth is the direct antecedent: Sakaguchi and Hosoi (IEICE report SSP2003-106, cited by [[10]](#ref-10)) replaced the electrolarynx with the same weak bone-conduction receiver, and their 2004-2005 project recorded it with a neck contact microphone, judged by listeners only, with statistical conversion only planned [[6]](#ref-6). This paper adds the machine back end (Sec. 3).

**State of the art:** Of 15 [later] artificial-source studies in the collection, 3 use a weak source with tissue pickup, all from this group, the last in 2010 (Appendix) [[4]](#ref-4), [[5]](#ref-5); the Nara team reported again in 2006 [[6]](#ref-6), and from 2009 this group converted audible electrolarynx speech instead [[12]](#ref-12). No later study shares a measure on this input.

The sensing idea is not this paper's; its gain is machine decoding of such speech. The radiated level is shown only as an air-microphone waveform (Fig. 5); the [concurrent] journal account gives relative recorded power at a dummy head about 1 m away in a sound-proof room: 42.4 dB with the same receiver (BR-41), 53.0 dB with an electrolarynx, 62.1 dB for normal speech [[10]](#ref-10). The authors argue that the converted output at normal level would mask the residue [[10]](#ref-10); that masking is untested, and a 10.6 dB reduction<!--calc--> is not inaudibility in the quiet room they name as the problem (Sec. 2.2). Verdict: ahead as a first demonstration of machine decoding from such a source, with [[6]](#ref-6) the closest prior (Appendix). The repetition is two back ends, a recognizer and a converter, on one non-disabled man (Sec. 4.1). The 64.7% trails murmur dictation by 23.9 points with one-seventh of the adaptation data [[2]](#ref-2)<!--calc-->; input, data and test set differ.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read newspaper sentences, one simulated speaker | Read-aloud sentences | – | standard |
| M02 Training-only supervision | Transcripts; own whisper as conversion target | Transcripts or parallel target voice | – | standard |
| M03 Training and adaptation | Iterative MLLR from an air-speech model, 50 sentences | Adapt a normal-speech model to the body-conducted input | – | standard |
| M04 Use-time action | Articulation over an external source, breath held | Electrolarynx speech | – | standard |
| M05 Sensors | Weak 100 Hz pulse source with tissue microphone pickup, decoded by machine | Audible source left radiating (5 of 6); one weak-source design judged by listeners only (5) | – | ahead |
| M06 Processing and decoding | Mixture spectral conversion; HMM recognizer | Mixture spectral conversion | – | standard |
| M07 Lexicon and LM | 20K-word trigram | Large-vocabulary trigram dictation | – | standard |
| M08 Output | Converted whisper and text | Voiced output from earlier converters | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Same speaker's whisper | Parallel recorded target voice | – | standard |
| M12 Evaluation | Word accuracy and distortion, 20 sentences | Word accuracy for recognizers; listener tests for converters | – | standard |
| M13 Device and cost | Offline laboratory | Offline laboratory | – | standard |

## Where the claims outrun the evidence

- "Consistently converted to a more natural voice" (Abstract) rests on mel-cepstral distortion falling from 6.7 to 5.0 dB toward the speaker's own whisper (Table 1); no listener test is in this paper, although the [concurrent] journal account adds subjective tests on the same simulated speaker [[10]](#ref-10).
- The unadapted word accuracy is 2.4% in Table 1 and 6.4% in Sec. 5; one of the two is wrong.
- "A speaking-aid system for total laryngectomees" (Sec. 5) is tested on one non-disabled speaker; the authors call him a simulated laryngectomee (Sec. 5), and the group first recorded a laryngectomee with this source two years later [[4]](#ref-4).
- The air-microphone argument (Fig. 5) is made "especially under noisy conditions" (Sec. 3.1), but no condition has added noise.
- Whisper output discards the one excitation parameter the system controls; the group later found converted normal speech preferred to converted whisper for electrolarynx input [[12]](#ref-12).

## What the field needs next

- M05: radiated level of the source against an electrolarynx at conversational distance and against room noise, with listeners asked whether they hear it.
- M05, M12: the same recognizer and converter on conventional electrolarynx speech recorded in air from the same speakers, so the source is compared, not only the processing.
- M12: listener intelligibility and naturalness tests on real laryngectomees, and a bystander audibility test, with a held-out set for model settings.

## Questions for the authors

- Is the unadapted word accuracy 2.4% or 6.4%?
- How were the 32 mixtures and 128 regression classes chosen, and on which sentences?
- Is the 5.0 dB distortion over speech frames or all frames, and why is the 0th (power) coefficient included?
- At what distance and ambient level can the new source still be heard?

## Appendix: literature search

M05, inaudible-artificial-excitation-body-conducted-capture. Inclusion rule: speech systems (enhancement, conversion, recognition, or an excitation device with its evaluation) whose input is speech articulated over an external electrolarynx-type source, merged by real title, classified by how the radiated source sound is handled (audible source in air, with or without filtering, shielding or pitch control, against a weak source with body-conducted pickup) and by whether a machine decodes it; esophageal, tracheoesophageal and whispered alaryngeal speech without an artificial source, perception and phonetics studies, reviews, theses compiling counted papers, and silent-speech interfaces that only name the electrolarynx are excluded. Counts: slot-filled 7,329 unique studies (collection-wide sensor entries, not a topic count); keyword matches over component text 105 unique studies (upper bound); 128 further records from a main-text keyword search for electrolarynx, artificial or electronic larynx, sound-source unit or alaryngeal over the whole collection; all 251 candidates decided, including those without a year; 19 unique studies included: 2 prior, the target, 1 [concurrent] [[10]](#ref-10), 15 [later]. Window: prior before 2006-03, [concurrent] 2006-03 to 2007-03. Prior population: 6 designs, 2 in the collection, both read [[9]](#ref-9), [[11]](#ref-11), and 4 outside it: acoustic shielding (account in [[9]](#ref-9) Sec. 1), two pitch-controlled electrolarynxes of 1995 and 2001 (reference list of [[10]](#ref-10)), and the weak-source design of Sakaguchi and Hosoi 2003-2005 (reference list of [[10]](#ref-10); project record [[6]](#ref-6), read). Weak source with body-conducted pickup 1 of 6; machine recognition or conversion of such speech 0 of 6 (confirmed). Recall sample of 30 decided, none with the design. Later in the collection: 3 of 15 with a weak source, all from the target group, the last in 2010; the Nara team's 2006 report is listed in [[6]](#ref-6). Known-item recall 1.0 (5 of 5). Read in full: [[9]](#ref-9); at the matching passage: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[11]](#ref-11), [[6]](#ref-6), [[10]](#ref-10), [[4]](#ref-4), [[12]](#ref-12), [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Nakamura, K., Toda, T., Saruwatari, H., Shikano, K. “Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech.” *Interspeech 2006 - ICSLP*, 2006, 1395-1398. doi:[10.21437/Interspeech.2006-419](https://doi.org/10.21437/Interspeech.2006-419). [wiki: isca-nakamura06b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakamura06b_interspeech/article.md)
2. <a id="ref-2"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU)*, 2003, 73-76. doi:[10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a) [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)
3. <a id="ref-3"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone.” *Interspeech 2004 - ICSLP*, 2004, 1469-1472. doi:[10.21437/Interspeech.2004-559](https://doi.org/10.21437/Interspeech.2004-559). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-nam-speech-recognition-using-a-stethoscopic-nam-microphone) [wiki: isca-heracleous04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous04_interspeech/article.md)
4. <a id="ref-4"></a>Nakamura, K., Toda, T., Nakajima, Y., Saruwatari, H., Shikano, K. “Evaluation of Speaking-Aid System with Voice Conversion for Laryngectomees Toward Its Use in Practical Environments.” *Interspeech 2008*, 2008, 2209-2212. doi:[10.21437/Interspeech.2008-577](https://doi.org/10.21437/Interspeech.2008-577). [later] [wiki: isca-nakamura08b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakamura08b_interspeech/article.md)
5. <a id="ref-5"></a>Nakamura, K., Toda, T., Saruwatari, H., Shikano, K. “Evaluation of Extremely Small Sound Source Signals Used in Speaking-Aid System with Statistical Voice Conversion.” *IEICE Transactions on Information and Systems*, 2010, E93-D(7), 1909-1917. doi:[10.1587/transinf.E93.D.1909](https://doi.org/10.1587/transinf.E93.D.1909). [later] [wiki: doi-10.1587-transinf.e93.d.1909](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1587-transinf.e93.d.1909/article.md)
6. <a id="ref-6"></a>Hosoi, H., Sakaguchi, T. “Research on the Development of a Silent Speech Input Device for Laryngectomees (Grant-in-Aid for Exploratory Research 16659468, research report).” *KAKEN, Japan Society for the Promotion of Science*, 2005. <https://kaken.nii.ac.jp/grant/KAKENHI-PROJECT-16659468/> In Japanese.
7. <a id="ref-7"></a>Toda, T., Shikano, K. “NAM-to-Speech Conversion with Gaussian Mixture Models.” *Interspeech 2005*, 2005, 1957-1960. doi:[10.21437/Interspeech.2005-611](https://doi.org/10.21437/Interspeech.2005-611). [wiki: isca-toda05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda05_interspeech/article.md)
8. <a id="ref-8"></a>Nakagiri, M., Toda, T., Kashioka, H., Shikano, K. “Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion.” *Interspeech 2006 - ICSLP*, 2006, 2270-2273. doi:[10.21437/Interspeech.2006-583](https://doi.org/10.21437/Interspeech.2006-583). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion) [wiki: isca-nakagiri06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakagiri06_interspeech/article.md)
9. <a id="ref-9"></a>Espy-Wilson, C. Y., Chari, V. R., Huang, C. B. “Enhancement of Alaryngeal Speech by Adaptive Filtering.” *4th International Conference on Spoken Language Processing (ICSLP 96)*, 1996. doi:[10.21437/ICSLP.1996-193](https://doi.org/10.21437/ICSLP.1996-193). [wiki: isca-espywilson96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-espywilson96_icslp/article.md)
10. <a id="ref-10"></a>Nakamura, K., Toda, T., Saruwatari, H., Shikano, K. “A Speech Communication Aid System for Total Laryngectomees Using Voice Conversion of Body-Transmitted Artificial Speech.” *IEICE Transactions on Information and Systems D (Japanese Edition)*, 2007, J90-D(3), 780-787. <https://naist.repo.nii.ac.jp/record/3832/files/A366.pdf> In Japanese. [concurrent] [wiki: ieice2007-nakamura-laryngectomee-vc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice2007-nakamura-laryngectomee-vc/article.md)
11. <a id="ref-11"></a>Kikuchi, Y., Kasuya, H. “Development and Evaluation of Pitch Adjustable Electrolarynx.” *Speech Prosody 2004*, 2004, 761-764. doi:[10.21437/SpeechProsody.2004-176](https://doi.org/10.21437/SpeechProsody.2004-176). [wiki: doi-10.21437-speechprosody.2004-176](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-speechprosody.2004-176/article.md)
12. <a id="ref-12"></a>Nakamura, K., Toda, T., Saruwatari, H., Shikano, K. “Electrolaryngeal Speech Enhancement Based on Statistical Voice Conversion.” *Interspeech 2009*, 2009, 1431-1434. doi:[10.21437/Interspeech.2009-439](https://doi.org/10.21437/Interspeech.2009-439). [later] [wiki: isca-nakamura09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakamura09_interspeech/article.md)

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
- [`components/M05/inaudible-artificial-excitation-body-conducted-capture.csv`](../../components/M05/inaudible-artificial-excitation-body-conducted-capture.csv): M05 topic "inaudible-artificial-excitation-body-conducted-capture", every candidate paper with its decision (7329 slot-filled, 105 pattern match, usual design in 3, 7 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion](../improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion/) (2006). Best on its own matched test when published (75.85% vs 71.77% word correct) by outputting whisper instead of voiced speech; one speaker, lead untested.
- [Non-Audible Murmur (NAM) Recognition](../non-audible-murmur-nam-recognition/) (2006). Sensor, murmur mode and HMM retraining are the authors' 2003 design, standard for lack of repetition; noise robustness lacks levels and an air baseline.
- [Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor](../unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor/) (2007). Level with the best murmur dictation result when published (93.9%, one talker), but it repeats the authors' 2005 experiment; noise robustness is untested for murmur.
- [A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy](../a-tissue-conductive-acoustic-sensor-applied-in-speech-recognition-for-privacy/) (2005). Level with the best murmur dictation result of its time (93.9%, one talker); its murmur keyword spotter is new but shown once and reported a month earlier; no air microphone is tested in noise.
- [NAM Interface Communication: Development and evaluation of flesh conduction voice sensors as the basis](../nam-interface-communication-development-and-evaluation-of-flesh-conduction-voice-sensors-as-the-basi/) (2005). Level with the best earlier murmur dictation result (94.8% against 93.33%, one speaker, unrepeated); the soft-silicone sensor and its gain were already reported by the author in July 2004.
- [Remodeling of the Sensor for Non-Audible Murmur (NAM)](../remodeling-of-the-sensor-for-non-audible-murmur-nam/) (2005). Level with the best earlier murmur dictation result (about 92.5% against 93.5% in 2004, one speaker); the soft-silicone sensor was in a 2005 thesis; noise robustness is untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
