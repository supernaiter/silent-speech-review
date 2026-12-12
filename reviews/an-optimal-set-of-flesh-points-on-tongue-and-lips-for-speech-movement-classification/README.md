# An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification

Wang, J., Samal, A., Rong, P., Green, J. R. · Journal of Speech, Language, and Hearing Research 59(1) · 2016 · [doi:10.1044/2015_JSLHR-S-14-0112](https://doi.org/10.1044/2015_JSLHR-S-14-0112)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Prompted CVC, VCV, word and phrase stimuli, repeated, one session per speaker | Prompted read stimuli |  | ● Standard (13 healthy speakers; not all did every unit level (Method).) |
| M02 Teacher signal | Stimulus identity labels; audio used only to segment movements | Prompt labels, audio-aided segmentation |  | ● Standard (Manual segmentation checked by analysts (Data Preprocessing).) |
| M03 Train / calibrate | Per-speaker SVM, no adaptation; accuracies averaged across speakers | Speaker-dependent training |  | ● Standard (Per-participant training implied, not stated.) |
| M04 Use-time act | Audible speech at habitual rate and intensity | Audible articulation in laboratory recordings |  | ● Standard (No silent articulation.) |
| M05 Sensing | Six midline sensors (T1-T4, UL, LL), y/z; T1, T4, UL, LL proposed as optimal | No sensor-subset comparison, of 14 earlier point-tracking decoders | 12 of 12 | ▲ Ahead (Subsets compared earlier by Newman 2010 (nested removal) and the group's 2013-2014 reports, which already named this set [@wang2014contribution].) |
| M06 Decoding | RBF-kernel SVM on trajectories resampled to 10, 20 or 40 frames | SVM on time-normalised trajectories (group lineage) |  | ● Standard (From [@wang2012whole].) |
| M07 Runtime aids | None (closed-set classification) | None |  | – Not applicable (Closed set.) |
| M08 Output | Closed-set label: 8 vowels, 11 consonants, 25 words, phrases | Closed-set class label |  | ● Standard (Phrase count 11 listed, 12 implied.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompt identity as reference | Prompt identity as reference |  | ● Standard (Mispronunciations excluded.) |
| M12 Evaluation | Within-speaker leave-one-out; paired t tests against the four-sensor set | Within-speaker cross-validation |  | ● Standard (No equivalence margin or named correction.) |
| M13 Hardware & limits | Wired laboratory articulographs (AG500 for 11, Wave for 2) | Wired laboratory articulograph |  | ● Standard (Laboratory only.) |

</details>

## Verdict

On the 25-word list the four-sensor set reaches 96.88% speaker-dependent accuracy (Table 2) [[1]](#ref-1), a new best over the group's earlier 93.71% from all six sensors and ten female speakers on the same list and protocol [[2]](#ref-2), with no repeated runs and a 20 Hz rather than 10 Hz filter; no later decoder in the Appendix reports this list. The one changed component, the sensor set (M05), is ahead on that result, because dropping T2 and T3 also beats the paper's own six-sensor 94.76% (Table 2). The design is not new, so the claim to be first holds only in that no independent point-tracking study had chosen a set (Appendix): coil subsets were compared on MOCHA-TIMIT [[3]](#ref-3) and in surface EMG [[4]](#ref-4), [[5]](#ref-5), and the set itself was first named in the group's 2013 conference report on part of these data [[6]](#ref-6). Table 2 does not mark several differences the text claims, and with 16 of 63 subsets reported the evidence supports "sufficient", not "optimal"<!--calc-->.

## Against the field, component by component

### M05 Sensors: which tongue and lip flesh points to keep

**Usual approach:** 12 of 14 earlier point-tracking decoders with a classified design use one fixed sensor set without comparing subsets (Appendix), among them the group's six-sensor word classifier [[2]](#ref-2) and four-sensor real-time interface [[7]](#ref-7). The paper tests a hypothesised four-sensor set against smaller and larger sets (Table 1, Table 2).

**State of the art:** None of the 5 [later] point-tracking decoders compares subsets (Appendix). The [concurrent] 2015 test of the same set in continuous phoneme recognition on MOCHA-TIMIT reached 38.24% and 36.46% phoneme error rate with a DNN-HMM, but adding the tongue-blade coil lowered them to 35.20% and 34.74% (Table 2), which its authors judged not significant [[8]](#ref-8); later recognizers fix the set citing this paper [[9]](#ref-9).

Two of the 14 earlier studies compared sensor subsets by accuracy (Appendix). Newman et al. removed 8 MOCHA-TIMIT coils one at a time, from 45% phone accuracy to 12% with the lower lip alone, two speakers (Sec. 3.1), and chose no set (Sec. 5) [[3]](#ref-3). The group's 2014 paper adds a lateral sensor to "the optimal set" and attributes that set to its 2013 conference report, which classified individual and combined articulators (Sec. 1) [[6]](#ref-6); it holds about a quarter of the present data (Acknowledgments) and is counted with the target. In surface EMG, 5 of 11 channels gave 80.6% against 79.6% for all [[4]](#ref-4), and 4 of 8 cost 4 WER points [[5]](#ref-5). Verdict: ahead, on a 3.17-point gain over the best prior on the same list<!--calc--> and a significant gain over six sensors across 11 speakers (Table 2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted CVC, VCV, word and phrase stimuli, repeated, one session per speaker | Prompted read stimuli | – | standard |
| M02 Training-only supervision | Stimulus identity labels; audio used only to segment movements | Prompt labels, audio-aided segmentation | – | standard |
| M03 Training and adaptation | Per-speaker SVM, no adaptation; accuracies averaged across speakers | Speaker-dependent training | – | standard |
| M04 Use-time action | Audible speech at habitual rate and intensity | Audible articulation in laboratory recordings | – | standard |
| M05 Sensors | Six midline sensors (T1-T4, UL, LL), y/z; T1, T4, UL, LL proposed as optimal | No sensor-subset comparison, of 14 earlier point-tracking decoders (12) | [[1]](#ref-1) (2016): 96.88% on 25 words, speaker-dependent, four sensors | ahead |
| M06 Processing and decoding | RBF-kernel SVM on trajectories resampled to 10, 20 or 40 frames | SVM on time-normalised trajectories (group lineage) | – | standard |
| M07 Lexicon and LM | None (closed-set classification) | None | – | not applicable |
| M08 Output | Closed-set label: 8 vowels, 11 consonants, 25 words, phrases | Closed-set class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Prompt identity as reference | Prompt identity as reference | – | standard |
| M12 Evaluation | Within-speaker leave-one-out; paired t tests against the four-sensor set | Within-speaker cross-validation | – | standard |
| M13 Device and cost | Wired laboratory articulographs (AG500 for 11, Wave for 2) | Wired laboratory articulograph | – | standard |

## Where the claims outrun the evidence

- Text against table. The Results say the set beats every extra-sensor combination for vowels, consonants and words, but Table 2 marks only the word column; the Discussion says dropping any sensor lowers accuracy, yet without the lower lip consonants (90.33%), words (96.42%) and phrases (94.83%) are unmarked (Table 2).
- Minimality. The Results claim "all possible combinations" were compared, but Table 1 and Table 2 report 16 of 63 non-empty subsets<!--calc-->, and the set was fixed in advance from earlier findings on part of these data. The authors concede that replacing T1 or T4 by T2 or T3 is untested (Discussion).
- Equivalence is read from absent paired differences, with no margin and no named correction for the many tests (Table 2 note). The [concurrent] continuous test that the authors cite as confirmation rests on the same reading, with five coils 1.72 to 3.04 points better for two speakers (Table 2) [[8]](#ref-8).
- Phrases. The lower lip alone gives 95.90% against 95.08% for the set, p < .05 (Table 2); the authors say either lip suffices (Discussion), but the Abstract folds phrases into the 91%-95% four-sensor claim [[1]](#ref-1).
- Scope. Speech was audible, contexts fixed and models speaker-dependent (Limitations), yet the Conclusion says two tongue sensors suffice for assistive technology [[1]](#ref-1).
- Counts. Eleven phrases are listed, while 3,012 samples at 251 per phrase imply 12 [[1]](#ref-1)<!--calc-->.

## What the field needs next

- M05: all 63 subsets of the six midline sensors, chosen on some speakers and tested on others, with an equivalence margin in accuracy points.
- M05 with M04: the comparison on silent articulation and speaker-independent continuous recognition in laryngectomy or ALS speakers; the [concurrent] test covers two healthy voiced speakers [[8]](#ref-8).

## Questions for the authors

- How were λ and the SVM cost chosen, and on which data?
- Was each SVM trained on one participant, and were the 200 Hz AG500 and 100 Hz Wave recordings resampled to one rate?
- Which 2013 study, cited as Wang, Samal and Green but listed as Wang, Green and Samal, and which data (phonemes only, or also words) gave the four-sensor hypothesis (Results)?
- Which tests and correction produced the marks in Table 2?
- How many phrases were used, 11 or 12?

## Appendix: literature search

M05 articulator-point-sensor-subset. Inclusion rule: decoders that recognise or classify speech units (phonemes, words, phrases, sentences) from measured articulator point tracking (electromagnetic articulography coils, X-ray microbeam pellets, or magnets on the articulators sensed by magnetometers), alone or with audio, classified by whether they compare subsets of their articulator sensors by decoding accuracy. Acoustic input at test with articulation used only in training, acoustic-to-articulatory inversion, synthesis or animation from articulation, phonetic and motor analyses without a decoder, corpora, tools, reviews, and other signals (surface EMG, video, radar, neural recordings) are excluded; surface-EMG subset studies are named only as cross-signal comparisons. Versions merged by title and counted once; decoders the target cites are added when absent from the collection. Prior = first public before 2015-05 (target first public 2015-11, online ahead of the February 2016 issue); [concurrent] 2015-05 to 2016-05; [later] after 2016-05.

- Counts: 7,329 slot-filled studies for the sensor slot; 328 unique studies with keyword matches for articulator point tracking, plus 78 records found only by subset wording in the main text; 10 works cited by the target added. Every candidate has an include or exclude decision in the topic table.
- Prior population: 20 unique studies; 14 with a classified design, 6 cited by the target without a source (design unresolved). The group's 2013 conference report, an earlier partial report of the target experiment (about a quarter of the data, Acknowledgments) that already named the four-sensor set [[6]](#ref-6), is merged with the target. [concurrent]: 5, [later]: 5.
- Designs (confirmed, unique prior studies): one fixed sensor set 10; whole modalities compared with all coils kept 2; sensor subsets compared by decoding accuracy 2 ([[3]](#ref-3); [[6]](#ref-6)). Usual design: no sensor-subset comparison, 12 of 14. [concurrent] subset comparison 1 [[8]](#ref-8); [later] 0 of 5.
- Cross-signal comparisons (surface EMG, prior): [[4]](#ref-4), [[5]](#ref-5).
- Read at the matching passage: [[3]](#ref-3) (Sec. 3.1, Sec. 5), [[6]](#ref-6) (Abstract, Sec. 1), [[2]](#ref-2) (Sec. 4), [[7]](#ref-7) (Sec. 3-4), [[4]](#ref-4) (Abstract), [[5]](#ref-5) (Sec. 4.3), [[8]](#ref-8) (Abstract, Sec. 3, Table 2).
- Known-item recall: 1.0 (4 of 4: the point-tracking decoders and landmark study cited by the target that are in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, J., Samal, A., Rong, P., Green, J. R. “An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification.” *Journal of Speech, Language, and Hearing Research*, 2016, 59(1), 15-26. doi:[10.1044/2015_JSLHR-S-14-0112](https://doi.org/10.1044/2015_JSLHR-S-14-0112). Target. Online ahead of the February 2016 issue (PubMed entry 2015-11-14); PMC4867928. [wiki: doi-10.1044-2015_jslhr-s-14-0112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1044-2015_jslhr-s-14-0112/article.md)
2. <a id="ref-2"></a>Wang, J., Samal, A., Green, J. R., Rudzicz, F. “Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces.” *Interspeech 2012*, 2012, 1327-1330. doi:[10.21437/Interspeech.2012-318](https://doi.org/10.21437/Interspeech.2012-318). Prior; SVM classification of 25 words from six EMA sensors, ten speakers. [wiki: isca-wang12e-wholeword](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e-wholeword/article.md) [wiki: isca-wang12e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e_interspeech/article.md)
3. <a id="ref-3"></a>Newman, J. L., Theobald, B., Cox, S. J. “Limitations of Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/newman10_avsp.html> Prior; MOCHA-TIMIT coils removed one at a time, phone recognition. [wiki: isca-newman10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-newman10_avsp/article.md)
4. <a id="ref-4"></a>Sridhar, V. K. R., Prasad, R., Natarajan, P. “Mutual Information Analysis for Feature and Sensor Subset Selection in Surface Electromyography Based Speech Recognition.” *Interspeech 2010*, 2010. doi:[10.21437/Interspeech.2010-377](https://doi.org/10.21437/Interspeech.2010-377). Prior; surface EMG, sensor subset by mutual information. [wiki: isca-sridhar10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10_interspeech/article.md) [wiki: isca-sridhar10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10/article.md)
5. <a id="ref-5"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Interspeech 2014*, 2014. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). Prior; surface EMG, four-sensor subsets of eight. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-a-practical-silent-speech-recognition-system) [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md) [wiki: isca-deng14b-practicalssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b-practicalssi/article.md)
6. <a id="ref-6"></a>Wang, J., Katz, W. F., Campbell, T. F. “Contribution of Tongue Lateral to Consonant Production.” *Interspeech 2014*, 2014, 174-178. doi:[10.21437/Interspeech.2014-47](https://doi.org/10.21437/Interspeech.2014-47). Prior; same group, reports the four-sensor set and tests a lateral tongue sensor. [wiki: isca-wang14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14b_interspeech/article.md)
7. <a id="ref-7"></a>Wang, J., Samal, A., Green, J. R. “Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph.” *Proceedings of the 5th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT)*, 2014, 38-45. doi:[10.3115/v1/W14-1906](https://doi.org/10.3115/v1/W14-1906). Prior; same group, real-time interface with TT, TB, UL, LL. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul) [wiki: doi-10.3115-v1-w14-1906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3115-v1-w14-1906/article.md)
8. <a id="ref-8"></a>Wang, J., Hahm, S., Mau, T. “Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition.” *Proceedings of SLPAT 2015: 6th Workshop on Speech and Language Processing for Assistive Technologies*, 2015, 79-85. doi:[10.18653/v1/W15-5114](https://doi.org/10.18653/v1/W15-5114). [concurrent]; same four-sensor set in continuous phoneme recognition on MOCHA-TIMIT. [concurrent] [wiki: doi-10.18653-v1-w15-5114](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-w15-5114/article.md)
9. <a id="ref-9"></a>Kim, M., Cao, B., Mau, T., Wang, J. “Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2323-2336. doi:[10.1109/TASLP.2017.2758999](https://doi.org/10.1109/TASLP.2017.2758999). Later; fixes the four-sensor set citing the target. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm) [wiki: doi-10.1109-taslp-2017-2758999](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2758999/article.md)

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
- [`components/M05/articulator-point-sensor-subset.csv`](../../components/M05/articulator-point-sensor-subset.csv): M05 topic "articulator-point-sensor-subset", every candidate paper with its decision (7329 slot-filled, 328 pattern match, usual design in 12, 8 read in full)


## More reviews in Lip & face video

- [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/) (2016). MFA mapping and whispered direct-synthesis output are standard; tested only on overt speech of non-impaired speakers, one speaker for intelligibility.
- [A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms](../a-three-dimensional-approach-to-visual-speech-recognition-using-discrete-cosine-transforms/) (2016). Level with the best earlier VidTimit viseme result (39.4% vs about 37-38%); its claim that 3D features beat 2D rests on other papers' numbers from different test speakers.
- [An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging](../an-articulatory-based-singing-voice-synthesis-using-tongue-and-lips-imaging/) (2016). First singing synthesis driven by tongue and lip images (4.3 dB spectral distortion vs 5.2 dB for its PCA arm), but pitch comes from a throat sensor and the listening test reports no scores.
- [Deep Complementary Bottleneck Features for Visual Speech Recognition](../deep-complementary-bottleneck-features-for-visual-speech-recognition/) (2016). Pixel bottleneck features predate it (Takashima 2015); DCT injection is new, but its 2-3 point gain has no spread reported and a size tuned on test; 58.1% matches 2009 AVLetters work.
- [Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography](../direct-speech-generation-for-a-silent-speech-interface-based-on-permanent-magnet-articulography/) (2016). Magnet-sensor speech synthesis with no matched earlier score; the group's 2017 follow-up reached 92% intelligibility for one speaker. Its session-shift compensation is new but shown once.
- [Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR](../dynamic-stream-weighting-for-turbo-decoding-based-audiovisual-asr/) (2016). An oracle bound, not a recogniser: 96.06% average GRID accuracy with transcript-chosen weights, 1.83 points over an oracle-weighted coupled-HMM decoder; no blind estimator shown to approach it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
