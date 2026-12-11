# Triage: spatiotemporal-encoding-signatures-of-covert-speech-revealed-by-source-localized-eeg-and-fmri

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Supplementary Information (publisher MOESM2, sha256 3e07ef73...), Note S2: channel-level SVM 26.23% ± 6.41% vs 27.26%, paired p = .079, r = 0.79; authors' script opensource_step30_channel_level_svm.m uses twelve 50-ms window means per channel and training-fold z-scoring | Verdict sentence 3; M06 section rewritten around the authors' control (1.03-point gain, calc); Question 1 and M06 next step rewritten; short; slots M06 note; notes s1, s2, s7; t35 removed |
| 2 | accept | Crossref and abstract of Guo et al. ICASSP 2025 (doi:10.1109/ICASSP49660.2025.10889189): 54 subjects, no accuracy in the abstract; target ref. 50 | Standing scoped to the 57-participant set; verdict.json basis; Appendix same-group line; reference added; notes g1 |
| 3 | accept | Zhang et al. NeuroImage 2024 abstract: 32 participants, simultaneous EEG-fMRI, fMRI spatial constraints on EEG source localization; target ref. 26 | Verdict cohort claim limited to decoders; M05 strength sentence; M06 caveat on the dropped fMRI constraint; Appendix; reference added; notes z1 |
| 4 | accept | Supplementary Note S11.3-S11.4: 27.26% to 25.74% (p = .001); "fixed linear operator" caveat is the authors' | Reading-confound item credits S11 and gives the drop; calc marker removed |
| 5 | accept | FAST Sec. VI-C: one-utterance input is 2 s, covering the text display | Individual-specificity item reworded: null holds for the SVM on a 600-ms window; what transfers is unresolved |
| 6 | accept | Supplementary Note S12.3-S12.4: ocular components alone 25.91%; lateral eye-movement components +3.44 points, 40 of 57 participants | Reading-confound item and Verdict sentence 5; slots M11 note; notes s5, s6 |
| 7 | accept | doi-10.3389-fnhum.2025.1668935 decodes EEG only from the bimodal dataset; four papers share one four-participant dataset | M05 usual approach says "on two datasets"; Appendix states the counting rule |
| 8 | accept | FAST Table III: 28.4% one utterance, 34.7% five | verdict.json standing.today |
| 9 | accept | Crossref: v3 retitled; cited title is v1 (posted 2022-05-25) | Reference 4 note and v1 URL |
| 10 | accept in part | Note S11.2 states per-ROI baseline subtraction, column-wise z-scoring and one-versus-all linear SVM; the channel-level script fits z-scoring on training folds, but the source-space fold handling and the box constraint are not stated | Question 3 reduced to the open items |

Counts: 9 accepted, 1 accepted in part, 0 rejected.
