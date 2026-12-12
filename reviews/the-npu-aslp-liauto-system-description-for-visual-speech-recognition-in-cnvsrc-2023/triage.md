# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | The standing task is challenge data only; the CNVSRC 2024 open track allows extra data (T170 30.06%), while the fixed-track 30.46% (T237) follows the same data rules (CNVSRC 2024 Table 5). | Verdict sentence 1; verdict.json short and standing.today; linkedin.txt |
| 2 | accepted | 30.4679% in the system paper (Table 1, R2) is listed as 30.46% on the CNVSRC 2024 leaderboard (Table 5). | M07 State of the art line and table cell give both values; standing.today notes 30.4679% |
| 3 | accepted | GUA-Speech (arXiv 2312.07254, Dec 2023, [concurrent]) reports one system at 38.09% (Table 1; Abstract) with RNN LM shallow fusion. | Verdict sentence 3 cites it as the runner-up's single system; refs.json; notes u1, u2; standing.basis |
| 4 | accepted | Both Abdelaziz 2017 papers use ROVER over audio-only and video-only recognisers; all 3 prior ROVER users have audio-only members, so the step is voting with no audio member. Ahead under rule (a) still holds against prior work. | M07 Usual approach line; M07 slot note |
| 5 | accepted | Dev data entered training (Sec. 3.1), so a Dev/Eval gap is not run spread. | M07 sentence replaced: repetition across two tasks is the only one offered, no repeated runs |
| 6 | accepted in part | Leaderboard 41.05% against 41.06% in the paper (CNVSRC 2023 Table 4); the review states no multi-speaker value, so nothing in the text changes. | verification_status.standing (already recorded) |
