# Silent-Speech Command Word Recognition using Electro-Optical Stomatography

Simon Stone, Peter Birkholz. Interspeech 2016 (Show & Tell), 2350-2351, 2016. [isca-archive.org/interspeech_2016/stone16_interspeech](https://www.isca-archive.org/interspeech_2016/stone16_interspeech.html)

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05), recognising isolated words from an electro-optical stomatography (EOS) pseudopalate with 124 contact, 5 optical distance and one lip sensor (§2); this is standard, since palatal contact entered recognizers in 2000 [[2]](#ref-2) and the same group recognised vowels from the combined palate in 2012 [[3]](#ref-3) (Appendix). The single reported result, 52% on 30 German words, uses the distance sensors alone (Figure 3), so the combination that defines EOS is untested on words and "EOS is well-suited" (§4) rests on its optical half. The evaluation (M12) is behind the best comparable work: one speaker, one split of 5 against 5 repetitions per word, no spread, chance level or session information, where earlier recognizers tested 10, 3 and 7 speakers with rotated folds [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) (Appendix). The speaking mode (M04) is not reported, although the interface records an audio track (Figure 2). "Competitive performance accuracies" (§4) does not hold against prior intra-oral PMA, 75.7% on connected digits for one speaker [[7]](#ref-7), or EMA, 93.71% on 25 words over 10 speakers [[4]](#ref-4); the group's own EOS system later reached 97% on 30 words within one speaker [[8]](#ref-8) [later], as summarised in [[9]](#ref-9) [later].

## Against the field, component by component

### M05 Sensors: contact and optical distance on one pseudopalate

**Usual approach:** before 2016-03, 15 of 18 prior recognizers in the setting tracked articulator points with EMA coils or PMA magnets (confirmed, Appendix), e.g. [[4]](#ref-4), [[5]](#ref-5). Palatal contact entered 4 of 18, with EMA in [[2]](#ref-2), [[10]](#ref-10); palatal optical distance 1 of 18, the group's vowel recognizer [[3]](#ref-3). The paper moves word recognition onto the palate.

**State of the art:** in 2016 an intra-oral PMA retainer gave 75.7% word accuracy on connected digits for one speaker [[7]](#ref-7); in 2020 the group's EOS system reached 97% within one speaker and 56.17% across speakers on 30 German command words [[8]](#ref-8) [later], as summarised in [[9]](#ref-9) [later]. The paper's 52% is 45 points below the later within-speaker figure on a vocabulary of the same size (inference).

In 2012 the same palate gave 64.9% vowel recognition from contact sensors alone, 64.9% from optical sensors alone and 69.1% from both (6 vowels, one speaker, four-fold cross-validation; Table 1 of [[3]](#ref-3)), with EPG reduced to four indices after Nguyen, as the target does (§3.1); in MOCHA, EPG cut phone error a further 1.5% absolute on top of EMA [[10]](#ref-10). The target reports no such sensor comparison for words (Figure 3). The authors name contact-sensor noise and the lip measure as open problems (§4). Word recognition from palatal optical distance has no prior in the setting (0 of 18, Appendix), but it is shown once, for one speaker. Verdict: standard.

### M12 Evaluation: one speaker, one split

**Usual approach:** of 6 prior word or phrase recognizers in the setting, 4 rotated test folds within speakers and 3 tested 10, 3 and 7 speakers [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6); 0 of 6 tested after re-attaching the sensors (confirmed, Appendix). The paper uses one speaker and one fixed split (Figure 3).

**State of the art:** in 2022 the same group reported 99.17% multi-session and 88.87% inter-session accuracy on 50 German words for 2 speakers with radar [[9]](#ref-9) [later]; for EOS, 56.17% across speakers on 30 words [[8]](#ref-8) [later].

"Performance Accuracy" is undefined, chance (3.3% for 30 classes, inference) is not given, no spread is reported, and the participant is only "the same speaker" (Figure 3). Whether the corpora were recorded in one sitting or after re-inserting the palate is not stated; for an intra-oral device this decides whether the 52% includes placement variability, which the PMA retainer study kept out by not merging sessions [[7]](#ref-7). Verdict: behind, against the best comparable work: 3 earlier recognizers in the setting tested more than one speaker with rotated folds, the best 93.71% on 25 words over 10 speakers [[4]](#ref-4) (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted repetitions | Read prompts per speaker | – | standard |
| M02 Training-only supervision | Word labels from prompts | Prompt labels | – | standard |
| M03 Training and adaptation | Speaker-dependent word models | Speaker-dependent training | – | standard |
| M04 Use-time action | Not stated; audio recorded | Speaking mode stated | – | not reported |
| M05 Sensors | EOS palate: 124 contact, 5 distance, 1 lip sensor; result from distance sensors | EMA or PMA point tracking, of 18 prior (confirmed 15) | 97%, 30 words, one speaker, EOS, 2020 [[8]](#ref-8) [later] | standard |
| M06 Processing and decoding | Viterbi word models, Mahalanobis, nearest neighbour | HMM or template classifiers | – | standard |
| M07 Lexicon and LM | Closed 30-word set, no language model | Closed vocabulary | – | standard |
| M08 Output | Isolated word label | Word label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | 30 common German words | Closed word list | – | standard |
| M12 Evaluation | One speaker, one 5/5 split, no spread or chance | Rotated folds within speakers, of 6 prior (confirmed 4) | 88.87% inter-session, 50 words, radar, 2022 [[9]](#ref-9) [later] | behind |
| M13 Device and cost | Fitted pseudopalate, laboratory | Laboratory sensors | – | standard |

## Where the claims outrun the evidence

- "Silent-speech" in the title and Abstract: §3.1-3.3 and the Figure 3 caption do not state that the words were articulated without voice, and Figure 2 shows a recorded audio track.
- "EOS is well-suited to perform silent-speech recognition" (§4) rests on the distance sensors (Figure 3); contact and lip sensors are not evaluated on words.
- "Competitive performance accuracies" (§4): the comparison offered is an EMG word error rate of up to 60% (§1), another sensor, task and metric; 75.7% [[7]](#ref-7) and 93.71% [[4]](#ref-4) were prior.
- "Language-independent" (Abstract) is untested; one German vocabulary is shown (§3.3).
- The 52% comes from 150 trials of one split, a binomial standard error of about 4 points, with no repetition over splits (inference; Figure 3).

## What the field needs next

- M05: word recognition on one corpus with contact only, distance only, lip only and all EOS channels, to test whether the gain seen for vowels [[3]](#ref-3) holds for words.
- M12: several speakers, rotated folds and a test after re-inserting the palate on another day, with chance and spread.
- M04: the same vocabulary articulated silently and audibly, scored separately.

## Questions for the authors

- Were the training and test words articulated silently, mouthed, or aloud?
- Were the two corpora recorded in one sitting, or was the palate removed and re-inserted between them?
- How is "Performance Accuracy" computed, and what do contact and lip features score?
- On which data were the feature subset and normalization chosen?

## Appendix: literature search

**Setting.** Recognizers that output phones, vowels, words or phrases as text from sensors that track or touch the articulators: EMA coils, PMA magnets with magnetometers, palatal contact (EPG), palatal optical distance, or both (EOS); acoustic input at test, acoustic-to-articulatory inversion, synthesis, displays, corpora, tools and reviews excluded; versions merged by title. Target first public 2016-09 (Interspeech, 8-12 September 2016): prior before 2016-03, [concurrent] 2016-03 to 2017-03, [later] after. Same-group work: the 2011 prototype (target reference 3) and the 2015 calibration paper (reference 5) build and calibrate the palate without a recognizer and are excluded; [[3]](#ref-3) (reference 4) recognises vowels and is included as prior; [[8]](#ref-8) is [later].

**M05 / articulography-recognizer-sensing** (published table, reused; setting widened to palatal sensors). Inclusion rule: recognizers of phones, vowels, words or phrases from EMA, PMA, EPG, palatal optical distance or EOS sensors, classified by sensing principle and combination. Counts: 7,329 slot-filled; keyword matches 92 unique studies (88 in the published table), each with an include or exclude decision. Prior in the setting: 18 unique studies, 12 with a readable paper and 6 known from reference lists (Zlokarnik 1995; Soquet et al., reported in [[2]](#ref-2); Frankel and King 2001; Fagan et al. 2008; Gilbert et al. 2010; Hofe et al. 2013, journal). EMA only 7, EMA with EPG 2, PMA 6, EPG with lip and jaw tracking 1, EPG with palatal optical distance 1, unclassified 1: point tracking 15 of 18, palatal contact 4 of 18, palatal optical distance 1 of 18, word recognition from palatal optical distance 0 of 18. [concurrent] 0. [later] in the setting include EMA (Kim et al. 2017), PMA (Gonzalez et al. 2017), EPG (SilentSpeller, 2022), palatal optical distance with radar (Menezes et al. 2025) and EOS [[8]](#ref-8). Known-item recall 1.0 (7 seeds; 0.8 in the published table). Read in full: [[3]](#ref-3), [[2]](#ref-2), [[10]](#ref-10), [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7), [[9]](#ref-9).

**M12 / articulator-sensor-recognizer-test-protocol** (new topic). Inclusion rule: the word, phrase or command recognizers of the same setting, classified by speakers tested, rotated folds or one fixed split, test after sensor re-attachment, and chance level stated. Counts: 6,960 slot-filled; keyword matches 92 unique studies. Prior with a readable paper: 6 unique studies; rotated folds 4, one partition 1, unresolved 1; two or more speakers 3, one speaker 2, unresolved 1; speaker-independent test 1; test after re-attachment 0 of 6. Fagan et al. 2008, Gilbert et al. 2010 and Hofe et al. 2013 (journal) are unclassified. [concurrent] 0. Known-item recall 0.8 (5 seeds). Read in full: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [silent-speech-command-word-recognition-using-electro-optical-stomatography.bib](silent-speech-command-word-recognition-using-electro-optical-stomatography.bib).

1. <a id="ref-1"></a>Stone, S., Birkholz, P. “Silent-Speech Command Word Recognition using Electro-Optical Stomatography.” *Proc. Interspeech 2016 (Show & Tell)*, 2016, 2350-2351. <https://www.isca-archive.org/interspeech_2016/stone16_interspeech.html> Target. [wiki: isca-stone16-eos](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stone16-eos/article.md) [wiki: isca-stone16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stone16_interspeech/article.md)
2. <a id="ref-2"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
3. <a id="ref-3"></a>Birkholz, P., Dächert, P., Neuschaefer-Rube, C. “Advances in combined electro-optical palatography.” *Proc. Interspeech 2012*, 2012, 703-706. doi:[10.21437/Interspeech.2012-220](https://doi.org/10.21437/Interspeech.2012-220). [wiki: isca-birkholz12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-birkholz12_interspeech/article.md)
4. <a id="ref-4"></a>Wang, J., Samal, A., Green, J. R., Rudzicz, F. “Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces.” *Proc. Interspeech 2012*, 2012, 1327-1330. doi:[10.21437/Interspeech.2012-318](https://doi.org/10.21437/Interspeech.2012-318). [wiki: isca-wang12e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e_interspeech/article.md) [wiki: isca-wang12e-wholeword](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e-wholeword/article.md)
5. <a id="ref-5"></a>Hofe, R., Bai, J., Cheah, L. A., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Performance of the MVOCA Silent Speech Interface Across Multiple Speakers.” *Proc. Interspeech 2013*, 2013, 1140-1143. doi:[10.21437/Interspeech.2013-311](https://doi.org/10.21437/Interspeech.2013-311). [wiki: isca-hofe13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13_interspeech/article.md)
6. <a id="ref-6"></a>Wang, J., Samal, A., Green, J. R. “Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition.” *Proc. Interspeech 2014*, 2014, 1179-1183. doi:[10.21437/Interspeech.2014-299](https://doi.org/10.21437/Interspeech.2014-299). [wiki: isca-wang14g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14g_interspeech/article.md) [wiki: isca-wang14g-crossspeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14g-crossspeaker/article.md)
7. <a id="ref-7"></a>Cheah, L. A., Bai, J., Gonzalez, J. A., Gilbert, J. M., Ell, S. R., Green, P. D., et al. “Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing.” *Proc. 9th International Joint Conference on Biomedical Engineering Systems and Technologies (BIOSIGNALS 2016)*, 2016, 108-116. doi:[10.5220/0005824501080116](https://doi.org/10.5220/0005824501080116). [wiki: doi-10.5220-0005824501080116](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0005824501080116/article.md) [wiki: doi-10.1007-978-3-319-54717-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54717-6/article.md)
8. <a id="ref-8"></a>Stone, S., Birkholz, P. “Cross-Speaker Silent-Speech Command Word Recognition Using Electro-Optical Stomatography.” *Proc. ICASSP 2020*, 2020, 7849-7853. doi:[10.1109/ICASSP40776.2020.9053447](https://doi.org/10.1109/ICASSP40776.2020.9053447). [later]
9. <a id="ref-9"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports*, 2022, 12, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). [later] [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md) [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md)
10. <a id="ref-10"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
