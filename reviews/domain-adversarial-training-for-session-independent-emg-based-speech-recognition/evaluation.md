Evaluator: a language model separate from the writer

# Evaluation: Domain-Adversarial Training for Session Independent EMG-based Speech Recognition (isca-wand18_interspeech)

Sources checked: target text (wiki papers/isca-wand18_interspeech/source/text.txt, Secs. 1-6, Tables 1-2, figure captions); Wand and Schultz 2014 (isca-wand14_interspeech, Secs. 3-6); Wand and Schmidhuber 2016 (isca-wand16_interspeech, abstract, Sec. 5); Wand and Schmidhuber 2017 (arxiv-1708.01565, Sec. 4); Raugas et al. 2010; the three audits and the topic-table population for the 2014 review. DOIs checked against Crossref, arXiv id against the arXiv API. Gate: check_review.py 0 FAIL, 1 WARN (read count from the extended topic tables; acceptable). Body 6,745 characters.

## Findings

1. **Major. Standing misses the strongest prior label-free result on the same target sessions.**
   Text at fault (Verdict sentence 1, verdict.json `standing`, `short`, M03 State of the art): "gave the best result on unseen EMG-UKA sessions without target transcripts, 15.6% WER on 24 development and 28.5% on 24 held-out sessions (mean 22.05%) against 30.2% for unsupervised MLLR ... with seven rather than six source sessions"; `short`: "Best label-free result on unseen EMG-UKA sessions in 2018 (28.5% WER held out)".
   Evidence: Wand and Schultz 2014, Sec. 6, reports two background systems on the same 48 target sessions and the same 10 BASE test sentences, 108-word vocabulary and trigram LM: 7 source sessions, 34.9% → 30.2% with unsupervised MLLR; 15 source sessions, 27.0% → 23.3% with unsupervised MLLR (supervised MLLR 21.3% and 17.5%; session-dependent 20.5%). The review names only the 7-session figure. The target's held-out 28.5% is worse than the prior 23.3%. The 22.05% mean is below 23.3% only because it includes the development sessions, where "All parameter tuning is performed" on target-session WER (Sec. 3; LDA cutoff, adversary size and weights, Secs. 5.1-5.2). So 22.05% is not a clean headline. "New best" holds only at a matched source-set size (6 vs 7 sessions). The held-out comparison (28.5% vs 30.2%) favours the target further because its held-out half is harder (the GMM gives 41.4% vs 30.6%, Table 2), but that comparison is not on the same sessions.
   Fix: in the standing, use the held-out value and name the source-set size: "new best at a matched source-set size: 28.5% WER on 24 held-out sessions with six source sessions, against 30.2% for unsupervised MLLR with seven source sessions on all 48 [2]; with 15 source sessions the 2014 MLLR system had reached 23.3% [2]." Drop the 22.05% mean, or label it as including the tuning sessions. Add 23.3% (unsupervised, 15 sessions) and 17.5% (supervised, 15 sessions) to the M03 State-of-the-art line and to `standing.prior_best`/`basis`. Change `short` to "best at matched training size".

2. **Major. M06 "ahead (rule b)" rests on the wrong comparisons.**
   Text at fault: "Verdict: ahead (rule b): the first neural frontend in a held-out-session sEMG test (0 of 4 earlier, Appendix), with a label-matched held-out gain of 11.5 points" and Verdict sentence 2 "against 36.0% for the paper's own GMM frontend".
   Evidence: rule (b) requires beating the best prior value on a matched condition. The 11.5-point gain is over the paper's own GMM baseline, which is not prior work. "0 of 4 earlier" is a design count, which is rule (a), not (b). A prior-work comparison that supports (b) does exist: on the same 48 target sessions the unadapted DNN averages 24.35% (18.8% / 29.9%, Table 2) <!--calc-->, against 34.9% for the 2014 unadapted GMM with 7 source sessions and 27.0% with 15 source sessions [2, Sec. 6]. That margin of more than 10 points over 34.9% is large compared with the session-to-session spread shown in [2, Fig. 2]. The design count is also thin. Its denominator is the 4 held-out-session tests among 47 prior decoders, and 11 of those 47 are unresolved. They include NASA's Jorgensen and Binsted 2005, from a group whose 2003 decoder used a neural classifier on pooled multi-session data. The paper's own GMM (36.0% mean, 6 source sessions) is close to the 2014 GMM (34.9%, 7 sessions), which argues against crediting the gain to per-session normalization. That point supports the verdict and should be stated.
   Fix: keep `ahead` and restate it as (b) against [2]: "unadapted, the DNN frontend averages 24.35% on the 48 target sessions against 34.9% for the 2014 unadapted GMM with one more source session and 27.0% with 15 [2]<!--calc-->". If the "first neural frontend" claim stays, label it (a) and give the 11 unresolved members. In Verdict sentence 2, replace the own-GMM comparison with the [2] figure.

3. **Minor. "Same 48 sessions" is an inference presented as fact.**
   Text at fault: "on the same 48 sessions" (Verdict; `standing.prior_best`).
   Evidence: the 2018 paper names speaker 2 sessions 1-32 and speaker 8 sessions 1-16 (Sec. 3). The 2014 paper describes the same speakers, the same 32 + 16 sessions and the same eight-session blocks (Sec. 4), but its data table labels the speakers "1" and "2" and gives 2:26 h in total. The 2018 Table 1 gives 1:09:17 + 1:04:30 = 2:13:47 <!--calc-->.
   Fix: write "the same two speakers' 32 and 16 sessions in the same eight-session blocks [2]". The prose can stay as is if this is attached once.

4. **Minor. The speaker-2 inference is arithmetically right but does not credit the authors.**
   Text at fault: "which implies that speaker 2's 16 held-out sessions got about one point worse" (Verdict); "imply a small loss for speaker 2" (claims section).
   Evidence: with equal per-session weighting, (29.9×24 − 15.9×8)/16 = 36.9% and (28.5×24 − 9.7×8)/16 = 37.9%, so +1.0 point. Rounding of the reported values bounds this at about +0.8 to +1.2 <!--calc-->. Equal weighting is justified because every session has the same 10 BASE sentences and results are "averaged over all sessions" (Sec. 5). The authors themselves say that on speaker 2's sessions "we frequently see no improvement at all" (Sec. 5.3).
   Fix: credit that sentence to the authors, then add the review's own point that the averages imply a net loss of about one point for speaker 2 <!--calc-->.

5. **Minor. The M03 count wording misstates the population.**
   Text at fault: "1 of 4 earlier decoders with an identity adversary on the encoder (Appendix)".
   Evidence: in the audit, 3 of the 4 prior studies have "no identity adversary on the encoder (multi-speaker training, adaptation or feature normalisation)". The 4 are keyword-selected speaker-removal decoders, and only the 2017 lipreader uses gradient reversal. The sentence reads as if all 4 had identity adversaries.
   Fix: "1 of the 4 earlier non-acoustic decoders that suppress speaker identity does so with a gradient-reversal adversary (Appendix)". The Appendix already says "1 names gradient reversal".

6. **Minor. The session-classification result is presented without its selection.**
   Text at fault: "Session classification at the adversary layer drops only from 53% to 44% over seven sessions".
   Evidence: Sec. 5.2 runs this test on one session combination from block 3 of speaker 2, "for which adversarial training has a strong effect (WER 36% → 25%)".
   Fix: add "on one combination picked for a strong effect (Sec. 5.2)". This strengthens the review's point.

7. **Minor. A concurrent neural sEMG decoder is not considered.**
   Evidence: AlterEgo (Kapur et al., IUI 2018, March 2018) is a neural-network sEMG speech decoder, about six months before the target. It is absent from the concurrent list ([concurrent] = 3). It cannot take away a prior-only `ahead`, but it belongs in the concurrent count if it qualifies.
   Fix: classify it in the M03 and M06 concurrent lists, or record why it is excluded.

## Checks passed
- Numbers against the paper: 15.6/28.5, 18.8/29.9, 30.6/41.4 (Table 2); 4.7% relative; 17.2% → 17.4% and 16.4% → 21.9% frame accuracy; 53% → 44%; 15.9% → 9.7%; 600 Hz; 5 of 6 channels; 108 words; 40 untranscribed sentences. 2014: 34.9 → 30.2 (13.5%), 21.3%, paired t-tests. 2016: 13% relative. All correct.
- Own arithmetic checked: 22.05, 24.35 and 36.0 means; 38.6% and 27.8% relative; 11.5 points; 1/7 ≈ 14.3%; "two to three times" the 13% gain.
- Quotes verified: "to confuse speakers instead of separating them", "varies drastically", "greatly improves", "after initial experiments", "the test data of the source sessions", "domain-adversarial training is applicable to a state-of-the-art session-independent" (the capital D is the review's).
- The early-stopping finding (BASE sentences of the source sessions are identical to the target's test sentences) is correct and important.
- Chronology: the 2017 lipreader (arXiv 2017-08) is correctly prior. No later held-out EMG-UKA result was found. The M06 tally's 2.85% WER candidate (arXiv 2602.01879) is EMG-to-speech voice conversion and was rightly not used.
- Citations: all 7 DOIs resolve to matching titles, venues and pages (2018-2318, 2014-301, 2017-421, 2016-340, 2010-382, ASRU.2005.1566521, 10.5220/0003169702950300). arXiv 1708.01565 matches (v1 2017-08-04).
- Format: English only; no pipeline words before the Appendix; Verdict has 5 sentences; `short` has no slot codes; M12 is not given a ritual section; state-of-the-art cells use "–" outside M03/M06.

2 major, 5 minor (7 findings).
