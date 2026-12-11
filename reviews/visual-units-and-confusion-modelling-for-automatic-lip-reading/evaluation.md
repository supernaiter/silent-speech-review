Evaluator: a language model separate from the writer

# Evaluation: Visual Units and Confusion Modelling for Automatic Lip-reading (doi-10.1016-j.imavis.2016.03.003)

Sources checked: the target accepted manuscript (wiki imavis-58310-visunits, source text; received 26 June 2015, revised 20 January 2016, accepted 3 March 2016; the Crossref record was created 2016-04-03); Thangthai et al., FAAVSP 2015 (isca-thangthai15b_avsp, Sec. 4 and Table 1); Howell et al., AVSP 2013 (isca-howell13_avsp, Sec. 5 and Table 1); Bear et al., FAAVSP 2015 (isca-bear15_avsp); Thangthai and Harvey, Interspeech 2017 (isca-thangthai17_interspeech, Table 1 and Sec. 1); D. Howell, "Confusion Modelling for Lip-Reading", PhD thesis, University of East Anglia, dated May 2015 (UEA eprint 53395, https://ueaeprints.uea.ac.uk/id/eprint/53395/1/D_Howell_Thesis.pdf); the topic audits, notes.json and slots.json; Crossref and arXiv for the DOIs and arXiv ids. Gate run: check_review.py gives 0 FAIL, 0 WARN, body 6,869 characters.

## Verified as correct

- 84.67% (CD-DNN-HMM, HiLDA, trigram LM) and 77.49% (CD-DNN, AAM) are in Thangthai 2015, Table 1. The study uses the same corpus: RM-3000, one male talker, about 1,000 words. It uses ten-fold cross-validation with 2400/300/300 utterances per fold, and this target's Table 5 uses 8/1/1 folds of 300 sentences. The paper is from the same group (Cox and Theobald are co-authors). Its first public date is 11-13 September 2015. Measured against the article's first public date (about 3 April 2016), that is 6.7 months earlier, so it is just outside the six-month window and the "prior" label is right. The arithmetic is also right: 84.67 - 76.14 = 8.53, and 77.49 - 76.14 = 1.35.
- The Interspeech 2017 paper lists RM-3000 best = 84.67 [5] in Table 1, and no later RM-3000 word-recognition result in the collection is higher. The RM-3000 hits found in the collection are surveys, database descriptions, or Websdale 2017, which reports speech-enhancement metrics.
- Rows A, B, C, D and G of Table 4 match AVSP 2013 Table 1 to rounding, standard deviations included: 59.95 (4.19), 20.16 (1.43), 35.36 (2.27), 21.42 (3.30) and 49.70 (1.60). Row E (46.1) and row H (52.9) are not in the 2013 paper. The target's reference list does not cite Howell et al. 2013.
- The Table 5 figures all check: 20,500 to 20,477; 2,308 to 2,363; 3,306 to 3,274; 763 to 596; total 26,114 against 26,710, where 26,710 = 26,114 + 596; and 75.58 to 76.14. The text says 0.58 and the table gives 0.56. The quotes "optimised to give the best results", "this explanation is wrong", 92% and about 98% are all in Sec. 4.1/4.1.1. "most of this gain seems to have come from reducing the number of inserted words" is in Sec. 7.1, and so is McNemar p < 0.001. The citation "speaker-independent results on a 1000 word connected speech task" is in Sec. 2, although Thangthai 2015 is single-speaker.
- 33.32 and 47.48 (HTK, AAM) are in Thangthai 2015, Table 1. 66.3 is in Sec. 7. The gaps of 32.98 and 28.10 are correct.
- 1 of 134 (M06): of the 31 collection texts that contain "confusion model", the only earlier lip-reading decoder with a learned confusion model at decoding is Howell 2013. Thangthai 2015 and Bear 2015 match only through a reference to the Howell thesis. 1 of 134 (M08): Bear 2015 is a word-recognition comparison of phoneme and viseme classifiers (abstract; 12 LiLiR talkers of RM sentences), and Hassanat 2014 compares visemes with whole words. The counts hold for the stated population.
- The DOIs and arXiv ids match their titles: 10.21437/Interspeech.2017-106, 10.21437/Interspeech.2015-203, 10.1155/2009/308340, arXiv 1710.01142 and arXiv 1805.02924. There is no Japanese, no pipeline vocabulary before the Appendix, and no slot codes in `short`. No M12 section is present.

## Findings

1. **Major. The author's PhD thesis (May 2015) is missing, and it changes both the standing and the novelty statements.** Text at fault (Verdict): "trails the 84.67% that a same-group context-dependent DNN-HMM reported on the same corpus and fold scheme seven months earlier". Text at fault (M06): "New are the bigram confusion model (52.9%, still 7 points below the plain HMM, Sec. 6) and continuous speech". Text at fault (M08): "The homophene test is new against the Appendix population".
   - Evidence: D. Howell's thesis, "Confusion Modelling for Lip-Reading" (UEA, dated May 2015, eprint 53395), already reports the RM-3000 confusion system at 76.14% against 75.58%. It gives the same error counts (20,477 correct, 2,363 deleted, 596 inserted), a "0.56%" gain and a McNemar test (Ch. 6). It also contains the Fisher-viseme homophene analysis and the GSF synthetic-feature experiment (Ch. 6, p. 135). It states that 76.14% is "an accuracy that is the highest seen in lip-reading recognition so far".
   - Both deciding priors the review read cite this thesis: Thangthai 2015 [18], where it is the RM-3000 corpus reference, and Bear 2015 [11]. So the headline result and both "new" items were public about four months before the 84.67% DNN paper.
   - Fix: add the thesis as a same-author prior (with a locator). In M06 and M08, describe the continuous-speech system, the bigram confusion model and the homophene test as "first reported in the author's 2015 thesis", not as new.
   - Fix: keep "below the best" at article publication, but say in the Verdict and in `standing.basis` that the 76.14% figure was public in May 2015, four months before the DNN result. Add a sentence saying that judging at the journal date is deliberate. (Alternatively, if the review treats the thesis as the first public version of the result, the standing at first public becomes "new best on RM-3000" and the field later overtook it.)

2. **Minor. "Same folds" is stronger than either source.** Text at fault: the M06 state-of-the-art cell, "84.67% RM-3000 word accuracy, CD-DNN-HMM, same folds", and `standing.prior_best`, "same corpus and ten-fold scheme".
   - Evidence: both papers use ten folds of 300 sentences with 8/1/1 rotation. Neither states that the partitions are identical. Thangthai's middle fold is a development set; the target uses the middle fold to train the confusion model.
   - Fix: write "same ten-fold 8/1/1 scheme" in the cell and keep "fold scheme" in the Verdict.

3. **Minor. The insertion-penalty statement is an inference presented as a result.** Text at fault: "A gain made only of fewer insertions is what a retuned insertion penalty on the baseline would also give<!--calc-->".
   - Evidence: this is not arithmetic, so the calc marker does not cover it. Sec. 7 reports only that moving the phoneme recogniser's insertion penalty off its optimum lowers accuracy. The baseline word decoder's penalty setting is not given.
   - Fix: "A gain made only of fewer insertions could also come from retuning the baseline's insertion penalty; that control is missing, so ...". Remove the calc marker.

4. **Minor. Prior work the authors cite themselves is not credited to them.** Text at fault (Verdict and M08): "but Bear et al. had reported phoneme classifiers 'often better' on 12 talkers ... in 2015".
   - Evidence: Sec. 4.1.1 of the target cites Hazen 2006, Hassanat 2014 (27 speakers) and Yu 2008 as finding visemes sub-optimal. It also states the single-speaker caveat itself ("should be treated with caution").
   - Fix: add one clause saying that the authors themselves cite Hazen, Hassanat and Yu for the same conclusion, and that the uncited same-institution study is Bear et al.

5. **Minor. The M08 state-of-the-art entry is not a matched condition.** Text at fault: the M08 cell, "Phonemes ahead of visemes in word accuracy, DNN-HMM, TCD-TIMIT".
   - Evidence: that study is multi-talker TCD-TIMIT with 13 against 38 units, while the target is one talker on RM-3000 with 14 Fisher visemes against 45 phonemes. The cell carries no value. The rule allows a state-of-the-art cell only for the same task and condition, otherwise "–".
   - Fix: put "–" in the cell and keep the 2017 study in the prose as later corroboration.

6. **Minor. "Same feature type" is too strong for the HTK baseline gap.** Text at fault: "Gaps of 32.98 and 28.10 points<!--calc--> on one corpus and feature type are unexplained".
   - Evidence: Thangthai's HTK baselines use 23-dimensional AAM features upsampled from 25 Hz to 100 Hz (Sec. 4.4), a trigram LM and a different fold role. The target's AAM retains 95%/90% shape and appearance variance (Sec. 3) and uses a bigram LM, so the dimensions and frame rate may differ.
   - Fix: "on one corpus with AAM features from the same group".

7. **Minor. A keyword count is worded as a design count.** Text at fault: "HMMs appear in 122 of 134 earlier lip-reading decoders".
   - Evidence: the Appendix gives 122 as keyword matches.
   - Fix: "122 of 134 earlier lip-reading decoders mention HMMs (Appendix)".

8. **Minor. The homophene-cost figure includes more than homophenes.** Text at fault: "puts the homophene cost at about 2%" (Verdict), and "the 2% homophene cost is a floor" (claims section).
   - Evidence: Sec. 4.1.1 says the remaining error comes from two ambiguities, word segmentation and homophenous words.
   - Fix: "puts the combined segmentation and homophene cost at about 2%".

9. **Minor. One recall seed is anomalous.** Text at fault (Appendix M06): "Known-item recall 0.67 (2 of 3 seeds; the missed seed has no confusion model)".
   - Evidence: a seed without the design should not be a known item, and the thesis (finding 1) is a natural seed that the collection lacks.
   - Fix: replace the seed or drop it, recompute the recall, and record the thesis as a cited prior that is not in the collection.

10. **Minor. Bibliographic details are incomplete.** Text at fault: reference 8 (Kalantari et al., Interspeech 2015) has no pages, and reference 5 gives only the arXiv locator for a FAAVSP paper.
    - Evidence: Crossref gives pages 558-562 for 10.21437/Interspeech.2015-203.
    - Fix: add the pages, and add the ISCA archive URL for Bear et al. 2015 (avsp_2015/bear15_avsp).

Count: 10 findings (1 major, 9 minor).
