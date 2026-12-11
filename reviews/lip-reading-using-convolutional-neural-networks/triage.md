# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Kim et al. 2023 (arXiv 2302.08102) Table 5 gives 4.17% mean WER on speakers 1, 2, 20 and 22 with 5 minutes of adaptation data; the split is stated in Sec. 4.1. | Verdict sentence 1, standing (prior_best, today), short, M12 State of the art; reference added |
| 2 | accept | Jeon et al. Sec. 4.6: their LipNet rerun gives 16.341% WER against the reported 11.4%. SIFLip Table 1 lists LipNet at 17.5 unseen. | M12 evidence paragraph; standing basis |
| 3 | accept in part | PCPG (arXiv 2003.03983) compares 11.2% with LipNet's unseen-speaker 13.6% and 11.4%, so it is relabelled as an unseen-speaker study. LRNeuNet, LipNet + LipsID and 3D-ResNet50-TCN-CTC (Jeon Table 2) and LCSNet (SIFLip Table 1) are added as decoders without source text. The count is now 17 of 37. HLR-Net is not added because the NAVIR table was not checked. | Audit decisions and usual approach; Verdict, M12 Usual approach, slots M12, Appendix |
| 4 | accept | Zhang et al. 2020 (Entropy 22:1367) Sec. 8.3: a model trained on 6 speakers scores 82.82% on those speakers and 50.32% on 9 unseen speakers. | M12 evidence; reference added |
| 5 | accept | The full sentence in Sec. 3.3.3 ends "considering the differences in evaluation methodology and dataset complexity". | Claims section, LipNet bullet |
| 6 | accept | Sec. 3.2 gives 1,600 training videos; 28,775 / 1,600 is about 18. | M12 Usual approach (the Verdict clause was removed) |
| 7 | accept | The audit label for the remaining 20 covers overlapped-speaker, random and unstated splits. | M12 Usual approach now reads "report no unseen-speaker test" |
| 8 | accept | Two training speakers against 28 or 29 in LipNet, Jeon et al. and Wu et al. (all read). | Slots M03 set to behind; field "28-29 training speakers (LipNet split)"; note points to M12 |
| 9 | accept | A grep finds neither "CTC" nor "connectionist" anywhere in the target. | M06: "CTC is named nowhere in the paper"; the 40 characters plus blank reading is marked as the reviewer's inference; no longer counted as a departure |
| 10 | accept | The State of the art cell must use the same condition. | M06 cell set to "–"; M12 cell labelled "Nearest protocol ... without test-speaker data" |
| 11 | accept | The LipNet 95.2% against 88.6% point appeared twice. | The claims bullet now refers back to the Verdict; the Miled loss bullet was dropped for length |
| C1 | accept (coordinator point) | Kumar et al. (IRE Journals 9(6), December 2025, doi:10.64388/IREV9I6-1713196) report WER 17.06% and CER 7.12% on GRID, the same values to four digits. Their paper describes Conv3D blocks of 64, 128 and 256 filters, a CTC loss, an 80/10/10 speaker-independent split and 70 epochs, and its reference list does not cite the target. The target was published online on 2025-07-21, so its figures came first. Neither paper states how the two relate. | Verdict last sentence; M12 evidence; question to the authors; reference added ([concurrent]); open item in extra.json |
