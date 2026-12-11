# Audio-Visual Speech Recognition in Challenging Environments

Gerasimos Potamianos, Chalapathy Neti. Proc. Eurospeech 2003, Geneva, pp. 1293-1296. 2003. DOI: [10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410)

## Verdict

This is the first audio-visual recognizer measured on office-webcam and moving-car video against a studio baseline: in babble noise, speaker-adapted digit WER falls from 22.01% to 5.71% in the studio, 21.47% to 8.42% in offices and 20.54% to 13.10% in the car (Table 2) [[1]](#ref-1), where none of 48 earlier recognizers had any measure (Appendix); later in-car work reports on a different corpus, AVICAR [[2]](#ref-2), so no later number is directly comparable. The recording environment is ahead as a first demonstration; the closest earlier systems let light or head pose vary within one room, with one speaker or visual-only output [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5). The explanation, that harder video cuts the visual gain, is confounded: the car set has under a quarter of the studio's training utterances and a smaller model<!--calc-->. The clean-condition ranking of visual benefit rests on a handful of word errors, and vision "remains beneficial" in the car only under added babble.

## Against the field, component by component

### M05 Sensors and recording environment

**Usual approach:** 27 of 48 earlier audio-visual or visual-only recognizers used studio or laboratory video, and 4 allowed uncontrolled light or head movement within one room (Appendix). The paper adds a laptop webcam in 109 subjects' own offices and a visor camera in a car at 0, 30 and 60 mph with 87 subjects [[1]](#ref-1).

**State of the art:** later in-car work uses a different corpus. On AVICAR (2004) [[6]](#ref-6), which crosses in-car video with real driving noise, video adds 10.2% relative word accuracy on top of 7-channel beamformed audio (2011) [[2]](#ref-2).

None of the 48 earlier recognizers used office-webcam or in-vehicle video, and none compared one system across recording environments (Appendix). The deciding priors are smaller: Meier et al. track a moving speaker in a room but test one speaker on 30 sequences [[3]](#ref-3); Lee and Kim record 70 talkers "in a natural environment" with visual-only output (53.5% word accuracy) [[4]](#ref-4); Daubias and Deléglise recognize from images without lighting control, for one speaker [[5]](#ref-5). Verdict **ahead** (first demonstration). A concurrent in-vehicle corpus paper found no earlier audio-visual in-car corpus [[7]](#ref-7). Real car noise and in-car video are not crossed: the noisy condition is added babble (Sec. 4.1).

### M12 Evaluation: what the domain comparison can show

**Usual approach:** train and test within each corpus and add noise to the audio; the paper adds babble to about 25% audio-only multi-speaker WER (Sec. 4.1).

**State of the art:** the 2011 in-car study averages five speaker folds per driving condition [[2]](#ref-2); none separates domain from training-set size on these corpora.

The paper attributes the rise in visual-only WER (17.6% studio, 30.7% office, 56.85% car, speaker-adapted) to poorer video, but the car condition also trains on 1,209 utterances (1:04 h) against 5,403 (7:53 h), about one-seventh of the hours, with a 101-state, 1.7k-mixture model instead of 159 states and 3.2k (Table 1, Sec. 4.1)<!--calc-->. The authors call the car data "sparse" themselves. Audio-only WER also triples in the car, which points to data size as much as to video. This undoes the explanation of the car result, not the measurement.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read connected-digit strings, ordinary voiced speech | Voiced speech corpora | – | standard |
| M02 Training-only supervision | Word transcripts; manual facial-feature annotation for the face tracker | Transcripts | – | standard |
| M03 Training and adaptation | ML HMMs per corpus; SI, MS and MAP plus MLLR adaptation | Supervised training per corpus, speaker adaptation | – | standard |
| M04 Use-time action | Overt speech, offline | Overt speech, offline | – | standard |
| M05 Sensors | Studio camera; office laptop webcam; car visor camera at 0-60 mph | Studio or laboratory video, of 48 earlier recognizers (27) | Video adds 10.2% relative accuracy over beamformed audio in real car noise [[2]](#ref-2) | ahead |
| M06 Processing and decoding | DCT and LDA/MLLT lip features; feature or two-stream decision fusion | Stream-weighted decision fusion | – | standard |
| M07 Lexicon and LM | 11-word digit vocabulary, stack decoder | Closed vocabulary with grammar | – | standard |
| M08 Output | Digit word strings | Words | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted digit transcripts; manual face annotation | Prompted transcripts | – | standard |
| M12 Evaluation | WER per corpus and paradigm; added babble; no significance tests | WER per condition, additive noise | – | standard |
| M13 Device and cost | Webcam and laptop; no cost or latency figures | No cost figures | – | standard |

## Where the claims outrun the evidence

- "All audio-visual ASR work has concentrated on visually clean data" (Abstract; Sec. 3) is contradicted by earlier recognizers under uncontrolled light or movement [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5).
- The clean ranking of visual benefit, 15% relative in the studio against 10% in offices (Sec. 4.3), compares 0.84% to 0.71% and 2.54% to 2.28% on 623 and 587 test utterances; even at ten digits per utterance the studio gain is at most about eight word errors<!--calc-->. No significance tests are given; the authors flag the small test sets (Sec. 4.2).
- "Visual speech remains beneficial to ASR in both challenging environments" (Sec. 5) holds under added babble. On original car audio the multi-speaker gain is zero (2.83% both), at 30 mph decision fusion is worse than audio alone, 2.87% against 2.05% (Table 3), and clean feature fusion is worse than audio alone in all three car paradigms (Table 2).
- The noise is artificial babble on clean-trained models (Sec. 4.1), not real cabin noise.

## What the field needs next

- M12: match training size and model capacity across domains, and test studio-trained models on office and car video.
- M05: record in-car video with real driving noise at each speed, crossing visual and acoustic degradation.
- M06: replace the database-wide stream weight with a per-utterance reliability weight; with one weight, fusion falls below audio alone at 30 mph (Table 3).

## Questions for the authors

- How many words does each test set contain, and how many errors separate audio-only and audio-visual results in the clean condition?
- How were speaker-independent test subjects chosen in each corpus?
- Which stream weight was selected per database?
- What is face-detection accuracy at each car speed?

## Appendix: literature search

Target first public 2003-09 (Eurospeech 2003, Geneva, 1-4 September 2003). Prior before 2003-03; [concurrent] 2003-03 to 2004-03; [later] after.

- M05, topic av-recognition-recording-environment. Inclusion rule: automatic speech recognizers that take video of the speaker's face or mouth (audio-visual or visual-only), output speech units and report a recognition result, first public up to 2004 and dated against the target; one label per study for where the evaluated video was recorded. Excluded: perception studies, synthesis, corpora without a recognition result, lip tracking or analysis without recognition, speaker identification and systems without face video; artificial distortion of laboratory video counts as controlled recording. Population: records with camera input and audio-visual, lip-reading, speechreading or bimodal terms first public up to 2004 (records with an empty year dated from venue or identifier), the early entries of the M06 topic table avsr-posterior-level-fusion-network and every recognizer the target cites (slot-filled 7,329 unique studies; keyword matches 211 candidate studies after merging versions, every one decided). Included: 48 prior, 6 [concurrent], 7 [later]; 5 prior without source text. Per-study labels, prior: controlled studio or laboratory recording 27 of 48; uncontrolled lighting or head movement within one indoor setting 4 [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), plus Gao et al. 2000; real-use environments compared with a studio baseline by one system 0; not determined 17. Usual design: controlled studio or laboratory recording, 27 of 48 (pattern match tier). [concurrent]: [[8]](#ref-8); excluded [concurrent] corpora without a recognizer [[7]](#ref-7) and Daubias and Deléglise 2003. [later]: [[6]](#ref-6), [[2]](#ref-2). Target references: 9, all decided (6 included, 3 excluded). Read: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7), [[8]](#ref-8), [[6]](#ref-6), [[2]](#ref-2). Known-item recall 0.67 (2 of 3 cited recognizers held in the collection found by the record search; Dupont and Luettin 2000 added from the reference list).

## References

Numbered by first citation. BibTeX in the same order and keys: [audio-visual-speech-recognition-in-challenging-environments.bib](audio-visual-speech-recognition-in-challenging-environments.bib).

1. <a id="ref-1"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Proc. 8th European Conference on Speech Communication and Technology (Eurospeech 2003)*, 2003, 1293-1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Target. [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
2. <a id="ref-2"></a>Navarathna, R., Kleinschmidt, T., Dean, D., Sridharan, S., Lucey, P. “Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environment?.” *Proc. Interspeech 2011*, 2011, 2241-2244. doi:[10.21437/Interspeech.2011-596](https://doi.org/10.21437/Interspeech.2011-596). Later; in-car audio-visual recognition with real driving noise on AVICAR. [later] [wiki: isca-navarathna11-dsb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-navarathna11-dsb/article.md) [wiki: isca-navarathna11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-navarathna11_interspeech/article.md)
3. <a id="ref-3"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of Visual Speech under Real World Conditions.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; face tracking for free movement in a room, one speaker. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
4. <a id="ref-4"></a>Lee, J., Kim, J. “An Efficient Lipreading Method Using the Symmetry of Lip.” *Proc. 7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-292](https://doi.org/10.21437/Eurospeech.2001-292). Prior; 70 talkers recorded in a natural environment, visual-only. [wiki: isca-lee01b_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee01b_eurospeech/article.md)
5. <a id="ref-5"></a>Daubias, P., Deléglise, P. “Lip-reading Based on a Fully Automatic Statistical Model.” *Proc. 7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002. doi:[10.21437/ICSLP.2002-122](https://doi.org/10.21437/ICSLP.2002-122). Prior; audio-visual recognition on natural images without lighting control, one speaker. [wiki: isca-daubias02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-daubias02_icslp/article.md)
6. <a id="ref-6"></a>Lee, B., Hasegawa-Johnson, M., Goudeseune, C., Kamdar, S., Borys, S., Liu, M., et al. “AVICAR: Audio-Visual Speech Corpus in a Car Environment.” *Proc. Interspeech 2004 (ICSLP)*, 2004. doi:[10.21437/Interspeech.2004-424](https://doi.org/10.21437/Interspeech.2004-424). Later; public in-car audio-visual corpus. [later] [wiki: isca-lee04m_avicar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee04m_avicar/article.md) [wiki: isca-lee04m_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee04m_interspeech/article.md)
7. <a id="ref-7"></a>Železný, M., Císař, P. “Czech Audio-Visual Speech Corpus of a Car Driver for In-Vehicle Audio-Visual Speech Recognition.” *Proc. International Conference on Audio-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/zelezny03_avsp.html> Concurrent; in-vehicle corpus without recognition results. [concurrent] [wiki: isca-zelezny03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zelezny03_avsp/article.md)
8. <a id="ref-8"></a>Huang, J., Potamianos, G., Neti, C. “Improving Audio-Visual Speech Recognition with an Infrared Headset.” *Proc. International Conference on Audio-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/huang03_avsp.html> Concurrent; same group, studio and office data against a head-mounted infrared camera. [concurrent] [wiki: isca-huang03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huang03_avsp/article.md)
