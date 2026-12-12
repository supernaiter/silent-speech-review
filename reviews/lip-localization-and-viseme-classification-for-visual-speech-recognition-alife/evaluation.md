Evaluator: a language model separate from the writer

# Evaluation: Lip Localization and Viseme Classification for Visual Speech Recognition (arxiv-1301.4558)

Checked against: target text and PDF in the wiki (v1, journal header "Vol.5, No.1, April 2007, On-Line"; received May 2006, accepted September 2006); Watanabe and Kohda 1990 (text and rendered PDF page 4, Table 4); Aboutabit et al. 2007; Wojdel and Rothkrantz 2001; the M06 audit decisions for this slug; Crossref for all five DOIs; arXiv API for 1301.4558.

Confirmed correct:
- "No shared measure" holds. No earlier, concurrent or later decoder in the population reports visual-only recognition of /ba/, /bi/, /bou/ on this corpus; the nearest works differ in language, class set, speaker protocol and isolated-versus-sentence context.
- 72.73% = 24 of 33 test tokens (Tab. 3: 7 + 8 + 9 of 11 per class); 42 native speakers (Sec. 4.2.1); 70/30 split (Sec. 5.2); training 73.33% = 66 of 90; training /ba/ to /bi/ confusion 7 of 30 = 23.33%; test 4 of 11. The Wilson 95% interval for 24/33 is 55.8% to 84.9%, so "about 56% to 85%" is right.
- First public 2007-04 follows the paper's own first page. (The arXiv journal reference says "December 2007"; either date leaves every prior/concurrent label unchanged.) Watanabe 1990 is prior. Aboutabit 2007 (Interspeech, 27 August 2007) is 4 months after 2007-04, so [concurrent] is right.
- Aboutabit: one female French Cued Speech speaker, blue-painted lips, 15 CV classes (5 consonant groups x 3 vowel visemes), 80.3% global rate, pinching parameters compared with and without. All correct.
- Wojdel 2001: one female Dutch speaker, connected digits, geometric only 80.0% vs combined 91.1% correct (unconstrained, Table 1). The quote "the amount of the mouth cavity that is not obscured by the tongue" is in Sec. 3. Correct.
- M06 counts (26 of 53 geometric, 19 geometric only, 7 with appearance, 27 appearance only, 1 unclassified, 5 inner-mouth flags, 2 vowel tasks) match the audit's design counts and per-study decisions. The "standard" verdict is supported.
- All five DOIs match their titles, venues, years and pages. arXiv:1301.4558 matches the title.
- The quotes ("72.73% of French Vowels", "the addition of the dark area feature", "confusion rate (23.33%)", "the four points already presented in section 4") are in the paper. The six detected points (two corners, lower lip, three Cupid's-bow points, Sec. 3.1) are right.
- English only; no banned or pipeline words before the Appendix; `short` has no slot codes; no M12 section; every state-of-the-art cell is "–".

## Findings

1. **major. The standing anchor understates the best earlier result.** Text at fault (Verdict, verdict.json `standing.prior_best` and `position`, linkedin.txt, audit `state_of_the_art_<slug>.note`): "91% and 76% on five Japanese vowels for two speakers tested speaker-dependently". Evidence: 91/76 is mapping <2-B> in Watanabe and Kohda's Tables 2 and 3. Their proposed combined network (<2-A>+<5-A>, Table 4, rendered PDF p. 4) reaches 94% (subject X) and 80% (subject Y) testing accuracy, and the conclusion presents that combined mapping as the paper's result. Fix: replace "91% and 76%" with "94% and 80%" everywhere (Verdict, verdict.json position and prior_best, linkedin.txt, audit note). The notes.json entry needs Table 4 as its location.

2. **minor. The same-group prior is credited with the wrong parts.** Text at fault: "Snake localisation on the first frame and block tracking with eight-direction voting (Sec. 3) are the authors' own, presented a year earlier [[6]](#ref-6)". Evidence: the target cites [31] (ISIVC 2006) for the localisation details (Sec. 3.1, "The details of our lip localization approach are accessible in [31]"), [29] (SITIS 2005) for the tracking (Sec. 3.2), and [30] = ICTTA 2006 = review ref [6] for "our new approach for viseme classification and recognition" (Sec. 4.2.2). The audit's own cited-reference record lists [30] as "geometric ... with dark area". The classifier, and by that record the dark-area feature, were therefore already in [6]. Fix: "Localisation, tracking and the template classifier come from the group's 2005–2006 papers (the classifier from [6], Sec. 4.2.2)". Add that the dark-area feature appears there too only if the writer's record of [6] is supported.

3. **minor. The target's own oldest reference is a dark-area precedent.** Text at fault: "The dark area has a direct precedent: Wojdel and Rothkrantz ..." (2001). Evidence: the audit's cited-decision record for target ref [1]/[25] (Petajan et al. 1985/1988) reads "mouth height, width, perimeter and area from a thresholded mouth image". That is the area of the dark mouth opening, from a system the target itself cites (Sec. 2.2). Fix: name Petajan [target ref 1] as the earliest thresholded mouth-area measure, cited by the target. Keep Wojdel as the closest test by removal.

4. **minor. Wojdel did not isolate the cavity measure.** Text at fault (Verdict and linkedin.txt): "a dark mouth-cavity measure had been added to geometric features, and tested by removal, in 2001". Evidence: Wojdel's Table 1 compares "geometric only" with "combined", where combined adds teeth and cavity area features together. The cavity measure alone was never removed. Fix: "teeth and dark-cavity area measures had been added to geometric features, and tested together by removal, in 2001".

5. **minor. The usual-approach count is a near tie.** Text at fault (table cell and M06 Usual approach): "Geometric lip features, of 53 (26)". Evidence: 27 of 53 were appearance only (same audit), so geometric front ends are not the majority design. Fix: in the M06 section, say "about half (26 of 53; 27 appearance only)". The table can keep 26 of 53 but should not imply that geometric front ends dominate.

6. **minor. Inferences are stated as facts.**
   - "the averaged templates do not separate even the training data, so the limit is the features or templates, not generalisation". Near-equal train and test accuracy is diagnostic only if test speakers are disjoint from training speakers, and the review itself says that is not stated.
   - "11 test tokens (Tab. 3), 41 of 42 speakers" and the matching question ("leave one of 42 speakers unused"). Both assume one token per speaker per syllable, which the paper does not state.
   Fix: word both as inferences ("suggests"; "if each speaker gave one token per syllable, ...").

7. **minor. The tracker description omits the qualitative comparison.** Text at fault (Verdict and M06 section): "the lip tracker ... is shown only in example frames (Sec. 5.1, Fig. 22)". Evidence: Sec. 5.1 puts the voting tracker side by side with SIMI°MatchiX (normalised cross-correlation) and claims MatchiX fails on the lower lip. Fig. 22 is that comparison. It is still unmeasured, but it is a comparison. Fix: "compared with a cross-correlation tracker only in example frames (Sec. 5.1, Fig. 22), with no error measure".

8. **minor. The back end is described incompletely.** Text at fault: "The back end, per-syllable templates averaged over training speakers (Sec. 4.2.2), keeps the template matching of the oldest system the paper cites (Sec. 2.2)." Evidence: the template distances feed i x j small neural networks (Eq. 11, Fig. 21), whose outputs are combined by weights C_i into a posterior (Eqs. 13–15). It is template matching followed by per-feature networks, not plain template matching. Fix: add "with the template distances scored by small per-feature, per-syllable networks (Eqs. 11–15)".

9. **minor. The authors' own goals are restated inaccurately.** Text at fault: "M08: the full French vowel set the authors name as their goal (Sec. 6)". Evidence: Sec. 6 says "the totality of the French language visemes". The same section also proposes adding "the appearance rate of tooth and tongue" and PCA-set feature coefficients. Fix: "the full French viseme set the authors name as their goal (Sec. 6)". Credit the planned teeth and tongue features to the authors where Wojdel's teeth feature is discussed.

10. **minor. The concurrent comparator's condition is incomplete.** Text at fault: "a [concurrent] French system scored 80.3% on 15 syllable viseme classes for one speaker with painted lips". Evidence: Aboutabit's CV tokens are cut from 267 Cued Speech sentences using the acoustic labelling, not isolated syllables (Sec. 2–3). Fix: add "CV syllables cut from sentences" to the Verdict and to verdict.json `standing.today`.

11. **minor. The body sits at the length cap.** The body from "## Verdict" to the Appendix is 6,962 characters; with the title block it is 7,226. Fix: trim about 300 characters (for example, shorten the M06 Usual approach examples) so that the body is clearly under 7,000 whichever way it is counted.

Count: 11 findings (1 major, 10 minor).
