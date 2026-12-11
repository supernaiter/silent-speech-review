Evaluator: a language model separate from the writer

# Evaluation: Automatic lipreading using convolutional neural networks and orthogonal moments (doi-10.23939-mmc2025.01.090)

Sources checked: target `papers/doi-10.23939-mmc2025.01.090/source/sc_text.txt` (journal PDF, sha256 5d9b91ff...); Petridis et al. 2019 (`arxiv-1904.01954`, Table 4, Secs. 5.1 and 6); HCNN (`w3082193865-hahncnn`, Secs. 4.3-4.4, Tables 2 and 4); Hu et al. 2018 (`arxiv-1810.03414`, Sec. 4.2, Table 5); Makar and Vashkevich 2026 (`bguir-2026-makarvsr`); Cox et al. 2008 (`isca-cox08_avsp`, Table 2); Bear et al. 2015 (`isca-bear15b_avsp`); Pei et al. 2013, fetched from CVF open access (https://openaccess.thecvf.com/content_iccv_2013/papers/Pei_Unsupervised_Random_Forest_2013_ICCV_paper.pdf, retrieved 2026-12-11T10:31Z, sha256 11899ac848b4a328333683eb6889878bd6d546283111b9476b9f243c85e97318). All nine DOIs were checked against Crossref, and the three arXiv ids against arXiv. Every DOI and arXiv id matches its title, authors, venue and year.

Checks that passed:
- GWO's fitness is reconstruction MSE (Algorithm 1, step 5, and Sec. 4: "the GWO algorithm aims to optimize the objective function MSE"). Fig. 1 and Fig. 5 compare GWO with the classical parameters only on reconstruction.
- The four Table 2 baselines (44.64, 58.85, 58.10, 59.23) match HCNN's AVLetters Table 4 (44.6, 58.85, 58.1, 59.23). HCNN's CNN-only result is 39.23%, and HCNN chose its order on the test set (Sec. 4.3).
- Petridis 2019 reports 36.8 (2.9) mean of ten runs, max 42.6, on the five-fold held-out protocol with a validation speaker. Makar 2026 reports 14.3% on five-fold speaker-held-out and is [later] (Crossref 2026-03-04). The Knowledge-Based Systems paper is [concurrent] (issue 2024-11, online about 2024-09; both fall within the window).
- The arithmetic holds: 98.65 − 59.23 = 39.4 and 98.65 − 36.8 = 61.85. Table 1 vs Table 2 (99.75 vs 98.65) is correctly flagged as inconsistent.
- No banned or pipeline words appear before the Appendix ("wiki" and "preprint" occur only in References). `short` has no slot codes. Body length is within limits once links are counted as [n].
- M12 `behind` meets its rule: at least 3 read earlier studies state a split (Cox 2008, Bear 2015, Hu 2016, Hu 2018, Petridis 2019), and the best one, Petridis 2019, was read. The section also names the conclusion that the missing split undoes.

## Findings

1. **Major. The seen-speaker standing anchor is misquoted and rests on a paper the review did not read.** Text at fault: "the best earlier results are 91.2% with seen speakers [[2]]" (Verdict). The same figure appears in the M06 State of the art line ("with seen speakers, 91.2% (2013)"), in "7.5 points above the seen-speaker mark", in verdict.json `standing.prior_best`, in reference 2's note ("Seen-speaker AVLetters2 result of 91.2%, as listed by Petridis et al."), and in extra.json `state_of_the_art.metric`.
   Evidence: Pei et al.'s own paper reports 91.8% on AVLetters2 in subject-dependent experiments. This is Table 2, criterion I, and Table 4, "AVLetters2 RFMA fusion 91.8", with 60% of the trajectories used for training and 40% for testing (Sec. 5). The 91.2% comes from the Petridis et al. Sec. 6 sentence, which misquotes Pei. Pei's paper is openly available, so the review should not have relied on that secondhand number. Pei's Table 4 also lists Cox 2008 "AAM & Sieves" at 89.4% on AVLetters2. That is the multi-speaker (seen-speaker) figure, 0.894 in Cox Table 2.
   Fix: replace 91.2% with 91.8% everywhere and cite Pei Table 4 directly. Change "7.5 points" to "6.9 points"<!--calc--> (98.65 − 91.8 = 6.85). Change reference 2's note to "91.8% subject-dependent (60/40 split), Table 4". Add a notes.json entry for Pei and a `read_fulltext` entry for `pei2013unsupervised` (loc Table 4) to the audit, and remove the Pei line from verification_status.

2. **Minor. The held-out anchor needs a qualifier.** Text at fault: "36.8% (mean of ten runs) with held-out speakers [[3]]" given as "the best earlier" result (Verdict, first sentence). verdict.json `standing.task` says "video only at test".
   Evidence: Hu et al. 2018 report 75.87% with video-only input at test on a held-out speaker (Sec. 4.2, Table 5), so it meets the stated task. The review mentions it only in the M06 section. The Petridis maximum is 42.6.
   Fix: in the first sentence write "36.8% ... with held-out speakers and video-only training [[3]] (75.87% on one held-out speaker after audio-visual training [[7]])". Set `standing.task` to "video only in training and test" so that the 36.8% anchor is like-for-like with a target that uses no audio.

3. **Minor. The "11 of 11 state their split" count is overstated.** Text at fault: "all 11 earlier AVLetters2 recognizers state how test data are separated (Appendix)" (Verdict). The table's M12 cell has "test split stated or listed (11)", and the Appendix has "held-out speakers 5 ([[6]], [[10]] as listed by Petridis et al., ...)".
   Evidence: the review read nothing by Frisky 2015 [[10]]. Its held-out label is inferred from its row in Petridis Table 4, but that table's caption describes the protocol of Petridis's own end-to-end models, not of the listed works. Pei's split was likewise taken from Petridis. It is now confirmed from Pei's own Sec. 5: seen speakers, 60/40. Cox 2008 reports both a multi-speaker (seen-speaker) result and a five-fold held-out result (Table 2), yet the review labels it held-out only. The `behind` verdict is unaffected, since at least 5 read studies state a split.
   Fix: in the Verdict write "10 of 11 earlier AVLetters2 recognizers state how test data are separated; the eleventh is known only from a later comparison table (Appendix)". Alternatively, read Frisky and confirm the split. Label Cox as reporting both splits and adjust the seen/held-out tally (for example "seen speakers 7, held-out speakers 5; Cox in both").

4. **Minor. The Appendix population description and known-item recall are wrong.** Text at fault: "plus AVLetters2 decoders cited by the target and earlier results listed in Table 4 of [[3]] (3 from outside the collection)" and "Known-item recall 1.0 (1 of 1 AVLetters2 decoder cited by the target and present in the collection)". The audit candidate for Pei also says "cited by the target".
   Evidence: the target's reference list ([1]-[28]) does not cite Pei, Frisky or Hu 2016. Pei is not in Petridis Table 4 either; it appears only in the Sec. 6 text. The target does cite Hilder et al. 2009 ([8], `isca-hilder09_avsp`), which is an AVLetters2 decoder in the collection and in the population.
   Fix: write "plus earlier AVLetters2 results named in Table 4 and Sec. 6 of [[3]] (3 outside the collection)". Set known-item recall to 2 of 2 (Cox 2008, Hilder 2009). Correct the audit candidate note for Pei.

5. **Minor. The Appendix list of studies read is incomplete.** Text at fault: "Read: [[3]], [[6]], [[7]], [[5]], [[8]], [[4]]; [[2]] and [[10]] as listed by Petridis et al."
   Evidence: the audit's `read_fulltext` has `hu2016temporal` (Sec. 4.1, 4.3; Table 2), so [[11]] was read but is not listed. After finding 1, Pei [[2]] is read as well.
   Fix: change the list to "Read: [[3]], [[6]], [[7]], [[11]], [[2]], [[5]], [[8]], [[4]]; [[10]] as listed by Petridis et al."

6. **Minor. One location is wrong.** Text at fault: "AVLetters has 780 clips from 10 speakers, AVLetters2 five speakers with seven repetitions (Sec. 5.1)."
   Evidence: the target's Sec. 5.1 describes only AVLetters2. The 780 videos and 10 speakers figure is from HCNN Sec. 4.1 (notes.json entry quoting "AVLetters: a dataset that contains 780 videos for 10 speakers").
   Fix: write "AVLetters has 780 clips from 10 speakers [[5]]; AVLetters2 has five speakers with seven repetitions (Sec. 5.1)."

7. **Minor. The Table 2 finding is correct but leaves out its strongest evidence.** Text at fault: "its rows (44.64%, 58.85%, 58.10%, 59.23%) are the AVLetters values of HCNN's Table 4 [[5]]".
   Evidence: the target attributes these rows to its own references: HMM [9] is Matthews et al. 2002, LBM-SVM [28] is Zhao et al. 2009, LSTM-RNN [15] and HCNN [17]. Matthews 2002 predates the AVLetters2 corpus (2008), so that row cannot be an AVLetters2 result. Pei Table 4 also lists 44.6 and 58.85 under AVLetters. HCNN prints 44.6%, not 44.64%, and labels the second row "LBP-SVM", not "LBM-SVM".
   Fix: add one clause: "the HMM row cites Matthews et al. (2002), six years before AVLetters2 existed (target ref. [9])".

8. **Minor. The M06 `standard` verdict is defensible, but its boundary should be stated and its evidence strengthened.** Text at fault: "Verdict: standard. The design is new for AVLetters2 (Appendix), but it is a variant of the HCNN pipeline".
   Evidence: within the declared AVLetters2 population (0 of 11 use moments or a CNN), rule (a) would read as `ahead`. The review instead judges novelty against moment front ends in any corpus, which is correct under the rule that precedents from any signal count. However, the Appendix never states this boundary for M06. The variant claim has more support than the review gives:
   - The target's CNN head has the same fully connected sizes as HCNN, 300 and 240 neurons (target Fig. 2; HCNN Sec. 4.3: "the two layers with 300 and 240 neurons").
   - Both papers use the same CFI preprocessing with first-frame padding (target Sec. 5.2; HCNN Sec. 4.2).
   Fix: add the shared 300/240 head and CFI padding as evidence. In the Appendix moments line, state "novelty for M06 is judged against moment front ends in any corpus".

9. **Minor. The M06 state-of-the-art cell names only one of two conditions.** Text at fault: the M06 table cell "36.8% held-out speakers [[3]]".
   Evidence: the target's split is unknown, and the text gives both a seen-speaker and a held-out anchor. A cell with only the held-out value implies that the condition matches.
   Fix: set the cell to "91.8% seen speakers [[2]]; 36.8% held-out [[3]]".

Total: 9 findings (1 major, 8 minor).
