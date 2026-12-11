Evaluator: a language model separate from the writer

# Evaluation: MEBM-Speech (arXiv:2603.02255v1, 27 Feb 2026)

Sources checked: wiki `arxiv-2603-02255-mebm/source/sc_text.txt` (v1, the target itself; manifest sha256 1a918ef7…); Landau et al. 2506.10165 (wiki text, Table 2 and Sec. 1.5-1.6); LibriBrain 2506.02098 (wiki text, Table 3); NeuroVAD (wiki `pmc-7218843-neurovad`); the organisers' PMLR 276 report (elvers26a.pdf from the PMLR asset link, pp. 69-89; landing page `citation_publication_date` 2026/11/21); MEGConformer arXiv:2512.01443v1 PDF (Table 1); arXiv API for 2603.02255, 2506.02098, 2506.10165, 2512.01443, 2602.18253, 2608.25204. Cross-checked against the work dirs `megconformer-…`, `meg-to-meg-transfer-learning-…`, `libribrain100-…`. `check_review.py` on a scratch copy: 0 FAIL, 0 WARN, body 6,914 characters.

## Findings

1. **Major. M06 section misreads Table 1.**
   Text: "Only removing both the BrainMagic encoders and the BiLSTM hurts, at 85.59±0.20: the detector needs one long-context path, and either suffices."
   Evidence: Table 1 gives "w/o BM Encoder 88.36±0.13" (0.98 below the full model, about four seed SDs) and "w/o BM Encoder + Multi-scale Conv 87.91±0.13" (1.43 below)<!--calc-->. Both drops are well outside the seed spread. The authors themselves write "Removing the BM Encoder leads to the largest performance drop" among single removals (Sec. 3.2). The BiLSTM does not replace the BM encoders (88.36 vs 89.21 without the BiLSTM), so "either suffices" is false.
   Fix: "Removing the BrainMagic encoders costs about one point (88.36±0.13) and removing them with the BiLSTM costs 3.75 points (85.59±0.20)<!--calc-->; only the two added branches sit inside the seed spread." Change the related bullet in "Where the claims outrun the evidence" ("the ablation ranking, built from differences of 0.2 points or less, does not") to "the ranking of the two added branches, built from differences of 0.17 points or less, does not".

2. **Major. The headline is compared across two different holdout sets, and the matched concurrent comparator is missing.**
   Text (Verdict, verdict.json `standing.task`): "The system scores about 89% F1-macro on the competition's online test server … below the Standard-track best of 92.18% and the Extended-track best of 95.6%"; `task`: "F1-macro on the competition holdout".
   Evidence: Elvers et al. (Sec. 2, p. 72): submissions "were scored automatically against the public leaderboard holdout set … Final rankings were computed on an independent holdout set". The paper's "official online test server" is the public-leaderboard set. 92.18% and 95.6% are on the final set. On the public-leaderboard set, MEGConformer arXiv v1 (1 Dec 2025, [concurrent], already reference [8]) Table 1 gives "Top-1 91.66%", "Top-10 88.89%" and its own 88.90% for speech detection. So about 89% sat at roughly the top-10 line, about 2.7 points below the public-leaderboard leader<!--calc-->. The review cites [8] only in the Appendix. The MEGConformer review in this pipeline already separates the two sets and quotes 91.66%. The MEBM review should be consistent with it.
   Fix: name both sets in `standing.task`. In the Verdict and `standing.paper`: "about 89% on the public-leaderboard holdout, level with the concurrent top-10 line (88.89%) and below the leader at 91.66% (MEGConformer v1, Table 1) [8]; on the independent final-ranking holdout its team scored 90.74% …".

3. **Major. `standing.at_publication` contradicts `prior_best`.**
   Text: `"at_publication": "below the best"` with `"prior_best": "68.04%, organisers' reference model"`. The `basis` also says "the competition's own final ranking, settled before the arXiv version".
   Evidence: 89% is above 68.04%, so "below the best" can only refer to concurrent scores. The rule is "standing at publication against the best prior comparable result". The final-ranking scores were first made public with the PMLR report (2026-11) or on the leaderboard around the NeurIPS 2025 workshop, which is [concurrent] for a Feb 2026 target. Neither is prior. The MEGConformer evaluation raised the same contradiction (its finding 2).
   Fix: `at_publication`: "above the only prior score (68.04% reference); below [concurrent] public-leaderboard and final-ranking leaders". Reword `basis` to match.

4. **Minor. The 95.6% Extended-track state of the art leaves out its decisive condition.**
   Text: "95.6% for the Extended-track best" (M06 State of the art, table cell, `standing.today`, short, LinkedIn).
   Evidence: Elvers et al. Sec. 3.3: "one approach required a closed-set audio database and therefore has different applicability assumptions from open-vocabulary decoding (see Sherlock Holmes Team, 2025)". Sherlock Holmes holds the 95.6%.
   Fix: add "(Sherlock Holmes, using a closed-set audio database)" wherever 95.6% is given as the state of the art, or name SHINE's 95.1% as the best Extended-track entry without that condition.

5. **Minor. The BiLSTM state-of-the-art sentence counts this team without saying so.**
   Text: "all three Extended-track speech prize winners added bidirectional LSTM heads".
   Evidence: Elvers Table 1 lists the three Extended-track speech prize winners as Sherlock Holmes, SHINE and I love silksong (this paper's team).
   Fix: "both other Extended-track speech prize winners (Sherlock Holmes, SHINE) also used bidirectional LSTM heads [3] [later]". This also shows that the recurrent head was shared by concurrent top entries, which supports the `standard` verdict.

6. **Minor. "Balanced hidden session" is not the organisers' wording.**
   Text: "on the organisers' balanced hidden session the best entry reached 51.44% F1-macro". LinkedIn: "near chance on a balanced session".
   Evidence: Elvers Sec. 3.4.4 says "hidden track evaluations … For balanced Speech Detection, the best score was 51.44% F1-macro". No session is named, and the prize went to NeuroAI, not this team.
   Fix: "on the organisers' balanced hidden track the best entry (another team) reached 51.44% …". Make the same change in linkedin.txt.

7. **Minor. "The earliest score on this task" is too broad.**
   Text: "the 68.04% of the organisers' published reference model, the earliest score on this task [2]".
   Evidence: LibriBrain (arXiv 2506.02098v1, 2 Jun 2025, nine days before 2506.10165) Table 3 reports speech detection on the test split over 10 seeds: F1 0.8989, balanced accuracy 0.7082, AUROC 0.8644. That is a different metric (not F1-macro), so 68.04% is still the right like-for-like prior.
   Fix: "the earliest F1-macro score on this task".

8. **Minor. The split behind 68.04% is not stated, but the review treats it as a holdout score.**
   Text: `standing.prior_best` "68.04%, organisers' reference model" under a task defined "on the competition holdout".
   Evidence: Landau et al. Table 2 and Sec. 1.6 give "F1macro = 68.04%" without naming the split. Elvers Sec. 3.3 calls it the "reference model baseline of 68%".
   Fix: add "(split not stated)" to `prior_best`, as the MEGConformer review does for its unnamed set.

9. **Minor. M03 row: the table contradicts its own verdict.**
   Text: M03 "Squared-error regression; selection on sessions 11-12" | usual "Framewise classification loss" | `standard`.
   Evidence: the table shows the paper departing from the usual approach. The Verdict calls this the paper's "first stated innovation" and says it "is not scored against the framewise baseline". NeuroVAD already output a per-time-point class probability (softmax). So `standard` may be defensible, but the row gives no reason, and the slot has no audit (matched null).
   Fix: set the M03 note to "Probability output has a NeuroVAD precedent; regression vs classification not compared". Otherwise mark M03 as changed with an audit.

10. **Minor. The concurrent population leaves out competition workshop papers on the same task.**
    Text (Appendix): "[concurrent] 3".
    Evidence: Elvers Sec. 3.1 lists speech-detection teams with papers, including SHINE (Xu et al., 2026), Sherlock Holmes Team (2025) and Parameter Team. The audit's concurrent set has only MEGConformer, MEG-to-MEG transfer (2602.18253) and LibriBrain100 (2608.25204, first public 25 Aug 2026, inside the ±6-month window, so correctly [concurrent]). The prior counts (4) are unaffected.
    Fix: screen the workshop papers that Elvers Table 1 links. At minimum, write "[concurrent] 3 with a source text; further competition entries listed in [3] not screened" in the Appendix.

11. **Minor. LinkedIn post carries the same set mixing as finding 2.**
    Text: "about 89% F1-macro on the competition's online test server … On the final-ranking holdout the team scored 90.74% … below the 92.18% Standard-track and 95.6% Extended-track winners."
    Evidence: as in finding 2. The rest of the post matches the review: NeuroVAD precedent, 0.17-point gain below one seed SD, unmeasured gradiometer claim, tuning on reported sessions, Extended-track listing.
    Fix: "about 89% on the public leaderboard, around the top-10 line and below the 91.66% leader; 90.74% on the final ranking, below the 92.18% Standard-track winner". Apply finding 6 as well.

12. **Minor (cross-review consistency). The LibriBrain venue differs between reviews.**
    Text: this review gives "*arXiv preprint*, 2025" for 2506.02098. The MEG-to-MEG review gives "NeurIPS 2025 Datasets and Benchmarks Track".
    Evidence: the arXiv record comment says "Under review" and has no journal_ref.
    Fix: no change here unless an accepted venue is confirmed. Flag it so the MEG-to-MEG review can be aligned.

Checked and correct: Table 1 values 89.34±0.24, 89.17±0.19, 89.21±0.17, 89.17±0.21, 85.59±0.20; 0.17 < 0.24 SD; removal costs 0.13-0.17 for the two added branches; 204 gradiometers, 100 Hz, 12-s windows, five checkpoints × 99 thresholds selected on Sherlock1 sessions 11-12; "approximately 89%" and "strong generalization to unseen sessions" (Sec. 3.2); "without degrading performance" (Sec. 1); future work on real-time and cross-subject use (Sec. 4). Elvers: 90.74% I love silksong Extended, 92.18% Parameter Team, 95.6% Sherlock Holmes, 51.44% balanced hidden, about 78% speech frames in all splits, +21 points from smoothing, 306-channel common template, Extended-track confirmation of extra data, PMLR 276:69-89, 2026, author order. NeuroVAD: gradiometers only "considering their effectiveness in noise suppression", LSTM with per-time-point class probability. LibriBrain and Landau priors dated June 2025 (prior). MEGConformer Dec 2025 and LibriBrain100 25 Aug 2026 correctly [concurrent]; Elvers (Nov 2026) correctly [later]. Speech-detection numbers (68.04, 92.18, 95.6) agree with the MEGConformer review and its evaluation. The prior MEG detector set (NeuroVAD, Jayalath 2024, LibriBrain, PNPL 2025) is the same four that the MEG-to-MEG review counts. arXiv ids 2603.02255, 2506.10165, 2506.02098, 2406.04328, 2208.12266 and 2512.01443 match their titles. DOIs 10.3390/s20082248, 10.1038/s42256-023-00714-5 and 10.21437/Odyssey.2026-18 match. Format: English only, no pipeline words before the Appendix, `short` has no slot codes, no M12 section, body within limits, gates clean.

Count: 12 findings (3 major, 9 minor).
