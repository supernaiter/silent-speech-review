# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| H1 | applied | Csaky et al. Sec. 3.3: "Running the same decoding approach on all 10 sessions reduced cross-validated accuracy to 23.2%" and "Evaluating transferability between sessions was also not feasible". | M12 now says Csaky et al. pool sessions and could not evaluate transfer; M04 keeps them only as a recording precedent; claim table and audit notes corrected. |
| H2 | applied | Protocol judged, not dataset: held-out day, nested selection and label-permutation null are absent from the 114 dated priors and from the whole-wiki full-text matches; read priors each lack a part; repetition is eight held-out-day folds in two conditions. | M12 verdict changed to ahead, with the form of repetition stated; Verdict, 13-components table, verdict.json and row updated. |
| H3 | applied | Sato et al. 2024 is overt speech only and outside the population; Suppes et al. 1997: "For S1-S5 and all conditions EMG sensors also were recorded". | M05 priors are now Nieto 2022, Csaky 2025 and Suppes 1997 (all read); best comparable named; Sato 2024 removed. |
| H4 | applied | Published M12 table carried a candidate title with Chinese characters. | Chinese characters removed; English title kept. |
| M1 | applied | Sato et al. 2026 (arXiv v1, 31 May 2026, prior): overt and covert speech tasks, EEG with facial EMG and audio in every session, three speakers; no decoder. | Named as M04 and M05 state of the art; "deepest single-speaker corpus" wording removed. |
| M2 | applied | Target Table 1 lists UGR-MINDVOICE (overt, covert, 1-2 sessions); Khanday et al. 2026 compare foundation models on overt and imagined speech EEG. | UGR-MINDVOICE named by citation as same-group [concurrent] work in M04; the foundation-model benchmark named in M06; both in the Appendix and References. |
| M3 | applied | Whole-wiki full-text step run: 716 folders with imagined-speech and EEG terms, 21 with both a held-out-session and a permutation term, all 21 snippets read, none with the design. | Appendix M12 entry; deciding priors Maghsoudi and Shamma 2026 and Bhadra et al. 2025 added and cited; the absence sentence refers to the 114 dated priors. |
| M4 | applied | Zhang et al. 2026 (Communications Biology, 2026-10): leave-one-block-out with a within-block label-permutation null (20.01%), 57 participants. | Added as [concurrent] in the M12 state of the art; not counted as prior. |
| M5 | applied | MultiDiffNet Table 1: base 11.62%, with Mixup 12.12%; Sec. 3.3: unseen-subject statistics from "their own calibration trials"; its published review gives two of 14 held-out subjects. | M06 state of the art rewritten (base and Mixup values, normalization on scored subjects); held-out count placed in the reference note. |
| M6 | applied | Sec. 3.3: "is consistent with a large peripheral contribution ... without electromyography these readings cannot be separated". | M05 section now quotes and credits the authors; "largely peripheral" removed from the Verdict and LinkedIn text. |
| M7 | applied | The string "unseen day" is not in the paper; Sec. 2.8 says "a recording day the decoder has not seen"; Sec. 2.7 discloses the transduction. | Verdict and first claims bullet quote Sec. 2.8 and credit the Sec. 2.7 disclosure. |
| M8 | applied | Published ledger_tally, tally, counts and sota_candidates blocks differed from origin/main. | Both reused tables restored to the published blocks; this review's values only under keys suffixed with the slug; candidates and read lists appended. |
| M9 | applied | Combined design (paired overt condition and many sessions) exists in Sato et al. 2026; UGR-MINDVOICE pairs conditions over 1-2 sessions; Nieto et al. over three sessions on one day. | M04 states which prior meets the combined design; standard kept on that ground. |
| L1 | applied | Sec. 6: "Three imagined-speech results that would have appeared positive did not pass its checks". | M12 credits the authors' conclusion with a quote. |
| L2 | applied | The projection applies to covariance pipelines (Sec. 2.7). | Bullet now says the covariance rows of Table 4, including the nested estimate. |
| L3 | applied | Ambiguous "uncited here". | Now "not cited by the paper". |
| L4 | applied | Sec. 2.9 states the independence assumption itself. | Bullet dropped. |
| L5 | applied | The count measures the absence of a multi-session or held-out-day term, not participant number. | Table cell and audit design wording changed. |
| L6 | applied | Odyssey 2026 (23-26 June 2026) falls in the [concurrent] window. | Notes role set to concurrent; the topic-table read entry keeps the schema role used for deciding works read. |

Applied 19, rejected 0.
