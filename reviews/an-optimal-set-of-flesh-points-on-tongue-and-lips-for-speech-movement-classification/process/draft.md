# An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification

Wang, J., Samal, A., Rong, P., Green, J. R. · Journal of Speech, Language, and Hearing Research 59(1) · 2016 · [doi:10.1044/2015_JSLHR-S-14-0112](https://doi.org/10.1044/2015_JSLHR-S-14-0112)

## Verdict

On its 25-word task the four-sensor set reaches 96.88% speaker-dependent accuracy (Table 2) [[1]](#ref-1), level with the group's earlier six-sensor 93.71% from ten speakers [[2]](#ref-2) once the paper's own six-sensor 94.76% is the yardstick; today the set is the fixed input of the group's later recognizers [[3]](#ref-3), and no later decoder in the Appendix reruns the comparison. The one changed component, the sensor set (M05), is standard: the claim to be the first empirical choice of sensor number and location (Discussion) fails against Newman et al., who removed MOCHA-TIMIT coils one at a time [[4]](#ref-4), the group's own 2014 report of the same set [[5]](#ref-5), and surface-EMG subset searches [[6]](#ref-6), [[7]](#ref-7). It adds evidence, 13 speakers and 13,235 samples at four unit levels (Conclusion), the best-supported tongue and lip subset result of its time. The strongest overreach is internal: Table 2 does not mark the differences the text claims for extra sensors or for dropping the lower lip. With 16 of 63 subsets reported and the set hypothesised from part of the same data, the evidence supports "sufficient", not "optimal"<!--calc-->.

## Against the field, component by component

### M05 Sensors: which tongue and lip flesh points to keep

**Usual approach:** 12 of 15 earlier point-tracking decoders with a classified design use one fixed sensor set without comparing subsets (Appendix), among them the group's six-sensor word classifier [[2]](#ref-2) and four-sensor real-time interface [[8]](#ref-8). The paper tests a hypothesised four-sensor set against smaller and larger sets (Table 1, Table 2).

**State of the art:** None of the 5 [later] point-tracking decoders compares subsets (Appendix). The [concurrent] 2015 test of the same set in continuous phoneme recognition on MOCHA-TIMIT reached 38.2% and 36.5% phoneme error rate for its two speakers and did not test alternatives of equal size [[9]](#ref-9); later recognizers fix the set citing this paper [[3]](#ref-3).

Three of the 15 earlier studies chose sensors by decoding accuracy (Appendix). Newman et al. removed 8 MOCHA-TIMIT coils one at a time, from 45% phone accuracy with all to 12% with the lower lip alone, two speakers (Sec. 3.1) [[4]](#ref-4). The group's 2014 paper already states the four-sensor set "has been found" and tests a lateral sensor on six speakers [[5]](#ref-5); about a quarter of the present data appeared at ICASSP 2013 (Acknowledgments). In surface EMG, 5 of 11 sensors gave 80.6% against 79.6% for all [[6]](#ref-6), and the best 4 of 8 cost 4 WER points (15.2%) [[7]](#ref-7). The design is not new; the gain is 13 speakers against 2 and 6. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted CVC, VCV, word and phrase stimuli, repeated, one session per speaker | Prompted read stimuli | – | standard |
| M02 Training-only supervision | Stimulus identity labels; audio used only to segment movements | Prompt labels, audio-aided segmentation | – | standard |
| M03 Training and adaptation | Per-speaker SVM, no adaptation; accuracies averaged across speakers | Speaker-dependent training | – | standard |
| M04 Use-time action | Audible speech at habitual rate and intensity | Audible articulation in laboratory recordings | – | standard |
| M05 Sensors | Six midline sensors (T1-T4, UL, LL), y/z; T1, T4, UL, LL proposed as optimal | No sensor-subset comparison, of 15 earlier point-tracking decoders (12) | – | standard |
| M06 Processing and decoding | RBF-kernel SVM on trajectories resampled to 10, 20 or 40 frames | SVM on time-normalised trajectories (group lineage) | – | standard |
| M07 Lexicon and LM | None (closed-set classification) | None | – | not applicable |
| M08 Output | Closed-set label: 8 vowels, 11 consonants, 25 words, phrases | Closed-set class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Prompt identity as reference | Prompt identity as reference | – | standard |
| M12 Evaluation | Within-speaker leave-one-out; paired t tests against the four-sensor set | Within-speaker cross-validation | – | standard |
| M13 Device and cost | Wired laboratory articulographs (AG500 for 11, Wave for 2) | Wired laboratory articulograph | – | standard |

## Where the claims outrun the evidence

- Text against table. The Results say the set beats every extra-sensor combination for vowels, consonants and words, but Table 2 marks only the word column; adding T2 gives 91.37% and 91.26% against 91.67% and 91.8%, unmarked. The Discussion says dropping any sensor lowers accuracy significantly, yet the row without the lower lip is unmarked for consonants (90.33%), words (96.42%) and phrases (94.83%) (Table 2).
- Minimality. The Results claim "all possible combinations" were compared, but Table 1 and Table 2 report 16 of 63 non-empty subsets<!--calc-->, and the set was fixed in advance from earlier findings on part of these data. The authors concede other sets may do as well and that replacing T1 or T4 by T2 or T3 is untested (Discussion), the comparison that decides minimality.
- Equivalence is read from absent paired differences, with no margin and no named correction for the many tests (Table 2 note).
- Phrases. The lower lip alone gives 95.90% against 95.08% for the set, p < .05 (Table 2); the authors say either lip suffices (Discussion), but the Abstract folds phrases into the 91%-95% four-sensor claim [[1]](#ref-1).
- Scope. Speech was audible, phonemes sat in fixed frames, and models were speaker-dependent; the authors concede harder contexts and missing contrasts (Limitations), yet the Conclusion says two tongue sensors suffice for assistive technology [[1]](#ref-1).
- Counts. Eleven phrases are listed, while 3,012 samples at 251 per phrase imply 12 [[1]](#ref-1)<!--calc-->.

## What the field needs next

- M05: all 63 subsets of the six midline sensors, chosen on some speakers and tested on others, with an equivalence margin in accuracy points.
- M05 with M04: the comparison on silent articulation and speaker-independent continuous recognition in laryngectomy or ALS speakers; the [concurrent] test covers two healthy voiced speakers [[9]](#ref-9).
- M05: lateral and jaw sensors in motor speech disorders, the open case the authors name (Limitations).

## Questions for the authors

- How were λ and the SVM cost chosen, and on which data?
- Was each SVM trained on one participant, and were the 200 Hz AG500 and 100 Hz Wave recordings resampled to one rate?
- Which tests and correction produced the marks in Table 2?
- How many phrases were used, 11 or 12?
- What are the accuracies with T2 or T3 replacing T1 or T4?

## Appendix: literature search

M05 articulator-point-sensor-subset. Inclusion rule: decoders that recognise or classify speech units (phonemes, words, phrases, sentences) from measured articulator point tracking (electromagnetic articulography coils, X-ray microbeam pellets, or magnets on the articulators sensed by magnetometers), alone or with audio, classified by whether they compare subsets of their articulator sensors by decoding accuracy. Acoustic input at test with articulation used only in training, acoustic-to-articulatory inversion, synthesis or animation from articulation, phonetic and motor analyses without a decoder, corpora, tools, reviews, and other signals (surface EMG, video, radar, neural recordings) are excluded; surface-EMG subset studies are named only as cross-signal comparisons. Versions merged by title and counted once; decoders the target cites are added when absent from the collection. Prior = first public before 2015-05 (target first public 2015-11, online ahead of the February 2016 issue); [concurrent] 2015-05 to 2016-05; [later] after 2016-05.

- Counts: 7,329 slot-filled studies for the sensor slot; 328 unique studies with keyword matches for articulator point tracking, plus 78 records found only by subset wording in the main text; 10 works cited by the target added. Every candidate has an include or exclude decision in the topic table.
- Prior population: 21 unique studies; 15 with a classified design, 6 cited by the target without a source (design unresolved). [concurrent]: 5, [later]: 5.
- Designs (confirmed, unique prior studies): one fixed sensor set 10; whole modalities compared with all coils kept 2; sensor subsets compared by decoding accuracy 3 ([[4]](#ref-4); [[5]](#ref-5); the group's 2013 conference report, per the target). Usual design: no sensor-subset comparison, 12 of 15. [concurrent] subset comparison 1 [[9]](#ref-9); [later] 0 of 5.
- Cross-signal comparisons (surface EMG, prior): [[6]](#ref-6), [[7]](#ref-7).
- Read at the matching passage: [[4]](#ref-4) (Sec. 3.1, Sec. 5), [[5]](#ref-5) (Abstract), [[2]](#ref-2) (Sec. 4), [[8]](#ref-8) (Sec. 3-4), [[6]](#ref-6) (Abstract), [[7]](#ref-7) (Sec. 4.3), [[9]](#ref-9) (Abstract, Sec. 3).
- Known-item recall: 1.0 (4 of 4: the point-tracking decoders and landmark study cited by the target that are in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [an-optimal-set-of-flesh-points-on-tongue-and-lips-for-speech-movement-classification.bib](an-optimal-set-of-flesh-points-on-tongue-and-lips-for-speech-movement-classification.bib).

1. <a id="ref-1"></a>Wang, J., Samal, A., Rong, P., Green, J. R. “An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification.” *Journal of Speech, Language, and Hearing Research*, 2016, 59(1), 15-26. doi:[10.1044/2015_JSLHR-S-14-0112](https://doi.org/10.1044/2015_JSLHR-S-14-0112). Target. Online ahead of the February 2016 issue (PubMed entry 2015-11-14); PMC4867928. [wiki: doi-10.1044-2015_jslhr-s-14-0112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1044-2015_jslhr-s-14-0112/article.md)
2. <a id="ref-2"></a>Wang, J., Samal, A., Green, J. R., Rudzicz, F. “Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces.” *Interspeech 2012*, 2012, 1327-1330. doi:[10.21437/Interspeech.2012-318](https://doi.org/10.21437/Interspeech.2012-318). Prior; SVM classification of 25 words from six EMA sensors, ten speakers. [wiki: isca-wang12e-wholeword](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e-wholeword/article.md) [wiki: isca-wang12e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e_interspeech/article.md)
3. <a id="ref-3"></a>Kim, M., Cao, B., Mau, T., Wang, J. “Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12). doi:[10.1109/TASLP.2017.2758999](https://doi.org/10.1109/TASLP.2017.2758999). Later; fixes the four-sensor set citing the target. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm) [wiki: doi-10.1109-taslp-2017-2758999](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2758999/article.md)
4. <a id="ref-4"></a>Newman, J. L., Theobald, B., Cox, S. J. “Limitations of Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/newman10_avsp.html> Prior; MOCHA-TIMIT coils removed one at a time, phone recognition. [wiki: isca-newman10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-newman10_avsp/article.md)
5. <a id="ref-5"></a>Wang, J., Katz, W. F., Campbell, T. F. “Contribution of Tongue Lateral to Consonant Production.” *Interspeech 2014*, 2014, 174-178. doi:[10.21437/Interspeech.2014-47](https://doi.org/10.21437/Interspeech.2014-47). Prior; same group, reports the four-sensor set and tests a lateral tongue sensor. [wiki: isca-wang14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14b_interspeech/article.md)
6. <a id="ref-6"></a>Sridhar, V. K. R., Prasad, R., Natarajan, P. “Mutual Information Analysis for Feature and Sensor Subset Selection in Surface Electromyography Based Speech Recognition.” *Interspeech 2010*, 2010. doi:[10.21437/Interspeech.2010-377](https://doi.org/10.21437/Interspeech.2010-377). Prior; surface EMG, sensor subset by mutual information. [wiki: isca-sridhar10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10_interspeech/article.md) [wiki: isca-sridhar10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10/article.md)
7. <a id="ref-7"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Interspeech 2014*, 2014. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). Prior; surface EMG, four-sensor subsets of eight. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-a-practical-silent-speech-recognition-system) [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md) [wiki: isca-deng14b-practicalssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b-practicalssi/article.md)
8. <a id="ref-8"></a>Wang, J., Samal, A., Green, J. R. “Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph.” *Proceedings of the 5th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT)*, 2014, 38-45. doi:[10.3115/v1/W14-1906](https://doi.org/10.3115/v1/W14-1906). Prior; same group, real-time interface with TT, TB, UL, LL. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul) [wiki: doi-10.3115-v1-w14-1906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3115-v1-w14-1906/article.md)
9. <a id="ref-9"></a>Wang, J., Hahm, S., Mau, T. “Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition.” *Proceedings of SLPAT 2015: 6th Workshop on Speech and Language Processing for Assistive Technologies*, 2015, 79-85. doi:[10.18653/v1/W15-5114](https://doi.org/10.18653/v1/W15-5114). [concurrent]; same four-sensor set in continuous phoneme recognition on MOCHA-TIMIT. [concurrent] [wiki: doi-10.18653-v1-w15-5114](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-w15-5114/article.md)
