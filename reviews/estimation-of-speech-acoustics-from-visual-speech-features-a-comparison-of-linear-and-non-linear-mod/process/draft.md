# Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models

Jon P. Barker, Frédéric Berthommier. Proc. Auditory-Visual Speech Processing (AVSP 1999), 1999, 112-117. [isca-archive.org/avsp_1999/barker99_avsp](https://www.isca-archive.org/avsp_1999/barker99_avsp.html)

## Verdict

At publication the headline correlations, 0.55 for line spectral pairs from a linear estimate and up to 0.64 with a 15-unit network on one French speaker (Table 4) [[1]](#ref-1), had no matched comparison: the best earlier figure, about 0.73 from 3-D facial markers [[2]](#ref-2) as the paper reports it (Sec. 3.2), comes from other speakers and visual measures, and the nearest later figure is 0.46 from face markers on English syllables [[3]](#ref-3). The paper changes one component, the estimator (M06), and is ahead there: none of the six earlier studies that fit face or lip measurements to acoustic features uses a non-linear estimator or compares static with dynamic lip input (Appendix). The dynamic result carries the verdict: from lip velocities alone the network reaches 0.42 against 0.15 for the linear map, and adding velocities to six static features lifts the network from 0.49 to 0.54 while the linear map stays at 0.36 to 0.37 (Table 5), gaps far beyond the spreads of 0.01 to 0.05. The strongest overreach is the abstract's "remarkably similar" for static features, which its own tables contradict. All numbers rest on one speaker and 54 nonsense words whose repetitions fall on both sides of a random split by utterance (Sec. 2, Sec. 3.1), so whether the network's edge survives unseen words is open.

## Against the field, component by component

### M06 Processing: estimating acoustics from lip and jaw measurements

**Usual approach:** 5 of 6 earlier studies that fit face or lip measurements to acoustic features use a linear estimate, from 3-D facial markers [[2]](#ref-2), [[4]](#ref-4) or from lip width, height and area, alone or with noisy or partial audio [[5]](#ref-5), [[6]](#ref-6); the sixth does not state its estimator (Appendix). The paper adds a two-layer tanh network (Sec. 4) and dynamic lip features (Sec. 5).

**State of the art:** No later study reports frame correlation on this corpus. The field moved to intelligibility of generated speech: Le Cornu and Milner (2017) [[7]](#ref-7) reach 84.5% listener word accuracy on GRID, speaker-dependent (Table VIII), a different task and measure.

Before 1999, networks in this area mapped muscle EMG to facial motion [[4]](#ref-4) or lip shape (Appendix), never the face to acoustics; the earlier face-to-acoustics fits were linear [[5]](#ref-5), [[6]](#ref-6). On static input the network's gain is real but small: line spectral pairs rise from 0.55 to 0.62 with 10 hidden units and 0.64 with 15 (Table 4), 13% to 16% relative<!--calc-->, and a 5-unit network with 140 parameters beats the 150-parameter linear map (Sec. 4.2). The authors call the gains "modest" (Sec. 4.2), and for consonant energy the network is worse, 0.46 to 0.48 against 0.50. The dynamic case is where the network changes the conclusion: a gain of 0.27 on velocity input<!--calc-->, against none for the linear map from adding velocities.

Jiang et al. (2002) [[3]](#ref-3) cite the paper as the visual-to-acoustic study that used neural networks yet stay linear (Sec. 1); Engwall (2005) [[8]](#ref-8) finds a network estimate from articulatory parameters "did not give a much" higher correlation but was perceptually superior (Sec. 6), so correlation likely understates what non-linearity buys. The second author later returned to multi-linear regression [[9]](#ref-9), and mixture models arrived with Deligne et al. (2002) [[10]](#ref-10). Verdict: ahead by design, repeated over three jackknife partitions, two acoustic targets and vowel and consonant subsets; one speaker is a separate limit.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | None; nonsense-word corpus | Speech corpora | – | standard |
| M02 Training-only supervision | Paired LSP and RMS energy targets | Paired audio of the same recordings | – | standard |
| M03 Training and adaptation | One speaker; three-fold jackknife; BFGS training | Per-speaker fitting | – | standard |
| M04 Use-time action | Voiced speech; face only at estimation | Voiced articulation | – | standard |
| M05 Sensors | Lip make-up, front and profile cameras, 15 lip and jaw parameters at 50 Hz | Lip geometry or facial markers | – | standard |
| M06 Processing and decoding | Linear estimate against a two-layer tanh network (5-15 hidden units); static against dynamic lip features | Linear estimate; 6 earlier studies (5) | – | ahead |
| M07 Lexicon and LM | None (frame-wise estimate) | None | – | not applicable |
| M08 Output | 10 LSP plus log RMS energy; LP compared | LSP and energy | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | 54 nonsense words x 10, random split by utterance | Within-speaker splits | – | standard |
| M12 Evaluation | Correlation, residual variance and conditional 95% intervals | Correlation of estimate and measurement | – | standard |
| M13 Device and cost | Offline | Laboratory recording | – | not applicable |

## Where the claims outrun the evidence

- The abstract calls the two models "remarkably similar" for static features, yet Table 4 gives 0.55 against 0.62 to 0.64, Table 5 gives 0.36 against 0.49 on six static features, and Sec. 4.2 calls the networks "significantly better" in nearly all cases, with no test reported.
- The dynamic advantage is shown only with 5-unit networks on a six-feature subset (Sec. 5.1). The combined network, 0.54 (Table 5), stays below the 10-unit network on all 15 static features, 0.62 (Table 4), so velocities do not beat the full static set.
- Each word is spoken ten times and partitions are drawn at random by utterance (Sec. 2, Sec. 3.1), so repetitions of nearly every test word occur in training<!--calc-->; a network can store word-specific trajectories more easily than a linear map.
- The authors themselves state the make-up and profile-view limits (Sec. 2.1) and leave practical value open (Sec. 6).

## What the field needs next

- M06: linear against non-linear estimates with whole words and whole speakers held out.
- M06: static and dynamic features combined on the full lip set, at matched network size.
- M12: intelligibility or spectral distortion beside correlation, since correlation hides the perceptual gain reported later [[8]](#ref-8).

## Questions for the authors

- Were the ten repetitions of each word kept within one partition, or spread across training and test?
- How is one correlation formed from ten line spectral pairs, and are silent frames included?
- Were the normalisation means and variances computed on training data only?
- Why were only 5-unit networks tested in Sec. 5, when 10 and 15 units did better in Sec. 4?

## Appendix: literature search

- M06 visual-to-acoustic-feature-estimation. Inclusion rule: studies first public before 1999-02 that fit a model from measurements of the speaker's visible face or mouth (video, lip geometry or facial markers) to acoustic speech features, alone or with noisy or partial audio, for estimation, enhancement or coding; one estimator class, one visual-input class and whether static and dynamic inputs are compared, each from the method section. Excluded: audio-to-face synthesis, EMG-to-face or EMG-to-lip mappings, inversion, recognition, perception and descriptive comparisons without a fitted model. Target first public 1999-08; prior before 1999-02, [concurrent] 1999-02 to 2000-02, [later] after 2000-02.
- Counts: slot-filled 7,345 unique studies; keyword matches 36 unique studies in study records, plus 71 records matched in main text only, 112 candidates in all. Of these, 1 is earlier than the target (Foucher et al. 1998), 1 is [concurrent] (Kuratate et al. 1999, EMG input, excluded), and the rest are [later]. Recall sample: 30 records, none earlier than the target, none with the same design. Known-item recall 0.67 (2 of 3: Foucher et al. 1998 and Jiang et al. 2002 matched, Berthommier 2003 missed); the topic table's earlier run gave 0.5.
- Prior population (n = 6, design labels from method sections or from the descriptions noted next): Yehia et al. 1998 [[2]](#ref-2), Vatikiotis-Bateson et al. 1996 [[4]](#ref-4), Vatikiotis-Bateson and Yehia 1996 (the target's reference 9), Girin et al. 1995 (Eurospeech), Girin et al. 1997 [[5]](#ref-5), Foucher et al. 1998 [[6]](#ref-6). Yehia et al. 1998 is assigned from its description in the target (Sec. 1, Sec. 3.2) and Jiang et al. 2002 (Sec. 1); Girin et al. 1995 from that in Girin et al. 1997 (Sec. 1, Sec. 3); Vatikiotis-Bateson and Yehia 1996 from the target (Sec. 3.2). Design counts: linear estimate 5; estimator not stated 1; non-linear estimator 0; linear and non-linear compared 0; static and dynamic inputs compared 0. Visual input: facial markers 3, lip geometry 3; face alone 4, face with audio 2. Usual design: linear estimate, 5 of 6.
- Excluded earlier or [concurrent] records: Grant and Seitz 1998 (meeting abstract, no fitted estimator), Mori and Sonoda 1998 (descriptive), Yamamoto et al. 1998 (two records, audio-to-lip), Arslan and Talkin 1998 (audio-to-face), Hirayama et al. 1994 (non-linear network from EMG to lip shape, no acoustic output), Barker et al. 1998 (scene analysis), Barker and Berthommier 1999 (ICPhS, [concurrent], same authors), Kuratate et al. 1999 ([concurrent], EMG).
- Read in full: [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4), target. Read at the matching passage, all [later]: [[3]](#ref-3), [[8]](#ref-8), [[7]](#ref-7), [[9]](#ref-9), [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [estimation-of-speech-acoustics-from-visual-speech-features-a-comparison-of-linear-and-non-linear-mod.bib](estimation-of-speech-acoustics-from-visual-speech-features-a-comparison-of-linear-and-non-linear-mod.bib).

1. <a id="ref-1"></a>Barker, J. P., Berthommier, F. “Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models.” *Proc. Auditory-Visual Speech Processing (AVSP 1999)*, 1999, 112-117. <https://www.isca-archive.org/avsp_1999/barker99_avsp.html> Target. [wiki: openaccess_avsp_barker99](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openaccess_avsp_barker99/article.md)
2. <a id="ref-2"></a>Yehia, H., Rubin, P., Vatikiotis-Bateson, E. “Quantitative association of vocal-tract and facial behavior.” *Speech Communication*, 1998, 26(1-2), 23-43. doi:[10.1016/S0167-6393(98)00048-X](https://doi.org/10.1016/S0167-6393(98)00048-X). Prior; the target's reference [10]; assigned from its description in the target and in a later paper.
3. <a id="ref-3"></a>Jiang, J., Alwan, A., Keating, P. A., Auer, E. T., Bernstein, L. E. “On the Relationship between Face Movements, Tongue Movements, and Speech Acoustics.” *EURASIP Journal on Applied Signal Processing*, 2002, 2002(11), 1174-1188. doi:[10.1155/S1110865702206046](https://doi.org/10.1155/S1110865702206046). Later. [later] [wiki: doi-10.1155-s1110865702206046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-s1110865702206046/article.md)
4. <a id="ref-4"></a>Vatikiotis-Bateson, E., Munhall, K. G., Kasahara, Y., Garcia, F., Yehia, H. “Characterizing audiovisual information during speech.” *Proc. ICSLP 1996*, 1996. doi:[10.21437/ICSLP.1996-379](https://doi.org/10.21437/ICSLP.1996-379). Prior; the target's reference [8]; deciding prior for M06.
5. <a id="ref-5"></a>Girin, L., Feng, G., Schwartz, J. “Noisy speech enhancement by fusion of auditory and visual information: a study of vowel transitions.” *Proc. Eurospeech 1997*, 1997, 2555-2558. doi:[10.21437/Eurospeech.1997-395](https://doi.org/10.21437/Eurospeech.1997-395). Prior; the target's reference [5]; deciding prior for M06.
6. <a id="ref-6"></a>Foucher, E., Girin, L., Feng, G. “Audiovisual Speech Coder: Using Vector Quantization To Exploit The Audio/Video Correlation.” *Proc. AVSP 1998*, 1998. <https://www.isca-archive.org/avsp_1998/foucher98_avsp.html> Prior; deciding prior for M06. [wiki: isca-foucher98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-foucher98_avsp/article.md)
7. <a id="ref-7"></a>Le Cornu, T., Milner, B. “Generating Intelligible Audio Speech From Visual Speech.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(9), 1751-1761. doi:[10.1109/TASLP.2017.2716178](https://doi.org/10.1109/TASLP.2017.2716178). Later; state of the art for M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generating-intelligible-audio-speech-from-visual-speech) [wiki: doi-10.1109-taslp.2017.2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2716178/article.md) [wiki: doi-10.1109-taslp-2017-2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2716178/article.md)
8. <a id="ref-8"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). Later. [later] [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
9. <a id="ref-9"></a>Berthommier, F. “Audiovisual speech enhancement based on the association between speech envelope and video features.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-348](https://doi.org/10.21437/Eurospeech.2003-348). Later work of the second author. [later] [wiki: isca-berthommier03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-berthommier03_eurospeech/article.md)
10. <a id="ref-10"></a>Deligne, S., Potamianos, G., Neti, C. “Audio-visual speech enhancement with AVCDCN (audio-visual codebook dependent cepstral normalization).” *Proc. ICSLP 2002*, 2002. doi:[10.21437/ICSLP.2002-421](https://doi.org/10.21437/ICSLP.2002-421). Later. [later] [wiki: isca-deligne02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deligne02_icslp/article.md)
