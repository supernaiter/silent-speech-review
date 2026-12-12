# Triage: robust-audiovisual-speech-recognition-models-with-mixture-of-experts

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | applied | BPO Table 1: 9.2 / 14.5 / 56.5; AVATAR 9.11 How2 (AVATAR Table 1), prompted Whisper 7.60 VisSpeech (Peng et al. Table 2) are lower | Verdict sentence 2, verdict.json standing.today and short, ref-5 note, M06 and M03 state-of-the-art lines and cells, linkedin.txt |
| 2 | applied | AVFormer Table 2: 100% model 16.39 ± 0.11 VisSpeech, 64.63 ± 0.79 Ego4D | Verdict sentence 1 and 5, standing prior_best and basis (lead 7.43), M03 evidence |
| 3 | applied | EVA Table 2: 59.9 without experts, 57.2 with | Verdict sentence 4, linkedin.txt |
| 4 | applied | AVFormer Sec. 4.2 ground-truth boundaries; EVA Sec. 4 segmentation unstated | Verdict sentence 1, standing basis; the separate claims bullet merged into it |
| 5 | applied | EVA Sec. 5 concedes AVATAR on How2; Sec. 2 first-use claim | Verdict sentences 1 and 3 |
| 6 | applied | EVA Table 2 How2 10.3 vs BPO OWSM-ft small 10.8 | Claims bullet reworded; question added |
| 7 | applied | Run spread missing is typical; protocol mixing kept in the claims section | M12 set to standard in slots.json and extra.json |
| 8 | applied | Gan et al. 2007 Sec. 3.3: "approach is similar to the mixture of experts (ME) architecture" | Appendix, M06 section, audit design label, notes entry g1 |
| 9 | applied | EVA Sec. 3.3: only the second FFN of each block is replaced | linkedin.txt |
