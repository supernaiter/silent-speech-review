# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | doi-10.1109-icassp.2016.7472088 has source text (Abstract; Sec. 3; Fig. 1): RBM-initialised deep autoencoder, fine-tuned on 15 k-means viseme clusters, bottleneck features fed to an LSTM. Labelled in the audit; named as closest prior. | Verdict; M06; Appendix; refs; audit decisions; notes q1-q5 |
| 2 | accept | (a) isca-wand17_lipread has source text: feedforward + LSTM trained from random weights. (b) Recount: labels 9 of 14, unsupervised pre-training 6 of 14, fixed 5 of 14 (the 2016 model is fixed while its LSTM trains). (c) arxiv-1701.05847, 1709.00443, 1709.04343 use the published OuluVS2 40/12 protocol; with 1710.07161/07168 and the 2016 AVLetters protocol, 10 of 15. | Verdict; M06; M12; Appendix; slots (M06 14/9, M12 15/10); audit |
| 3 | accept | arxiv-1701.05847 Table 1 caption: end-to-end models use 40 training/validation and 12 test subjects; leave-one-subject-out marks only the baselines. | Notes p5 condition; M06 sentence removed in trimming, protocol stated in M12 |
| 4 | accept | The 500-word figure cannot refute a 9-word claim. Reworded to "untested"; the 79.45 versus 79.6 comparison is stated as an inference from task size, marked as the reviewer's calculation. | Verdict; M12; verdict.json; linkedin.txt |
| 5 | accept | Target Tables 4-5: "HOGc + HOG d + MBH [6]"; no seen-speaker split is given for the reference. | Verdict; claims-outrun bullet; standing |
| 6 | accept in part | The 2016 Multimedia Tools and Applications paper exists (doi:10.1007/s11042-015-2774-3), but its accuracy and protocol could not be checked against the source, so it is not used as an anchor; the 91.13% is quoted secondhand by pmc-12749688-multistream with no protocol. 90.67% is now given only as a later value under its own split. | standing.today; Verdict; verification_status |
| 7 | accept | State-of-the-art cells were on the full LRW vocabulary, not the target task. | slots M06 and M12 sota "–"; M06 line names no-boundary 93.2% (95.0% with) and audio-token training |
| 8 | accept | The target attributes the HMM only to ref. [6]. | Appendix boundary text; audit inclusion rule |
| 9 | accept | "labelled" was ambiguous. | Verdict; M06; slots field |
| 10 | accept | Body trimmed to 6,933 characters (LRW-arms bullet and sentence-level bullet removed). | Whole body |
