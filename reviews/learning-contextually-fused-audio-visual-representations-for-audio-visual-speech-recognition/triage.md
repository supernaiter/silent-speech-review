# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| F1 | accept | LiRA Table 1 row "LiRA-Supervised [15] Supervised 87.4" cites Ma et al. (target ref. 36); the target copies that row, so it is not a mislabel. Table 3 shows DC-TCN 88.4, so the listed lead is 0.5, not 0.8. | Mislabel claim and "0.8" removed; claims item reduced to the missing 88.5% ensemble; first question replaced; Verdict sentence rewritten. |
| F2 | accept | Lee et al. (arXiv:2012.04124, Dec 2020; ICLR 2021), target ref. 25, pre-trains an audio-visual transformer by contrastive masked embedding prediction, tested on video and sound classification only. | Verdict and M03 name it; Appendix and M03 audit decisions list it as excluded (no speech evaluation); ahead kept as first use for lip reading. |
| F3 | accept in part | The LiRA margin is one number each and the spread comes from SyncVSR; the LRS3 evidence is within-paper only. Ahead by design (a) still holds: no prior lip-reading encoder masks and predicts from context, and the recall sample has no prior match. | Basis narrowed to design (a); spread stated as a conditional with calc marker; "shown on two datasets" removed. |
| F4 | accept | arxiv-2209.01383 Table 3 "Ours (w/o S.D., Scratch) 90.4"; ICASSP 2022 (May 2022, DOI 10.1109/ICASSP43922.2022.9746706) falls in the concurrent window. | Claims item, Appendix M12 entry, standing basis, M12 audit key; reference added. |
| F5 | accept | Sec. 3.2.3 describes no word-boundary input; SyncVSR trains with audio-token targets. | Verdict, standing task/today, Appendix wording; question on word boundaries added. |
| F6 | accept | Target is a single model; best earlier single model is DC-TCN 88.4%. | Verdict first sentence, standing prior_best, short, M12 note. |
| F7 | accept | v1 PDF (sha256 34dbecc...) has no AV-HuBERT mention; the paragraph is v2 only. | Authors' caveat sentence now names the July 2022 revision. |
| F8 | accept | arxiv-2205.14295 authors: Jing-Xuan Zhang, Gen-Shun Wan, Jia Pan; AV-HuBERT re-trained on full faces. | Appendix concurrent list; audit decision note. |
| F9 | accept | USR 2.0 Table 2 Base LRS3: "USR✓36.03.2 3.0" against USR 2.0 36.2. | State of the art line and M03 table cell note USR 36.0%. |
| F10 | accept | Sec. 3.2.1 "Viterbi decoding without language model"; number of runs not stated. | Decoding wording, "likely" with calc marker, "one number per configuration, no repeats reported". |

Counts: 9 accepted, 1 accepted in part, 0 rejected. Standing unchanged (new best at publication; margin now stated as 0.5 over the best single model and 0.4 over the ensemble).
