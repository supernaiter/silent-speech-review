# Triage: personalized-one-shot-lipreading-for-an-als-patient

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Table 2: patient top-5 62.6, 68.1, 75.2, 83.2 (steps 5.5, 7.1, 8.0); five-speaker top-5 51.6, 58.7, 61.3, 69.4 | Verdict sentence 3 rewritten; M03 evidence gives top-1 and top-5 per step; "most of the gain" removed |
| 2 | accept | Supplementary Table 1: average 70.6 to 65.8, patient 81.4 to 74.9; Supp. Sec. 1.2 "accuracy drop at top-5 is higher than top-1" | M03 section; "contributes little" removed; notes t40, t41 |
| 3 | accept | Sec. 2: "create 1 hour of speaker-specific synthetic data on an average"; footage length not stated | M03 section and Usual approach line; Question 1; notes t42 |
| 4 | accept in part | Own-face rendering is new by count (0 of 375), but no run compares own-face with other-face clips and the Variational Encoders vary the cited VAE and adversarial adaptation families (Sec. 2.1); the gain is not attributed to the new design | M03 kept standard; the reason is written out explicitly as "not supported well enough to call" |
| 5 | accept | Sec. 3.1 claims priority on a personalised vocabulary; [2] is speaker-independent LRW and [4] is zero-shot | Verdict sentence 2; first claims bullet |
| 6 | accept | Sec. 3: the helper "can then either select one of the displayed words ... or manually assign"; the split is not given | Verdict, claims bullet, short; M02/M11 notes |
| 7 | accept | Evaluation is reported, one value per condition; the selection concern does not undo a named conclusion | M12 set to standard; the bullet moved to Questions |
| 8 | accept | M09 is offline data collection; M13 gives no figures for the deployed system | M09 cell "None evaluated", not applicable; M13 cell "Not stated", not reported |
| 9 | accept | One of the 4 (Siamese EEG) does metric matching on trained classes | Usual approach line: "3 enrol words absent from training" |
| 10 | accept | LipLearner Sec. 7.1 (16 participants), Sec. 8.2.2 (voiced enrolment, 81.67% unvocalised) | Verdict sentence 1; standing basis; notes p11, p12 |
| 11 | accept | SynthVSR Sec. 4.5: 36.7% to 27.9% LRS3 WER with 3,652 h of generated video | State of the art line; reference added [later]; notes p13, p14 |
| 12 | accept | Body was 6,763 characters but crowded | Trimmed; next-steps merged; body 6,775 characters with additions |
