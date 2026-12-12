# Lip Localization and Viseme Classification for Visual Speech Recognition

Salah Werda, Walid Mahdi, Abdelmajid Ben Hamadou. International Journal of Computing & Information Sciences 5(1):62-75, 2007. [arXiv:1301.4558](https://arxiv.org/abs/1301.4558)

## Verdict

The headline has no shared measure, then or now: 72.73% visual-only recognition of three French syllables on 33 test tokens from a 42-speaker corpus [[1]](#ref-1) cannot be ranked against the nearest earlier vowel lip-reader, 91% and 76% on five Japanese vowels for two speakers tested speaker-dependently [[2]](#ref-2), and no later work uses this corpus; a [concurrent] French system scored 80.3% on 15 syllable viseme classes for one speaker with painted lips [[3]](#ref-3). The one changed component, two lip distances plus a centre-weighted dark-area measure from snake-localised, block-tracked lip points, is standard: 26 of 53 earlier classified lip-reading decoders used geometric lip measurements, and a dark mouth-cavity measure had been added to geometric features, and tested by removal, in 2001 [[4]](#ref-4) (Appendix). The paper's main explanatory claim, that the dark-area feature gives /bou/ its higher rate (Sec. 5.2), rests on no run without that feature, and /bou/ leads /ba/ by two test tokens of 11<!--calc-->. With 33 test tokens the 95% interval on the headline runs from about 56% to 85%<!--calc-->, and the lip tracker, the other stated contribution, is shown only in example frames (Sec. 5.1, Fig. 22), so its accuracy is unmeasured.

## Against the field, component by component

### M06 Processing: geometric and dark-area lip features

**Usual approach:** Among 53 classified lip-reading decoders published before 2006-10, 26 used geometric lip measurements or shape parameters, 19 of them with no appearance features at all, and 27 used appearance only (pixels, DCT, PCA); only 5 added an explicit measure of what is inside the mouth (dark cavity, teeth or tongue) (Appendix). Typical examples feed lip width, height and lip-to-jaw distance to a neural network for vowels [[2]](#ref-2), or contour descriptors with oral-cavity width and height to HMMs [[5]](#ref-5). ALiFE joins that small inner-mouth group: lip-corner distance and lip opening plus dark pixels inside the polygon of tracked points, weighted by distance from its centre (Sec. 4.1).

**State of the art:** No earlier or later decoder reports on this three-syllable French task (Appendix). The closest test of the same idea is from 2001: on one Dutch speaker's connected digits, adding teeth and dark-cavity area measures to geometric features raised correct digits from 80.0% to 91.1% [[4]](#ref-4). The [concurrent] French work reached 80.3% on 15 CV viseme classes from lip width, aperture and area, and also tests its added parameters by removal [[3]](#ref-3).

The dark area has a direct precedent: Wojdel and Rothkrantz measure "the amount of the mouth cavity that is not obscured by the tongue" with a darkness filter (Sec. 3 of [[4]](#ref-4)). The centre weighting (Eq. 9) is new in detail, but weighted and unweighted counts are not compared (Sec. 5). Snake localisation on the first frame and block tracking with eight-direction voting (Sec. 3) are the authors' own, presented a year earlier [[6]](#ref-6), and are checked only by example frames (Fig. 22). The back end, per-syllable templates averaged over training speakers (Sec. 4.2.2), keeps the template matching of the oldest system the paper cites (Sec. 2.2). Verdict: standard; the paper also omits the test its closest prior ran, recognition with and without the added measure.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Own French corpus, 42 speakers, read CV syllables | Own small corpus | – | standard |
| M02 Training-only supervision | One class label per syllable token | Class labels | – | standard |
| M03 Training and adaptation | Per-syllable templates averaged over 30 speakers; small networks on distances | Per-class models from training speakers | – | standard |
| M04 Use-time action | Offline isolated syllables, curves resampled to 10 points | Offline isolated units | – | standard |
| M05 Sensors | One CCD camera, 0.35 megapixel, 25 frames/s; head assumed still | One frontal camera | – | standard |
| M06 Processing and decoding | Lip-corner distance, lip opening, centre-weighted dark area | Geometric lip features, of 53 (26) | – | standard |
| M07 Lexicon and LM | Closed set of three syllables, no language model | Closed vocabulary | – | standard |
| M08 Output | One of /ba/, /bi/, /bou/ | Word or viseme class labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted syllables | Prompted transcripts | – | standard |
| M12 Evaluation | One 70/30 partition, 33 test tokens, accuracy and confusion matrices | Fixed partition, one figure per system | – | standard |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- The abstract reports "72.73% of French Vowels", but the test covers three syllables, /ba/, /bi/ and /bou/ (Sec. 4.2.1); the authors themselves plan to extend the corpus to all French visemes (Sec. 6).
- The /bou/ result is credited to "the addition of the dark area feature" (Sec. 5.2), yet no recognition run without that feature is reported (Sec. 5). On the test set /bou/ is right 9 times of 11 against 8 for /bi/ (Tab. 3), a one-token difference.
- The "confusion rate (23.33%) between the visemes /ba/ and /bi/" (Sec. 5.2) is the training-stage rate, 7 of 30 (Tab. 2); on the test set it is 4 of 11<!--calc-->.
- Training and test accuracy are nearly equal, 73.33% and 72.73% (Tab. 4): the averaged templates do not separate even the training data, so the limit is the features or templates, not generalisation<!--calc-->.
- Templates come from 30 speakers (Fig. 19) and each class has 11 test tokens (Tab. 3), 41 of 42 speakers<!--calc-->; whether test speakers were excluded from the templates is not stated (Sec. 5.2).
- Sec. 4.1 says the features rest on "the four points already presented in section 4", while Sec. 3.1 detects two lip corners, the lower lip and three Cupid's-bow points.

## What the field needs next

- M06: rerun the classifier with and without the dark-area feature, and with unweighted dark-pixel counts, on the same split, as [[4]](#ref-4) did for its cavity measures.
- M06: report lip-point tracking error against hand-marked points.
- M12: a speaker-disjoint split, per-speaker accuracy and enough test tokens that one token no longer decides a ranking.
- M08: the full French vowel set the authors name as their goal (Sec. 6).

## Questions for the authors

- Were the 33 test tokens spoken by people whose recordings also built the templates? Why do 30 template speakers and 11 test tokens per class leave one of 42 speakers unused?
- What are the weights C_i (Eq. 13) and the constant in Eq. 11, and on which data were they set?
- Was the threshold coefficient of 0.3 (Eq. 7) tuned on recordings later used for testing?

## Appendix: literature search

**M06, lip-landmark-geometric-stream.** Inclusion rule: one filtered lip-reading decoder population (optical-camera input and lip reading, VSR or AVSR named in the study record or the title; versions merged by record key and real title; perception, neuroimaging, synthesis, enhancement, tracking-only and survey items removed; target excluded), dated against 2007-04: prior before 2006-10, [concurrent] 2006-10 to 2007-10, [later] after 2007-10. Each prior, concurrent and date-unresolved decoder gets one front-end label from its recorded design, checked against its main text where the record is vague (geometric only; geometric with appearance; appearance only; unclassified), and two flags (inner-mouth intensity measure; vowel classification task). Marker-based distances count as geometric; landmarks used only to crop do not; a lip-segmentation study with no speech recognizer is excluded.

Counts: 7345 unique studies slot-filled for this component; 1116 unique studies with keyword matches in the topic table's base population (pattern match). Dated population: 146 prior candidates, of which 91 removed by the category list (29) or for lacking any recognizer term (62), 55 kept, 1 excluded (lip segmentation, no speech recognizer), 54 included, 53 classified: geometric only 19, geometric with appearance 7, appearance only 27, unclassified 1 (confirmed design labels, unique studies). Inner-mouth intensity measure: 5 of 53 (three from the Delft group, including [[4]](#ref-4)). Vowel classification task: 2 of 53 (including [[2]](#ref-2)). [Concurrent]: 11 included (geometric 1, geometric with appearance 1, appearance only 9); date unresolved: 2. [Later]: 802 kept, not labelled. Usual design: geometric lip measurements or shape parameters, alone or with appearance, 26 of 53. Decoders the target cites that are not in the collection (14, among them its own group's 2005 and 2006 papers including [[6]](#ref-6)) are listed with the design the target states and are not added to the counts. Papers read at the matching passages: [[2]](#ref-2) and [[4]](#ref-4) (deciding priors), [[3]](#ref-3) ([concurrent]). Known-item recall: 1.0 (4 of 4: the two decoders the target cites that are in the collection and the two deciding priors).

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-localization-and-viseme-classification-for-visual-speech-recognition-alife.bib](lip-localization-and-viseme-classification-for-visual-speech-recognition-alife.bib).

1. <a id="ref-1"></a>Werda, S., Mahdi, W., Ben Hamadou, A. “Lip Localization and Viseme Classification for Visual Speech Recognition.” *International Journal of Computing & Information Sciences*, 2007, 5(1), 62-75. arXiv:[1301.4558](https://arxiv.org/abs/1301.4558). Target. [wiki: arxiv-1301.4558](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1301.4558/article.md)
2. <a id="ref-2"></a>Watanabe, T., Kohda, M. “Lip-Reading of Japanese Vowels Using Neural Networks.” *Proc. First International Conference on Spoken Language Processing (ICSLP 90)*, 1990. doi:[10.21437/ICSLP.1990-207](https://doi.org/10.21437/ICSLP.1990-207). Prior; three geometric lip features into a neural network, five Japanese vowels, two subjects, speaker dependent. [wiki: isca-watanabe90_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-watanabe90_icslp/article.md)
3. <a id="ref-3"></a>Aboutabit, N., Beautemps, D., Clarke, J., Besacier, L. “A HMM Recognition of Consonant-Vowel Syllables from Lip Contours: the Cued Speech Case.” *Proc. Interspeech 2007*, 2007, 646-649. doi:[10.21437/Interspeech.2007-280](https://doi.org/10.21437/Interspeech.2007-280). Concurrent; French CV syllables in viseme classes from inner and outer lip parameters, one speaker. [concurrent] [wiki: isca-aboutabit07-cued](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit07-cued/article.md)
4. <a id="ref-4"></a>Wojdel, J. C., Rothkrantz, L. J. M. “Using Aerial and Geometric Features in Automatic Lip-reading.” *Proc. Eurospeech 2001*, 2001, 2463-2466. doi:[10.21437/Eurospeech.2001-581](https://doi.org/10.21437/Eurospeech.2001-581). Prior; teeth and dark-cavity area measures added to geometric lip features, with and without them compared. [wiki: isca-wojdel01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wojdel01_eurospeech/article.md)
5. <a id="ref-5"></a>Gurbuz, S., Patterson, E. K., Tufekci, Z., Gowdy, J. N. “Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition.” *Proc. Eurospeech 2001*, 2001, 1181-1184. doi:[10.21437/Eurospeech.2001-308](https://doi.org/10.21437/Eurospeech.2001-308). Prior; contour descriptors plus oral-cavity width, height and outer-lip area. [wiki: isca-gurbuz01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gurbuz01_eurospeech/article.md)
6. <a id="ref-6"></a>Werda, S., Mahdi, W., Tmar, M., Ben Hamadou, A. “ALiFE: Automatic Lip Feature Extraction: A New Approach for Speech Recognition Application.” *2006 2nd International Conference on Information & Communication Technologies (ICTTA'06)*, 2006, 2963-2968. doi:[10.1109/ICTTA.2006.1684886](https://doi.org/10.1109/ICTTA.2006.1684886). Same group, earlier ALiFE paper cited by the target as ref. [30].
