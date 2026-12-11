# Triage: audio-visual-speech-modeling-for-continuous-speech-recognition

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Bengio, NIPS 15 (2002), Sec. 5 and Table 1: continuous M2VTS digits, 37 subjects, 5-fold cross-validation, word order not used, Noisex noise; AHMM 4.8% at 15 dB, no clean audio-visual value. | Verdict sentence 1; M06 State of the art; verdict.json standing.today; audit state_of_the_art; reference added as [later] |
| 2 | accept in part | Option (i): M06 is the decoder slot, so it covers the MLP/HMM state estimator. The verdict stays ahead on result, but the margin is now credited to the acoustic model (audio 3.4% to 1.4%); fusion adds a non-significant 0.2 points clean (Sec. IV-C); the comparator is the authors' own version; the 1998 version gives no spread. | Verdict sentence 2; M06 heading and verdict paragraph; short; standing.basis; slots note |
| 3 | accept | Audit labels: the 7 continuous-task studies include all 4 out-of-step designs. The in-step / concatenated / late-combination design count is 7 of 11 (Duchnowski, Meier, Potamianos 97, Krone, Talle, Matthews, Vogt). | Usual approach line; slots M06 field and matched; audit usual_approach pids; Appendix population |
| 4 | accept | Sec. IV-E: "not significantly different across the models"; SDs 0.5, 0.9 and 0.8 overlap. | Verdict sentence 3; M06 noise paragraph |
| 5 | accept | Separately modelled streams: 8 of 11, of which 6 continuous and 5 from other groups. | Verdict sentence 4 (calc); Appendix population; duplicate "Prior work" bullet removed for length |
| 6 | accept | Sec. III-B4: "The method used for final experiments however was to automatically estimate the acoustic SNR from the test data"; only Table III uses the estimate. | Oracle weights bullet; notes t43 |
| 7 | accept | Sec. IV: same 37 speakers in train and test; one recording per cut held out from a separate session; offline. | Row en.speaker, en.session, en.mode |
| 8 | accept | Wording rule. | Appendix candidates sentence ("keyword matches", slot-filled tier) |
| 9 | accept | IDIAP RR 98-02 (the ECCV 1998 version, doi 10.1007/BFb0054771) gives 43.9%, 3.4% and 2.6%, identical to ICSLP 1998. | Verdict sentence 1 citation; Appendix versions note; standing.prior_best; reference added |
