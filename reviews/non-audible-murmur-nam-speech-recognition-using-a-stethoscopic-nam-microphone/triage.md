# Triage: Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | The 2003 quiet row has 0.28% insertions, so its test has about 360 words. That size cannot produce 93.5%, 92.7%, 83.2% or 65.7%, so the two tests differ. Our own check of the 38 values in Figs. 7-12 puts the smallest fitting test at about 600 words, not 800. Either way, 0.17 points is one or two words. | M03 "Against retraining" sentence; Verdict sentences 1-2; standing basis and prior_best; Appendix standing line; Question 2 reworded; verification_status |
| 2 | accept | The paper limits the statement: "in this experiment the different initial models do not have a serious effect" (Sec. 2.2). The authors themselves call MAP from normal-speech priors "not high" (Sec. 2.3). | Bullet removed. The MAP initial-model effect is credited to the authors in the M03 section. |
| 3 | accept | Sec. 2.4 claims "equal performance". At six passes Fig. 12 gives 92.4% and Fig. 10 gives 93.5%, i.e. 7.6% against 6.5% word error, 17% more errors. | New claims bullet "Combined against MAP" |
| 4 | accept | IEICE 2006, Sec. 3.5: the male speaker read 1,255 Mainichi newspaper sentences twice (2,510 utterances). The 24 test newspaper sentences were recorded separately (Sec. 3.6). | M03 data paragraph (stated as an inference); "Speaker-independent" bullet; Question 1; reference added |
| 5 | accept | Interspeech 2005, Sec. 3: 93.9% silicone and 88.9% stethoscopic, with 350 adaptation and 48 test utterances. DOI 10.21437/Interspeech.2005-149, first public 2005-09, so [later]. | Verdict, State of the art, table cell, Appendix, audit state_of_the_art, extra.json |
| 6 | accept | Fig. 11 gives 92.7% at six passes, 0.63 points below 93.33%, on a different test. | M03 data paragraph |
| 7 | accept | The cell crossed sensors. | M03 cell now reads "93.9% with a silicone microphone (stethoscopic 88.9%), other test, 2005" |
| 8 | accept | "Label-matched" is the wrong term here; the issue is the amount of data. `short` used unexplained method names. | "data-matched"; `short` rewritten |
| 9 | accept | The DOI record lists vol. V, pp. V-708-711. | Volume and pages updated in refs.json, so the .bib and References change too |
