# Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech

Keigo Nakamura, Tomoki Toda, Hiroshi Saruwatari, Kiyohiro Shikano. Interspeech 2006 - ICSLP, 2006. DOI: [10.21437/Interspeech.2006-419](https://doi.org/10.21437/Interspeech.2006-419)

## Verdict

When it appeared, this was the first system to recognize or convert speech excited by a source too quiet to be heard, at 64.7% word accuracy in 20K-word dictation for one simulated speaker (Table 1) [[1]](#ref-1), with no earlier result on this input (Appendix); the nearest yardstick, murmur dictation with the same iterative adaptation, had reached 88.62% with 350 adaptation utterances against 50 here [[2]](#ref-2), and later papers on this input report conversion and articulation tests, not dictation [[3]](#ref-3), [[4]](#ref-4). The changed component, an inaudible 100 Hz pulse source picked up through the neck tissue, is ahead by design: the 3 earlier artificial-source designs all left an audible source radiating (Appendix) [[5]](#ref-5), [[6]](#ref-6). Recognition, conversion and adaptation are the group's murmur tools, taken over unchanged [[7]](#ref-7), [[2]](#ref-2), and whisper output follows [concurrent] group work [[8]](#ref-8). The strongest overreach is the abstract's "more natural voice", resting on a 1.7 dB drop in mel-cepstral distortion with no listener, for a non-disabled speaker holding his breath; the paper also gives two starting word accuracies, 2.4% (Table 1) and 6.4% (Sec. 5)<!--calc-->. The source's inaudibility to bystanders is asserted in the abstract, not measured (Sec. 3.1; Fig. 5).

## Against the field, component by component

### M05 Sensors: inaudible excitation with tissue pickup

**Usual approach:** All 3 earlier artificial-source designs keep an audible transcutaneous source and an air recording (3 of 3; Appendix). Espy-Wilson et al. cancelled the leaked source noise in the recording with a reference microphone near the source and an adaptive filter, on 2 laryngectomees and 2 normal speakers, after acoustic shielding gave "only a marginal reduction" [[5]](#ref-5); Kikuchi and Kasuya changed the pitch of the device instead [[6]](#ref-6). This paper removes the radiation problem at the source: a wave transducer emits a 100 Hz pulse train too weak for an air microphone, and the murmur microphone behind the ear picks up the articulated result (Secs. 3.1-3.2; Fig. 5).

**State of the art:** The design stayed within the group. Of 15 [later] artificial-source studies, 3 use an inaudible source with tissue pickup, all from this group, the last in 2010 (Appendix) [[3]](#ref-3), [[4]](#ref-4); from 2009 the group converted conventional audible electrolarynx speech instead [[9]](#ref-9). No later study reports a shared measure on this input, so no gap is defined.

The difference is large in kind: earlier work cleaned the signal for the far listener while bystanders still heard the source [[5]](#ref-5), whereas here the source itself is meant to stay inaudible (Sec. 3.1). This paper shows the radiated level only as an air-microphone waveform (Fig. 5); the [concurrent] journal account measured speech made with the same kind of source, a bone-conduction receiver, at 42.4 dB against 53.0 dB for an electrolarynx and 62.1 dB for normal speech with a dummy head about 1 m away [[10]](#ref-10). A 10.6 dB reduction<!--calc--> is substantial but is not inaudibility in a quiet room, the setting the authors themselves name as the problem (Sec. 2.2). Verdict: ahead by design and as a first demonstration of decoding from such a source (Appendix). The repetition is two back ends, a recognizer and a converter, both improving on the same recordings of one non-disabled man (Sec. 4.1); a real laryngectomee followed two years later [[3]](#ref-3). The 64.7% result trails murmur recognition by 23.9 points with one-seventh of the adaptation data [[2]](#ref-2)<!--calc-->; the two sides differ in input, data amount and test set, so the gap says nothing yet about the source itself.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read newspaper sentences, one simulated speaker | Read-aloud sentences | – | standard |
| M02 Training-only supervision | Transcripts; own whisper as conversion target | Transcripts or parallel target voice | – | standard |
| M03 Training and adaptation | Iterative MLLR from an air-speech model, 50 sentences | Adapt a normal-speech model to the body-conducted input | – | standard |
| M04 Use-time action | Articulation over an external source, breath held | Electrolarynx speech | – | standard |
| M05 Sensors | Inaudible 100 Hz pulse source with tissue microphone pickup | Audible source left radiating; of 3 prior designs (3) | – | ahead |
| M06 Processing and decoding | Mixture spectral conversion; HMM recognizer | Mixture spectral conversion | – | standard |
| M07 Lexicon and LM | 20K-word trigram | Large-vocabulary trigram dictation | – | standard |
| M08 Output | Converted whisper and text | Voiced output from earlier converters | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Same speaker's whisper | Parallel recorded target voice | – | standard |
| M12 Evaluation | Word accuracy and distortion, 20 sentences | Word accuracy for recognizers; listener tests for converters | – | standard |
| M13 Device and cost | Offline laboratory | Offline laboratory | – | standard |

## Where the claims outrun the evidence

- "Consistently converted to a more natural voice" (Abstract) rests on mel-cepstral distortion falling from 6.7 to 5.0 dB toward the speaker's own whisper (Table 1); no listener judged naturalness or intelligibility, although the method this paper adopts was evaluated with listeners [[7]](#ref-7).
- The unadapted word accuracy is 2.4% in Table 1 and 6.4% in Sec. 5; one of the two is wrong.
- "A speaking-aid system for total laryngectomees" (Sec. 5) is tested on one non-disabled speaker; the authors call him a simulated laryngectomee (Sec. 5), and the group first recorded a laryngectomee with this source two years later [[3]](#ref-3).
- The air-microphone argument (Fig. 5) is made "especially under noisy conditions" (Sec. 3.1), but no condition has added noise.
- Whisper output discards the one excitation parameter the system controls; the group later found converted normal speech preferred to converted whisper for electrolarynx input [[9]](#ref-9).

## What the field needs next

- M05: radiated level of the source against an electrolarynx at conversational distance and against room noise, with listeners asked whether they hear it.
- M05, M12: the same recognizer and converter on conventional electrolarynx speech recorded in air from the same speakers, so the source is compared, not only the processing.
- M12: listener intelligibility and naturalness tests on laryngectomees, with a held-out set for model settings.

## Questions for the authors

- Is the unadapted word accuracy 2.4% or 6.4%?
- How were the 32 mixtures and 128 regression classes chosen, and on which sentences?
- Does the 5.0 dB distortion include the power coefficient, and over speech frames or all frames?
- At what distance and ambient level can the new source still be heard?

## Appendix: literature search

M05, inaudible-artificial-excitation-body-conducted-capture. Inclusion rule: speech systems (enhancement, conversion, recognition, or an excitation device with its evaluation) whose input is speech articulated over an external electrolarynx-type source, merged by real title, classified by how the radiated source sound is handled (audible source in air, with or without filtering, shielding or pitch control, against an inaudible source with body-conducted pickup); esophageal, tracheoesophageal and whispered alaryngeal speech without an artificial source, perception and phonetics studies, reviews, theses compiling counted papers, and silent-speech interfaces that only name the electrolarynx are excluded. Counts: slot-filled 7,329 unique studies; keyword matches over component text 105 unique studies (upper bound); 128 further records from a main-text keyword search for electrolarynx, artificial or electronic larynx, sound-source unit or alaryngeal over the whole collection; all 251 candidates decided, including those without a year; 19 unique studies included: 3 prior designs, the target, 1 [concurrent] [[10]](#ref-10), 15 [later]. Window: prior before 2006-03, [concurrent] 2006-03 to 2007-03. Prior population: 2 in the collection, both read [[5]](#ref-5), [[6]](#ref-6), and 1 outside it (acoustic shielding) labelled from the account in [[5]](#ref-5) Sec. 1; inaudible source with body-conducted pickup 0 of 3 (confirmed). Recall sample of 30 decided, none with the design. Later: 3 of 15 with the design, all from the target group, the last in 2010; 0 from other groups. Known-item recall 1.0 (5 of 5). Read in full: [[5]](#ref-5); at the matching passage: [[2]](#ref-2), [[7]](#ref-7), [[6]](#ref-6), [[10]](#ref-10), [[3]](#ref-3), [[9]](#ref-9), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [speaking-aid-system-for-total-laryngectomees-using-voice-conversion-of-body-transmitted-artificial-s.bib](speaking-aid-system-for-total-laryngectomees-using-voice-conversion-of-body-transmitted-artificial-s.bib).

1. <a id="ref-1"></a>Nakamura, K., Toda, T., Saruwatari, H., Shikano, K. “Speaking Aid System for Total Laryngectomees Using Voice Conversion of Body Transmitted Artificial Speech.” *Interspeech 2006 - ICSLP*, 2006, 1395-1398. doi:[10.21437/Interspeech.2006-419](https://doi.org/10.21437/Interspeech.2006-419). [wiki: isca-nakamura06b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakamura06b_interspeech/article.md)
2. <a id="ref-2"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU)*, 2003, 73-76. doi:[10.1109/ASRU.2003.1318406](https://doi.org/10.1109/ASRU.2003.1318406). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a) [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)
3. <a id="ref-3"></a>Nakamura, K., Toda, T., Nakajima, Y., Saruwatari, H., Shikano, K. “Evaluation of Speaking-Aid System with Voice Conversion for Laryngectomees Toward Its Use in Practical Environments.” *Interspeech 2008*, 2008, 2209-2212. doi:[10.21437/Interspeech.2008-577](https://doi.org/10.21437/Interspeech.2008-577). [later] [wiki: isca-nakamura08b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakamura08b_interspeech/article.md)
4. <a id="ref-4"></a>Nakamura, K., Toda, T., Saruwatari, H., Shikano, K. “Evaluation of Extremely Small Sound Source Signals Used in Speaking-Aid System with Statistical Voice Conversion.” *IEICE Transactions on Information and Systems*, 2010, E93-D(7), 1909-1917. doi:[10.1587/transinf.E93.D.1909](https://doi.org/10.1587/transinf.E93.D.1909). [later] [wiki: doi-10.1587-transinf.e93.d.1909](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1587-transinf.e93.d.1909/article.md)
5. <a id="ref-5"></a>Espy-Wilson, C. Y., Chari, V. R., Huang, C. B. “Enhancement of Alaryngeal Speech by Adaptive Filtering.” *4th International Conference on Spoken Language Processing (ICSLP 96)*, 1996. doi:[10.21437/ICSLP.1996-193](https://doi.org/10.21437/ICSLP.1996-193). [wiki: isca-espywilson96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-espywilson96_icslp/article.md)
6. <a id="ref-6"></a>Kikuchi, Y., Kasuya, H. “Development and Evaluation of Pitch Adjustable Electrolarynx.” *Speech Prosody 2004*, 2004. doi:[10.21437/SpeechProsody.2004-176](https://doi.org/10.21437/SpeechProsody.2004-176). [wiki: doi-10.21437-speechprosody.2004-176](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-speechprosody.2004-176/article.md)
7. <a id="ref-7"></a>Toda, T., Shikano, K. “NAM-to-Speech Conversion with Gaussian Mixture Models.” *Interspeech 2005*, 2005, 1957-1960. doi:[10.21437/Interspeech.2005-611](https://doi.org/10.21437/Interspeech.2005-611). [wiki: isca-toda05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda05_interspeech/article.md)
8. <a id="ref-8"></a>Nakagiri, M., Toda, T., Kashioka, H., Shikano, K. “Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion.” *Interspeech 2006 - ICSLP*, 2006, 2270-2273. doi:[10.21437/Interspeech.2006-583](https://doi.org/10.21437/Interspeech.2006-583). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion) [wiki: isca-nakagiri06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakagiri06_interspeech/article.md)
9. <a id="ref-9"></a>Nakamura, K., Toda, T., Saruwatari, H., Shikano, K. “Electrolaryngeal Speech Enhancement Based on Statistical Voice Conversion.” *Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-439](https://doi.org/10.21437/Interspeech.2009-439). [later] [wiki: isca-nakamura09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakamura09_interspeech/article.md)
10. <a id="ref-10"></a>Nakamura, K., Toda, T., Saruwatari, H., Shikano, K. “A Speech Communication Aid System for Total Laryngectomees Using Voice Conversion of Body-Transmitted Artificial Speech.” *IEICE Transactions on Information and Systems (Japanese Edition)*, 2007, J90-D(3), 780-787. <https://naist.repo.nii.ac.jp/record/3832/files/A366.pdf> In Japanese. [concurrent] [wiki: ieice2007-nakamura-laryngectomee-vc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice2007-nakamura-laryngectomee-vc/article.md)
