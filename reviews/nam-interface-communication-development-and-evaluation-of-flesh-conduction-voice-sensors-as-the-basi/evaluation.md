Evaluator: a language model separate from the writer

# Evaluation: NAM Interface Communication (Nakajima, NAIST PhD thesis 2005)

Checked against: the thesis PDF and text in the wiki (papers/naist-phd2005-nakajima-nam-interface/source; Figs. 3.21, 3.22 and 3.24 rendered from pages 85-87), the target's reference list and publication list (pp. 137-143), the wiki texts of the Interspeech 2005 "Remodeling" paper, IEICE 2006 J89-D, the Takenae 2005 thesis, EUSIPCO 2004 (naist-4544), EURASIP 2007, Heracleous 2009/2010, Nagai 2009 and Babani 2011, the published Remodeling review (origin/main), the CiNii record of the July 2004 IPSJ report, and Crossref / JaLC for every DOI. check_review.py run by me: 0 FAIL, 0 WARN, body 6,987 characters.

Confirmed: 94.8% (OCWSS, pass 10) and 89.7% (stethoscopic, pass 9) are printed on Fig. 3.21, with 350 adaptation utterances, 128-class tree, Julius 3.4 and 24 test utterances; the stethoscopic curve ends near 88%; the 57% error cut is right (5.2 against about 12.1 errors per 100 words); the Sec. 3.7 text gives only "約5%"; Fig. 3.24 text says all three silicone builds beat the stethoscope with 400 sentences, and OCWSS is left out of Fig. 3.25 because of overflow; Takenae's thesis is dated 3 February 2005 and reports 90.5%; no later NAM dictation result above 93.9% in the wiki (EURASIP 2007, Heracleous 2009/2010 restate 93.9%; EUSIPCO 2004's 93.8% is normal speech through the NAM microphone, not murmur; Nagai 2009 and Babani 2011 are multi-speaker). All seven DOIs resolve to the stated titles; 10.34413/dr.00461 is the JaLC record of this thesis (issued 2005-03-24).

## Findings

1. **major. An earlier report by the same author, cited by the target but left out of the review, already presented the soft-silicone microphone and its recognition gain in July 2004.**
   Text at fault: "The medium itself appeared months earlier in a September 2004 report the thesis cites (Sec. 3.6.3)." / "the medium first appears in a September 2004 report by Takenae et al." / "Ahead on the result: this is the earliest report in the Appendix population that attributes a recognition gain to the sensor build under a fixed recipe".
   Evidence: target ref. [40] (and publication list, 研究会 1): Nakajima, Takenae, Kashioka, Shikano, Campbell, "NAM Interface Communication," IPSJ SIG technical report, vol. 2004, no. 74, pp. 33-40, July 2004 (CiNii dates it 2004-07-16; the thesis labels it SLP-52, CiNii files it under the HI series). Its abstract (CiNii) describes skin-attached NAM sensors that use soft silicone with flesh-like acoustic impedance, say they capture wider-band sound than the stethoscopic type, and report improved NAM recognition accuracy. The IEICE 2006 journal version and Takenae's thesis also cite it. July 2004 is before the review's own prior cutoff (2004-08). The Appendix decisions list refs. [11], [12], [13], [14], [41], [42], [55] and others, but not [40] or [39] (Maui workshop 2004). Ref. [42] (ASJ March 2004, "improvement of the sensing method") and patent application 2004-004163 (January 2004) are other possible earlier disclosures.
   Fix: decide [40] (and [39]) in the M05 population. Either treat the July 2004 report as an earlier version of the same comparison (then first public moves to July 2004, the time windows shift, and the standing compares against priors before January 2004), or count it as a same-author prior that already had the soft-silicone build and a recognition gain. Then re-decide M05: the "earliest report" and "first appears in September 2004" sentences must go. "Ahead" can stand only if it is re-argued on the matched-recipe gain against the stethoscopic priors with the July 2004 report labelled as an earlier version. Otherwise the verdict is standard, as the published Remodeling review ruled for the same comparison. Replace "September 2004" with "July 2004 at the latest (ref. [40])" wherever it appears, including the third Question.

2. **major. The first Verdict sentence calls 94.8% "still the highest figure on this task" today, which the review itself takes back.**
   Text at fault: "today it is still the highest figure on this task, above the 93.9% of a [later] same-laboratory study [3]" (Verdict, M05 State of the art, the table cell, verdict.json `today`) against "The gain survives; the level does not." (claims section).
   Evidence: 94.8% is one unrepeated run on 24 sentences. With the same build (OCWSS) and 400 sentences, Fig. 3.24 shows a peak of about 93% and about 92.5% at pass 10 (estimated from the bars: 60-100 axis, 2-point grid). Both later versions drop the 350-sentence run. 93.9% [3] is within about one point, on 48 test utterances.
   Fix: say that 94.8% is the highest reported value but rests on one unrepeated 24-sentence run, and that the same build's repeated runs (about 93%) are level with the later 93.9%. Phrase `today` the same way.

3. **minor. The headline-level argument uses the wrong figure: Fig. 3.22 is a different build.**
   Text at fault: "the thesis's own 400-sentence runs peak at about 93% (Fig. 3.22)" and "More data giving lower accuracy points to run or recording differences" (Verdict, claims section).
   Evidence: Fig. 3.22 is the OCMSS build. The 94.8% is OCWSS. Comparing them is a build difference, not a data-amount effect. The matched comparison is the OCWSS bar in Fig. 3.24 (400 sentences, Julius 3.4.2): peak about 93%. Both figures also changed the decoder version (3.4.2 against 3.4, Sec. 3.7).
   Fix: cite Fig. 3.24 (OCWSS) for the 400-sentence level and keep Fig. 3.22 only as a second build. Name the Julius version change as a further difference.

4. **minor. The "beyond run spread" test is thin and mixes conditions.**
   Text at fault: "more than the 3.3-point spread between published stethoscopic results under this recipe".
   Evidence: the 3.3 points is 90.3% (Interspeech 2004, 710 utterances, 4 passes) against about 87% (the later Remodeling paper, 400 sentences). That is a spread across data amounts and papers, not a run-to-run spread. The 5.1 points compares the silicone pass-10 value with the stethoscopic peak at pass 9. At pass 9 the silicone curve is about 93.9%, a gap of about 4.1 points, only about 0.8 above the 3.3. The more convincing repetition is Fig. 3.24, where all three builds lead by roughly 3-6 points at most passes, and the later same-laboratory 93.9% against 88.9% [3], although that is later.
   Fix: describe the 3.3 points as the spread across published stethoscopic results with different data amounts. Rest "ahead" mainly on the consistent lead in Fig. 3.24 and in [4], and mark the read-off values as estimates.

5. **minor. "About five words" uses a word count that the review then asks the authors for.**
   Text at fault: "a lead of about five words <!--calc-->" against the Question "How many words do the 24 test sentences contain?"
   Evidence: about 360 words can be worked out from the ICASSP 2003 error rates (0.28% insertions, 1.67% deletions, 4.72% substitutions match 1, 6 and 17 of about 360). But 94.8% is not a multiple of 1/360 (19 errors would give 94.7%), so the thesis test set may not be the same 24 sentences.
   Fix: state the basis (about 360 words, worked out from the 2003 error breakdown), or drop the word count. Rephrase the Question to ask whether the 24 test sentences are those of the 2003 test.

6. **minor. The noise claim is overstated in the Verdict.**
   Text at fault: "The abstract's noise-robustness claim has no recognition test of the new sensor in noise behind it."
   Evidence: Sec. 3.6.3 cites Takenae et al. [55] for a simultaneous-recording recognition test in which the soft-silicone microphone beat a close-talking microphone at 60-70 dBA. The thesis has no such test of its own, which the claims section says correctly.
   Fix: "no recognition test of its own in noise; it relies on a cited same-laboratory test (Sec. 3.6.3)."

7. **minor. The duplicate boundary with the published Remodeling review is not resolved, and the two reviews now contradict each other.**
   Text at fault: ref. [4] note "Conference version of the thesis's soft-silicone comparison", and the M05 "ahead" verdict.
   Evidence: the published Remodeling review rules M05 standard because soft silicone was "described in a February 2005 thesis" (Takenae). It says its paper's value is "a measurement of the change against the old build ... which the thesis does not report", and that today's best is 93.9%. This thesis does report that comparison (Figs. 3.21, 3.24) and claims 94.8% today. The two reviews give the same comparison different verdicts and different "today" figures. Finding 1 may move both.
   Fix: in this review, state in one sentence that Ch. 3 and [4] report one comparison, and that this review judges the thesis as its first public version. Flag the Remodeling review for a standing and wording update. That is outside this review's files, so the note is for the caller.

8. **minor. Reference entry 5 has no page range.**
   Text at fault: "*IEICE Transactions on Information and Systems (Japanese Edition)*, 2006, J89-D(8)."
   Evidence: the wiki text header reads "電子情報通信学会論文誌 D Vol.J89-D No.8 pp.1802-1810 (2006)". The journal is IEICE Trans. D (Japanese Edition), August 2006.
   Fix: add "pp. 1802-1810" and the month, in the .md and the .bib.

9. **minor. The Appendix does not decide every candidate.**
   Text at fault: Appendix, "plus 10 works from the target's reference list with no record in the collection, decided on the target's description".
   Evidence: EURASIP 2007 (eurasip2007-heracleous-tissue-conductive, "Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor") is in the wiki, reports silicon NAM 93.9% against stethoscope 88.9% (350/48), and is absent from the audit rows. It changes no number but should be merged with [3]. Refs. [39] and [40] are also undecided (see finding 1).
   Fix: add these decisions and update the counts.

Gate-only citations: none found. Each of [2]-[9] supports a specific number, a dating or the reprinted-table point. Labels: [3] and [4] are later (September 2005, seven months after first public). [9] is concurrent only through its Japanese September 2004 version, as the entry says. Format: English only, no pipeline words before the Appendix, M12 section absent, state-of-the-art cells "–" except M05.

Count: 9 findings (2 major, 7 minor).
