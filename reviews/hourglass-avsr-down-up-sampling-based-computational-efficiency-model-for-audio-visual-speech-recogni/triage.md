# Triage: Hourglass-AVSR evaluation (11 findings)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target Table 3 (CA 33.7, ML 33.9 single); NPU-ASLP Sec. 1 fused 31.21%; MLCA Table 4 XMU +ROVER 31.88; Table 1 ASR 39.8 vs 30.0 (9.8 of 13.2 points) | Verdict sentence 1, standing in verdict.json, new claims-outrun items on "even surpassing" (Sec. 3.4) and the audio-baseline share of the MISP2021 gap, short, linkedin.txt |
| 2 | accept | MLCA Table 4: 30.57 single, 29.13 ROVER | M06 state-of-the-art line, standing.today |
| 3 | accept | MRE Sec. 3.1 decimates only the FullCNN; target Eq. 3 pairs adjacent frames (n/2 elements) | Verdict sentence 2, M06 down-up paragraph, audit note; verdict stays standard |
| 4 | accept in part | Target Sec. 1 cites ref. 19 as in-layer summation; keyword run's single prior match was a false positive | Fusion usual-approach line ("at least 1"), Appendix lower-bound wording; XMU named through the target's reference, not added as a reference |
| 5 | accept | Table 1 CA-AVSR dev22 ASR 26.6 | Claims-outrun bullet |
| 6 | accept | Sec. 3.2 states pre-computed features for all three; footnote marks two | Claims-outrun bullet |
| 7 | accept | 144.2/48.2 are model minus ASR, not visual branch alone | M06 paragraph |
| 8 | accept | Process narration in verification_status | extra.json: query_vision_wording removed, rank-1 item rewritten as fact |
| 9 | accept | Table 2 evaluates the 4x model on four sets | short rewritten |
| 10 | accept in part | Cell now states "48 of 49 keyword-matched"; matched kept at 48 with the Appendix listing what the 48 contain | slots M06 field, Appendix |
| 11 | accept | Dai Table 4: NIO 3,300 h, LRW-1000; target Sec. 3.4 multi-channel explanation | Verdict sentence 1 names multi-channel audio and LRW-1000; hours discrepancy in standing and verification_status |

Counts: 9 accepted, 2 accepted in part, 0 rejected. Standing stays "below the best".
