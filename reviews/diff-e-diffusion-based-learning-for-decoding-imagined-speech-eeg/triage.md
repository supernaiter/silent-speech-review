# Triage of the evaluation: Diff-E

21 findings (9 major, 12 minor): 20 applied, 1 rejected, 0 unverified. No verdict changed (M02 standard, M06 standard, M12 behind).

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | main.py:194-218 keeps the best test accuracy and best test AUC separately; the paper gives no selection rule (§3.4), so the Table 1 values can only be said to possibly be such maxima. | Verdict; M06 body; claims bullet 2; en.json key_result |
| 2 | applied | A maximum over test epochs can bias both arms, so "upper bound" does not follow; the gain is measured on test-selected epochs and its size is not established. | Verdict; M06 body |
| 3 | applied | The rule for ahead needs repetition; the ± unit is unstated, there is no per-subject paired result, and epochs are selected on the test set. Verdict stays standard on that clause. The later results are now context only. | Verdict; M06 body; slots M06 note |
| 4 | applied | The authors claim the first for imagined-speech EEG (§1, t2); DreamDiffusion (arXiv 2306.16934, 2023-06) predates the arXiv v1 and is [concurrent]. "Earliest diffusion EEG decoder" is removed; 0 prior is kept within the stated population. | Verdict; M06 Usual approach; Appendix M06; refs.json |
| 5 | applied | Full-text scan over 1,026 unique EEG studies (1,118 folders) first public up to 2023: generative hits are only the target's versions. Count stated at the target date. | Verdict; M06 Usual approach; slots M06; audit M06 at_target_time_<slug> |
| 6 | applied | MultiDiffNet Table 13 (c21, c22): DDPM off, decoder used 19.22 / 13.76, decoder not used 19.22 / 11.36 (seen/unseen). | M02 State of the art; slots M02 sota |
| 7 | applied | DML (doi 10.1109/TNSRE.2021.3096874) read: five-fold CV (c18). Added to the population (32), to read_fulltext and to the M12 rule_of_three entry; DAL, DML and EEG-Transformer are the three read cross-validated priors. | M12 body; Appendix M12; audits M02, M12 |
| 8 | applied | M06 audit rebuilt from the published table; a key-by-key diff of the published fields is empty. This review's values sit only in slug-suffixed keys and appended candidates. | M06 audit |
| 9 | applied | Git log of the clone: utils.py and models.py last changed 2023-03-16, main.py and evaluation.py 2023-03-28; later commits touch only README.md. | notes.json questions; extra.json code dates and verification_status |
| 10 | applied | DAL Eq. 3 (c20) with α = 0.9 (c1): cross-entropy 0.9, MSE 0.1. | M02 body; notes c1 |
| 11 | applied | §4.2 (t78): the w/o-DDPM row trains encoder and classifier separately, so it does not test a joint loss. | M02 body |
| 12 | applied | Audit usual_approach.design counts studies with no autoencoder, VAE or reconstruction term; other training-only objectives are not excluded. Reworded to "no autoencoder, VAE or reconstruction term" (27 of 32 after the population change). | M02 Usual approach; M06 Usual approach; slots M02 field |
| 13 | applied | The cross-validation count is a pattern-match upper bound. The Verdict now rests M12 on the three read priors, and the count, where given, carries "pattern match, upper bound" (24 of 32); the M06 count carries its scope. | Verdict; M12 Usual approach |
| 14 | applied | Conditions added: the ensemble uses Diff-E's fixed-seed 20% test on spoken speech (c23, c11); MultiDiffNet 11 classes, chance 9.1% (t79). | M06 State of the art and body |
| 15 | applied | The reading covered named passages, not whole papers. "Read in full" replaced by "Read (passages with the cited values)" with sections. | Appendix M06, M02, M12 |
| 16 | applied | The audit scope is up to 2023 or year unknown; scope now says so. "Added by hand" replaced by "2 same-group studies outside the ledger pattern", also in the audits. | Appendix M06, M02; audits M02, M12 |
| 17 | applied | Target ref [31] (DML, TNSRE 2021, doi checked on Crossref) is a prior and now in the population; ref [11] (NeuroTalk, arXiv 2301.07173) is [concurrent] and named in Appendix M02. | Appendix M02, M12; refs.json; audits M02, M12 |
| 18 | rejected | The chance count (18 of 32) is a secondary design inside the new M12 topic over this review's target-time population, which includes two studies outside the ledger pattern; no verdict rests on it. The finding's fix allows this justification. The published chance-reference table stays untouched (append-only rule; nothing from this review needs to be appended there). | none |
| 19 | applied | The ablation without the DDPM is the w/o-DDPM row, 46.59% (t32), set against CSP-SVM 46.27% (t26). | Claims bullet 4 |
| 20 | applied | EEG-Transformer uses 10 selected channels and its own recordings (c24), so its omission from Table 1 is not a fault. Clause dropped. | M12 body; notes c24 |
| 21 | applied | Stray reader file contained a model name. Deleted. | notes.reader.json removed |
