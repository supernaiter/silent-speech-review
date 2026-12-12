# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | SpikGRU2+ Table 1: 75.3% spiking on DVS-Lip (cea-4613773-sgrulip, 2024-06, concurrent); MTGA Table 1: 75.08% (arxiv-2404.11979, 2024-04, concurrent); target Sec. II-A cites Liu, Ge and Li 2024 (Information Sciences 675:120660). 72.10% stays the best prior figure. | Verdict; M06 visual-stream paragraph; needs next (75%); new question; Appendix; refs; audit visual_stream and read entries; slots note |
| 2 | accepted | v1 energy section compares with "ANN counterparts with the same network structure"; v2 Table III uses a ResNet+LSTM ANN. | M13 paragraph |
| 3 | accepted | NAVIR reports GRID sentence recognition, not DVSlip-Audio word AVSR. | slots M13 sota set to "–"; State of the art line labels it another task |
| 4 | accepted | NAVIR Sec. II-C names "DVS-Lip-Audio [25]" without results. | Appendix; audit state_of_the_art note |
| 5 | accepted in part | Independent-sample assumption stated; the point now also rests on the missing run spread. Paired error not computed (per-item outputs are not published). | M06 paragraph |
| 6 | accepted | Sec. IV-F says "clean and noisy audio samples from the DVSlip-Audio dataset" and uses a four-block SPN; the 88.63-89.93 vs 87.60 comparison mixes training conditions. | Claims section: "apparently test samples"; "exceed" comparison dropped |
| 7 | accepted | Target names only [7] and [9] as non-causal (Sec. IV-E). | M13 Usual approach |
| 8 | accepted | Guo et al. counted under concatenation and cross-attention. | Appendix; audit note |
| 9 | accepted | Wording of short. | verdict.json and slug.verdict.json short |
| 10 | accepted | Three wiki ids of one NAVIR paper in reference 6. | refs.json pid reduced to arxiv-2609.24391 |

Counts: 9 accepted, 1 accepted in part, 0 rejected.
