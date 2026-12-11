# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Table 2: noise input drops WavLM to 0.319 and HuBERT to 0.243; only automatic MOS stays high (3.98). WavLM 0.319 is below FESDE's 0.331, so the timbre claim is not undone; w/o-Acoustic keeps 0.732. | Verdict sentence 4; M08 voice-prompt sentence (worded as a suggestion); M12 restricted to the quality claim, other metrics credited; linkedin.txt |
| 2 | accept | Wiki texts: arXiv 2502.17465 (TTS stage), 2402.15011 (answers played as TTS audio), doi 10.1007/s41133-016-0001-z (speech synthesizer); none predicts the voice. Geng et al. use the Dutch-iBIDS single-word production data (stereotactic EEG). | M08 evidence paragraph names all three plus the signal of Geng et al.; ahead basis stated as first scalp EEG/MEG recording-predicted voice prompt plus the matched MEG result; Appendix novelty check extended; three references added |
| 3 | accept | 1.44 is FESDE EEG Sentence in Table 1. | Verdict: "(Table 2) ... (at most 1.44, Table 1)" |
| 4 | accept in part | MEG-MASC text: audio "synthesized using Mac OS Mojave" text-to-speech, voices varied every 5–20 sentences. The voice names and "three female" are not in the dataset text in the collection, so they are not stated. | M12 adds that MEG targets are TTS audio; next-experiment bullet moved to MEG-MASC voice identification; Brennan narrator bullet dropped for length |
| 5 | accept | Table 1 re-runs are speech-output results on the same corpora. | Verdict sentence 1; verdict.json short and standing basis |
| 6 | accept | 4.35 is the mean automatic MOS (Table 1, Appendix A.3). | Claims section bullet |
| 7 | accept | BrainECHO v1 resamples MEG to 100 Hz; v1 spells "bandpass filtered". | M06 sentence restricted to EEG preprocessing; notes p4 quote corrected; p18 added |
| 8 | accept | Crossref 10.18653/v1/2025.findings-acl.142: same title, pages 2762-2778, seven authors. | Reference 4 and refs.bib |
| 9 | accept | Body was at the cap. | M06 codebook sentence cut; body 6,937 characters |

Counts: 8 accepted, 1 accepted in part, 0 rejected.
