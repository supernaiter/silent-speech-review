# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | TaLNet* keeps scheduled sampling (Sec. Comparison with Baselines); the cell with neither transfer nor scheduled sampling is not in Tables 1 or 3. | Verdict "main overreach" sentence; claims bullet 1 shortened |
| 2 | accept | Angrick et al. 2019 Sec. 2.5: "We used a separate dataset for training our Wavenet model." Boundary justified (signals measured at the articulators or face); claim narrowed to acoustic-decoder transfer. | Verdict sentence 2; Appendix M03 boundary; M03 audit boundary_note and read entry; refs |
| 3 | accept | Csapó et al. 2020 arXiv v1 2020-08; Gaddy and Klein 2020-10; both move to prior under the 2021-05 online date; neither transfers an acoustic decoder. | Appendix M03; M03 audit date_note |
| 4 | accept | LipSound Sec. 2.1: generator "similar to the Tacotron2 system" with location-sensitive attention; DOI 10.21437/Interspeech.2019-1393 confirmed. | Verdict; M06 paragraph; Appendix M06 (cross-signal priors 2); M06 audit; refs |
| 5 | accept | BLSTM uses STRAIGHT features, TaLNet* mel plus Parallel WaveGAN (Sec. Comparison with Baselines). | M06 paragraph |
| 6 | accept | TaL corpus arXiv v1 2020-11-19 predates both target dates; standing remains first of its kind because it is concurrent. | Verdict sentence 1 |
| 7 | accept | Abstract sentence quoted in full. | Claims bullet 2; notes t18 |
| 8 | accept | Zheng et al. Sec. 4.2: "speaker-independent one without speaker-dependent finetuning"; one vocalized test utterance per speaker; iFLYTEK. | Verdict sentence 1; notes s5 |
| 9 | accept | arXiv 2104.13332 (2021-04) trains on paired data; pre-trained encoder only in a loss. | Appendix M03 concurrent count 6; M03 audit labels |
| 10 | accept in part | The current gate splits joined pids and reported 0 FAIL before and after; the read pid is now listed first in each multi-version reference for robustness. | refs.json pid order |
