# Inner Lips Parameter Estimation based on Adaptive Ellipse Model

Li Liu, Gang Feng, Denis Beautemps. AVSP 2017, Stockholm, 2017. DOI: [10.21437/AVSP.2017-15](https://doi.org/10.21437/AVSP.2017-15)

## Verdict

At publication the paper's error of 3.37 mm for inner-lip width A and 0.84 mm for height B over 4,693 frames of three speakers [[1]](#ref-1) was level with the best earlier marker-free estimate, from the same laboratory: 1.22 mm for B on held-out frames and 3.0 mm for A on fitting frames of one speaker [[2]](#ref-2)<!--calc-->; no later cued speech recogniser reports either parameter (Appendix), as they read lip crops or landmarks instead [[3]](#ref-3). The changed component, the visual front end, departs from all 4 earlier cued speech recognisers, which used blue-painted lips (Appendix), but it is standard: marker-free estimation of A and B was shown before [[2]](#ref-2), and ellipse axes from image moments as lip features go back to [[4]](#ref-4). What holds is the matched comparison with the CLNF tracker on the same frames, where the error SD falls from 8.55 to 3.37 mm for A and from 1.99 to 0.84 mm for B (Tables 1-2). The recognition test, 62.0% against 59.8% phoneme accuracy with no split or interval (Table 3), does not "confirm the high precision" of A and B, and the claim of "far superior performance" rests on a one-sentence 1998 result [[5]](#ref-5) while leaving out [[2]](#ref-2).

## Against the field, component by component

### M06 Visual front end: lip parameters without paint

**Usual approach:** All 4 earlier cued speech recognisers took lip contour parameters from lips painted blue [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), as did the recogniser the paper cites first [[10]](#ref-10) (target Sec. 1). The paper drops the paint: colour thresholds isolate the mouth opening, an expanding ellipse is fitted to it, and its scaled axes give A and B; recognition uses PCA on the lip region with the ellipse painted white (Fig. 11).

**State of the art:** The best earlier marker-free estimate (2010) is a DCT-plus-PCA regression on one speaker's natural lips: 1.22 mm RMSE for B on 759 held-out frames and 3.0 mm for A on 811 fitting frames [[2]](#ref-2)<!--calc-->. The paper's B is 0.38 mm lower and its A 0.37 mm higher, on other speakers and frames<!--calc-->. None of the later cued speech recognisers reports A or B error (Appendix); the group's next recogniser [[3]](#ref-3) fed 64 by 64 grey-scale lip crops to a CNN and did not carry the ellipse forward.

The paper's "state of the art" is a tracker scored on 90 frames of one sentence, mean error 3.5 mm and SD 4.5 mm for inner width [[5]](#ref-5), set against the paper's own error SD; Sec. 1 credits these figures to a reference numbered 34, absent from a list ending at 21. The closest prior, [[2]](#ref-2), shares two of the three authors and the laboratory, used a 50-word French list, held out test frames and measured the effect of fingers near the mouth, and is not cited. The initial ellipse from second-order moments (Eqs. 2-3) is the construction of [[4]](#ref-4), also uncited.

On the same frames the error SD is less than half of CLNF's for both parameters (Tables 1-2), the paper's strongest evidence. But the scale factor and thresholds were set on these frames while CLNF was used as is; its mean error of 13.02 mm for A shows its inner-lip points mark a different width from the expert's contour, a bias one calibration constant would remove.

Verdict: standard. Dropping the paint is real progress for cued speech, but marker-free A and B estimation came from the same laboratory seven years earlier [[2]](#ref-2), the A result does not improve on it, and the recognition test does not show that the ellipse helps.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 50 French words, first repetition; about 1,500 phonemes for recognition | Isolated words or tokens | – | standard |
| M02 Training-only supervision | Phoneme boundaries from audio forced alignment | Audio-derived phonetic segmentation | – | standard |
| M03 Training and adaptation | PCA and HMM-GMM training; hand-set thresholds and scale factor | PCA or contour features with HMM training | – | standard |
| M04 Use-time action | Three speakers reading words, one of them cueing | One or two cuers | – | standard |
| M05 Sensors | RGB video, 50 fps, lips unpainted | Video of painted lips | – | standard |
| M06 Processing and decoding | Colour thresholds and an expanding ellipse give inner-lip width and height; PCA on the lip region with the ellipse painted in | Lip contour parameters from blue-painted lips (4) | – | standard |
| M07 Lexicon and LM | Not stated | Phoneme recognition without language model | – | not reported |
| M08 Output | Inner-lip width and height in mm; 34 phoneme labels | Phoneme or syllable labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | One expert's manual inner-lip landmarks | Manual or marker-derived contours | – | standard |
| M12 Evaluation | Error SD reported as RMSE; no held-out frames; recognition split and interval not given | Held-out frames or partitions | – | not reported |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- "This confirms the high precision of the estimated A and B parameters" (Sec. 4). The features are PCA on the lip image with a white ellipse pasted over the mouth (Fig. 11), so A and B are not isolated; the 2.2-point gain on about 1,500 phonemes is about 1.2 standard errors of a difference of two independent proportions<!--calc-->, and the split and speakers are not stated (Sec. 4).
- The headline "RMSE" is the error SD (Sec. 4). With its mean error of -0.48 mm, speaker 1's B has an RMSE of 1.14 mm, not 1.03 mm (Table 2)<!--calc-->.
- No frame or speaker is held out (Secs. 2-4): the scale factor 0.87 was chosen because it fits the ground truth better (Sec. 3.3.2), and the thresholds vary per subject, as the authors concede (Sec. 3.1), proposing a CNN to remove them (Sec. 5).
- Hand occlusion motivates the method (Sec. 1), yet no error is given for occluded frames; [[2]](#ref-2) reported 1.41 against 1.22 mm for B with and without fingers near the mouth<!--calc-->.

## What the field needs next

- M06: score A and B on held-out speakers against the regression of [[2]](#ref-2) and a calibrated inner-lip landmark detector, with occluded frames reported separately.
- M06 and M12: feed the two parameters themselves to the recogniser beside lip crops, with the hand stream, on a stated split with an interval for the difference.
- M11: a second annotator on a subset, to set a 0.84 mm error against inter-expert agreement.

## Questions for the authors

- Were the thresholds and the scale factor chosen on the scored frames, and with which per-speaker values?
- Which speakers, words, split and phone grammar did the 34-phoneme test use?
- What are the RMSE values including the mean error, and which work is the reference numbered 34?
- Why is [[2]](#ref-2) not compared?

## Appendix: literature search

M06, topic cued-speech-visual-input-region. Inclusion rule: automatic cued speech recognisers (hand cues, lips or both, from video to phonemes, syllables or words) first public before 2017-02, classified by the visual region their streams read; a lips-only phoneme recogniser on cued speech recordings counts, so the target is a member; lip-parameter estimators without a recogniser [[2]](#ref-2) and generic lip models [[5]](#ref-5), [[4]](#ref-4) are comparators excluded from the count; versions count once; the target's reference list was checked for recognisers (the recogniser cited as its reference 1, Heracleous et al. 2010, is excluded from the count; its lips were painted, target Sec. 1). Counts: slot filled 7,345 unique studies scanned, keyword matches 44 unique studies naming cued speech; filtered population before 2017-02: 4 unique studies. Usual design: lip contour parameters from blue-painted lips, 4 of 4 (confirmed, unique studies). Read at the matching passage: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9); read in full: [[2]](#ref-2), [[5]](#ref-5); abstract and feature section: [[4]](#ref-4); later: [[3]](#ref-3). Later recognisers in the topic table: lip or hand crops 8, landmark coordinates 3, geometric lip parameters from unpainted lips none<!--calc-->. Known-item recall: 1.0 (2 of 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [inner-lips-parameter-estimation-based-on-adaptive-ellipse-model.bib](inner-lips-parameter-estimation-based-on-adaptive-ellipse-model.bib).

1. <a id="ref-1"></a>Liu, L., Feng, G., Beautemps, D. “Inner Lips Parameter Estimation based on Adaptive Ellipse Model.” *Proc. 14th International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017, 78-83. doi:[10.21437/AVSP.2017-15](https://doi.org/10.21437/AVSP.2017-15). [wiki: isca-liu17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu17_avsp/article.md)
2. <a id="ref-2"></a>Ming, Z., Beautemps, D., Feng, G., Schmerber, S. “Estimation of Speech Lip Features from Discrete Cosinus Transform.” *Interspeech 2010*, 2010, 1612-1615. doi:[10.21437/Interspeech.2010-467](https://doi.org/10.21437/Interspeech.2010-467). [wiki: isca-ming10b_dctlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ming10b_dctlip/article.md)
3. <a id="ref-3"></a>Liu, L., Hueber, T., Feng, G., Beautemps, D. “Visual recognition of continuous Cued Speech using a tandem CNN-HMM approach.” *Interspeech 2018*, 2018, 2643-2647. doi:[10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434). [later] [wiki: isca-liu18h-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h-cuedspeech/article.md) [wiki: isca-liu18h_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h_cuedspeech/article.md)
4. <a id="ref-4"></a>Czap, L. “Lip representation by image ellipse.” *Proc. ICSLP 2000*, 2000. doi:[10.21437/ICSLP.2000-759](https://doi.org/10.21437/ICSLP.2000-759). [wiki: isca-czap00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-czap00_icslp/article.md)
5. <a id="ref-5"></a>Revéret, L., Benoît, C. “A New 3D Lip Model for Analysis and Synthesis of Lip Motion in Speech Production.” *Proc. AVSP 1998*, 1998. <https://www.isca-archive.org/avsp_1998/reveret98_avsp.html> [wiki: avsp-reveret98-3dlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp-reveret98-3dlip/article.md)
6. <a id="ref-6"></a>Aboutabit, N., Beautemps, D., Besacier, L. “Characterization of Cued Speech Vowels from the Inner Lip Contour.” *Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-309](https://doi.org/10.21437/Interspeech.2006-309). [wiki: isca-aboutabit06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit06_interspeech/article.md)
7. <a id="ref-7"></a>Aboutabit, N., Beautemps, D., Clarke, J., Besacier, L. “A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case.” *Interspeech 2007*, 2007, 646-649. doi:[10.21437/Interspeech.2007-280](https://doi.org/10.21437/Interspeech.2007-280). [wiki: isca-aboutabit07-cued](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit07-cued/article.md) [wiki: isca-aboutabit07_cuedcv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit07_cuedcv/article.md) [wiki: isca-aboutabit07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit07_interspeech/article.md)
8. <a id="ref-8"></a>Aboutabit, N., Beautemps, D., Mathieu, O., Besacier, L. “Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context.” *Interspeech 2008*, 2008, 2843-2846. doi:[10.21437/Interspeech.2008-694](https://doi.org/10.21437/Interspeech.2008-694). [wiki: isca-aboutabit08_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit08_cuedspeech/article.md) [wiki: isca-aboutabit08_cuedvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit08_cuedvowel/article.md)
9. <a id="ref-9"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects.” *Interspeech 2009*, 2009, 1383-1386. doi:[10.21437/Interspeech.2009-427](https://doi.org/10.21437/Interspeech.2009-427). [wiki: isca-heracleous09_cuedrecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_cuedrecog/article.md) [wiki: isca-heracleous09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_interspeech/article.md)
10. <a id="ref-10"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech automatic recognition in normal-hearing and deaf subjects.” *Speech Communication*, 2010, 52(6), 504-512. doi:[10.1016/j.specom.2010.03.001](https://doi.org/10.1016/j.specom.2010.03.001).
