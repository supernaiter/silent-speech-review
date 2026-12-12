# Performance of the MVOCA Silent Speech Interface Across Multiple Speakers

Robin Hofe, Jie Bai, Lam A. Cheah, Stephen R. Ell, James M. Gilbert, Roger K. Moore, Phil D. Green. Proc. Interspeech 2013, 1140-1143, 2013. [doi:10.21437/Interspeech.2013-311](https://doi.org/10.21437/Interspeech.2013-311)

## Verdict

In August 2013 the paper's word accuracies of 90.97%, 82.72% and 84.91% for three speakers on its own 71-word minimal-pair set (Table 2) [[1]](#ref-1) had no matched earlier value: the same sensor had given 98.7% on 57 words for one speaker [[2]](#ref-2), and EMA 93.71% over ten speakers on 25 words [[3]](#ref-3); no later study reports this vocabulary, and the largest later PMA speaker set is six, scored for synthesis at 74.81% words correct [[4]](#ref-4) [later]. The changed component, evaluation across speakers (M12), is standard: 4 of 7 classified earlier magnetic-articulator recognizers already tested two or more speakers, one of them ten (Appendix). The voicing claim (§5) is the weakest part: frame-level evidence before and after points the other way, an unvoiced f-score of 0.203 from EMA against 0.683 from audio [[5]](#ref-5) and a voiced-unvoiced divergence of 0.20 for PMA against 0.90 for audio from the same group [[6]](#ref-6) [later], which credits the word-level result to modelling "temporal dynamics and duration", a cue this overt-speech design (§2.3) cannot separate from articulation. The new speakers' drop is confounded by headset fit and familiarity, as the authors say (§4).

## Against the field, component by component

### M12 Evaluation: speaker count and pair confusions

**Usual approach:** Of 9 earlier speech recognizers driven by magnetically sensed articulators, 7 state their speaker count, and 4 of those tested two or more speakers with speaker-dependent models: two [[7]](#ref-7), three [[8]](#ref-8), two with the second speaker held out [[9]](#ref-9) and ten [[3]](#ref-3) (Appendix). The paper follows it with three men, each in five jack-knife cycles on his own data (§2.5); its departure is that two wore a headset built for the third (§2.1).

**State of the art:** No later study reports recognition on this vocabulary; on the same sensor the largest later set is six speakers, four men and two women, in 2017, scored at 74.81% words correct for direct synthesis [[4]](#ref-4) [later], against ten speakers at 93.71% with EMA, one session each, before the paper [[3]](#ref-3).

The claim of being first holds only within PMA (Appendix): the group's earlier recognizers used one speaker [[2]](#ref-2), [[10]](#ref-10) (§1), and the ten-speaker EMA study appeared eleven months before<!--calc-->. The two new speakers lose 6.06 and 8.25 points against M1 under the word grammar<!--calc-->. The authors name M1's experience and the prototype fitted to his anatomy (§4), and M2's 568 utterances against 710 (§2.3, §3.1); none is separated, and sessions per speaker are not stated. This undoes "can be successfully used by untrained speakers" (§5) as a general claim: every model was trained on the speaker's own audio-endpointed overt data (§2.3), which laryngectomees cannot supply (§1). Table 3 pools the three speakers and M2's b/p pair fails at p=0.07 (§3.2), yet §5 calls the voicing result "consistent across all speakers". Verdict: standard, with fewer speakers than [[3]](#ref-3) and all of one sex.

### M05 Sensors: voicing without a laryngeal sensor

**Usual approach:** Of the same 9 earlier recognizers, 2 took voicing from a separate laryngeal sensor, a laryngograph [[7]](#ref-7) or EGG [[11]](#ref-11); 2, both from this group, inferred it from lip and tongue sensing with minimal-pair analysis [[2]](#ref-2), [[10]](#ref-10) (§1); 5 did not address it (Appendix). The paper keeps the group's magnetometer frame, here 15 channels, with no laryngeal or velar marker (§1, §3.2).

**State of the art:** Frame-level tests say lip and tongue sensing carries little voicing: f-score 0.203 against 0.683 for audio on one EMA speaker in 2005 [[5]](#ref-5), and divergence 0.20 against 0.90 on one PMA speaker in 2014 [[6]](#ref-6) [later], which states that it contradicts this paper.

The paper's "about 90%" correct voicing (§4) is the complement of pair rates computed after discarding other errors (§3.2): the b/p rate of 15.8% ignores b/m confusions, which reach 20.0%. Averaged over the four voicing pairs the pair error is 12.3%<!--calc-->. The speakers read aloud (§2.3), so voiced and voiceless words can differ in timing as well as articulation, the cue [[6]](#ref-6) names; no duration-only baseline is run. The proposed velum marker (§4) is not new: EMA recognizers tracked a velum coil [[7]](#ref-7), [[8]](#ref-8). Verdict: standard, the sensing of [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read isolated words, parallel audio | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Audio for endpoints and labels | Parallel audio for labels | – | standard |
| M03 Training and adaptation | Speaker-dependent HMMs, no adaptation | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt speech | Overt articulation | – | standard |
| M05 Sensors | 5 magnetometers, 15 channels, no voicing sensor | EMA coils (6) | – | standard |
| M06 Processing and decoding | HTK HMMs, 3 segments, 30 features | HMM recognizer | – | standard |
| M07 Lexicon and LM | 71 CVC minimal pairs; segment or word grammar | Closed small vocabulary | – | standard |
| M08 Output | Words and initial/final segments | Words or phones | – | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Audio-endpointed, errors removed | Parallel audio as reference | – | standard |
| M12 Evaluation | 3 speakers, 5 jack-knife cycles, pooled pairs | Two or more speakers, speaker-dependent (4) | – | standard |
| M13 Device and cost | Frame fitted to one speaker | Laboratory recording | – | not reported |

## Where the claims outrun the evidence

- Being first (§2.1) holds for PMA only; multi-speaker magnetic-articulator recognition was not new (Appendix; [[3]](#ref-3)).
- "PMA data is to some extent sufficient to reconstruct voicing information from articulatory movements alone" (§5) rests on overt speech with audible voicing (§2.3) and on pooled pair rates that exclude other errors (§3.2, Table 3).
- That all systematic confusions "can be explained by articulatory similarity" (§4) is asserted from Figs. 2-3, untested against duration.

## What the field needs next

1. M04: the same 71 words mouthed without voice by the same speakers, scored per speaker with the voicing pairs separated.
2. M06: a duration-only classifier on the segment boundaries (§2.5) as a baseline for every voicing pair.
3. M12: held-out sessions with re-attached magnets and a headset fitted to each speaker, so that fit and familiarity separate.

## Questions for the authors

- How many recording sessions did each speaker give, and were jack-knife folds split by session or by token?
- What are the per-speaker confusion rates for each voicing pair, and how many tokens enter each?

## Appendix: literature search

Setting for M12 and M05 (one definition): speech recognizers whose test-time input is articulator movement sensed magnetically, by EMA coils or by permanent magnets and magnetometers; synthesis decoders, acoustic-input recognizers, articulatory analysis and phonetic-feature prediction without a recognizer excluded; versions merged by title; the group's own earlier recognizers counted as separate designs. Prior = first public before 2013-02 (target first public 2013-08); [concurrent] 2013-02 to 2014-02; [later] after 2014-02.

- **M12 / magnetic-articulator-recognizer-speaker-count.** Inclusion rule: as the setting, with the candidate set and include decisions of the magnetometer speech-sensing topic table. Counts: 6,960 slot-filled; 352 unique studies by keyword match (main text, all years), each with an include or exclude decision; 65 records included as magnetic decoders. Prior recognizers: 9 unique, 7 in the collection and 2 from the target's reference list ([[10]](#ref-10); [[12]](#ref-12)). Speakers: two or more 4 of 7 classified ([[7]](#ref-7) 2, [[8]](#ref-8) 3, [[9]](#ref-9) 2, [[3]](#ref-3) 10); one speaker 3 of 7 ([[11]](#ref-11), [[2]](#ref-2), [[10]](#ref-10)); unclassified 2 (Frankel et al. 2000, count not stated; [[12]](#ref-12), not in the collection). Sensor: EMA 6, PMA 3 of 9. Voicing source (M05, same population): separate laryngeal sensor 2 of 9, inferred from lip and tongue sensing with minimal-pair analysis 2 of 9, not addressed 5 of 9; velum sensor in [[7]](#ref-7) and [[8]](#ref-8). [[5]](#ref-5) predicts phonetic features without a recognizer and is excluded from the count; it is cited for voicing. The target's other references: an EMA method paper and the HTK manual (excluded), and the group's 2011 formant-prediction study (synthesis, excluded). Read: [[3]](#ref-3), [[2]](#ref-2), [[7]](#ref-7), [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4); checked at the speaker passage: [[11]](#ref-11), [[8]](#ref-8), [[9]](#ref-9). Known-item recall 1.0 (4 of 4 magnetic-articulator recognizers up to 2012 found by this review's own keyword search are in the table).

## References

Numbered by first citation. BibTeX in the same order and keys: [performance-of-the-mvoca-silent-speech-interface-across-multiple-speakers.bib](performance-of-the-mvoca-silent-speech-interface-across-multiple-speakers.bib).

1. <a id="ref-1"></a>Hofe, R., Bai, J., Cheah, L. A., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Performance of the MVOCA Silent Speech Interface Across Multiple Speakers.” *Proc. Interspeech 2013*, 2013, 1140-1143. doi:[10.21437/Interspeech.2013-311](https://doi.org/10.21437/Interspeech.2013-311). Target. [wiki: isca-hofe13-mvocaspeakers](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13-mvocaspeakers/article.md) [wiki: isca-hofe13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13_interspeech/article.md)
2. <a id="ref-2"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing.” *Proc. Interspeech 2010*, 2010, 246-249. doi:[10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing) [wiki: isca-hofe10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10_interspeech/article.md) [wiki: isca-hofe10-magsense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10-magsense/article.md) [wiki: isca-hofe10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10/article.md)
3. <a id="ref-3"></a>Wang, J., Samal, A., Green, J. R., Rudzicz, F. “Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces.” *Proc. Interspeech 2012*, 2012, 1327-1330. doi:[10.21437/Interspeech.2012-318](https://doi.org/10.21437/Interspeech.2012-318). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whole-word-recognition-from-articulatory-movements-for-silent-speech-interfaces) [wiki: isca-wang12e-wholeword](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e-wholeword/article.md) [wiki: isca-wang12e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e_interspeech/article.md)
4. <a id="ref-4"></a>Gonzalez, J. A., Cheah, L. A., Gomez, A. M., Green, P. D., Gilbert, J. M., Ell, S. R., et al. “Direct Speech Reconstruction From Articulatory Sensor Data by Machine Learning.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2362-2374. doi:[10.1109/TASLP.2017.2757263](https://doi.org/10.1109/TASLP.2017.2757263). [later] [wiki: doi-10.1109-taslp-2017-2757263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2757263/article.md)
5. <a id="ref-5"></a>Toth, A. R., Black, A. W. “Cross-Speaker Articulatory Position Data for Phonetic Feature Prediction.” *Proc. Interspeech 2005*, 2005, 2973-2976. doi:[10.21437/Interspeech.2005-132](https://doi.org/10.21437/Interspeech.2005-132). [wiki: isca-toth05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth05_interspeech/article.md)
6. <a id="ref-6"></a>Gonzalez, J. A., Cheah, L. A., Bai, J., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Analysis of Phonetic Similarity in a Silent Speech Interface based on Permanent Magnetic Articulography.” *Proc. Interspeech 2014*, 2014, 1018-1022. doi:[10.21437/Interspeech.2014-266](https://doi.org/10.21437/Interspeech.2014-266). [later] [wiki: isca-gonzalez14-pma](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez14-pma/article.md) [wiki: isca-gonzalez14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez14_interspeech/article.md)
7. <a id="ref-7"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-recognition-using-articulatory-data) [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
8. <a id="ref-8"></a>Demange, S., Ouni, S. “Continuous episodic memory based speech recognition using articulatory dynamics.” *Proc. Interspeech 2011*, 2011, 2305-2308. doi:[10.21437/Interspeech.2011-612](https://doi.org/10.21437/Interspeech.2011-612). [wiki: isca-demange11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-demange11_interspeech/article.md)
9. <a id="ref-9"></a>Molina, C., Lee, S., Narayanan, S., Becerra Yoma, N. “A study of the effectiveness of articulatory strokes for phonemic recognition.” *Proc. Interspeech 2011*, 2011, 2513-2516. doi:[10.21437/Interspeech.2011-643](https://doi.org/10.21437/Interspeech.2011-643). [wiki: isca-molina11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-molina11_interspeech/article.md)
10. <a id="ref-10"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Small-vocabulary speech recognition using a silent speech interface based on magnetic sensing.” *Speech Communication*, 2013, 55(1), 22-32. doi:[10.1016/j.specom.2012.02.001](https://doi.org/10.1016/j.specom.2012.02.001).
11. <a id="ref-11"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
12. <a id="ref-12"></a>Gilbert, J. M., Rybchenko, S. I., Hofe, R., Ell, S. R., Fagan, M. J., Moore, R. K., et al. “Isolated word recognition of silent speech using magnetic implants and sensors.” *Medical Engineering & Physics*, 2010, 32(10), 1189-1197. doi:[10.1016/j.medengphy.2010.08.011](https://doi.org/10.1016/j.medengphy.2010.08.011).
