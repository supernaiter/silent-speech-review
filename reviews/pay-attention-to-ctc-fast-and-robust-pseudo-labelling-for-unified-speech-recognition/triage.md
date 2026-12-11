# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Table 13: Table 2's USR Base 36.0 is the 75-epoch run; at 50 epochs USR 37.6±0.7 against USR 2.0 36.2±0.5; at 75 epochs 36.0 against 36.1; App. C.5 states it | Verdict sentence 4; claims bullet 2; linkedin.txt |
| 2 | accepted | Sec. 8 sentence continues "since unlabelled data often comes from out-of-distribution sources" | Claims bullet 2 quotes it in full and credits the scope to the authors |
| 3 | accepted | DLLM-VSR uses the Huge USR 2.0 encoder with a diffusion LLM decoder, fine-tuned on LRS3; not "LRS3 labels only" | M02 State of the art line; verdict.json standing.today; notes l1 |
| 4 | accepted | Table 13 deviations are Base on LRS3; transfer to Huge on WildVSR marked as the reviewer's estimate | Verdict sentence 5; M12 WildVSR sentence (<!--calc-->) |
| 5 | accepted | ASR SD 0.1 in Table 13; 1.3 against 1.2 is within it | M12: claim holds for ASR only as "matches" |
| 6 | accepted | Table 7: USR with LM, USR 2.0 without; dropping the LM works against USR 2.0 | Claims bullet 1 |
| 7 | accepted | Table 3 is greedy; Sec. 5.1 / Fig. 3c: larger beams narrow the gap | M02 out-of-distribution sentence |
| 8 | accepted | Song 2021 and MPL are cited by the target, outside the lip-reading population | M02: described as cited by the authors (Sec. 2); novelty scoped to lip-reading and audio-visual studies (Appendix) |
| 9 | accepted | No offline-labelling count in this population | M02 Usual approach recast as "as in [Auto-AVSR]" without a count |
| 10 | accepted | RAVEn, Auto-AVSR and USR uncited in the Appendix line | Added RAVEn reference; cited Auto-AVSR and USR |
| 11 | accepted | 26.9 to 23.7 is the 30-labelled-hour setting; headline adds AVSpeech unlabelled hours; finding 1 | linkedin.txt |

Accepted 11, in part 0, rejected 0. Standing unchanged: new best at publication (17.6% against SynthVSR 18.2% without LM), unchanged today.
