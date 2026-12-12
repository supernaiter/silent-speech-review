Evaluator: a language model separate from the writer

# Evaluation: Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA (isca-hofe11-mvoca)

Checked against the target text (wiki isca-hofe11-mvoca, identical to isca-hofe11_interspeech; Interspeech 2011, pp. 3009-3012, DOI printed on p. 3009), Engwall 2005 (isca-engwall05_interspeech), Gonzalez et al. 2017 (doi-10.1109-taslp-2017-2757263), Guenther et al. 2009, Felps et al. 2010, Kaburagi and Honda 1998, Al Bawab et al. 2009, and DOI resolution for all eight references.

Confirmed correct: every Table 1 value quoted (per-set r and errors, totals 0.56/0.71, 94.4 Hz/221.16 Hz; set 3 largest F1 error 98.7 Hz; set 4 smallest F2 error 199.9 Hz; spreads 0.48-0.61 and 0.62-0.76); 38.1% valid frames, 36 inputs, 12 channels, 7 pellets; the quotes "a direct relationship" (§5) and "Set1 was the worst and set2 the best performer in both formants" (§4); Engwall 0.60 (linear) and 0.67 (ANN) mean LSP correlations and the quote "Perceptually, linear estimation was clearly not enough to achieve acceptable speech synthesis" (Sec. 5.1); Gonzalez 2017 Table II (74.81% RNN whispered, 69.48% DNN-MLEGV, 6 speakers, 21 listeners, differences not significant); Guenther 2009 (feedback within 50 ms, hit rate 45% to 70%). DOI 10.21437/Interspeech.2011-753 resolves to hofe11_interspeech at the ISCA archive and is printed on the paper; the other seven DOIs match their titles, venues and pages. Concurrent label on Hueber 2011 (same conference) and later label on Gonzalez 2017 are right. Body 6,684 characters before the Appendix; no banned wording before the Appendix; `short` has no slot codes. No linkedin.txt is present, which is correct for a non-arXiv paper.

On the caller's questions: (2) M06 `behind` is fair as a design judgment: the authors chose a linear map deliberately for speed (§3, §4), but the closest prior had already shown linear estimation perceptually insufficient on comparable data, and the rule (>=3 comparable earlier works, best one read) is met. It is not undone by the "feasibility study" framing. (3) M08 `behind` also meets the rule, but its count needs correction (finding 2). (1) Same-group priors: see finding 3.

## Findings

1. **Major. Linear articulatory-to-spectrum priors missing; standing and M06 count overstated.**
   Text at fault: Verdict "shared no measure with earlier articulatory-to-acoustic decoders; the nearest, an EMA study, had reached mean correlations of 0.60 ..."; M06 "none used a linear map as its main design (Appendix)"; Appendix "linear as main design 0".
   Evidence: Engwall 2005, the review's own deciding prior, states (Sec. 5.1) that its 0.60 "is lower than the 0.76-0.78 achieved in [8] when the LSP parameters were predicted from facial and vocal tract data", and (Sec. 4.1) that linear estimators "have been used in several previous studies (e.g., [8, 9]) to calculate correlations between the acoustic speech signal and articulatory measurements". [8] is Yehia, Rubin and Vatikiotis-Bateson 1998, Speech Communication 26:23-43; [9] is Jiang, Alwan, Keating, Auer and Bernstein 2002, EURASIP JASP 11:1174-1188. Both linearly predict acoustic spectral parameters from measured EMA (and face) data with a correlation measure, i.e. the target's exact design and metric, earlier and with higher correlations. Neither appears among the 14 priors or the excluded candidates.
   Fix: give both an explicit include/exclude decision in the audit. If included (they predict acoustic synthesis parameters from measured articulation, which the inclusion rule admits), revise to "linear as main design 2 of 16, non-linear 12 of 16" and add to the standing: "the nearest linear result, LSP correlations of 0.76-0.78 from vocal-tract and facial data (Yehia et al. 1998, as reported by Engwall 2005), was higher than the paper's 0.56 and 0.71 on a different parameter set". If excluded as association analyses without a synthesis aim, say so in the Appendix and soften "none used a linear map" to "no synthesis decoder used a linear map as its main design". Either way, "shared no measure" should become "shared no parameter set", since correlation between predicted and measured spectral parameters was an established measure.

2. **Minor. Felps 2010 counted as rendering audible speech.**
   Text at fault: M08 "7 of the 8 earlier decoders in this setting with text rendered audible speech ... none stopped at parameters"; Appendix "audible speech rendered 7 of 8 ... parameters only 0".
   Evidence: Felps et al. 2010 report spectral estimation error only and state that integration with an MLSA synthesis filter is complete and "perceptual evaluation of synthesized utterances is forthcoming"; no rendered speech is evaluated in that paper (the audit note itself says it "defers the perceptual test").
   Fix: "6 of the 8 ... rendered audible speech, 1 (Felps et al. 2010) reported spectral error only, 1 unresolved". Drop "none stopped at parameters". The `behind` verdict still holds (6 of 8, best one read); update slots.json M08 matched to 6.

3. **Minor. Same-group earliest prior omitted from the Appendix.**
   Text at fault: "The group's earlier designs are recognisers ([[8]]; Gilbert et al. 2010, the target's reference 4), outside the setting."
   Evidence: the audit's same_group list includes Fagan et al. 2008, Med. Eng. Phys. (doi:10.1016/j.medengphy.2007.05.003), the first PMA paper (isolated word and phoneme recognition), but the published Appendix names only Hofe 2010 and Gilbert 2010.
   Fix: "The group's three earlier designs are recognisers (Fagan et al. 2008; Gilbert et al. 2010, the target's reference 4; [[8]]), outside the setting." The conclusion that no same-group prior is in the setting is correct.

4. **Minor. `<!--calc-->` on a sentence with no arithmetic.**
   Text at fault: "a small network adds little cost per frame, so speed (§4) hardly favours linear<!--calc-->."
   Evidence: no figure is computed; the claim is an inference.
   Fix: show the arithmetic, e.g. "a network with five hidden units per output, as in [[2]], needs about 185 multiply-adds per formant per frame against the paper's 36<!--calc-->, trivial on a mobile device", or reword as an inference without the marker.

5. **Minor. "least squares" is not in the paper.**
   Text at fault: table M03 "Speaker-dependent least squares"; slots.json M03 choice.
   Evidence: the paper says "simple linear predictors were trained" in WEKA (§3-4) and "linear regression" (Figure 5 caption); the fitting criterion is not stated.
   Fix: "Speaker-dependent linear regression".

6. **Minor. Today's standing omits the single-speaker figure that matches the target's one-speaker design.**
   Text at fault: Verdict "today the same sensor gives 74.81% words correct on transcribed sentences from six speakers".
   Evidence: Gonzalez 2017 Table III gives 92.00% words correct (RNN, whispered excitation) for its best speaker, and its abstract headlines "up to 92% intelligibility". 74.81% is the six-speaker mean.
   Fix: "74.81% words correct averaged over six speakers and 92.00% for the best single speaker (Tables II-III)".

7. **Minor. M12 row field description does not match the verdict.**
   Text at fault: M12 row "r and error, 5 overlapping splits | Listener test or spectral distortion | – | standard".
   Evidence: by the review's own usual-approach cell, the paper departs from the field (no listening test, no spectral distortion, no baseline), so `standard` with that field label reads as contradictory. Engwall 2005 and the Yehia/Jiang line (finding 1) also used parameter correlations.
   Fix: either change the field cell to "Correlation or spectral error against parallel audio" (then `standard` is consistent), or keep the field cell and explain the verdict in the note. Do not raise M12 to a section; it does not undo a named conclusion beyond the existing claims bullet.

8. **Minor. Authors' own framing of scope not credited in M08.**
   Text at fault: M08 "Without F0, voicing or frication, left to future work (§5), nothing can be heard".
   Evidence: the abstract calls the work "a feasibility study that investigates whether it is possible to infer speech synthesis parameters", and §3 justifies formants by expected low mapping complexity. The review credits §5 but presents the missing waveform only as a shortfall.
   Fix: add one clause: "the authors frame the study as a feasibility test of parameter inference (Abstract), but ...". Verdict unchanged.

Count: 8 findings (1 major, 7 minor).
