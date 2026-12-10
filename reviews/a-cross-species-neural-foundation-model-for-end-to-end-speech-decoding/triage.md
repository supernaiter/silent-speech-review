# Triage of the evaluation (2026-12-10)

| # | Decision | Reason / evidence | Where applied |
|---|---|---|---|
| 1 | applied | The spread now comes from DCoND 8.39 ± 0.22 (SD, 5 seeds; arXiv 2411.10657 App. A.1 Table 4). That gives about 0.31 for the difference of two runs. The 1.65-point lead is about 5 times this and the 0.76-point lead (7.24%) about 2.4 times, so `ahead` rests on both figures and stays. | Verdict s3; M03 paragraph; verdict.json standing.basis |
| 2 | applied | The 7.877% rerun from the released encoders (arXiv 2611.29457 Table 15; App. C, unreleased phoneme-level encoders) is now in the standing, `short`, M03 State of the art and the M03 text. The release of the encoders is asked as a question. | Verdict s1; M03; verdict.json short and today; slots M03 sota; questions |
| 3 | applied | Table 4 is validation PER, and App. A.4 allows the validation recordings into pretraining. The text says so, and Table 8a (7.24%) is named as the exposure-free evidence. Validation PER without the T12/T15 recordings is asked as a question. | M03; questions |
| 4 | applied | The text now says "most of the gain". The from-scratch Transformer's share (about a third of 4.28 and 2.52 PER points) is credited with the authors' Sec. 5.1 wording. BIT-TFS holdout WER is asked as a question. | Verdict s3; M03; questions |
| 5 | applied | The 7.24% run is described in the App. P wording, the Table 8 caption mismatch goes to the questions, and "no substantial difference" is challenged (0.89 points, 14% relative). | M03; claims bullet 3; questions; row limitations |
| 6 | applied | A PER spread now supports the PER difference: DCoND's 0.46 PER SD, set against the [concurrent] POSSM's SDs below 0.1. The M12 seed argument is removed. | Claims bullet 1 |
| 7 | applied | The M12 section is dropped. M12 is a table row only (state of the art "–", "One value per cell."), and `incidental` is now []. | draft; slots M12; extra/plan incidental |
| 8 | applied | The all-years M06/M07/M12 counts are replaced by counts from three benchmark-population audits cut at first public before 2025-05. The old audits are retired. | M06/M07 Usual approach; table; Appendix; extra topics |
| 9 | applied | The step_role tag count is replaced by the design count: 4 of 5 decoders use a phoneme CTC encoder plus n-gram LM, and Feng et al. decode end to end. | M06; slots M06; Appendix |
| 10 | applied | 9.76% is now attributed to Table 1 of the target (9.7% in Lessons). DCoND is cited at 8.06% from its own Table 1. The notes rows for the target's table now point to the target. | M06; notes r24d |
| 11 | applied | NDT and POYO (cited in the target's Sec. 2) and POSSM [concurrent] are named in M03. The boundary is justified in the inclusion rule (Appendix and audits). The POSSM reference is added. | M03; Appendix; audits; refs |
| 12 | applied | Every candidate has a decision, the population pids are added, and the tally is written (confirmed_unique 5). The Card 2024 exclusion is stated. | M03 audit; Appendix |
| 13 | applied | The JSON state of the art now matches the cells (target 6.35% / MAS-BIT later / LightBeam concurrent). s06 is given the role concurrent. | extra.json topics; notes s06 |
| 14 | applied | The authors' comparator is credited as the [concurrent] 7.98%. Row evidence entry 1 is rewritten as an author claim. | M03; row evidence |
| 15 | applied | The text now notes the change from a GPT-3.5 merger with ten models to a GPT-4 merger with 29 models. | M07 |
| 16 | applied | The Verdict now carries [concurrent] on LightBeam and labels 1.76% as "'25 public, final version". The M06 sentence uses the 8.00% yardstick. | Verdict |
| 17 | applied | The latency and bidirectional caveats are kept only as a contradiction of the authors' own Sec. 6 deployment claim. The Sec. 5.1 vs App. P inconsistency is stated. | Claims bullets 2 and 5 |
| 18 | applied | The 21 is labelled as entries matched in the main text only, with versions counted separately. | Appendix |
| 19 | applied | The read lists now match the state-of-the-art lines (MAS-BIT is read under M03 and M06), and the "online state of the art" labels are dropped. | Appendix; audits |
| 20 | partly applied | `changes_from_first_plan` is removed. The plan key is renamed to `main_text_pattern`, the extra.json key to `main_text_only_entries`, and the row location "Full text" becomes section names. `inherited` stays because SKILL.md requires that key. `review_basis` / `evidence_kind` "full_text" stay because they are fixed schema values set by the row builder. | plan.json; extra.json; row evidence |
| 21 | applied | The 1,162 keyword count is no longer used. M07 now counts the 5-decoder benchmark population. | M07; Appendix |
| 22 | applied | The evaluator's wording is used: "on an adapted version of this encoder … within 0.58 points on '24". | M06 |
