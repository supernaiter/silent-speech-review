Evaluator: a language model separate from the writer

# Evaluation: Almajai, Milner, Darch, Interspeech 2006 (doi-10.21437-interspeech.2006-619)

Sources checked:
- the target text, and Fig. 4 in the wiki PDF (sha256 ab95ce55...);
- Barker and Berthommier 1999, Berthommier 2003, Engwall 2005, Deligne 2002, Potamianos 2003, Goecke 2001 and Le Cornu and Milner 2017 (wiki texts);
- the published review of Le Cornu and Milner 2017 (origin/main);
- Toda, Black and Tokuda, SSW5 2004 (author PDF at cs.cmu.edu/~awb/papers/ssw5/toda.pdf);
- Crossref for all seven DOIs.

Confirmed correct:
- R = 0.85 (MFCC 0) and 0.82 (log energy) with AAM; F1 and F2 at 0.56; F4 at 0.16 (Sec. 5.1).
- 200/77 sentences, one male speaker, video upsampled from 25 to 100 fps, 24,297 test vectors (Sec. 5, 5.2).
- Fig. 4 reads about 12.76% at K=1, 12.38% at K=4, 12.42% at K=8, 12.33% at K=16 and 12.33% at K=32. So "about 0.4 points", "3% relative" and "8 components sit above 4" all hold.
- Eq. 10 averages the error over the four formants.
- The quotes from Sec. 6 are exact.
- Barker 1999: r = 0.55 (Table 1) and "remarkably similar".
- Berthommier 2003: r = 0.80/0.86/0.73/0.76 (Fig. 2) and "clearly outperform" (Sec. 5).
- The target cites Berthommier only for the Wiener filter (Sec. 1).
- Le Cornu 2017, Table VIII: 33.0% and 84.5%.
- All DOIs match their titles, venues and years.
- Body length (Verdict to Appendix) is 6,939 characters, inside 2,500-7,000.
- No banned words before the Appendix; English only.

## Findings

1. **major** - The M06 estimator misses a matched prior, so its novelty is overstated.
   - Text at fault: "Its estimator (M06), a Gaussian mixture predicting formants from face appearance alone, has no exact precedent among 11 earlier studies (Appendix)" and, in the Appendix, "mixture regression from video alone 0".
   - Evidence, the missed prior: Toda, Black and Tokuda, "Mapping from articulatory movements to vocal tract spectrum with Gaussian mixture model for articulatory speech synthesis", Proc. 5th ISCA Speech Synthesis Workshop (SSW5), 2004, pp. 31-36.
     - It maps EMA positions of the top lip, bottom lip, bottom incisor and tongue to mel-cepstrum, using MOCHA data from two speakers.
     - It uses the same GMM conditional-mean mapping, in the cross-covariance form of the target's Eq. 8.
     - It sweeps the number of mixtures from 1 to 256 (Fig. 1) and reports the mean and standard deviation of mel-cepstral distortion (Table 1).
   - Evidence, why it is inside the setting: its input class (lip and jaw coils with tongue tracking) is the one the review already admits through Engwall 2005 [4] (Qualisys face markers plus EMA on lip, incisor and tongue) and Jiang 2002 [8]. The writer excluded the companion inversion paper (Toda 2004, Interspeech) but missed this forward mapping.
   - Evidence, other precedents:
     - The rules count precedents from any signal for novelty. Toda and Shikano, "NAM-to-Speech Conversion with Gaussian Mixture Models", Interspeech 2005 (in the collection as isca-toda05_interspeech), applies the same GMM regression from a silent-speech sensor to speech spectra.
     - The target attributes its MAP estimator to its own group's earlier paper, ref. [9]: Shao and Milner 2005, JASA, GMM MAP prediction of F0 from MFCCs. The review does not mention this same-group prior design.
   - Effect: the "standard" verdict stands, and more firmly. The estimator design and the error-versus-K experiment were published two years earlier with two speakers and a spread, which the target lacks.
   - Fix:
     - Add Toda et al. 2004 (SSW5) to the prior population: 12 studies, with mixture regression from mouth and articulator measurements 1 and from video 0.
     - Replace "has no exact precedent among 11 earlier studies" with "follows GMM regression already used from lip and tongue coils (Toda et al. 2004, two speakers, error against mixture count) and the group's own F0 predictor (target ref. [9]); only the video input is new".
     - Mention Toda and Shikano 2005 in the M06 section as a precedent from another signal.
     - Update the Appendix counts and the known-item list.

2. **major** - The M06 state-of-the-art line and table cell are not like-for-like and are not the best today.
   - Text at fault: "**State of the art:** No later study reports formant error from video. In the same group's 2017 listener test [5] [later], regression without temporal information reached 33.0% word accuracy against 84.5% for classification with feature-level temporal context (Table VIII)." Also the table cell "Regression 33.0% against 84.5% with temporal context, listener test [5]".
   - Evidence:
     - The cell compares a listener word-accuracy test on GRID with a formant-error task. This breaks the rule that state-of-the-art cells are filled only for the same task and condition.
     - The pair is uncontrolled. The published review of Le Cornu and Milner 2017 states that the controlled regression-against-classification contrast is 77.3% against 84.5% (Table VIII), and that the 33.0% REG baseline is unspecified (Sec. VI-C).
     - A 2017 paper is not "where the best work stands now" for estimating speech from face video. Neural lip-to-speech on speaker-dependent GRID and on LRS3 is far beyond it, for example the systems compared in the published NaturalL2S review, with LipVoicer at 21.4% WER on LRS3. None of these reports formant error.
   - Fix:
     - Set the M06 table cell to "–".
     - In the prose, state that no later study reports formant error and that the field moved to end-to-end video-to-speech judged by intelligibility. Cite a current speaker-dependent GRID or LRS3 result from a published lip-to-speech review.
     - If Le Cornu 2017 stays, quote the controlled 77.3% against 84.5% contrast, not 33.0%.

3. **minor** - The standing cites the less comparable earlier values.
   - Text at fault: "the nearest earlier values, r = 0.55 for line spectral pairs from lip and jaw parameters [2]", in the Verdict and in verdict.json `standing.basis`.
   - Evidence:
     - The target's headline R values (0.85 for MFCC 0, 0.82 for log energy) are for energy-type features.
     - Barker and Berthommier 1999 report Face to Energy r = 0.58 in the same Table 1. They also cite Yehia et al. 1998 (the target's ref. [6]) at about 0.83 for RMS energy from facial markers (Sec. 3.2).
     - The target's R is an in-sample multiple correlation on the training data (Sec. 5.1), not a correlation between estimates and measurements.
     - "No shared measure" is defensible because speakers, features and data all differ. But the nearest values should compare energy with energy.
   - Fix: write "the nearest earlier values for energy are r = 0.58 from lip and jaw parameters [2] and about 0.83 from facial markers (Yehia et al. 1998, as reported in [2]); r = 0.55 for LSPs [2]". Add that the target's R is computed on its training set.

4. **minor** - Two priors the target cites are left out of the population.
   - Text at fault: "Two studies the target cites, Yehia et al. 1998 and Girin et al. 2001, have no text in the collection and are not classified."
   - Evidence:
     - Both are face-to-acoustic estimation studies inside the declared setting, cited by the target as [6] and [4].
     - The lessons require an include decision for every decoder the target cites, and counting it even without source text.
     - Yehia 1998 is a linear estimate from facial markers (as reported in [2] and [8]). Girin et al. 2001 is audio-visual enhancement with a fitted visual-to-acoustic estimator.
     - The sentence is also process wording in the published Appendix.
   - Fix:
     - Include both: population 13, or 14 with finding 1.
     - Classify them from the method descriptions available, say which are unclassified, and update "linear estimate 7 of 11".
     - Drop "have no text in the collection".

5. **minor** - The M12 verdict label is wrong.
   - Text at fault: the M12 row "Training-set R; mean formant error from a plot | Correlation or estimation error | – | not reported".
   - Evidence:
     - The paper does report an evaluation (multiple correlation and the Eq. 10 error), and the row's own usual-approach cell matches it. "not reported" is for components the paper does not report.
     - Raising the silence-frame and training-set issues is justified, because they bear on the named conclusion that broad features (MFCC 0, log energy) correlate best. That point belongs in "claims outrun", where it already is.
   - Fix: set M12 to "standard", or keep the weakness in the prose only. Keep the M12 item under "What the field needs next", since it is tied to that conclusion.

6. **minor** - The M08 state-of-the-art cell names a prior work and another metric.
   - Text at fault: the M08 cell "Coarse sub-band estimates beat LSP, r 0.73-0.86 [3]" and "**State of the art:** Berthommier (2003) [3] ...".
   - Evidence: a 2003 prior is not today's best. Its r values are a "typical output" for one female speaker (Fig. 2), and its comparison is on enhancement gain, not on the target's measures.
   - Fix: set the cell to "–", and say in the prose that no later study in the setting ranks audio representations by how well the face predicts them. Keep Berthommier 2003 as the deciding prior under "Usual approach".

7. **minor** - `<!--calc-->` is placed on inferences that involve no arithmetic.
   - Text at fault: "this can carry much of R = 0.85<!--calc-->." and "overstate the independent observations<!--calc-->."
   - Evidence: the marker is for the reviewer's own arithmetic. The first sentence is an inference and should read as one. The second could carry real arithmetic: 24,297 / 4 = about 6,074 distinct video frames.
   - Fix: write "silence frames may account for much of R = 0.85" with no marker, and "the 24,297 test vectors rest on about 6,074 distinct video frames<!--calc-->".

8. **minor** - Small wording points.
   - Text at fault: "R = 0.85 between mouth features and MFCC 0" and "Mouth DCT features without markers were used in [3]".
   - Evidence:
     - The AAM covers the lower half of the face (Sec. 2.1, Fig. 1b), not only the mouth.
     - The y-axis of Fig. 4 spans only 12.3-12.8%, which makes the effect of K look larger than it is. The axis is also labelled "Ec", not Ep as in Eq. 10. This supports the review's "small gain" point and could be stated.
   - Fix: write "lower-face AAM features". Optionally add "on an axis spanning 12.3-12.8%" after the Fig. 4 numbers.

Not found to be wrong:
- The M08 "standard" verdict. The broad-over-fine conclusion repeats Berthommier 2003, which the target cites only for its Wiener filter, and Goecke 2001 had already reported strong correlation of F1 and F2 with mouth height.
- The prior and [later] labels. Milner and Almajai, AVSP 2007, falls outside the +6-month window, and the collection has no concurrent study.
- `short` has no slot codes.

Count: 8 findings (2 major, 6 minor).
