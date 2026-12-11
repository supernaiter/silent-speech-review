# Triage of the evaluation of 2026-12-11

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | No open copy of Hernandez-Galvan et al. 2023 (BSPC, closed). Its condition is taken from two works in the collection: Carvalho et al. 2024 ("meta-training and meta-testing ... nearly perfect performance ... including the 11-class problem") and a 2026 systematic review ("12 from KaraOne ... Subject-independent meta-learning"). The 91.5% figure could not be traced to a source we hold, so no number is given. Prototypical meta-testing uses labeled support trials from the test subject; this is stated as an inference. | Added as a prior: leave-one-subject-out and few-shot counts 5 + 1 of 12. Standing now reads "35.82% without test-subject labels; near-perfect with few-shot labeled support". Verdict, short, standing, M12 usual approach and state of the art, slots, Appendix and audit updated. |
| 2 | accept | The TeleProNet abstract (Semantic Scholar, DOI 10.1109/APSIPAASC65261.2025.11248991) reports "93.84% accuracy on an 11-class task under a leave-one-subject-out setting" with few-shot prototypical classification. Full text closed, so the 8-subject and 3-shot details are not stated. | Cited as [concurrent] in the Verdict, M12 state of the art, standing.today and the Appendix. The "none reports" sentence was removed; a leakage-controlled evaluation is added to What the field needs next. |
| 3 | accept | Table 1: 12.12±0.38 vs 10.61±0.93. The 1.51-point lead clears both seed SDs. | Verdict, M12 and linkedin now give both variants. The conclusion is undone by the two-person test set, not by seed spread. |
| 4 | accept | Van Dyck Table 2 and Results: within-category pairs 48.8-55.7%; phone/word pairs up to 93.2%. | Verdict no longer states "near chance" for KARA ONE as a whole. M12 gives both the within-category and the cross-category figures. |
| 5 | accept | Table 1: 15.55-11.62 = 3.93 and 17.57-12.12 = 5.45, against EEGNet 0.65. | Claims bullet 2. |
| 6 | accept | Sec. 3.3 reports calibration trials; the scored overlap comes from main.py. | Verdict says "in the released code"; M03 wording and linkedin updated. |
| 7 | accept | Saha et al. 2019, Sec. 3.3, describe the earlier KARA ONE works as "14-fold where the model is trained on 13 subjects' data and tested on the 14th". | Corpus paper classified as leave-one-subject-out (as described by a later work); counts updated. |
| 8 | accept | Saha Table 5: 28.08 (EEG) and 53.36 (phonological features). Panachakel Table I caption: S01 to S08. | M12 seen-subject sentence. |
| 9 | accept | Appendix Table 2: MI EEGNet 43.89, MultiDiffNet 40.25. | Claims bullet 3. |
| 10 | accept | arXiv:2610.20954v1 Sec. 4.1: "No cross-subject cell reached its per-participant threshold on any corpus" (KARA ONE phoneme and word cells under leave-one-subject-out; not 11 prompts). | Cited as [later] in M12, standing.today and the Appendix. |
| 11 | accept | Format. | Leading dash removed from the M06 and M03 state-of-the-art lines. |

Counts: 10 accepted, 1 accepted in part, 0 rejected. Gates after triage: check_review 0 FAIL with 1 WARN (read budget, 9 papers); verify_quotes 0 missing; audit_tally exit 0 for both topics.
