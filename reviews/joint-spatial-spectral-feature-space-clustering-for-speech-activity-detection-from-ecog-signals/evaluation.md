Evaluator: a language model separate from the writer

# Evaluation: joint-spatial-spectral-feature-space-clustering-for-speech-activity-detection-from-ecog-signals

Target: wiki pid pmc-4005607-speechad (PMC author manuscript of IEEE TBME 61(4):1241-1250; DOI created 2014-01-31, issue 2014-04). The source text is the target article. Work dir: /home/user/lw/joint-spatial-spectral-feature-space-clustering-for-speech-activity-detection-from-ecog-signals/.

Checked and correct (no finding): 98.8% / 98.84% / 95.25% / 3.59 points / 95.35% and 90.34% (Abstract, §IV.A, §IV.B, Tables II and IV); Table II has 45 cells and Table IV 16 cells; 95.25 and 98.84 are the maxima of those tables; SVM grid 4 x 6 = 24 points (§III.D); misses 4.75% to 1.16% is a 76% relative cut; 256 samples at 10 kHz = 25.6 ms; 257 PSD values at 1 Hz spacing need about 1 s of data; 50% frame overlap (w = 256, s = 128); C "manually selected" (§III.C); accuracy definition (§III.D) is the speech-class hit rate, so the M12 "no false-alarm rate" critique is accurate to the paper's own definition; Matthews 2012 thesis average minimum DCF 0.2980 / 0.2533 / 0.2539 (Sec. 4.4.5, Table 6); Leuthardt 2011 "2 Hz bins ranging from 0 to 550 Hz"; Stuart 2022 94.1% (s.e. 3.5%) (§V.A), held-out session per fold (§III.E), chance 50% (§IV.C.1), auditory-electrode removal (§IV.C.2). All five DOIs match their titles, venues, volumes and pages (Crossref). Prior/later labels are right (Matthews 2012-12 prior; Kanas ICDSP 2014-08 later; Stuart 2022 later). Verdict has 4 sentences; body before the Appendix about 6,900 characters (inside the range, but at the cap); no banned pipeline words before the Appendix except item 7.

Search for an earlier ECoG speech/non-speech detector before 2014-01: the target's reference list (Pei 2011 vowels/consonants, Kellis 2010, Pasley 2012, Leuthardt 2011, DaSalla 2009, Guenther 2009), the M06 topic candidates (289 records; only Matthews 2012 dated before 2013-07), and web searches for 2011-2013 ECoG speech onset / speech-versus-silence detection. Pei 2011, Kellis 2010 and Pasley 2012 are trial-level classifiers or reconstruction without a speech/non-speech detector. No offline frame-level ECoG detector scored against speech timing was found before the target, so the core standing survives; but see item 1. A MEDICON 2013 same-group conference version could not be confirmed.

## Findings

1. **major** - Text at fault: Verdict "was the first speech activity detector built on ECoG"; M06 "Ahead under first demonstration: no ECoG detector precedes it"; Appendix "Boundary priors ... excluded from the count as trial-level classifiers without event timing: Leuthardt et al. 2011 (ECoG phoneme-versus-rest screening and cursor control)".
   Evidence: Leuthardt 2011 [4] is not trial-level without timing. In patients 3 and 4 the online decoder separated phoneme articulation (overt or covert) from rest continuously: "Cursor velocity was updated every 40 ms and based on spectral estimates acquired over the previous 280 ms" (Methods, Closed-Loop Control), with final target accuracies of 73% and 69% for the AH-versus-rest and EE-versus-rest pairs. That is a time-resolved ECoG speech-versus-rest readout two and a half years before the target, scored by cursor-target hits rather than against speech timing. The target's genuine first is narrower: the first ECoG detector whose frame-level output is scored against the audio-labelled timing of speech.
   Fix: narrow the claim in Verdict, M06, `short` and `standing.at_publication` to "the first ECoG detector scored frame by frame against the timing of spoken speech"; in M06 add one sentence that Leuthardt 2011 already drove a cursor from ECoG articulation-versus-rest power updated every 40 ms, scored by target hits; correct the Appendix boundary description to "online articulation-versus-rest control scored by target hits, not against speech timing". M06 can stay `ahead` (first demonstration) under the narrowed wording.

2. **major** - Text at fault: M12 "of 4 earlier speech decoders that selected channels or features from data (Appendix), 2 selected on the scored data and said so"; "only 1 of the 4 earlier selectors kept selection off the scored data"; table "Selection on the scored data, stated (2)"; Appendix "Prior 4"; slots.json M12 n = 4.
   Evidence: Pei et al. 2011 (J Neural Eng 8:046028; wiki pmc-3772685-vowelcons), an ECoG speech decoder that the target itself cites (§I, "Pei et al. proposed the discrimination of vowels and consonants"), ranked features per channel with MRMR and "submitted the best (35 or 40 ...) features at each location to a Naive Bayes classifier"; the ranking is described before the 10-fold cross-validation and its placement relative to the folds is not stated. It meets the M12 inclusion rule and is missing from the prior population. It is also the likely referent of the target's "instead of, for example, selecting the K-best parameters as in [ ]" (§II), so it is a direct ECoG precedent for data-selected per-channel multi-band features (supports "the features are standard" in M06).
   Fix: add Pei 2011 to the M12 prior population as "not stated" (5 prior: 2 on scored data stated, 1 separate screening run, 1 a priori, 1 not stated); update body, table count, Appendix and slots (n = 5, matched = 2); cite it in M06 next to Leuthardt as a K-best per-channel feature precedent; add it to References with DOI 10.1088/1741-2560/8/4/046028. Verdict `not_reported` is unchanged.

3. **minor** - Text at fault: Verdict "Stuart et al. 2022 report 94.1% ... on held-out sessions with balanced labels [3] [later], a stricter protocol"; M12 "Stuart et al. 2022 hold out whole sessions and balance labels".
   Evidence: Stuart is stricter on split and scores both classes, but its labels are fixed cue windows (0.5-1.5 s after cue "speaking", 2.0-3.0 s "not-speaking"; the transitions "were purposefully left unlabeled", §II.D), which removes the hardest onset/offset frames that the target scores; and Table III / §V.C report "the mean test fold accuracy for each participants' best performing model configuration, effectively the highest bar for each participant". So "a stricter protocol" overstates the contrast; Stuart also reports best configurations.
   Fix: "a stricter split that scores both classes, though with cue-window labels that leave transitions unscored (§II.D) and per-participant best configurations (§V.C)". Optionally add that the same group's later ECoG sensor-selection paper (ICARCV 2014, DOI 10.1109/ICARCV.2014.7064274) reports 98.2%, so the 94.1% "today" line is the best multi-participant held-out figure, not the highest number.

4. **minor** - Text at fault: "\"Optimal ... 8 Hz\" ... 95.25% at 8 Hz against 94.4% at 4 Hz (Table II, column M1) is a 0.85-point lead".
   Evidence: correct, but incomplete: in column M2 the order reverses (4 Hz 94.28 vs 8 Hz 93.88, Table II), so the optimum depends on the cluster count chosen with it.
   Fix: append "and in column M2 4 Hz leads (94.28 vs 93.88)".

5. **minor** - Missed internal inconsistency on the post-processing parameters.
   Evidence: §II defines T as the number of neighbouring probabilities concatenated for the post-processing classifier and L as the relabelling window; §IV.A first describes T as "the number of adjacent frames required to reclassify a label" and L as "the number of frames smoothed", then explains L = 2, T = 1 as "the fusion of the two preceding and two succeeding speech probabilities and the smoothing of decisions within a window of three frames", which assigns fusion to L and smoothing to T. Which setting produced 98.84% is therefore ambiguous.
   Fix: add one bullet under "Where the claims outrun the evidence" (or a question to the authors) citing §II versus §IV.A and Table IV.

6. **minor** - Text at fault: "The top band is 168-216 Hz (Fig. 5a)".
   Evidence: 168-216 Hz is the §IV.B text; the Fig. 5 caption says "high (168-208 Hz)".
   Fix: cite "§IV.B" for 168-216 Hz or write "168-208/216 Hz (Fig. 5a caption and §IV.B disagree)".

7. **minor** - Text at fault: M06 "no ECoG detector precedes it among 45 included detector studies with source text and 7 without (Appendix)".
   Evidence: "source text" is collection wording before the Appendix, and 45 + 7 is mostly later work; the deciding denominator at the target's time is 1 prior detector (Matthews 2012).
   Fix: "no earlier ECoG detector exists among the earlier neural detectors (1 of 1 is intracortical, Appendix)".

8. **minor** - Text at fault: Verdict "the score is a speech-window hit rate with no false-alarm rate (§III.D), and the band count, cluster set and smoothing behind 98.84% are each the best cell".
   Evidence: accurate to §III.D and Tables II and IV, but (a) it is the paper's stated definition, and the classifier comparison (SVM 95.25% vs MLP 92.90%, §III.D) may in fact be overall frame accuracy, which the review asks in its Questions; (b) the classifier itself was also picked as the best of five algorithms on the same scores (§III.D), a fourth best-of choice the review omits.
   Fix: "by the paper's own definition (§III.D)"; add "and the classifier, the best of five on the same scores (§III.D)" to the list of best-cell choices.

9. **minor** - Text at fault: M06 table State-of-the-art cell "Overt words, ECoG, 5 participants, held-out sessions, balanced labels: 94.1%".
   Evidence: the format allows a state-of-the-art cell only for the same task and condition; the task matches but the scorer differs (both-class window accuracy versus the target's speech-class hit rate).
   Fix: add "both classes scored; not the target's metric" to the cell, or replace with "–" and keep Stuart in the prose.

Count: 9 findings (2 major, 7 minor).
