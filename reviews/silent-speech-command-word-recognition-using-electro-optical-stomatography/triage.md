# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| H1 | applied | Neither audit had a whole-collection search with a recall sample for the claim "0 of 18 for word recognition from palatal optical distance". | Absence clause removed from the M05 section, the Appendix, extra.json and the M05 tally; the M05 section now says the design is shown once, without repetition. |
| H2 | applied | Hofe 2010, Sec. 3.1, 4.1, 4.3 and 7: one male speaker, 57 isolated words, whole-word HMMs trained with Viterbi, four-cycle jack-knife (three sets of five instances train each cycle), 98% word accuracy, auditory feedback available. Cheah 2016 tests connected digits; Wang 2012 is speaker-dependent with about four times the target's training data. | Verdict ("not supported", Hofe 2010 with its conditions); M05 State of the art now opens with Hofe 2010; claims bullet 3; refs.json (Hofe 2010 added); notes hf1-hf6. |
| H3 | applied | Hofe 2010, Sec. 4.3: four-cycle jack-knife. SLPAT 2014, Abstract: "Three English talkers ... mouthed (silently articulated) phrases"; Sec. 2: training and test data from the same speakers. | M12 audit (rotated folds 5 of 6; two or more speakers 4 of 6; both conditions 3), M12 text, Verdict, Appendix, slots (matched 5), extra.json; SLPAT 2014 added to refs; notes s1, s2. The "behind" verdict rests on the 3 studies that meet both conditions. |
| M1 | applied | Wrench and Richmond 2000, ref. 3: Soquet et al., Proc. ICPhS 1999. Cheah 2016 already recognized words from an intra-oral retainer under the palate. | "by 1999 (Soquet et al., in [n])"; "moves word recognition onto palatal optical distance"; Soquet dated 1999 in the Appendix and the audit; notes w3. |
| M2 | applied | The verdict rule gives "standard" because the departure from point tracking has no repetition, not because the design is old. | Verdict sentence 1; M05 slot note; M05 closing sentence. |
| M3 | applied | Wagner et al. 2022, Methods: antennas on both cheeks and the chin; 2 male speakers, 3 sessions over two days; leave-one-session-out. | M12 State of the art is the in-setting EOS figure (56.17% across speakers); the radar result is kept with its conditions, labelled as outside the setting; table cell, audit and extra.json updated. |
| M4 | applied | The 2020 figures exist here only as the summary in Wagner et al. 2022, which gives no sensor subset or classifier. | Table cells cite [8] via [9]; the 45-point gap was dropped; the M05 text notes what [9] does not give. |
| M5 | applied | Target Abstract: "Silent-speech recognition refers to the recognition of speech without any acoustic data"; Fig. 2: "audio track (reference only)". | Claims bullet 1 credits the authors' definition; Verdict and the M04 cell say audio is kept for reference; notes t50. |
| M6 | applied | The new M12 table carried chronology labels dated against a 2010 target. | M12 candidates re-dated against 2016-09 (prior before 2016-03; date unresolved for 2016 items with an unknown month and for the 2017 extended Cheah version); published M05 candidates left as published. |
| M7 | applied | 4 of the 15 point-tracking studies are known only from other papers' reference lists. | Text and table use 11 of 12 read priors (confirmed), with 15 of 18 including reference-list studies; slots matched 11 of 12; audit and extra.json updated. |
| L1 | applied | Target §3.1 cites [9] without saying how many coefficients it uses. | "the method the target cites (§3.1)". |
| L2 | applied | Birkholz 2012, Sec. 3: full sentence with both single-sensor conditions. | notes b2 quote. |
| L3 | applied | Target §1 cites the 60% as background; §4 gives no comparator. | Claims bullet 3. |
| L4 | applied | Wang 2012, Sec. 3.1 and Sec. 4: speaker-dependent, one session per speaker. | M12 closing sentence. |
| L5 | applied | Banned wording. | slots.json M13 note now reads "conceded by the authors". |
| L6 | applied | Gate output and a statement about our own process sat in published JSON. | verification_status keeps only the open item about the 2020 figures and a fact about the paper (52% is the caption value; no per-word accuracies in the text). |
| L7 | applied | The M05 audit records the 2013 optopalatography animation paper as excluded same-group work. | Appendix same-group sentence (given by year and topic). |

Counts: 17 applied, 0 rejected, 0 unverified.
