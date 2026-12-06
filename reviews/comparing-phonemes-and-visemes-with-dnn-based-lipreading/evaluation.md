# Evaluator: a language model separate from the writer

Review: Thangthai, Bear & Harvey, "Comparing phonemes and visemes with DNN-based lipreading" (BMVC 2017 Deep Learning for Machine Lip Reading workshop; arXiv 1805.02924v1).

Totals: 3 high, 7 medium, 10 low (20 findings).

## Confirmed without change

- First public 2017-09 (BMVC 2017 workshop, London, 7 September 2017; arXiv v1 posted 2018-05) is right, so the windows are prior before 2017-03 and concurrent 2017-03 to 2018-03. The Interspeech 2017 companion (Crossref date 2017-08-20, pp. 3657-3661, doi:10.21437/Interspeech.2017-106) falls in the concurrent window and carries that label.
- Howell, Cox & Theobald 2016 (Image and Vision Computing 51:1-12, doi:10.1016/j.imavis.2016.03.003): both quotes are exact ("about 23% worse", "near 10% better", Sec. 4.1). Sec. 4.1.1 tests the homophone explanation with synthetic "perfect" features and rejects it, and the abstract says visemes are sub-optimal "not but because they introduce lexical ambiguity". The target cites Howell et al. only in Sec. 2.4, for the WFST decoder.
- "DNN-HMM not novel": Thangthai et al. 2015 (FAAVSP) trains Kaldi CD-DNN-HMMs (Sec. 3.1.2) with a WFST decoder (Sec. 3.2) on single-speaker RM-3000. The companion reaches 51.29% SI word accuracy with sMBR at the eighth iteration (Sec. 6.3) on the same TCD-TIMIT split, and Sec. 6 fixes phonemes as the unit.
- Table arithmetic: viseme DNN/Eigenlips SD-to-SI drop 33.06 to 19.15 = 13.91 points (42.1%); GMM+SAT 16.71 to 12.15 = 4.56 (27.3%); phoneme DNN 48.74 to 42.97 = 5.77 (11.8%); GMM+SAT 28.79 to 24.57 = 4.22 (14.7%). 44.61 - 34.77 = 9.84, not the stated 10.16 (the SD figure, 46.61 - 34.54 = 12.07, matches the text). The benchmark uses 12 visemes (Sec. 4.1) and the paper uses 13 (Table 1: A-H, V1-V4, S).
- Thangthai & Harvey 2018 (pp. 2648-2652, doi:10.21437/Interspeech.2018-2112): 53.83% is the mean of three folds (abstract), and Table 3 gives uniform 6.24, unigram 10.69, bigram 53.83 and trigram 67.69. Koumparoulis et al. 2020: 44.86% WER (Table 2, MRE with embedding, d = 1) under the official 39/17 SI protocol (Sec. 4.2). The 100 − WER step is labelled as inference.
- The "not optimised" caveat (Sec. 5.3) and the viseme-overfitting concession (Sec. 6) are credited to the authors.
- All nine DOIs and page ranges match Crossref. The four appended topic tables are append-only on top of the current main: every published key, including tally, ledger_tally and the earlier read_fulltext entries, is unchanged, and only new keys and read_fulltext items were added.
- No banned wording, tool names or CJK text in the review, claims, JSON fields, plan, reference notes or the appended table entries.

## Findings

### 1. High: a same-group SAT+DNN prior cited by the target is missing (M06, M08)
- Location: M06 section and Verdict ("had a same-group prior [3]"); Appendix M06 reads.
- Evidence: the target cites Almajai, Cox, Harvey & Lan, "Improved speaker independent lip reading using speaker adaptive training and deep neural networks", ICASSP 2016, pp. 2722-2726, doi:10.1109/ICASSP.2016.7472172, in Sec. 2.2: MLLT and fMLLR "have only recently been applied to visual speech recognition [2]". The companion cites the same paper (its [7], with Hazen 2006) as evidence that phonemes "give the better word accuracy than visemes" (Sec. 6). The ledger has no record of it. It is a closer prior than Thangthai et al. 2015 for this pipeline: SAT plus DNN, speaker-independent, from the same group, whereas the 2015 paper is single-speaker RM. The rules require reference-list priors that the ledger lacks to be named and labelled.
- Fix: in M06, after "[3] (Sec. 3.1.2)", add one clause, e.g. "and, as the target cites it (Sec. 2.2), Almajai et al. 2016 combined speaker-adaptive training with a DNN for speaker-independent lip reading", plus a reference entry that says the target cites it. To stay within the character budget, cut the same number of characters elsewhere (see finding 3).

### 2. High: the phoneme rows repeat the companion's experiment, which states the run basis and LM text
- Location: M12 ("standard-error bars of unstated basis"); slot table M12 note ("No run count; SE basis unstated"); limitations in en.json ("no run count"); Questions 1-3; M07 ("names neither LM text").
- Evidence: the companion's Table 3 lists CD-GMM SAT fMLLR at 28.79/24.57 and DNN fMLLR 440 (±5) at 48.74/42.97 (SD/SI). These are exactly the target's Eigenlips phoneme rows in Table 4, so the phoneme arm is one experiment reported twice. The companion also says: "The results are reported as the mean of 10-fold cross-validation word accuracy where 10% of whole training set were used as a development set in each training fold" (Sec. 6.2); the bigram LM was trained on the "only text provided in the training set" (Sec. 5); and in SD "all 56 speakers are seen in the training" (Sec. 6). In the same table, ±3 splicing gives a higher SI result (43.61%) than the ±5 setting the target reports (42.97%). The decoder settings are word-for-word the same as the target's Sec. 2.4 (scale 5-15, "Only the lowest word error rates after LM re-scoring are used").
- Fix: state in M08 or M12 that the Eigenlips phoneme rows match the [concurrent] companion's Table 3. That paper gives the basis (a 10-fold mean), the LM text (training-set transcripts) and the SD speaker coverage. Reword the M12 note and the en.json limitation as "run basis stated only in the companion". Drop or narrow Questions 1-3 to the viseme arm.

### 3. High: the M08 "led by" state-of-the-art line contradicts the M06 line and subtracts across protocols
- Location: M08 State of the art ("led by 53.83% SI word accuracy ... 10.86 points above the paper's 42.97% (inference)").
- Evidence: 53.83% is a three-fold mean with DAE+fMLLR features and sMBR (Thangthai & Harvey 2018, abstract and Sec. 5.2). The target's 42.97% comes from the single official split. The review's own M06 line gives 44.86% WER on the official split (Koumparoulis et al. 2020), which is 55.14% under the review's 100 − WER inference and therefore above 53.83%, so "led by" does not hold on the review's own numbers. The rule bars comparisons across protocols presented as like-for-like.
- Fix: replace "led by 53.83% ... 10.86 points above the paper's 42.97% (inference)" with "e.g. 53.83% SI word accuracy as a three-fold mean (2018, sMBR) [4]". This also saves about 45 characters for finding 1.

### 4. Medium: the M07 state of the art is not the best figure, and its conditions are missing
- Location: M07 State of the art; Verdict ("from 6.24% to 67.69%"); slot table M07 sota cell; the appended M07 table entry (state_of_the_art value 67.69).
- Evidence: Thangthai & Harvey 2018, Table 3, also reports a 4-gram LM at 68.45%, the highest value; the text says "about 68% when we use trigrams and 4grams". The deciding conditions are also missing: the LMs are "learnt from the training text" (Sec. 5.3), and the "Guessing" column (random-noise input) stays near 2% for every LM, which the authors offer as evidence that the LM alone does not produce the gain.
- Fix: cite "68.45% with 4-grams" (or "6.24% to 68.45%") and add "LMs from training text; about 2% on noise input". The published table entries cannot be edited; if the value matters, append a correction key instead.

### 5. Medium: "holds for phonemes" is true only in relative terms with Eigenlips
- Location: Verdict, last sentence; "Where the claims outrun the evidence", second bullet ("'reduced the effect' holds for phonemes only").
- Evidence: with Eigenlips, the phoneme SD-to-SI gap widens in points from 4.22 (GMM+SAT) to 5.77 (DNN); only the relative gap shrinks (14.7% to 11.8%). With DCT, both measures shrink for phonemes: 21.88 to 17.72 = 4.16 (19.0%) against 37.40 to 33.87 = 3.53 (9.4%). With DCT, visemes widen: 3.90 (27.1%) against 14.72 (61.6%).
- Fix: Verdict: "holds for phonemes in relative terms and fails for visemes". Bullet: "holds for phonemes only relatively; in points the Eigenlips phoneme gap widens".

### 6. Medium: same-group prior designs for M08 are not counted
- Location: M08 Usual approach; Appendix M08.
- Evidence: the rules require a count of the authors' own distinct earlier designs. The review names only Bear et al. 2014 (120 maps). The target itself cites Bear & Harvey, "Decoding visemes: Improving machine lip-reading", ICASSP 2016 (target [4], Sec. 6). That paper trains phoneme classifiers initialised from visemes and states that "with enough data, classifiers based on phoneme labels can outperform viseme classification". Also earlier: Bear, Harvey & Lan 2015, "Finding phonemes: improving machine lip-reading" (AVSP 2015), and Bear et al. 2015, "Speaker-independent machine lip-reading with speaker-dependent viseme classifiers" (FAAVSP 2015). With Almajai et al. 2016 (finding 1), the group had at least four earlier unit or viseme-map designs.
- Fix: add one line to Appendix M08: "Same-group priors: n (Bear et al. 2014; Bear et al. 2015 x2; Bear & Harvey 2016; Almajai et al. 2016, cited by the target)". In the body, turn "where the same group had compared 120 [5]" into "after n same-group unit studies [5]".

### 7. Medium: the LM-ablation absence claim rests on a pattern match and is contradicted by a paper the review read
- Location: M07 Usual approach ("none of 162 prior and 33 [concurrent] decoders reports an LM ablation with word accuracy (pattern match, Appendix)").
- Evidence: "none ... reports" reads like a statement about texts that were read, but the 0 is a regex count. Howell et al. 2016, Fig. 4 and Sec. 4.1.1, report word accuracy as the grammar scale factor goes from 0 ("the language model has no effect", 92%) to about 98% at 1, with synthetic features. That is an LM-weight ablation in a paper the review read and cites.
- Fix: "no prior text matched the LM-ablation pattern; Howell et al. varied LM weight only on synthetic features [2] (Fig. 4)". Alternatively, say "0 pattern matches" in place of "none".

### 8. Medium: the unequal-chance bullet presents the authors' own caveat as a finding
- Location: "Where the claims outrun the evidence", third bullet.
- Evidence: Sec. 5.3: "The phoneme recogniser naturally obtained lower unit accuracy scores because it has three times more phoneme classes than viseme classes (13 to 38 respectively)." The point that is missing is the chance level itself, not the class-count caveat.
- Fix: "The authors attribute lower phoneme unit accuracy to 38 against 13 classes (Sec. 5.3) but give no chance levels."

### 9. Medium: the Howell contrast in M07 is one-sided
- Location: M07 ("Howell et al. trained their bigrams on RM text held out from testing [2] (Sec. 4.1)").
- Evidence: the same Howell paragraph continues: "The grammar-scale factor was optimised to give the best results." No selection split is named. Howell differs from the target on LM text, not on scale selection.
- Fix: add "though they too tuned the scale for best results" or limit the sentence to LM text. Offset the characters with the cut in finding 3.

### 10. Medium: a published review elsewhere has the wrong Koumparoulis 2020 pages
- Location: outside this review, in the published Matryoshka AVSR review (review.md and README reference 2, and its evaluation note).
- Evidence: Crossref lists doi:10.21437/Interspeech.2020-3003 at pp. 3510-3514, and the PDF's own page header is 3510. "pp. 3652–3656" appears in that paper's reference list for a different work. This review's 3510-3514 is correct; the published one is wrong.
- Fix: no change here. Correct the published Matryoshka review's reference to 3510-3514 in a separate pass.

### 11. Low: the M06 state-of-the-art line omits the LM condition
- Location: M06 State of the art.
- Evidence: Koumparoulis et al. 2020 decode "with a WFST" using "a bigram language model with Witten-Bell smoothing, developed on the training set" (Sec. 4.1), on a 6k-word vocabulary. The review stresses LM effects, so this condition decides the comparison.
- Fix: "... reaches 44.86% WER with a training-text bigram (2020) [9]".

### 12. Low: the M12 table cell cites a result that is not on M12's step
- Location: component table, M12 State of the art ("44.86% WER, same SI split").
- Evidence: M12 covers partition and spread reporting, and a WER is a decoder result. The body's M12 line (three-fold means with standard errors) is the step-relevant one.
- Fix: cell text "3-fold means ± SE [4]", which is also shorter.

### 13. Low: the speaker-dependent pattern over-matches
- Location: M12 Usual approach ("SD in 54"); the plan's speaker_dependent pattern.
- Evidence: the alternative "seen speakers?" matches inside "unseen speakers", and "same speakers?" matches generic wording. Mentions of speaker-independent tests alone are therefore counted as SD. The figure is labelled an upper bound, but it is inflated in a known direction.
- Fix: add "(includes 'unseen speaker' wording)", or anchor the pattern with a word boundary in a later table (published keys stay as they are).

### 14. Low: the homophone claim is quoted in part, with an odd location
- Location: "Where the claims outrun the evidence", first bullet.
- Evidence: the full clause is "given the evidence showing a significant improvement in word accuracy from the reduction in homophonic words in a pronunciation dictionary, we suggest that phonemes are the current optimal class labels for lipreading" (Sec. 6). "(Fig. 5)" is cited as the place where no test is reported. The authors' evidence for homophony is the dictionary analysis in Sec. 3 and Fig. 4, which the review does not mention.
- Fix: quote to "...in a pronunciation dictionary" and replace "(Fig. 5)" with "beyond homophone counts (Sec. 3, Fig. 4)".

### 15. Low: the baseline comparison system is misnamed
- Location: fourth bullet ("context-independent HMMs against CD-DNNs (Sec. 4.1)").
- Evidence: the best SI viseme figure, 44.61%, is CD-GMM+SAT (Table 3). The CD-DNN gives 44.60%.
- Fix: "against CD-GMM+SAT".

### 16. Low: "scale-selection data are not given" understates Sec. 2.4
- Location: Verdict.
- Evidence: Sec. 2.4 says the scale giving the lowest WER after rescoring is kept, which means it was selected on the reported results. M07 in the review says "keeps the lowest-WER scale", which is the accurate form.
- Fix: "a bigram of unstated text with the scale picked on the reported results (Sec. 2.4)".

### 17. Low: the conditions of later-work state-of-the-art results in M08 are missing
- Location: M08 State of the art, second sentence.
- Evidence: Bear & Harvey 2019 report word correctness, not accuracy, for 12 RMAV speakers (Fig. 5). Haliassos et al. 2026 reach 17.6% WER with a Huge model and about 2,500 hours of unlabelled data.
- Fix: add "(word correctness)" and "(about 2,500 h unlabelled)", or cut the LRS3 clause if characters are short.

### 18. Low: an appended published cutoff text misdates ISCA venues
- Location: the appended dated_pattern_counts entries for this review in all four topic tables ("ISCA venues September").
- Evidence: Interspeech 2017 ran on 20-24 August 2017 (Crossref date 2017-08-20). The companion still falls in the concurrent window, so no count changes.
- Fix: none required for this review. Future cutoff texts can say "ISCA venues by event month".

### 19. Low: reference 5 has a punctuation slip
- Location: References, item 5 ("Lip-Reading?.").
- Fix: drop the period after the question mark.

### 20. Low: the M06 table cell is redundant
- Location: component table, M06 "Usual approach" ("HMM classifier (150 of 162 prior); hybrid DNN-HMM 16 (pattern match 150)").
- Evidence: 150 appears twice. The rendered tier note repeats the count.
- Fix: "HMM (150 of 162 prior); hybrid DNN-HMM 16 (pattern match)". This saves characters toward findings 1 and 9.

## Character budget

At 6,991 of 7,000 characters, the cut in finding 3 (about 45), finding 12 (about 15), finding 20 (about 15) and a shorter LRS3 clause in finding 17 (about 40) together cover the additions in findings 1, 5, 8 and 9.
