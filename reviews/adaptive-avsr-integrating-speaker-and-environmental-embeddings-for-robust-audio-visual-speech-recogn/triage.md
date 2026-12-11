# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted in part | MMS-LLaMA Table 1 gives 1.9% at 0 dB babble (LRS3 + VoxCeleb2, 1,759 h), but its babble is from NOISEX (Sec. 4), not MUSAN as the finding says; AVUR-LLM Sec. 3.3.2 lists MMS-LLaMA at 2.7% under MUSAN babble. MMS-LLaMA is the best prior at 0 dB babble; MoHAVE-Large stays the best prior for speech, music and natural noise. | Verdict sentence 1; M06 State of the art; M03 State of the art; table cell M06; standing.prior_best; audit state_of_the_art metric and read_fulltext; reference added |
| 2 | rejected | The review's window is counted in calendar months, the convention used for every label in this collection (first public recorded as YYYY-MM). AVUR-LLM v1 (2026-03) is six months before the target (2026-09), so it is [concurrent]. The day-level gap is recorded in verification_status, and the Appendix now says the window is counted in months. The standing does not change: below the best either way. | Appendix dating line; extra.json verification_status; standing.today |
| 3 | accepted | Target Table 2: AV-HuBERT Base 7.2% at 0 dB babble; MoHAVE Table 5: AV-HuBERT-BASE 6.1%. Against the shared row the target moves 7.2 to 7.1 and MoHAVE-Large 6.1 to 4.1. | Verdict sentence 2; standing.basis |
| 4 | accepted | Sec. 5.3 says x-vectors "contain explicit information about noise scenarios, which explains the similarity" and that the two embeddings are redundant. It does not say the speaker gain is only noise. Table 1 shows losses at 5 and 10 dB (2.61 vs 2.52; 2.00 vs 1.91). The 0.03 maximum is over All Mix cells. | Verdict last sentence; M03 paragraph and verdict reason; short ("appears to be"); "no All Mix cell" |
| 5 | accepted | Sec. 2.2 and Sec. 5.1 describe an alternative noise set "to enforce a stricter separation" and report no significant difference without numbers. | Seen-noise bullet |
| 6 | accepted | The target's reference [22] is Wagner et al., ASRU 2023 (doi 10.1109/ASRU57964.2023.10389710), from the same group and audio-only. | M03 paragraph; Appendix; reference added |
| 7 | accepted | In the audit, isca-miao16-opendomain is labelled as visual scene features, not as an acoustic estimate. | Verdict ("6 acoustic, 1 from the visual scene"); M06 Usual approach; slots M06 note; audit note |

Counts: 5 accepted, 1 accepted in part, 1 rejected.
