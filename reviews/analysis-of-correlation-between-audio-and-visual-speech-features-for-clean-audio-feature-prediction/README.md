# Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise

Ibrahim Almajai, Ben Milner, Jonathan Darch. Interspeech 2006 - ICSLP, 2006, 2470-2473. [doi:10.21437/Interspeech.2006-619](https://doi.org/10.21437/Interspeech.2006-619)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | None; read sentences | Speech corpora |  | ● Standard (No user training action.) |
| M02 Teacher signal | Paired MFCC or formant targets | Paired clean audio |  | ● Standard (Audio features of the same recordings are the regression targets.) |
| M03 Train / calibrate | One speaker; GMM fitted by EM on 200 sentences | Per-speaker fitting |  | ● Standard (Speaker-dependent; no seeds or repeated fits reported.) |
| M04 Use-time act | Voiced speech; video only at prediction | Voiced articulation |  | ● Standard (The speaker produced audible speech.) |
| M05 Sensing | Face video, 25 fps upsampled to 100 | Lip geometry or facial markers |  | ● Standard (Frontal video without markers; one speaker.) |
| M06 Decoding | Lower-face AAM, 2-D DCT or cross-DCT (14-D); GMM MAP | Linear estimate (confirmed 8 of 14) | 8 of 14 | ● Standard (Gaussian-mixture regression already used from lip and tongue coils [@toda2004mapping]; here from video, about 0.4 points better than its one-component case (Fig. 4), one speaker.) |
| M07 Runtime aids | None (frame-wise estimate) | None |  | – Not applicable (No lexicon or language model in a feature estimator.) |
| M08 Output | Formants predicted; MFCCs correlated | LSP or cepstra (confirmed 8 of 14) | 8 of 14 | ● Standard (Broad-over-fine ranking matches Berthommier (2003).) |
| M09 Confirmation | None | None |  | – Not applicable (Offline analysis.) |
| M10 Correction | None | None |  | – Not applicable (Offline analysis.) |
| M11 Eval reference | One male speaker, 200/77 sentence split | Within-speaker splits |  | ● Standard (Formant references from LP analysis with Kalman tracking (Sec. 3.2).) |
| M12 Evaluation | Training-set R; mean formant error from a plot | Correlation or estimation error |  | ● Standard (Correlation on the training set; mean formant error from a plot; no per-formant error or reference predictor (Sec. 5).) |
| M13 Hardware & limits | Offline | Laboratory recording |  | – Not applicable (No device.) |

</details>

## Verdict

The headline numbers, R = 0.85 between lower-face AAM features and MFCC 0, computed on the training set, and a mean formant error near 12.3% at 16 mixture components (Sec. 5.1, Fig. 4) [[1]](#ref-1), had no matched comparison at publication and have none today; the nearest earlier energy values, r = 0.58 from lip and jaw parameters and about 0.83 from facial markers in [[2]](#ref-2) as reported in [[3]](#ref-3), come from other speakers and estimates. The paper changes two components. Its estimator (M06) applies the Gaussian-mixture regression that Toda et al. (2004) [[4]](#ref-4) had used from lip and tongue coils, error against mixture count included, and that the group took from its own F0 predictor [[5]](#ref-5); only the video input is new, and it beats its one-component linear case by about 0.4 points on one speaker (Fig. 4): standard. Its audio-side finding (M08), that broad spectral features are easier to predict from the face than fine ones, repeats the conclusion of [[6]](#ref-6), which the paper cites for another purpose: standard. The strongest overreach: F1 and F2 "could be predicted more accurately" than F3 and F4 rests on one spectrogram, with no per-formant error (Fig. 5).

## Against the field, component by component

### M06 Processing: estimating audio features from the face

**Usual approach:** 8 of 14 earlier studies fitting face or mouth measurements to acoustic features use a linear estimate, and 11 of the 14 describe the mouth by lip and jaw geometry, markers or coils, not image appearance (Appendix). Barker and Berthommier (1999) [[3]](#ref-3) found a linear estimate and a two-layer network "remarkably similar" for static features; Engwall (2005) [[7]](#ref-7) compared the same pair. The paper departs with three appearance features (AAM, 2-D DCT, cross-DCT, Sec. 2) and a Gaussian-mixture MAP estimate from video alone (Sec. 4.2).

**State of the art:** No later study reports formant error from video; the field moved to video-to-speech judged by intelligibility. In the same group's 2017 listener test [[8]](#ref-8) [later], regression with feature-level temporal context reached 77.3% word accuracy against 84.5% for classification (Table VIII).

Gaussian mixtures over audio-visual features predate the paper, with noisy audio at test: codeword posteriors in [[9]](#ref-9), reported to beat regression in [[10]](#ref-10). Toda et al. (2004) [[4]](#ref-4) regress mel-cepstra on lip, incisor and tongue coils with a Gaussian mixture, two speakers, mixtures swept from 1 to 256, distortion with its standard deviation (Sec. 3.2); Toda and Shikano (2005) [[11]](#ref-11) apply the same regression to non-audible murmur. None of the 14 does so from video (Appendix). Here the mixture's gain is small: about 12.75% error with one component against about 12.33% with 16 (Fig. 4), a 3% relative reduction<!--calc-->, one speaker, no spread; 8 components sit above 4, which "increases up to K=16" (Sec. 5.2) smooths over. Mouth DCT features without markers were used in [[6]](#ref-6); comparing three appearance features is new against the 14 (Appendix), and they "exhibit very similar levels of correlation" (Sec. 5.1). Verdict: standard.

### M08 Output: which audio features the face predicts

**Usual approach:** The earlier studies predict line spectral pairs and energy [[3]](#ref-3), [[12]](#ref-12) or correlate formants with lip geometry without a prediction error [[13]](#ref-13), [[14]](#ref-14); 2 of 14 compare audio representations for how well the face predicts them (Appendix).

**State of the art:** No later study in the setting ranks audio representations by how well the face predicts them or reports formant error (Appendix). The deciding prior is Berthommier (2003) [[6]](#ref-6): coarse spectral estimates from video "clearly outperform" LSP in enhancement gain (Sec. 5), sub-band correlations 0.73 to 0.86 for one speaker (Fig. 2).

The paper's ranking (MFCC 0 at R = 0.85 and log energy at 0.82, falling for higher MFCCs; F1 and F2 at 0.56, F4 at 0.16; Sec. 5.1) restates that conclusion with new features, and Goecke et al. (2001) [[13]](#ref-13) had reported F1, F2 and mouth height as strongly correlated. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | None; read sentences | Speech corpora | – | standard |
| M02 Training-only supervision | Paired MFCC or formant targets | Paired clean audio | – | standard |
| M03 Training and adaptation | One speaker; GMM fitted by EM on 200 sentences | Per-speaker fitting | – | standard |
| M04 Use-time action | Voiced speech; video only at prediction | Voiced articulation | – | standard |
| M05 Sensors | Face video, 25 fps upsampled to 100 | Lip geometry or facial markers | – | standard |
| M06 Processing and decoding | Lower-face AAM, 2-D DCT or cross-DCT (14-D); GMM MAP | Linear estimate (confirmed 8 of 14) (8) | – | standard |
| M07 Lexicon and LM | None (frame-wise estimate) | None | – | not applicable |
| M08 Output | Formants predicted; MFCCs correlated | LSP or cepstra (confirmed 8 of 14) (8) | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | One male speaker, 200/77 sentence split | Within-speaker splits | – | standard |
| M12 Evaluation | Training-set R; mean formant error from a plot | Correlation or estimation error | – | standard |
| M13 Device and cost | Offline | Laboratory recording | – | not applicable |

## Where the claims outrun the evidence

- "F1 and F2 could be predicted more accurately than F3 and F4" (Sec. 6) rests on one spectrogram (Fig. 5); Eq. 10 averages the error over all four formants.
- "These tests demonstrated that clean spectral envelope information can be extracted" (Sec. 6) lacks a reference predictor: no error of the speaker's mean formants is set against 12.3%.
- The correlations are computed on the pooled training set (Sec. 5.1), with no statement that non-speech frames were removed. MFCC 0 and log energy separate speech from silence, which a closed mouth also shows, so silence frames may account for much of R = 0.85.
- Video is upsampled from 25 to 100 frames per second (Sec. 5), so the 24,297 test vectors rest on about 6,074 distinct video frames<!--calc-->.
- The authors leave enhancement to "further work" (Sec. 6); the title's "in noise" is not tested.

## What the field needs next

- M06: the mixture estimator against linear regression and a mean predictor on several speakers, with per-formant error and its spread.
- M08: MFCC prediction error, not correlation alone.
- M12: correlation and error on speech frames only, on held-out data.

## Questions for the authors

- Were silence and pause frames included in the correlation of Sec. 5.1 and in the 24,297 test vectors of Sec. 5.2?
- What is the per-formant error for F1 to F4 at 16 components, and what error does the speaker's mean formant vector give?
- How were the AAM landmarks for the 277 sentences obtained, and were test images used to build the AAM?

## Appendix: literature search

- Setting (both topics): studies that fit a model from measurements of the speaker's visible face or mouth (video, lip geometry or facial markers, with or without tongue tracking) to acoustic speech features, or that measure their association with a fitted linear model, for estimation, enhancement, separation or coding. Target first public 2006-09; prior before 2006-03, [concurrent] 2006-03 to 2007-03, [later] after 2007-03. Prior population: 14 unique studies [[2]](#ref-2), [[15]](#ref-15), [[4]](#ref-4), [[16]](#ref-16), [[3]](#ref-3), [[13]](#ref-13), [[12]](#ref-12), [[9]](#ref-9), [[17]](#ref-17), [[18]](#ref-18), [[14]](#ref-14), [[6]](#ref-6), [[10]](#ref-10), [[7]](#ref-7); [concurrent] 0; [later] includes the same group's enhancement work [[19]](#ref-19). Excluded from the count (12 earlier studies): audio-to-lip inversion (Berthommier 2004), descriptive lip-formant comparison without a fitted model (Mori 1998), lip shape against tongue contact without acoustic features (2005), recognition (Goecke 2005, Berthommier 2001, Niyogi 1999, Patterson 2001, a Dutch lip-reading thesis 2003), authentication (Chetty 2005), perception (Kim 2001), EMG input (Kuratate 1999), acoustic-to-articulatory inversion (Toda et al., Interspeech 2004); non-audible murmur input, outside the setting but named as a precedent from another signal [[11]](#ref-11); every later keyword candidate is excluded as later. Yehia et al. 1998 [[2]](#ref-2) and Girin et al. 2001 [[15]](#ref-15), cited by the target, and Toda et al. 2004 [[4]](#ref-4) are classified from their descriptions in [[3]](#ref-3), [[13]](#ref-13), [[6]](#ref-6) and the text of [[4]](#ref-4). Versions merged by real title (two records of the target; three of Milner and Almajai 2007).
- M06 visual-to-acoustic-feature-estimation. Inclusion rule: the 14 prior studies, one estimator class and one visual-input class each, from their method sections. Slot-filled 7,345 unique studies; keyword matches in study records 36 unique studies, plus 71 records matched in main text only (all years; every match after 2007-03 excluded as later). Known-item recall 0.5: of the 2 cited earlier studies in the collection, Jiang et al. (2002) was matched and Berthommier (2003) was added from the reference list. Classified design counts (n = 14): linear estimate present 8 (linear only 5; linear and neural network compared 2; regression beside a mixture method 1); vector-quantization codebook 1; Gaussian-mixture regression from lip and tongue coils 1; Gaussian mixture over audio-visual features with noisy audio at test 2; joint audio-visual density for separation 2; estimator not classified 1 (Girin 2001); mixture regression from video alone 0. Visual input: lip and jaw geometry 7, facial markers or coils with or without tongue tracking 4, image appearance 3; more than one visual representation compared for acoustic estimation 1 (static against dynamic, [[3]](#ref-3)), appearance features compared 0. Speakers: one 3, several 7, not classified 4. Usual design: linear estimate, 8 of 14. Read in full: [[3]](#ref-3), [[6]](#ref-6), [[9]](#ref-9), [[4]](#ref-4), [[8]](#ref-8) [later], target.
- M08 visually-estimated-audio-representation. Inclusion rule: the same 14 prior studies, by the audio features estimated or correlated. Slot-filled 7,345 unique studies; keyword matches in study records 36 unique studies (same search as above). Known-item recall 0.5. Classified design counts (n = 14): line spectral pairs or cepstra estimated 8; audio representations compared for visual predictability 2 ([[3]](#ref-3), [[6]](#ref-6); coarse representation favoured in [[6]](#ref-6)); formants as the audio feature 2 (canonical correlation, no prediction error); formant prediction error reported 0. Usual design: line spectral pairs or cepstra as the estimated feature. Read in full: [[3]](#ref-3), [[6]](#ref-6), target.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Almajai, I., Milner, B., Darch, J. “Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise.” *Interspeech 2006 - ICSLP*, 2006, 2470-2473. doi:[10.21437/Interspeech.2006-619](https://doi.org/10.21437/Interspeech.2006-619). Target. [wiki: doi-10.21437-interspeech.2006-619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2006-619/article.md) [wiki: isca-almajai06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-almajai06_interspeech/article.md)
2. <a id="ref-2"></a>Yehia, H., Rubin, P., Vatikiotis-Bateson, E. “Quantitative association of vocal-tract and facial behavior.” *Speech Communication*, 1998, 26(1-2), 23-43. doi:[10.1016/S0167-6393(98)00048-X](https://doi.org/10.1016/S0167-6393(98)00048-X). Prior; the target's reference [6]; classified from the descriptions in later papers.
3. <a id="ref-3"></a>Barker, J. P., Berthommier, F. “Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models.” *Proc. AVSP 1999*, 1999. <https://www.isca-archive.org/avsp_1999/barker99_avsp.html> Prior; deciding prior for M06 and M08. [wiki: openaccess_avsp_barker99](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openaccess_avsp_barker99/article.md)
4. <a id="ref-4"></a>Toda, T., Black, A. W., Tokuda, K. “Mapping from articulatory movements to vocal tract spectrum with Gaussian mixture model for articulatory speech synthesis.” *Proc. 5th ISCA Speech Synthesis Workshop (SSW5)*, 2004, 31-36. <https://www.isca-archive.org/ssw_2004/toda04_ssw.html> Prior; deciding prior for M06 (Gaussian-mixture regression from lip and tongue coils).
5. <a id="ref-5"></a>Shao, X., Milner, B. “Predicting fundamental frequency from mel-frequency cepstral coefficients to enable speech reconstruction.” *Journal of the Acoustical Society of America*, 2005, 118(2), 1134-1143. doi:[10.1121/1.1953269](https://doi.org/10.1121/1.1953269). Same-group prior; the target's reference [9], source of its MAP estimator.
6. <a id="ref-6"></a>Berthommier, F. “Audiovisual speech enhancement based on the association between speech envelope and video features.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-348](https://doi.org/10.21437/Eurospeech.2003-348). Prior; the target's reference [5]; deciding prior for M06 and M08. [wiki: isca-berthommier03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-berthommier03_eurospeech/article.md)
7. <a id="ref-7"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). Prior. [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
8. <a id="ref-8"></a>Le Cornu, T., Milner, B. “Generating Intelligible Audio Speech From Visual Speech.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(9), 1751-1761. doi:[10.1109/TASLP.2017.2716178](https://doi.org/10.1109/TASLP.2017.2716178). Later work of the same group; state of the art for M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generating-intelligible-audio-speech-from-visual-speech) [wiki: doi-10.1109-taslp.2017.2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2716178/article.md) [wiki: doi-10.1109-taslp-2017-2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2716178/article.md)
9. <a id="ref-9"></a>Deligne, S., Potamianos, G., Neti, C. “Audio-visual speech enhancement with AVCDCN (audio-visual codebook dependent cepstral normalization).” *Proc. ICSLP 2002*, 2002. doi:[10.21437/ICSLP.2002-421](https://doi.org/10.21437/ICSLP.2002-421). Prior; deciding prior for M06 (Gaussian mixture over audio-visual features). [wiki: isca-deligne02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deligne02_icslp/article.md)
10. <a id="ref-10"></a>Potamianos, G., Neti, C., Deligne, S. “Joint Audio-Visual Speech Processing for Recognition and Enhancement.” *Proc. AVSP 2003*, 2003. <https://www.isca-archive.org/avsp_2003/potamianos03_avsp.html> Prior. [wiki: isca-potamianos03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_avsp/article.md)
11. <a id="ref-11"></a>Toda, T., Shikano, K. “NAM-to-Speech Conversion with Gaussian Mixture Models.” *Proc. Interspeech 2005*, 2005. <https://www.isca-archive.org/interspeech_2005/toda05_interspeech.html> Prior from another signal (non-audible murmur). [wiki: isca-toda05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda05_interspeech/article.md)
12. <a id="ref-12"></a>Jiang, J., Alwan, A., Keating, P. A., Auer, E. T., Bernstein, L. E. “On the Relationship between Face Movements, Tongue Movements, and Speech Acoustics.” *EURASIP Journal on Applied Signal Processing*, 2002, 2002(11), 1174-1188. doi:[10.1155/S1110865702206046](https://doi.org/10.1155/S1110865702206046). Prior; the target's reference [7]. [wiki: doi-10.1155-s1110865702206046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-s1110865702206046/article.md)
13. <a id="ref-13"></a>Goecke, R., Millar, J. B., Zelinsky, A., Robert-Ribes, J. “Analysis of audio-video correlation in vowels in Australian English.” *Proc. AVSP 2001*, 2001. <https://www.isca-archive.org/avsp_2001/goecke01_avsp.html> Prior. [wiki: isca-goecke01-avcorr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-goecke01-avcorr/article.md)
14. <a id="ref-14"></a>Goecke, R., Millar, B. “Statistical Analysis of the Relationship between Audio and Video Speech Parameters for Australian English.” *Proc. AVSP 2003*, 2003. <https://www.isca-archive.org/avsp_2003/goecke03_avsp.html> Prior. [wiki: avsp-goecke03-avparams](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp-goecke03-avparams/article.md)
15. <a id="ref-15"></a>Girin, L., Schwartz, J., Feng, G. “Audio-visual enhancement of speech in noise.” *Journal of the Acoustical Society of America*, 2001, 109(6), 3007-3020. doi:[10.1121/1.1358887](https://doi.org/10.1121/1.1358887). Prior; the target's reference [4]; classified from the descriptions in later papers.
16. <a id="ref-16"></a>Foucher, E., Girin, L., Feng, G. “Audiovisual Speech Coder: Using Vector Quantization To Exploit The Audio/Video Correlation.” *Proc. AVSP 1998*, 1998. <https://www.isca-archive.org/avsp_1998/foucher98_avsp.html> Prior. [wiki: isca-foucher98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-foucher98_avsp/article.md)
17. <a id="ref-17"></a>Sodoyer, D., Girin, L., Jutten, C., Schwartz, J. “Audio-visual speech sources separation: a new approach exploiting the audio-visual coherence of speech stimuli.” *Proc. ICSLP 2002*, 2002. doi:[10.21437/ICSLP.2002-441](https://doi.org/10.21437/ICSLP.2002-441). Prior. [wiki: isca-sodoyer02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sodoyer02_icslp/article.md)
18. <a id="ref-18"></a>Sodoyer, D., Girin, L., Jutten, C., Schwartz, J. “Further experiments on audio-visual speech source separation.” *Proc. AVSP 2003*, 2003. <https://www.isca-archive.org/avsp_2003/sodoyer03_avsp.html> Prior. [wiki: isca-sodoyer03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sodoyer03_avsp/article.md)
19. <a id="ref-19"></a>Milner, B., Almajai, I. “Noisy audio speech enhancement using Wiener filters derived from visual speech.” *Proc. AVSP 2007*, 2007. <https://www.isca-archive.org/avsp_2007/milner07_avsp.html> Later work of the same group; uses the visually derived estimate for enhancement. [later] [wiki: isca-milner07-viswien](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-milner07-viswien/article.md) [wiki: isca-milner07-vwiener](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-milner07-vwiener/article.md) [wiki: isca-milner07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-milner07_avsp/article.md)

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
- [`components/M06/visual-to-acoustic-feature-estimation.csv`](../../components/M06/visual-to-acoustic-feature-estimation.csv): M06 topic "visual-to-acoustic-feature-estimation", every candidate paper with its decision (7345 slot-filled, 36 pattern match, usual design in 8, 5 read in full)
- [`components/M08/visually-estimated-audio-representation.csv`](../../components/M08/visually-estimated-audio-representation.csv): M08 topic "visually-estimated-audio-representation", every candidate paper with its decision (3268 slot-filled, 36 pattern match, usual design in 8, 3 read in full)


## More reviews in Lip & face video

- [Lip Localization and Viseme Classification for Visual Speech Recognition](../lip-localization-and-viseme-classification-for-visual-speech-recognition-alife/) (2007). No shared measure: 72.73% on three French lip-read syllables from 33 test tokens. The dark-mouth feature credited for the result had a 2001 precedent and is never tested by removal.
- [A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition](../a-new-posterior-based-audio-visual-integration-method-for-robust-speech-recognition/) (2005). No shared benchmark: tested only on the authors' ten-speaker digit set. Per-frame choice among audio, video and joint streams echoes earlier multi-stream rules; compared only with fixed weights.
- [Audio-Visual Speech Recognition with a Hybrid SVM-HMM System](../audio-visual-speech-recognition-with-a-hybrid-svm-hmm-system/) (2005). First audio-visual recognizer with SVM frame scoring; its 91% on Tulips1 at 10 dB noise trails an earlier Tulips1 system (94.8% at 6 dB), and no Gaussian-mixture baseline is run.
- [Problems associated with current area-based visual speech feature extraction techniques](../problems-associated-with-current-area-based-visual-speech-feature-extraction-techniques/) (2005). No earlier result on its CUAVE split; 42.74% error on seen speakers trails later unseen-speaker work (17%). Mean removal and the front-end diagnosis came earlier; 'speaker independent' is a mislabel.
- [The challenge of multispeaker lip-reading](../the-challenge-of-multispeaker-lip-reading/) (2008). Evaluation and MLLR adaptation are standard: both were measured before; two conflicting speaker-independent AAM figures (0.21 vs a Table 2 mean of 0.083).
- [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/) (2009). Uncertainty-compensated fusion is standard: the authors' own 2006 design, after confidence-driven local weights; over per-SNR tuned weights it adds 2.3 or 0.6 WACC points.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
