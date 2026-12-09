# Can we decode phonetic features in inner speech using surface electromyography?

Nalborczyk, L., Grandchamp, R., Koster, E. H. W., Perrone-Bertolotti, M., Lœvenbruck, H. · PLOS ONE 15(5) · 2020 · [doi:10.1371/journal.pone.0233282](https://doi.org/10.1371/journal.pone.0233282)

## Verdict

The paper [[1]](#ref-1) changes the use-time action (M04), still-face inner speech paired with overt and listening conditions, and the evaluation (M12), one random forest over all participants on a trial-level split. M04 is standard: of 48 earlier sEMG decoders, 4 test a no-movement condition, and Meltzner et al. [[2]](#ref-2) had paired one with overt speech in the same speakers and found it no better than random (Appendix). M12 is behind the best comparable work: earlier decoders [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4) score each speaker, so the pooled 0.472 cannot test the paper's claim for two participants. The strong part is the null: Bayes factors of 64.45 (OOI) and 532.81 (ZYG) favour no class effect in inner speech (Tables 3-4), where the one earlier sEMG null gave no chance figure (Appendix). The authors' sensor account of the gap to AlterEgo's 92% [[4]](#ref-4) is untested: that study allowed subtle internal articulation and chose sites for accuracy.

## Against the field, component by component

### M04 Use-time action: still-face inner speech with overt and listening conditions

**Usual approach:** Silent articulation is the non-vocalized condition in 22 of 48 earlier sEMG decoders; 4 test a no-movement condition, 1 of them with an overt condition on the same items and speakers [[2]](#ref-2), and 0 with listening (Appendix). The paper keeps that pairing, adds listening, and monitors the face by video (p. 6).

**State of the art:** At the time, 92% median word accuracy on 10 digits (chance 10%, inference), per-user 80/20 splits, users told to read "without producing a sound and moving their lips" [[4]](#ref-4) (2018). Today, 0.90 on 10 Chinese words, seven pooled subjects "trained to imagine speaking", random 7:2:1 split, in a paper whose abstract calls the task mimed speech [[5]](#ref-5) [later] (2020). The target's 0.472 on two classes (chance 0.5, inference) is at chance.

The authors cite Meltzner et al. ("other teams failed to obtain such results", p. 4) and extend McGuigan and Winstead [[6]](#ref-6), who used no decoder. Motor content, not the decoder, separates the positive priors from the nulls: AlterEgo describes "subtle movements of internal speech articulators" and selected electrode areas by feature selection (Fig. 2) [[4]](#ref-4); Wang et al. name no movement check (Sec. 2) [[5]](#ref-5); Meltzner et al. checked engagement by respiration (Sec. 4). Verdict: standard. Listening is new among sEMG decoders (Appendix) but has EEG and MEG precedents, and a component shown once with a null is not ahead.

### M12 Evaluation: one pooled forest, trial-level split

**Usual approach:** 34 of 48 earlier sEMG decoders train and test within each speaker, 14 unresolved (Appendix): Maier-Hein et al. report accuracy "for each speaker" [[3]](#ref-3), Meltzner et al. per subject (Table 1) [[2]](#ref-2), Kapur et al. split each user's data [[4]](#ref-4). The target drops the participant column and splits trial rows of all participants (code, Rmd line 973).

**State of the art:** Per-participant decoding of covert-condition facial sEMG against a label-shuffle chance repeated 100 times; sEMG features alone exceed chance during imagined vocalisation in five participants, for emotion rather than phonetic content [[7]](#ref-7) [later] (2026).

Pooling suits the group question, which the Bayesian model answers well, but not the individual claim: the two participants are found "by visual inspection of the 2D plot" (p. 21), with no per-participant decoder or chance test, although each contributed 60 trials per class and condition before exclusions (p. 8). Chance appears only as "random guessing" (p. 17). Verdict: behind the best comparable work, Kapur et al. [[4]](#ref-4); three read priors with per-speaker evaluation meet the rule (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Trained on the tested condition | Training on the tested mode | – | standard |
| M02 Training-only supervision | Prompted class label | Prompted labels | – | standard |
| M03 Training and adaptation | One forest per condition, participants pooled | Per-speaker training | – | standard |
| M04 Use-time action | Inner, overt, listening; same 20 nonwords | Silent articulation as the non-vocalized mode (confirmed 22) | [[5]](#ref-5) (2020): 0.90, 10 imagined words, pooled split | standard |
| M05 Sensors | Five single-muscle sensors, four on the face | Several sites around the mouth and neck | – | standard |
| M06 Processing and decoding | Random forest on mean amplitude | Classifier on per-channel EMG features | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Binary class per trial | Class or word label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Designed nonword classes | Prompted items | – | standard |
| M12 Evaluation | One forest over all participants; trial-level 80/20 split | Within-speaker training and test (pattern match 34) | [[7]](#ref-7) (2026): per-participant shuffle chance | behind |
| M13 Device and cost | Laboratory, offline | Laboratory, offline | – | standard |

## Where the claims outrun the evidence

- Tables 5-7 print each forest's out-of-bag confusion on the training partition (code, Rmd line 1078), while 0.847, 0.472 and 0.46 come from the 20% test partition; Table 6 sums to 1,815 trials, against about 490 test trials (inference).
- The authors trace the AlterEgo gap to sensor positioning and count (p. 20) and say more sensors "could improve the sensitivity of the present approach" (p. 21); the paper tests no larger montage, and AlterEgo's task differs [[4]](#ref-4).
- "Seems to support the abstraction view" (p. 21): four mean amplitudes per one-second trial (p. 16) measure gross OOI and ZYG activity; the Bayes factors exclude a class difference in that measure, not articulatory planning (inference).
- The text reports 25 participants, while the processing script removes S_07, S_11, S_24 and S_28 for a sensor bug (code, R line 27); the authors state that sampling stopped early after a workflow error (p. 6) and that 7,285 of 9,000 planned observations remained (p. 22).

## What the field needs next

- M12: per-participant inner-speech decoders scored against label-permutation chance, as [[7]](#ref-7) do for emotion.
- M04: a graded series in the same participants (overt, mouthed, minimal internal articulation, still-face inner speech) with video.
- M05: added sites such as the risorius, as the authors propose, on the same trials.
- M04: a decoder on the same group's rumination paradigm [[8]](#ref-8).

## Questions for the authors

- Does the count of 25 participants apply before or after the four removed by the processing script?
- Why do Tables 5-7 show out-of-bag training counts rather than the test confusion?
- What do per-participant forests give, S_15 and S_17 included, against a permutation chance?
- How many inner-speech trials did video show with visible movement?

## Appendix: literature search

**Setting and window.** One population for both topics: surface-EMG speech decoders first public before 2019-03 (target first public 2019-09 as a PsyArXiv preprint, PLOS ONE 2020-05; [concurrent] 2019-03 to 2020-03; [later] after 2020-03), 48 unique studies after merging versions by title. Every surface-EMG candidate received a decision (member, version, excluded, [concurrent] or [later]); excluded are EMG analyses without a decoder, reviews, toolkits and non-speech EMG. The covert-speech EMG analyses the target builds on are the design ancestry and stay out of the decoder counts: McGuigan and Winstead 1974 [[6]](#ref-6), McGuigan and Dollins 1989, Locke 1970, Locke and Fehr 1970, Livesay et al. 1996, and the same group's Rapin et al. 2013 and Nalborczyk et al. 2017 [[8]](#ref-8). Same-group priors: no earlier sEMG decoder by any of the five authors. [concurrent]: an AlterEgo continuous-recognition thesis (2019-06), a tattoo-like sEMG patch (2020), audible and silent Thai number words (2020). Same boundary in both slots.

**M04 covert-speech-decoding-with-paired-overt-condition.** Inclusion rule: surface-EMG speech decoders before 2019-03 classified by the production modes tested in the same speakers (vocalized only, silent articulation, or a no-movement condition: inner speech, mental rehearsal, sub-auditory reading, internal vocalization without lip movement), and for no-movement studies whether an overt condition on the same items and a listening condition are recorded; EEG, MEG and intracranial decoders are cross-signal precedents only. Counts (published table, all years, all signals): slot-filled 5,595 unique studies; keyword matches 777 unique studies. At the target's time (48): vocalized only 15, silent articulation without a no-movement condition 22, no-movement condition 4 (Jorgensen et al. 2003, Jorgensen and Binsted 2005, Meltzner et al. 2008, Kapur et al. 2018), mode unresolved 7; of the 4, overt condition on the same items 1, listening 0; the one earlier null, Meltzner et al. 2008, reports rehearsal as "no better than random" (Sec. 3.2) without a chance figure. Jorgensen and Binsted 2005 report 72% on 15 words from 5 speakers as Meltzner et al. describe it (Sec. 1). Usual design: silent articulation, 22 of the 26 that test a non-vocalized condition. Known-item recall: published table 0.5; this population 1.0 (1 of 1 target-cited sEMG decoder). Read: [[2]](#ref-2), [[4]](#ref-4); state of the art [[5]](#ref-5), [[7]](#ref-7).

**M12 emg-decoder-speaker-and-session-count.** Inclusion rule: the M04 population classified by how test data relate to speakers: one speaker, per-speaker or per-session models, or one model pooled over speakers. Counts (published table, all years): slot-filled 6,960 unique studies; keyword matches 126 unique studies. At the target's time (48): one speaker 6, per-speaker or per-session models 28 (keyword matches; Maier-Hein et al. 2005, Meltzner et al. 2008 and Kapur et al. 2018 read), unresolved 14. Usual design: within-speaker training and test, 34 of 48. Known-item recall: published table 0.67. Read: [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4); state of the art [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [can-we-decode-phonetic-features-in-inner-speech-using-surface-electromyography.bib](can-we-decode-phonetic-features-in-inner-speech-using-surface-electromyography.bib).

1. <a id="ref-1"></a>Nalborczyk, L., Grandchamp, R., Koster, E. H. W., Perrone-Bertolotti, M., Lœvenbruck, H. “Can we decode phonetic features in inner speech using surface electromyography?.” *PLOS ONE*, 2020, 15(5), e0233282. doi:[10.1371/journal.pone.0233282](https://doi.org/10.1371/journal.pone.0233282). Preprint posted on PsyArXiv (8v5yd) on 27 September 2019 [wiki: doi-10.1371-journal.pone.0233282](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0233282/article.md) [wiki: pmc7252628_innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc7252628_innerspeech/article.md)
2. <a id="ref-2"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the) [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md)
3. <a id="ref-3"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
4. <a id="ref-4"></a>Kapur, A., Kapur, S., Maes, P. “AlterEgo: A Personalized Wearable Silent Speech Interface.” *Proc. 23rd International Conference on Intelligent User Interfaces (IUI 2018)*, 2018, 43-53. doi:[10.1145/3172944.3172977](https://doi.org/10.1145/3172944.3172977). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/alterego-a-personalized-wearable-silent-speech-interface)
5. <a id="ref-5"></a>Wang, Y., Zhang, M., Wu, R., Gao, H., Yang, M., Luo, Z., et al. “Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities.” *Brain Sciences*, 2020, 10(7), 442. doi:[10.3390/brainsci10070442](https://doi.org/10.3390/brainsci10070442). [later] [wiki: doi-10.3390-brainsci10070442](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci10070442/article.md) [wiki: pmc-7407985-spectrogram-emg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7407985-spectrogram-emg/article.md)
6. <a id="ref-6"></a>McGuigan, F. J., Winstead, C. L. “Discriminative relationship between covert oral behavior and the phonemic system in internal information processing.” *Journal of Experimental Psychology*, 1974, 103(5), 885-890. doi:[10.1037/h0037379](https://doi.org/10.1037/h0037379).
7. <a id="ref-7"></a>Tang, Y., Corballis, P. M., Hallum, L. E. “Involuntary facial muscle activity during imagined vocalisation contaminates EEG and enables emotion decoding.” *Journal of Neural Engineering*, 2026, 23(5), 056052. doi:[10.1088/1741-2552/aeb073](https://doi.org/10.1088/1741-2552/aeb073). [later] [wiki: doi-10.1088-1741-2552-aeb073](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aeb073/article.md)
8. <a id="ref-8"></a>Nalborczyk, L., Perrone-Bertolotti, M., Baeyens, C., Grandchamp, R., Polosan, M., Spinelli, E., et al. “Orofacial electromyographic correlates of induced verbal rumination.” *Biological Psychology*, 2017, 127, 53-63. doi:[10.1016/j.biopsycho.2017.04.013](https://doi.org/10.1016/j.biopsycho.2017.04.013).
