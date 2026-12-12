# Triage: correlation-based-multi-phasal-models-for-improved-imagined-speech-eeg-recognition

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Saha et al. Interspeech 2019, Sec. 3.5 and Fig. 4: a leave-one-subject-out 11-token confusion matrix for one held-out subject; the phonological-feature matrix diagonal is 73 of 132 (about 55%) | Verdict (now "averaged over all held-out subjects"), M12 usual approach and closing sentence, standing.prior_best, M12 audit (SA19 design, counts), notes p13 |
| 2 | accept in part | Sun and Qin Sec. III-A: INES maps imagined EEG to acoustic features of the spoken audio, so overt audio is a training-only target; IANES uses spoken EEG at test. Martin et al. 2014 stays under overt-trained model applied (no imagined data in training). Novelty narrowed to a jointly trained overt or articulated EEG view with imagined-only test; ahead kept | Verdict sentence 2, M03 usual approach, M03 audit design counts, Appendix, notes p14 |
| 3 | accept in part | Carvalho et al. Table 2: leave-one-subject-out accuracies 82/65/65/67/91 at AUC 0.47-0.56. Used as empirical chance-level floors (inference); the best row is 7-13 points above on four tasks and 8 below on /uw/, as is Saha et al. "Led Saha et al." is literally true and stays, with the /uw/ point added | Verdict sentence 1, M12 evidence paragraph, standing.basis, short |
| 4 | accept | DOI record created 2020-02-27 (online first), outside the ±6-month window | refs.json (prior), claims bullet, M03 and M12 audits (prior, counted) |
| 5 | accept | DAL is another corpus, within subject | slots M03 sota "–" |
| 6 | accept | Saha ICASSP 2019 and Interspeech 2019 report identical leave-one-subject-out values | Merged as one experiment in both audits; M12 2 of 6; M03 recount |
| 7 | accept | [1] stood after Saha et al. | Verdict sentence 1 |
| 8 | accept | The imagined-only comparison of support phases is Fig. 3, without spread; the blue rows use both phases at decode | Claims bullet 3 |
| 9 | accept in part | Process wording removed ("read on arXiv", "labelled from", "Earlier reads in this topic", reference notes); the tier label "pattern match" kept once, as the tier, since the Appendix must state the tier | Appendix, refs.json notes |
| 10 | accept | One denominator, 12 of 16 (one unclassified) | Verdict, M03, Appendix |
| 11 | accept | Body tightened to 6,819 characters | M03 state-of-the-art line and evidence, claims bullets |
