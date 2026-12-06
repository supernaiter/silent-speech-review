# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Sec. 3: frames are z-normalised over the training set independently for each speaker, so both arms use the target speaker's own frames. | Verdict last sentence rewritten (the adversary adds to normalisation); the novelty is narrowed to the adversary, and the M03 usual approach states that normalisation also uses unlabelled target frames; the 15-20 s figure excludes normalisation statistics (claims bullet, inference); question on the statistics added; notes t88 corrected, t94 added. |
| 2 | applied | Shinohara 2016 Abstract and Sec. 3.2 (labelled noise domains); Serdyuk et al. 2016 (arXiv 1612.01928, prior); Sun et al. 2017 (DOI registered 2017-02, inside the window, so [concurrent]). | Verdict and M03 name the acoustic precedents; the boundary is stated as the published rule for non-acoustic decoders; Shinohara has one role (deciding prior, acoustic) in text and Appendix; two references added. |
| 3 | applied | The Appendix split summed to 16 plus the target. | M03 now reads "16 unique studies ... besides the target"; Appendix says "the target included". |
| 4 | applied | arXiv 1807.07860 is talking-face generation and decodes no speech or text, so it fails the inclusion rule. | Excluded in the appended keys only: [later] 12, 8 naming gradient reversal; the appended note explains the difference from the earlier 6 of 18 (narrower phrase set). |
| 5 | applied | Luo et al. supplementary Table 1 gives per-speaker WER (17.96, 9.20, 6.46, 4.72, mean 9.59) without a test. | M12 state of the art rewritten (neither design dominates); appended state-of-the-art metric corrected; slots cell updated. |
| 6 | applied | Table 4: 18.7% to 24.1% word accuracy. | Verdict gives +5.4 points (inference). |
| 7 | applied | References [18], [28], [29], [39] and [41] of the paper; Sec. 2 and Sec. 4 framing. | Wang and Hahn 2015 and the authors' normalisation priors named in the M03 usual approach; [39] and [41] listed in the Appendix. |
| 8 | applied | The fields narrate our own process. | Hash fields removed from the review JSON; version, population and status fields rewritten; the chance-level item dropped. |
| 9 | applied | The wording describes our own process. | Appended entries now read "no prior study", "dates from the venue month or arXiv id, else year", "versions merged", and list the excluded record types. Published keys untouched. |
| 10 | applied | The Appendix should give plain data. | Appendix wording rewritten ("also in the table", "full-text pattern over all signals"). |
| 11 | applied | The published review of the 2016 lipreader gives M13 not applicable (offline); Sec. 5.4 is a suggestion. | M13 set to not applicable; retraining cost kept as a claim and added as a question. |
| 12 | applied | The ledger of Potamianos and Neti records MAP then MLLR adaptation of speaker-independent audio-visual HMMs. | M03 usual approach and reference note corrected. |
| 13 | applied | SIFLip Sec. 5: implicit (visual-text alignment) and explicit (gradient reversal) disentanglement. | M03 state of the art, reference note and appended metric corrected. |
| 14 | applied | Sec. 3: consecutive source speakers; seeds not stated (t27). | M12 paragraph adds that the configurations share source speakers (inference). |
| 15 | applied | Figure values used come from the text. | Notes and status fields read "Fig. 3 and Fig. 4 values as given in Secs. 5.3 and 6". |
| 16 | applied | Publisher record: EUSIPCO 2021, pp. 46-50, doi:10.23919/EUSIPCO54536.2021.9616266. | Reference updated with DOI; arXiv id kept. |

Applied 16, rejected 0, unverified 0. Removed for length: the 8-of-9 development-pairs sentence in M03 (the repetition claim rests on Table 4).
