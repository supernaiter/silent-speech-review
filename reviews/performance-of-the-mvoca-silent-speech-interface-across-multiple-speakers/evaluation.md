Evaluator: a language model separate from the writer

Evaluation of performance-of-the-mvoca-silent-speech-interface-across-multiple-speakers (2026-12-12). Target text checked: papers/isca-hofe13_interspeech/source/text.txt (Interspeech 2013, 1140-1143, DOI 10.21437/Interspeech.2013-311; the target's own first page). Comparators checked in their source files: Wang 2012 (isca-wang12e-wholeword), Toth 2005, Gonzalez 2014 (isca-gonzalez14_interspeech), Gonzalez 2017 (doi-10.1109-taslp-2017-2757263), Wrench 2000, Uraga 2006, Demange 2011, Molina 2011, Kim et al. 2017 (doi-10.1109-taslp-2017-2758999). Published reviews read from origin/main (de206d1): Hofe 2010, Wang 2012, Gonzalez 2016 (CSL) and Gonzalez 2016 (Interspeech). There is no published review of the 2011 MVOCA paper (Hofe et al. 2011, synthesis parameter generation). The two 2016 PMA synthesis reviews cite it. The target review leaves it out as a synthesis decoder, which matches both of those reviews. check_review.py: 0 FAIL, 0 WARN, body 6,716 characters. There is no linkedin.txt in the work dir, which is correct for a paper that is not on arXiv. All 12 DOIs resolve to the cited titles.

Verified as correct: Table 2 values (90.97/82.72/84.91 WordRec), 710/568 utterances, the 15.8% b/p and 20.0% b/m rates, M2 b/p p=0.07, the quotes from §4 and §5, and the 12.3% four-pair mean (15.8+3.8+17.7+11.9)/4. Hofe 2010 98.7% on 57 words for one speaker matches the published Hofe 2010 review. Wang 2012 93.71% over ten speakers on 25 words is in the source. Toth 2005 Table 1 (msak0) gives unvoiced 0.203 (EMA) against 0.683 (MFCC). Gonzalez 2014 gives SKL 0.20 (PMA) against 0.90 (MFCC). Gonzalez 2017 gives 74.81 ± 4.54% words correct over 6 subjects (4 men, 2 women). The standing "no shared measure" is defensible: the 71-word set was new, and no later study reports it.

## Findings

1. **Major. The M12 population includes two recognizers whose test-time input is acoustic, so "4 of 7" is wrong.**
   - Text at fault: Verdict, "4 of 7 classified earlier magnetic-articulator recognizers already tested two or more speakers, one of them ten (Appendix)". M12 Usual approach, "4 of those tested two or more speakers ... three [[8]] ... two with the second speaker held out [[9]]". Table "Two or more speakers, speaker-dependent (4)". Appendix tally. slots.json M12 n=7, matched=4.
   - Evidence: The inclusion rule excludes "acoustic-input recognizers". Demange & Ouni 2011 [8] recover "the phone string from an acoustic speech signal using the acoustic-articulatory memory" (§1-2). The same section says "We do not extend the acoustic feature with any explicit articulatory measurements". Its articulatory data are therefore in the memory, not in the test input. Molina et al. 2011 [9] report phonetic recognition by "augmenting the conventional MFCC features with the articulatory stroke features" (abstract). Its articulatory-only result is the critical/dummy stroke classification at 88%, which is not speech recognition. Wrench & Richmond 2000 [7] record two speakers, but report the articulatory-only result for fsew0 only (55%, Fig. 2). For msak0 they show only the acoustic+articulatory combination (Fig. 4).
   - Effect: Once [8] and [9] are removed, the classified prior population is 2 of 5 with two or more speakers (Wrench 2, Wang 10) and 3 of 5 with one speaker (Uraga, Hofe 2010, Hofe 2013 SC). The usual approach becomes one speaker. The M05 voicing counts (denominator 9; "5 did not address it") also change. The velum citation [8] is weakened because [8] is acoustic-input.
   - Fix:
     - Re-classify [8] and [9] as excluded (acoustic input at test).
     - Recount M12 and M05 with the new denominators, and update the Verdict, the M12 Usual approach, the table, slots.json (n, matched, field) and the Appendix.
     - Write "one speaker in 3 of 5 classified; two or more in 2 of 5 (Wrench 2, articulatory-only result for one; Wang 10)".
     - The M12 verdict can stay standard, because Wang 2012 with ten speakers is a prior. Rest it on Wang 2012, not on a majority count.

2. **Major. The prior population drops magnetic recognizers that published reviews already count.**
   - Text at fault: Appendix, "Prior recognizers: 9 unique, 7 in the collection and 2 from the target's reference list". Also "7 state their speaker count".
   - Evidence: The published Wang 2012 review (origin/main) counts these in its prior articulator-sensor recognizer population:
     - Fagan et al. 2008, Med. Eng. Phys. 30(4):419-425, a magnet recognizer with DTW, online 2007-06.
     - Wang et al. 2009 (ICSPCS, EMA vowel recognition).
     - Wang et al. 2010 (ICSPCS, vowels from continuous EMA).
     - Wang et al. ICASSP 2012, sentence recognition from EMA, 2012-03, which is prior to the target's 2013-02 cutoff.

     The published Gonzalez 2016 (CSL) review lists Fagan 2008 among the PMA recognizers. writer_lessons: "Do not drop known studies listed in published tables just because no source text exists; count them as having no source text." Gilbert et al. 2010 states its speaker count. It is unclassified only because no source is held, so "7 state their speaker count" misdescribes it.
   - Fix:
     - Add Fagan 2008, Wang 2009, Wang 2010 and Wang ICASSP 2012 to the prior population, each with an include/exclude decision.
     - Classify their speaker counts from the abstracts or the passages, or list them as having no source text.
     - Rewrite "7 state their speaker count" as "7 classified; 2 (or more) without source text".
     - Carry the new denominators into the M12 and M05 counts together with finding 1.

3. **Major. The state of the art for M12, and the standing "today", miss a stronger later magnetic recognizer in the collection.**
   - Text at fault: M12 State of the art, "No later study reports recognition on this vocabulary; on the same sensor the largest later set is six speakers ... 74.81% words correct". verdict.json standing.today.
   - Evidence: The review's setting is "magnetically sensed articulators, EMA or PMA", and it uses Wang 2012 (EMA) as the prior anchor. Kim, Cao, Gao and Wang 2017, IEEE/ACM TASLP (doi-10.1109-taslp-2017-2758999, in the collection), collected "a silent speech data set ... using an electromagnetic articulograph (EMA) from twelve healthy and two laryngectomized English speakers". It reports speaker-independent recognition (PER, Tables II-III). This is the current state of the art for multi-speaker magnetic-articulator recognition. It also speaks directly to the review's point that laryngectomees cannot supply the training data. Restricting "today" to the PMA sensor is inconsistent with the review's own setting. The 74.81% value is also a synthesis listening score, not recognition.
   - Fix: Name Kim et al. 2017 [later] in the M12 State of the art line and in standing.today, with its speaker count, its speaker-independent condition, silent speech and its best PER read from Table II/III. Keep Gonzalez 2017 only as the largest later PMA set.

4. **Minor. The Wang 2012 anchor is stated without the condition that decides it.**
   - Text at fault: Verdict, "EMA 93.71% over ten speakers on 25 words". standing.prior_best. The M12 State of the art line, "ten speakers at 93.71% with EMA, one session each".
   - Evidence: Wang 2012 §4 reports 93.71% as "The classification (training) accuracy", on pre-segmented words. Its headline task is word spotting in unsegmented sequences (1.93 of 25 missed, 8.08 false positives). The published Wang 2012 review states that the speaking mode is never given. The standing task here says "overt speech".
   - Fix: Write "EMA, 93.71% classification of pre-segmented words (reported as training accuracy), ten speakers, 25 words, speaking mode not stated [3]". Drop "overt speech" from the standing task, or note that the anchor's speaking mode is unknown.

5. **Minor. The same-sensor prior anchor omits its condition and the journal value.**
   - Text at fault: "the same sensor had given 98.7% on 57 words for one speaker [[2]]".
   - Evidence: The published Hofe 2010 review gives 98.7% as the best of four feature sets (SensorDex), with pooled and re-split sessions and audio endpoints. The journal version, Hofe et al. 2013, Speech Communication, which is a prior here (cited as [10]), reports 98.80% against 99.70% audio on the same 57 words. The published review cites that value.
   - Fix: Add "best of four feature sets, endpointed, one speaker". Optionally cite [10] at 98.80%.

6. **Minor. The Toth 2005 evidence is reported more narrowly and more strongly than the source supports.**
   - Text at fault: "f-score 0.203 against 0.683 for audio on one EMA speaker in 2005 [[5]]". Also "frame-level evidence before and after points the other way".
   - Evidence: Toth Table 3 gives a second speaker, fsew0: 0.356 (EMA) against 0.645 (MFCC). Toth predicts phonetic features at phone centres from static positions with CART. The class is "unvoiced" against all phones, including vowels. It is not minimal-pair discrimination and uses no dynamics, which is exactly the gap Gonzalez 2014 names. Toth itself attributes the result to the larynx not being "treated as an articulator in these experiments".
   - Fix: Write "0.203 and 0.356 against 0.683 and 0.645 for audio, two MOCHA speakers, phone-centre prediction from static EMA positions [5]". Say that this differs from the target's pair test.

7. **Minor. The review says Gonzalez 2014 "states that it contradicts this paper", which overstates it.**
   - Text at fault: That phrase in the M05 State of the art line. Also the Verdict clause "which credits the word-level result to modelling 'temporal dynamics and duration'".
   - Evidence: Gonzalez 2014 writes "Contrary to our previous work [3, 4] ..." and calls it an "apparent contradiction". It gives two explanations: HMM modelling of "temporal dynamics and duration", and coarticulation at phone boundaries, which HMMs represent better than KDE.
   - Fix: Quote "apparent contradiction", and name both explanations. Duration remains the review's own untested alternative.

8. **Minor. The review presents its own inference about the "about 90%" figure as fact.**
   - Text at fault: "The paper's 'about 90%' correct voicing (§4) is the complement of pair rates computed after discarding other errors (§3.2)".
   - Evidence: §4 states only "Overall, the voiced or unvoiced phone was correctly identified in about 90% of the cases". It does not say how this was computed. The equivalence is the reviewer's inference. 100 − 12.3 = 87.7 is consistent with it, but the paper does not state it.
   - Fix: Write "appears to be the complement of the Table 3 pair rates (mean 12.3%, so 87.7% correct)<!--calc-->". Ask the authors how it was computed.

9. **Minor. The 74.81% is the whispered-excitation system, a fact relevant to the voicing argument.**
   - Text at fault: "scored for synthesis at 74.81% words correct [[4]]" in the Verdict and in M12.
   - Evidence: Gonzalez 2017 Table II gives 74.81 ± 4.54 for the RNN with whispered excitation, that is, with no voicing. Variants with predicted F0 and voicing score 67.07-69.48. The published Gonzalez 2016 CSL review uses the same contrast (74.81% against 67.69%, not significant).
   - Fix: Write "74.81% words correct with whispered (unvoiced) excitation". In M05, note that the group's own later best output dropped predicted voicing. This is consistent with the published reviews.

10. **Minor. The M05 table row counts something different from its section.**
    - Text at fault: Table M05, "EMA coils (6)". slots.json M05 n=9, matched=6, verdict standard.
    - Evidence: The M05 section is about the voicing source. The cell counts sensor type, and on that count the target (PMA) departs from the usual design. The denominator also changes under findings 1 and 2.
    - Fix: Give the voicing-source count as the usual approach ("no laryngeal sensor, voicing not addressed, n of N"), or state that PMA follows the group's own lineage [2]. Recount the denominator.

11. **Minor. The speaker drops are not tied to their speakers.**
    - Text at fault: "The two new speakers lose 6.06 and 8.25 points against M1".
    - Evidence: Table 2 gives M2 90.97 − 82.72 = 8.25 and M3 90.97 − 84.91 = 6.06.
    - Fix: Write "M2 loses 8.25 and M3 6.06 points". Note that the paper links M2's drop partly to 568 against 710 utterances (§3.1).

12. **Minor. Reference [11] (Uraga & Hain 2006) has no pages.**
    - Evidence: The paper prints page 353 (Interspeech 2006, 353-356). The published Wang 2012 review gives 353-356.
    - Fix: Add the pages to refs.json and the bib.

Count: 12 findings (3 major, 9 minor).
