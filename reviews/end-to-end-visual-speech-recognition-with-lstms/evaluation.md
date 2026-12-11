Evaluator: a language model separate from the writer

# Evaluation: End-To-End Visual Speech Recognition With LSTMs (arxiv-1701.05847)

Sources checked: target source text (arXiv v1, 20 Jan 2017, Tables 1-2, Secs. 1-5, reference list); Petridis et al. 2019 (arxiv-1904.01954) Tables 1-2, Secs. 5-6; Ngiam et al. 2011 Sec. 4.2 and Table 1; the M06 audit (388 candidates); notes.json; DOIs against the registry (all five DOIs resolve to the stated titles, pages and years); a web check of Benhaim et al. 2013. check_review.py run read-only: 0 FAIL, 0 WARN, body 6,856 characters.

## Findings

1. **Major: standing and `short` overstate the CUAVE position.**
   Text at fault: `short` "Best result of its time on CUAVE digits (78.6% vs 69.0% on the same split)"; `standing.at_publication` "new best"; Verdict sentence 1 frames only the odd/even split.
   Evidence: two earlier visual-only CUAVE digit results are higher than 78.6%: visemic AAM + HMM 83.0% (Papandreou et al. 2009, 6-fold CV, target Table 2) and SVM + multiple kernel learning 85.0% (Benhaim, Sahbi, Vitte, ICASSP 2013, 9-fold CV; Petridis et al. 2019 Table 2, note "‡ This model is trained and tested using a 9-fold cross validation"). The protocols do differ: 9-fold CV on 36 speakers trains on about 32 speakers per fold, against 12 training + 6 validation speakers here, so 85.0% does not beat the paper on the matched split and the matched-split "new best" (78.6 vs 69.0) stands. But the same group later treats 85.0% as the CUAVE state of the art: "The maximum classification accuracy of 88.4% achieved by this models is the new state-of-the-art performance on the CUAVE dataset, which is an absolute improvement of 3.4% over (Benhaim et al., 2013)" (2019, Sec. 6). So "best result of its time on CUAVE digits" is false without the split qualifier, and the standing omits the highest earlier CUAVE figure, which the writer had in notes.json (Benhaim entry) and only raised in the last bullet of "claims outrun".
   Fix: `short`: "Best on the standard CUAVE odd/even speaker split (78.6% vs 69.0%) and first on the OuluVS2 40/12 split; ..."; `standing.at_publication`: "new best on the matched split"; `standing.basis` and Verdict sentence 1 add: "under cross-validation protocols that train on 30-32 speakers, 83.0% [8] and 85.0% (Benhaim et al. 2013) remained higher". Add Benhaim et al. 2013 as a reference (ICASSP 2013, Vancouver).

2. **Minor: OuluVS2 is compared across protocols and counted toward "new best".**
   Text at fault: Verdict "on OuluVS2 phrases its 84.5% beat the only earlier figure, the corpus authors' 74.8%, which was measured leave-one-speaker-out"; `standing.prior_best` "OuluVS2 74.8% ... not the same split".
   Evidence: the rules forbid comparing numbers across protocols as if like-for-like; with no prior on the 40/12 split the paper is first on that split, not a new best. On the same 40/12 split, [concurrent] ACCV 2016 workshop results reached 85.6% (Saitoh et al., CNN + augmentation) and 81.1% (Lee et al.), as listed in Petridis et al. 2019 Table 1; 85.6% is above 84.5% and is only in the Appendix.
   Fix: "on OuluVS2 it was the first result on the 12-test-speaker split (84.5%); the leave-one-speaker-out baseline of 74.8% is not comparable, and a [concurrent] CNN reached 85.6% on the same split". Make the same change in `standing`.

3. **Minor: the M06 population misses prior recognizers listed in the comparison tables the writer used.**
   Text at fault: "Of 139 lip-reading recognizers first public before July 2016 (Appendix), 124 use hand-crafted features ..."; Appendix "plus 17 works cited by the target or listed in OuluVS2 comparison tables".
   Evidence: none of these appears among the 388 audit candidates: Benhaim et al. 2013 (string kernels + MKL SVM, CUAVE), Bakry and Elgammal 2013 (MKPLS, AVLetters), Frisky et al. 2015 (LBP-TOP + KSRC, AVLetters2), Hu et al. 2016 (RTMRBM, CVPR 2016, AVLetters/AVLetters2; learned features). All are prior and are listed in Petridis et al. 2019 Tables 2-4. Adding them gives about 127 of 143 hand-crafted and 13 learned-feature designs. The ratio and the `ahead` verdict do not change. Also, three Hassanat items (the 2009 thesis posted 2014, an InTech chapter, "Visual Passwords") are counted separately; check whether they report the same experiments and merge if so.
   Fix: add the four works with labels, update 124/139 and 12 in the text, table, slots.json (`n`, `matched`) and the Appendix, and add the CUAVE, AVLetters and AVLetters2 tables to the inclusion note.

4. **Minor: the deciding comparator for the result-based `ahead` was not read.**
   Text at fault: Verdict "beat the best earlier result on that split, 69.0% [1], by 9.6 points"; `verification_status.open_items` "value (69.0%) taken from the comparison tables of the target and of Petridis et al. 2019".
   Evidence: the rules say no verdict may rest on a paper that was not read. Srivastava and Salakhutdinov 2014 is not in `read_fulltext`; Ngiam et al. 2011 (68.7% ± 1.8, odd/even split, read) is. The `ahead` survives on the read comparator (78.6 − 68.7 = 9.9, more than five times its s.d.). After checking the counterexamples (83.0% and 85.0% are on other protocols; no other prior result on the odd/even split appears in the collection; Yang et al. 2017 is [concurrent]), the M06 `ahead` holds under rule (b), repeated over 18 test speakers and two corpora. The open_items line is also a process note in published JSON.
   Fix: read Srivastava and Salakhutdinov 2014 (JMLR 15, CUAVE section) and add a `read_fulltext` prior entry, or anchor the M06 lead on Ngiam et al. [7] and cite [1] as "as listed in target Table 2". Remove the open_items process note from the published JSON.

5. **Minor: the Verdict credits the gain to the jointly trained chain, while the section shows that the difference-image stream carries it.**
   Text at fault: Verdict "The one changed component, the processing chain, is ahead on result: pixel encoders, an LSTM per stream and a fusing BLSTM are trained as one network".
   Evidence: the section says "The raw-image stream alone reaches 71.4%, 2.4 points above it ... so the difference-image stream carries most of the margin". A 2.4-point lead from one run is about 1.3 to 1.6 times the comparators' s.d. of 1.5-1.8, so joint training from raw pixels alone does not clearly meet rule (b). The `ahead` is earned by the two-stream design as a whole.
   Fix: in the Verdict, "ahead on result for the two-stream design, mostly through the difference-image stream; joint raw-pixel training alone leads by 2.4 points, within about 1.5 times the reported spread".

6. **Minor: the target carries a chronology label.**
   Text at fault: reference 2 "Target. [concurrent]".
   Fix: delete "[concurrent]" after "Target." in the md, the bib note and the JSON reference.

7. **Minor: ambiguous section citation for the later model.**
   Text at fault: "it also uses a BLSTM per stream and a vote over frame labels instead of the last-frame label (Sec. 4.3)".
   Evidence: the last-frame label is in target Sec. 4.3. The majority vote is in Petridis et al. 2019 Sec. 5.1 ("The majority label over each utterance is used for labeling the entire sequence").
   Fix: "... a majority vote over frame labels [3] instead of the last-frame label (Sec. 4.3)".

Checked with no finding: 9.6, 9.1, 8.7, 2.4, 6.5, 7.2, 1.8 and the "more than five times" figure are all correct and carry <!--calc-->. The 28/10 against 28/8 inconsistency is real (Sec. 5 against the Table 2 note; 36 subjects). Ngiam's use of unlabeled data from further corpora is confirmed (Sec. 4.2). The 94.1% LRW-pretrained result (Chung and Zisserman, ACCV 2016 workshop) is correctly labelled [concurrent]. Wand 2016 and LipNet are labelled correctly. All DOIs match their titles, pages and years. Body length is within limits and the text is English only. No pipeline words appear before the Appendix. `short` has no slot codes. No M12 section is raised.

Count: 7 findings (1 major, 6 minor).
