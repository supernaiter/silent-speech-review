Evaluator: a language model separate from the writer

# Evaluation: whole-word-recognition-from-articulatory-movements-for-silent-speech-interfaces

Target: isca-wang12e-wholeword (the same as isca-wang12e_interspeech), Interspeech 2012, 1327-1330, doi:10.21437/Interspeech.2012-318. The wiki text is the published ISCA version: the page header carries the DOI and the page numbers 1327-1330. Version check passed.

Checked against the target text: 1.93 misses (σ=1.01); 8.08 false positives (σ=4.45); 93.71% SVM against 92.69% DTW; 0.5 ms against 1287.5 ms; 786 ms latency on a 3.1 GHz PC; 370-608 ms words; 600 ms baseline; one threshold of 0.20; 100 ms tolerance; ten female speakers; y and z only; jaw sensors recorded and unused. All are correct, and the quotes from §1, §3.1 and §4 match. Arithmetic: 1.93/25 = 7.7%; (1.93+8.08)/25 = 40.0%; 8.08/23.07 = 0.35. All correct. The paper defines false positives as "words identified when there was no word", so counting them as insertions is valid. Checked comparators: Hofe 2010 (Table 3), Cai 2011 (Table 4 and the RTF table), Wang 2014 (Abstract and Table 1), and the Fagan 2008 and Gilbert 2010 abstracts. I also checked, outside the wiki, Wang et al. SLPAT 2013 (ACL Anthology W13-3919) and the abstracts of Wang et al. ICSPCS 2009 and 2010. All ten DOIs in the reference list resolve to the stated titles, venues and years.

## Findings

1. **Major. The standing "today" is wrong: a later study does report the measure, on the same protocol.** Text at fault: "no later study reports the measure" (Verdict); verdict.json `standing.today` "No later study reports the measure"; and the M06 audit note "no later study in the setting reports word detection on unsegmented sequences of isolated words".
   Evidence: Wang, Balasubramanian, Mojica de La Vega, Green, Samal, Prabhakaran, "Word Recognition from Continuous Articulatory Movement Time-series Data using Symbolic Representations", SLPAT 2013 (ACL Anthology W13-3919, 2013-08, [later], same group).
   - Its protocol is the same: one of the four 25-word PB lists repeated in sequences, leave-one-sequence-out within each speaker, and a sliding-window SVM spotter. It has 11 speakers and 5,900 samples, which extends the target's 10 speakers and 5,500 samples.
   - Its result (§4.2): it "failed to recognize 1.96 words (SD = 0.88) and generated 3.04 (SD = 1.95) false positives in a sequence of twenty-five words", with online recognition accuracy of 80.00% (SD = 10.95%) and 302 ms latency.
   - Its Table 1 sets "The Original Algorithm" (the target) beside it: missing words 1.93 against 1.96; false positives 8.08 against 3.04 (p < 0.001); online recognition accuracy 60.00% against 80.00% (p < 0.001).
   The appendix lists "wang2013c (SLPAT 2013)" as [later] but never uses it.
   Fix: in the Verdict, `standing.today` and the M12 State-of-the-art line, write that the group's 2013 follow-up on the same protocol (11 speakers) cut false positives from 8.08 to 3.04 per 25 words at a similar miss rate (1.96), for 80.00% online accuracy against 60.00% for the target's algorithm. Add the reference: doi:10.18653/v1/W13-3919 if Crossref confirms it, otherwise the anthology URL. Keep the 2014 live phrase test as a secondary later result.

2. **Major. The 40% error figure is presented as the review's own finding, but the authors gave it themselves.** Text at fault: "The evaluation (M12) does not support the "high accuracy" conclusion (§4): with false positives counted as insertions, the paper's numbers give 40% word errors" (Verdict). Also: "with the false positives added as insertions, errors reach 40%" (M12).
   Evidence: the same group's 2013 paper scores the target's algorithm at 60.00% online recognition accuracy, which is (25 − 1.93 − 8.08)/25. It also says of the target: "Although the results were promising (missing only 1.93 words on a sequence with twenty-five words), false positives caused a relatively low overall accuracy" (§1). The rules ask the review to credit the authors' own caveats and not to present them as its own findings. The arithmetic itself is correct.
   Fix: keep the calc, but credit it. For example: "The authors' own follow-up scores this algorithm at 60.00% online accuracy once false positives count as errors, and attributes the 'relatively low overall accuracy' to them [new ref]; the 2012 paper's 'high accuracy' (§4) rests on misses alone." The M12 conclusion that fails still stands, so the M12 section is still warranted.

3. **Major. Same-group prior designs are missing or misdescribed, which weakens the M06 novelty sentence and the population count.** Text at fault:
   - "New here is its use on isolated words with no grammar" (M06).
   - "from the target's reference list, with designs from their abstracts: [[8]], [[9]], and Wang et al. 2009 (EMA vowels, recognizer unresolved)" (Appendix).
   - "Prior population: 7 unique studies".

   Evidence:
   - (a) Wang, Green, Samal, Carrell, "Vowel recognition from continuous articulatory movements for speaker-dependent applications", ICSPCS 2010, doi:10.1109/ICSPCS.2010.5709716 (2010-12, prior, same group), is not in the population. Its abstract says it "recognizes vowels from continuous input stream of tongue and lip movements and plays the corresponding sound samples in near real-time". That is the same pipeline: EMA tongue and lip streams, recognition without segmentation, then playback of stored audio. It ran on vowels instead of words.
   - (b) The target's reference list has no Wang et al. 2009. It is Wang, Samal, Green, Carrell, ICSPCS 2009, doi:10.1109/ICSPCS.2009.5306418. Its recognizer can be resolved from its abstract: neural network, SVM and decision tree on "time-normalized and sampled to fixed-width vectors". That is the direct-mapping SVM of the target's §2.1, so it should not be listed as "unresolved".

   The M06 verdict `standard` is right and gets stronger. However, the claim of what is new should state that the group had already run recognition with playback on continuous EMA streams in 2010 (vowels) and 2012 (sentences, [concurrent]). The rules require counting the authors' own earlier designs as priors.
   Fix:
   - Add ICSPCS 2010 as a prior, which gives 8 unique studies. Re-tally M06: HMM 3 of 8, and fixed-length vector classifiers (SVM/NN/DT) 2 of 8 (2009 and 2010).
   - Correct the provenance of Wang 2009 ("from the group's earlier work", not from the target's reference list) and resolve its recognizer.
   - Reword the M06 sentence, for example: "New here is the step from vowels [ICSPCS 2010] and known sentences [[7]] to a 25-word list with no grammar."

4. **Minor. The M04 evidence could be stronger: the same protocol is described elsewhere as spoken aloud.** Text at fault: "The speaking mode is never stated, so the data do not show silent speech recognition (§3.1)." The `not_reported` verdict is correct for the target itself: §3.1 says only "when a subject was talking", and §3.2 justifies dropping x with "normal speech production".
   However, the group's 2013 follow-up on the same word lists and protocol says participants produced "the word sequences at their habitually comfortable speaking rate and loudness" and segmented them from "synchronously recorded" audio. The group's later JSLHR paper (doi:10.1044/2015_JSLHR-S-14-0112) says the same about vocal intensity.
   Fix: keep `not_reported`, and add one sentence of inference: "the group's follow-up on the same lists records them at habitual loudness [new ref], so the data are most likely vocalized." Also point out the hint in §3.2 ("normal speech production").

5. **Minor. The `short` text misstates what the paper reports.** Text at fault: "8.08 false alarms per 25 words go uncounted" (verdict.json `short`). §4 reports the 8.08, and the body says "§4 reports both numbers honestly". The false positives are left out of the Abstract and of the accuracy claim; they are not uncounted.
   Fix: "...but the 8.08 false alarms per 25 words are left out of the Abstract and the accuracy claim, and the speaking mode is never stated."

6. **Minor. The Hofe 98.7% figure is the best of four feature sets.** Text at fault: "98.7% on 57 words for one speaker [[2]]" (Verdict, standing.prior_best). Hofe 2010 Table 3 gives 88.5% (static), 96.8% (+Δ), 96.8% (+ΔΔ) and 98.7% (Δ only). The best condition was picked on the same jack-knife folds, and the speech was voiced, with an MFCC reference from simultaneous audio. Fagan 2008, the only prior that used mouthed words, reports 97% on a small vocabulary (abstract).
   Fix: write "98.7% (best of four feature sets; 88.5-96.8% for the others)". In the standing basis, also name Fagan 2008 (97%, mouthed words, abstract) and Gilbert 2010 (over 90% on 57 words, abstract).
   The "no shared measure" label for the headline is defensible: no prior scored unsegmented sequences of isolated words. The pre-segmented 93.71% comparison is correctly marked as not like-for-like.

7. **Minor. A caveat the authors stated themselves is presented as the review's own.** Text at fault: "the threshold is "obtained empirically from training data" with no stated procedure (§2.2)". §5 says: "First, an automated approach to determine the optimal parameters (e.g., candidate thresholds) in online recognition can be developed." §2.2 also says: "Each word has its own threshold in design [2], but in the early stage of this work, a single threshold 0.20 was used for all words."
   Fix: add "which the authors list as future work (§5)". The same applies to the question for the authors about the threshold.

8. **Minor. The body exceeds the length cap.** The body before the Appendix is 7,354 characters (7,081 from "## Verdict"), and the cap is 7,000. Findings 1-3 add text.
   Fix: shorten the M06 State-of-the-art paragraph about Cai (the Verdict already cites [[6]]), and merge the two Verdict clauses about the ICASSP source.

9. **Minor. The Uraga reference is incomplete.** Text at fault: reference 5, "*Proc. Interspeech 2006*, 2006." It has no pages and no note that the target cites it. The target's [9] gives pages 353-356 and cites Uraga in §1.
   Fix: add "353-356" and "cited by the target".

## Check summary

- Standing: the label "no shared measure" at publication is acceptable. The "today" part is wrong (Finding 1).
- M06 `standard`: correct. Wrench 2000 and Uraga 2006 are rightly prior unsegmented HMM decoders of articulatory recordings, although they are phone recognizers on voiced MOCHA sentences, and Wrench 2000 also uses a laryngograph. Cai 2011 is correctly a cross-signal prior: silent TIMIT sentences, 86.07% word accuracy, RTF 0.58, one speaker. The ICASSP 2012 paper is correctly labelled [concurrent]. Same-group priors are missing (Finding 3).
- M12 calc: correct. False positives are pure insertions by the paper's own definition. Credit is owed to the authors' 2013 follow-up (Finding 2).
- M04 `not_reported`: correct for the target text. A later source makes vocalized speech very likely (Finding 4).
- No `ahead` or `behind` verdicts. No banned wording before the Appendix. Citations are correct.

Count: 9 findings (3 major, 6 minor).
