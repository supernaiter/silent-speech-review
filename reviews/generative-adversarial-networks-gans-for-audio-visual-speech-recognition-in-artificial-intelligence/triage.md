# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | accepted | Kang et al. 2021 (hal-3326002-frontal) applies frontalizers, two GAN-based (Table 1), before an LRW lip reader and reports word classification scores (Table 3); Cheng et al. 2019 (arxiv-1911.06095) and Kumar et al. 2019 (arxiv-1901.10139) report accuracy with 3DMM- or GAN-generated training video; all three had been excluded as lacking a result and are now included. SynthVSR (arxiv-2303.17200, 2023-03) trains on speech-driven synthetic lip video. Keywords extended (frontalization, 3DMM, view synthesis, synthetic lip video, lip animation); the 58 matching prior or unresolved recognisers were read at the matching passage, giving 6 earlier designs (adds Estellers and Thiran 2012, virtual frontal views). New recall sample (30 of 51) held no further earlier design. | M06 set to standard; Verdict sentence 2; M06 section; table count 383 of 389; Appendix; audit decisions, dated_counts, usual_approach, read_fulltext, recall_check; 5 references added; short |
| 2 (major) | accepted | Cell by cell (Table 2 vs Sensors Table 2): drift 0.2/0.1 clean, 1.9/0.9 noisy; GFP-GAN gains 0.4/0.2 clean, 0.9/0.4 noisy. The clean gain is twice the drift. | Verdict sentence 3; claims bullet 1 heading and body; short |
| 3 (minor) | accepted | MV-LRS is not public; Ma 2021 trains on LRW + LRS2 or LRS3. Afouras Table 2: TM-seq2seq AV + extLM 8.5% (LRS2), 7.2% (LRS3), the same MV-LRS + LRS data. | Verdict sentence 1; standing prior_best and basis |
| 4 (minor) | accepted | Afouras Table 2: TM-CTC AV + extLM 8.2% on LRS2, above the target's baseline of 7.0%. | Claims bullet on the LRS3 baseline |
| 5 (minor) | accepted | Sec. 4.5: "calculated as ((512 × 8)/1024) × 10", which is 40. | Energy and storage bullet |
| 6 (minor) | accepted | The Sec. 4.4 sentence is ambiguous; Sec. 6 states the GAN architecture "improved on the performance of the AVSR framework". | M06 section now quotes Sec. 6 |
| 7 (minor) | accepted | deep_avsr README: AV model 29.1% / 22.1% at 0 dB on LRS2; the target's noisy rows are 29.4% / 22.4% at an unstated SNR (stated as such). | Claims bullet 1 |

Counts: 7 accepted, 0 in part, 0 rejected.
