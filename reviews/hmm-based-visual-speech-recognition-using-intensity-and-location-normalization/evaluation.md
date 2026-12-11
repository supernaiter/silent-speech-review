Evaluator: a language model separate from the writer

# Evaluation: HMM-based visual speech recognition using intensity and location normalization (isca-vanegas98_icslp)

Scope checked: <slug>.md, verdict.json, <slug>.slots.json, <slug>.json, both audits, notes.json, plan.json, claims.md, extra.json. Target text: wiki papers/isca-vanegas98_icslp/source/text.txt. Comparators: Luettin 1996 and Movellan & Mineiro 1999 (wiki), Makkook 2007 (wiki, Table 5.7), Gray, Sejnowski & Movellan, "Local Filter Selection Boosts Performance of Automatic Speechreading", 5th Joint Symposium on Neural Computation, UCSD, 1998 (papers.cnl.salk.edu PDF), Gray, Sejnowski & Movellan, NIPS 13 (2001) 939-945, Nankaku, Tokuda & Kitamura, Eurospeech 1999 (ISCA archive PDF), Crossref for the five DOIs.

## Findings

1. **Major. A stronger earlier Tulips1 result is missing, so the prior best, the lead and the M06 state-of-the-art line are wrong.**
   Text at fault: Verdict "above the 90.6% of the best earlier system, Luettin et al.'s shape-and-intensity HMM [2]"; "The lead over earlier work is 4 utterances"; verdict.json `standing.prior_best` "90.6%" and `basis` "the 4.2-point lead is 4 of 96 utterances"; `short` "(94.8% against 90.6%)"; M06 section "The best earlier Tulips1 system (1996, 90.6%) uses shape-model features and delta parameters with no explicit intensity step".
   Evidence: Gray, Sejnowski and Movellan, 5th Joint Symposium on Neural Computation (UCSD, 1998), Table 1 and Sec. 4: "The highest generalization performance reported here (91.7% with the bank of filters using unblocked variable selection) surpasses the best published performance on this dataset (Luettin [5])", under leave-one-subject-out ("This was repeated 12 times, each leaving out a different subject"). The series met in May (4th: 17 May 1997; 6th: 22 May 1999), so the 1998 meeting falls before 1998-06, which is prior under the review's own window; at the latest it is [concurrent]. The same 91.7% was published again in NIPS 13 (2001), and Makkook 2007, which the writer read, lists it in Table 5.7 ("Unblocked filter bank PCA/ICA [33] 91.7%"). Gray et al. also used explicit intensity normalization ("their intensity was normalized using logistic gain control") and tracker-based translation and rotation normalization. That makes the M06 line false, and the paper is a thirteenth classified prior for both topics.
   Fix: prior best = 91.7% [Gray et al. 1998] (88 of 96), with 90.6% [2] as the best HMM result. Lead = 3 utterances (91 vs 88)<!--calc-->. Update the Verdict, `standing`, `short`, `basis`, the M06 state-of-the-art line and cell, the Appendix counts (M03 (a) 7 of 13; M06 5 of 13) and the Tulips1 list. Add the reference (UCSD JSNC 1998 proceedings, p. 52 ff.; locator https://papers.cnl.salk.edu/PDFs/Local%20Filter%20Selection%20Boosts%20Performance%20of%20Automatic%20Speechreading%201998-3581.pdf; the NIPS 13 version as [later]).

2. **Major. "new best" contradicts the review's own conclusion.**
   Text at fault: `standing.at_publication` "new best"; `short` "Best Tulips1 lip-reading result of its time"; Verdict first sentence "was the best result when it appeared", against the last sentence "so it shows the method is competitive, not that it is better".
   Evidence: with 91.7% as the prior, the lead is 3.1 points. The binomial standard error of 94.8% on 96 trials is about 2.3 points<!--calc-->. The comparators themselves report ±2.8 to ±3.2 s.e.m. (Gray 1998, Table 1), and Makkook gives 92.7% [87.5%, 95.83%] (Table 5.7). Rule (b) in SKILL.md and rule 7 require a lead larger than the known spread before a result counts as better. A record cannot be called "the best result" in one sentence and "not better" in the last.
   Fix: set `at_publication` to "level with the best". Suggested first sentence: "the highest Tulips1 score at the time (94.8% against 91.7% [Gray 1998] and 90.6% [2]), but the 3-utterance margin is inside the ±3-point standard error these studies report". Rewrite `short` to match, for example "Highest Tulips1 lip-reading score of its time (94.8% vs 91.7%), within the test's error; choosing lip position with the word models is new." The alternative is to keep "new best" and drop "not that it is better". Either way the two statements must agree.

3. **Major. Open items leak into published JSON and the Appendix.**
   Text at fault: <slug>.json `verification_status.open_items`: "only pages 751-753 of the openly hosted PDF are available; their Tulips1 accuracies are not in those pages, so the prior best of 90.6% rests on ..." and "Movellan and Chadderdon 1996 ... is taken at the target's 'about 90%'". Appendix: "Read in full or at the matching passage: ... [6] (pages 751-753)".
   Evidence: these are process notes about what was read. None of the 399 rows in origin/main data/reviews.jsonl carry a `verification_status` field, so this row would be the only one that publishes them. "(pages 751-753)" in the Appendix tells the reader the paper was only partly read, which rule 3 bans. Finding 1 settles the first item: Gray et al. 1998/2001 state that 91.7% exceeds the best published result (Luettin), so the NIPS 9 numbers were below 90.6%.
   Fix: remove `verification_status.open_items` from <slug>.json. If an item stays open, keep it only in the hand-off. Delete "(pages 751-753)" and cite Gray 1998 as read for the normalization and the result.

4. **Minor. "today": correct value, incomplete list, misleading wording.**
   Text at fault: Verdict "no later Tulips1 result under the same protocol in the Appendix population exceeds it: 91.7% [3], 92.7% [4]"; M03 "repeated by the group in 2000 [8]".
   Evidence: I found no later leave-one-speaker-out Tulips1 result above 94.8%. Later results are Gray 2001 91.7%, Movellan, Mineiro & Williams (NIPS 13) 91.7%, Makkook 2007 92.7%, Gordan et al. 2002 90.6% (Makkook Table 5.7 and the 2023 survey arXiv:2306.08314, Table IV). PixelRNN (arXiv:2304.05440) uses an 80:10:10 random split and does not compare. So `today` = 94.8% stands. Two problems remain. First, "in the Appendix population" bounds the claim to the review's own search, which reads as a hedge. Second, 94.8% is not "repeated" in 2000: the IEICE paper re-reports the same experiment, and Nankaku et al., Eurospeech 1999, re-reports it again ("a recognition rate of 94.8% and error reduction of 76%"). Neither is an independent replication. The only real repetition is the M2VTS result.
   Fix: "no later leave-one-speaker-out Tulips1 result exceeds it (best by others 92.7% [4]); the benchmark has not been used under this protocol by recent systems". Replace "repeated" with "re-reported by the group in 1999 and 2000". Optionally add Nankaku 1999 as [later], same group.

5. **Minor. The test-speaker tuning criticism is aimed only at the target.**
   Text at fault: "Block size, feature type and the stopping iteration were all picked on the leave-one-speaker-out scores (Figs. 1-4); no held-out speakers fix them in advance." Verdict: "from the best of several block sizes and iteration counts scored on the same test speakers".
   Evidence: the comparators selected the same way. Luettin's 90.6% is the best cell of his Table 1 ("90.62"). Gray's 91.7% is "the best generalization performance (of the 9 HMM architectures tested)" plus the best of 50/100/150 variables. Makkook reports a configuration-selected 92.7%. The point stands but does not separate this paper from its comparators.
   Fix: add "as do the comparators (best of 9 HMM architectures in Gray 1998; best feature set in Luettin 1996, Table 1)". Keep the claim that this paper's "effectiveness ... confirmed" (Sec. 4.2) overstates.

6. **Minor. M03 "ahead by design" holds, with a smaller population caveat.**
   Text at fault: "which none of the 12 earlier recognizers in the Appendix does"; slots M03 `matched` 6 / `n` 12.
   Evidence: rule (a) is a design test, so the 3-to-4-utterance system lead and the test-tuned settings do not undo it. The within-system gain is also larger and paired: 86.5% → 94.8% at 5×5, 8 of 96 (journal, Sec. 3.2). It carries over to M2VTS (74.5%, 35.7% error reduction). My counterexample hunt found no prior visual-speech recognizer that chooses the mouth region by its own likelihood. Gray 1998 tracks lip contours with point distribution models and normalizes before recognition, so it is a separate front end. The verdict stands. Two weaknesses: the denominator is 12 collection items, which the Appendix should name as the boundary; and the "usual approach" is a 6/6 tie, not a default. Nankaku et al. 1999 note that "the lip areas were extracted manually in the Tulips1 database", so the target corrects residual misplacement of hand crops, not raw face video. Also, the best iteration (2) is itself chosen on the test speakers, and Fig. 3 declines after it.
   Fix: add Gray 1998 (7 of 13 separate front end). Say once that Tulips1 crops are hand-extracted, which limits what the location search has to correct. Word the usual approach as "half place the mouth with a separate front end, half do no position normalization".

7. **Minor. The confidence-interval method is not named.**
   Text at fault: "The 95% interval of 91/96 is 88.4% to 97.8%<!--calc-->, which contains 90.6%."
   Evidence: these are the Wilson bounds, which are correct. Clopper-Pearson gives 88.3% to 98.3%. After finding 1 the interval also contains 91.7%.
   Fix: "(Wilson)", and "contains both 90.6% and 91.7%".

8. **Minor. The M06 state-of-the-art cell compares a different condition.**
   Text at fault: slots M06 `sota` "90.6% without explicit normalization [@luettin1996speechreading]".
   Evidence: the cell names a system without the M06 step, so the condition does not match the component. Gray 1998 at 91.7% uses explicit intensity normalization (logistic gain control) on the same task.
   Fix: "91.7% with logistic gain control, Tulips1, leave-one-speaker-out [Gray 1998]", or "–".

Checked without fault:
- Target numbers: 94.8, 61%, 76%, 78.1, 86.5, 88.5 (20×5), 89.6 (DCT), "about 90%", L = 10, the Sec. 2/3/5 caveats and Eq. 2 wrap-around.
- Journal numbers: 87.5, 92.7, 74.5, 35.7.
- Comparators: Luettin 90.6 (Sec. 7), Movellan & Mineiro 91.7 (Table 1), Makkook 92.7 (Table 5.7), Baldwin 92.71.
- Own arithmetic: 50% error reduction, 91/96 vs 87/96.
- DOIs match their titles, venues and years (Crossref): ICSLP.1998-270, ICSLP.1996-15, ICSLP.1994-139, ICOSP.1998.770762, 978-3-662-13015-5_36. The Makkook handle 10012/3065 resolves to the right title.
- Chronology labels are correct: ICSP'98 [concurrent]; AVSP'99 and later [later].
- Body is 6,724 characters. English only. No slot codes in `short`. Pipeline words appear only in the Appendix. No M12 section.

Count: 8 findings (3 major, 5 minor).
