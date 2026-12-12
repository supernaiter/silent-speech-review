Evaluator: a language model separate from the writer

# Evaluation: Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition (doi-10.18653-v1-w15-5114)

Checked against: the target text (wiki source text, incl. Table 2, Sec. 1-4, reference list); Uraga and Hain 2006 (wiki source, Sec. 2-4, Tables 1-3); Newman et al. 2010 (wiki source, Sec. 3.1); Wrench and Richmond 2000 (wiki source); Canevari et al. 2013 Interspeech (wiki source) and the SPASR 2013 workshop paper (author PDF); Frankel and King, Eurospeech 2001 (CSTR PDF); Hahm and Wang, ICPhS 2015 (IPA proceedings PDF ICPHS0524); JSLHR 2016 Table 2 (wiki source); DOIs against the publishers' registry. Gates: check_review.py gives 0 FAIL, 0 WARN, body 6,830 characters.

## Findings

1. **Major. The group's concurrent ICPhS 2015 paper on the same corpus and the same five coils is left out, and it changes how the 1.7-3.0 point gains should be read.**
   Text at fault: Verdict "with articulation alone, the condition the title names, the DNN-HMM gains 3.04 and 1.72 points from that coil (Table 2)"; M05 "For continuous recognition the best subset evidence is still this paper's"; verdict.json `standing.today`; `verification_status.open_items` "Hahm and Wang, ICPhS 2015 ... has no source in the collection".
   Evidence: Hahm and Wang, "Silent speech recognition from articulatory movements using deep neural network", ICPhS 2015, Glasgow, 10-14 August 2015 (target ref [53]; openly available at internationalphoneticassociation.org/icphs-proceedings/ICPhS2015/Papers/ICPHS0524.pdf). It uses MOCHA-TIMIT, both speakers, EMA only, the same five coils {UL, LL, TT, TB, TD} ("10-dimensional x and y motion data obtained from UL, LL, TT, TB, and TD were used"), the same 5-fold jackknife with 92 test sentences, the same Table 1 setup (40 Hz filter, 1-6 hidden layers, phoneme bigram, Kaldi). Its results: female (FSEW0) 5-layer DNN-HMM 37.1% PER, GMM-HMM 41.5%; male (MSAK0) DNN-HMM 35.5%, GMM-HMM 40.9%. A two-sample t-test was used. The target reports the same five-coil configuration at 35.20% (female) and 34.74% (male) DNN, and 40.60% and 41.48% GMM (Table 2). The same group's own reports of the same configuration therefore differ by 1.9 points (female DNN), 0.8 (male DNN), 0.9 and 0.6 (GMM)<!--calc-->. That spread is the same size as the TB gains the review leans on (3.04 and 1.72), and the target's four-coil 38.24% is only 1.1 points above the concurrent five-coil 37.1%<!--calc-->. It also shows that the group ran significance tests a month earlier, which strengthens the point that Sec. 3.3's "did not significantly improve" has no test behind it.
   Fix: add the paper as a [concurrent] same-group reference; in the Verdict and the "Tongue blade" bullet, say that the group's own concurrent report of the identical five-coil set gives 37.1% / 35.5%, so differences of 1-3 points between coil sets fall within the spread between two reports of one configuration. Use it in `standing.basis`/`today` ("the group's concurrent report of the same five-coil setup gives 37.1% female"). Remove the open item; the paper is available.

2. **Minor. The standing basis claims a matched split and compares monophone with triphone results without saying so.**
   Text at fault: Verdict "level with the best earlier EMA-only result on the same speaker and five-fold split, 39.6% monophone and 36.2% triphone"; verdict.json `basis` "Same speaker, corpus, five-fold split and phone-bigram scoring".
   Evidence: Uraga and Hain say only "the complete fsew0 data set was split into five equally-sized subsets"; the fold assignment is not given, and whether their MOCHA bigram saw the test folds is not stated either. Wrench and Richmond 2000 used interleaved folds and trained the bigram on all 460 sentences. The target is monophone (Table 1), so the like-for-like prior number is 39.6% monophone. Against that, the target's four coils (38.24%) are 1.4 points lower and five coils (35.20%) 4.4 points lower, with fewer coils than Uraga's seven (42 dimensions)<!--calc-->. "Level" can stand, but only because of the spread in Finding 1, and the review should say so. I found no stronger prior EMA-only fsew0 phone result. Wrench and Richmond 2000 reach 55% accuracy with EMA+EPG+laryngograph. Frankel and King 2001 report 51% classification on real EMA with a 70/30 split. Canevari et al. 2013 (Interspeech and SPASR) combine acoustics with recovered or measured articulation and use msak0.
   Fix: "same speaker and five-fold protocol (fold assignment not stated in the 2006 paper); the like-for-like monophone figure is 39.6%". Add the spread from Finding 1 as the reason for "level".

3. **Minor. "Four coils cost 1-3 points" ignores the EMA-only row where four coils win.**
   Text at fault: Verdict "The data support \"four coils cost 1-3 points against five\""; `short` "the four-coil set loses 1.7-3.0 points".
   Evidence: In Table 2, the EMA-only differences are +1.44 (female GMM), +3.04 (female DNN), −0.60 (male GMM) and +1.72 (male DNN). The 1.40-point average over the four articulatory rows is correct, and so is the +0.61 over all eight (4.90/8). The "4 of 8 rows" count is also correct (+1.44, +3.04, +1.72, +0.08), but one of those rows is a 0.08-point difference.
   Fix: "with articulation alone, four coils cost 1.4-3.0 points in three of four rows (DNN 1.7-3.0) and gain 0.6 in the fourth"; in the "Definition" bullet, add "three of them by more than one point".

4. **Minor. The M05 state-of-the-art cell names the target itself.**
   Text at fault: table M05 "This paper (2015): five coils 35.20% and 34.74% PER, four coils 38.24% and 36.46%, DNN-HMM, EMA only".
   Evidence: The writer brief lists "target itself as SOTA" as a known defect. No later work compares subsets on this task, and the concurrent ICPhS paper (Finding 1) reports the same configuration at different values.
   Fix: use "–", or cite the concurrent same-configuration figures with their condition if the cell must carry a number.

5. **Minor. The location cited for the population claim is wrong, and part of the claim is an inference.**
   Text at fault: Verdict "Both talkers are healthy and read aloud, which leaves the laryngectomy and ALS users the paper addresses untested (Sec. 2.1)".
   Evidence: The paper names laryngectomy and ALS in Sec. 1, not Sec. 2.1. Sec. 2.1 says only that MOCHA-TIMIT has two British English speakers reading TIMIT sentences. "Healthy" is not stated.
   Fix: "Both talkers read aloud from the MOCHA-TIMIT corpus (Sec. 2.1), so the laryngectomy and ALS users the paper addresses (Sec. 1) are untested". Drop "healthy" or source it to the corpus.

6. **Minor. Process notes appear in the published JSON.**
   Text at fault: `verification_status.open_items` in <slug>.json and extra.json: "characterised from the target's Sec. 1 and Wang et al. 2014 Sec. 1"; "has no source in the collection".
   Evidence: The writer lessons ban process notes in JSON fields.
   Fix: delete both open items. The ICPhS item is resolved by Finding 1. Keep only "Full-set error rates are figure-only in the target", which describes the paper.

7. **Minor. One of the three subset-comparing priors is counted without being read.**
   Text at fault: Appendix "The group's 2013 conference report counts as a separate prior here, with its design taken from the target's Sec. 1 and [[6]]"; "sensor subsets compared by decoding accuracy 3".
   Evidence: The 2013 ICASSP paper (target ref [32]) is characterised only from secondary descriptions. The `standard` verdict rests on Newman et al. 2010, which was read and checked: same corpus, both speakers, 5 folds of 92 test utterances, cumulative back-to-front removal, 45% accuracy with all coils, 12% with the lower lip alone. So the verdict holds. The count of 3, however, partly rests on an unread work. Newman removes coils cumulatively and never tests TB removal with TT and TD kept, so the target's specific question is new even though the design is not.
   Fix: give the count as "2 read, plus the group's 2013 report as the target describes it (Sec. 1)", or count the 2013 report among the unresolved. Optionally add one clause that Newman's nested removal never isolates TB.

## Points checked without a finding

- The Newman precedent is confirmed, including the "seven of the eight coils" reading of the target's "first time" claim (Newman tests only the lower lip alone). The `standard` verdict for M05 is consistent with the rules: a minority design with a read prior on the same corpus, not a first, and no better matched result.
- The 12 of 15 count is a design count with a denominator (10 fixed sets + 2 whole-modality comparisons out of 15 classified; 7 unresolved), and matched=12/n=15 agree with the Appendix.
- Duplicate distinction: the JSLHR 2016 paper (received 2014-04, accepted 2015-08, issue 2016-02; [concurrent] is right) is the journal report of the isolated-unit classification study. The target is a separate experiment on MOCHA-TIMIT, and the review does not merge them or count JSLHR among the priors. The 96.88% vs 94.76% figures are word-classification accuracies from JSLHR Table 2, and 94.76% is marked significantly different there.
- Table 2 arithmetic: +0.61, 1.40, 8.0% and 4.7% relative are all correct. The velum wording ("substantial" in Sec. 3.2 vs "slightly" in the Abstract and Sec. 4) is confirmed.
- DOIs 10.18653/v1/W15-5114, 10.21437/Interspeech.2006-120, 10.21437/Interspeech.2014-47, 10.1044/2015_JSLHR-S-14-0112 and 10.1109/TASLP.2017.2758999 match their titles, venues and years.
- Body length is within limits, the text is English only, and no banned wording appears before the Appendix.

Count: 7 findings (1 major, 6 minor).
