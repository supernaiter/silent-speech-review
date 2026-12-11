# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | CMA MUSAN babble 22.7/9.9/4.0/2.2/1.8 (Whisper-Flamingo Table A2, CMA row); UniVPM 4.0 at 0 dB (CMA Table 1); CMA + MoHAVE babble average 7.3 (MoHAVE Table 3). Best prior at 0 dB is 4.0, best babble average 7.3. | Verdict sentence 1; M06 State of the art; slots M06 sota; verdict standing; extra best_prior; refs (kim2024cma added); notes c1, c2, m5, m7 |
| 2 | accept | AVUR Sec. 3.1 sets SNRs "as in [12]" (Whisper-Flamingo, LRS3-mixed babble from 30 speakers, Sec. 3.3); its AV-HuBERT row 34.9 at -10 dB equals Shi et al. Table 2 (LRS3 babble), not Table 5 MUSAN (28.4); LLaMA2-7B decoder. | Verdict; M06 State of the art (AVUR now cited as a different protocol, 10.18-point gap removed); standing.today; audit state_of_the_art now MoHAVE (prior); notes a5, a6, s5, wf1 |
| 3 | accept | Music: 7.86/2.9/2.04/1.74/1.63 vs MoHAVE-Large 8.2/4.0/2.6/1.8/1.8; averages 3.23 vs 3.7. Not a matched win: one run per cell, noise clips drawn per paper, pre-training unstated. | Verdict sentence 2; standing.paper / prior_best / basis |
| 4 | accept in part | MoHAVE-Large 553M active / 1.0B total (MoHAVE Table 2) verified; MIR-GAN 469M and MoHAVE beam 50 not verified, not added. | M06 State of the art; standing.basis; slots M13 note; notes m6 |
| 5 | accept | AD-AVSR Sec. 3.2: the T1 x D1 mask multiplies the audio features and is added back, enhancement within the audio stream. Excluded: 20 of 223, usual design 203 of 223, now consistent with the earlier topic-table decision. AV-RelScore cited as the per-time-step reliability precedent. | Verdict; M06; Appendix; audit decisions/usual_approach/tally; slots M06; refs (hong2023watch added); notes h1, d2 |
| 6 | accept | Authors name audio-only and visual-only settings (Sec. 4.3); the "audio" comparison is to a different, larger model. | Ablation bullet reworded as an inference with the query-branch reading of Eq. 2-3 |
| 7 | accept | Logit scaling of one query against one key block within a softmax redistributes attention between audio and video keys per frame, i.e. within-utterance stream weighting at a different position; no ablation against feature weights. | M06 paragraph on placement |
| 8 | accept | Target does not state where the AV-HuBERT rows come from. | Verdict: "one identical, cell for cell, to published results" |
| 9 | accept | AD-AVSR first page: SVC '25 (ACM MM 2025 workshop), doi 10.1145/3728425.3759905 resolves. Duplicate [concurrent] note on AVUR fixed. | refs.json xue2025adavsr, su2026avur |
| 10 | accept | en.task, en.key_result, en.limitations were empty. | Row fields via fill_row --en |
