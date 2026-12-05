# Triage of the evaluation (17 findings)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Sequential dual-view refinement is 0.23 / 0.33 / 0.85 points worse (Sec. 5.4; Table 16: 7.159 / 3.939 / 4.739) with matched adapters and passes | M06 section now reports the matched control; rank-24 / 4B clause removed; Verdict and verdict.json reworded |
| 2 | applied | Repeated separable effects: message-only arbiter 1.52 / 1.33 / 1.60 (Sec. 5.4); joint message training 0.06 to 0.58 with one seed (App. A.4). A signal-reading LLM corrector predates it (UADF, arXiv 2402.05457, Abstract, read) | M06 verdict downgraded from ahead to standard; Verdict, slots.json, verdict.json, LinkedIn text |
| 3 | applied | Target Sec. 2 cites deliberation with signal access and embedding messages; UADF read | M06 paragraph credits the authors' lineage and UADF [new ref]; boundary is any signal (Appendix) |
| 4 | applied | Fiedler 2025 (arXiv 2501.09459) is a T12 text decoder cited by the target (Table 13) | Added to all three populations (26 included, 17 prior); BEST and the BART word decoder named via the target; recall 0.88 on seeds and 0.65 over included |
| 5 | applied | BIT App. H: other leaderboard entries use a single model with a single seed | M12 count now at most 8 of 17; BIT removed from the seed-spread count; Appendix and slots |
| 6 | applied | BIT 1.76% on T15 public (Sec. 5.1) is below LightBeam's 2.08%; protocols differ (10-seed mean against one 29-model submission, target App. D) | M06/M07 state-of-the-art lines give the per-split best with both citations; Verdict cites both; verification_status |
| 7 | applied | The paper scopes the claim to end-to-end (Sec. 4.2); LightBeam appears without LLM correction in Table 15; BIT gives no T15 private value | Claims-outrun bullet 1 rewritten; "both lower on every split" removed |
| 8 | applied | BIT App. P, Table 8: end-to-end WER 15.67 to 15.34 and 11.06 to 11.00 when fine-tuning data are excluded | M12 paragraph adds BIT's exclusion test; question kept |
| 9 | applied | LISA prompts with a list of top text predictions (Sec. 4.5); only DConD-LIFT adds phonemes | M06 paragraph citation order fixed |
| 10 | applied | MoDAl first public 2026-05; caption gives 95% CI over five seeds | Labelled [concurrent]; "(95% CI, five seeds)" |
| 11 | applied | Five of nine gaps lie below 0.4 | "at or below one seed SD" |
| 12 | applied | Garbled sentence | Rewritten as "lower WER than every other end-to-end decoder" |
| 13 | applied | BIT shares Y. Zhang, L. He, N. Mesgarani with the target | Appendix: "Same-group prior" line |
| 14 | applied | Process-like phrasing in the Appendix and audit inclusion rules | Appendix rewritten ("25 further matches, none in the population"); audit inclusion rules, candidate reasons and novelty_check keys reworded |
| 15 | applied | The target cites the time-masked Transformer as NeurIPS 2025, vol. 38 | Reference container updated, arXiv id kept |
| 16 | applied | LightBeam labels its columns public / private; BIT names the '25 public leaderboard | Open item replaced by the protocol difference of finding 6 |
| 17 | applied | Follows findings 1 and 2 | linkedin.txt rewritten around the standard M06 position |

Accepted 17, rejected 0. Body after triage: 6,994 characters.
