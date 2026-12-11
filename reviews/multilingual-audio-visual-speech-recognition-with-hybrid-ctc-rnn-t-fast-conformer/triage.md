# Triage: multilingual-audio-visual-speech-recognition-with-hybrid-ctc-rnn-t-fast-conformer

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | 0.8% vs 0.9% from one run each, no spread in either paper; audio-only 0.7% (Table 2). | standing.at_publication "level with the best"; Verdict sentence 1; short; linkedin.txt |
| 2 | accept | Yeo et al. arXiv v1 2023-09-15, target v1 2024-03-14: [concurrent] by one day; Yeo applies Whisper language id and labels to VoxCeleb2/AVSpeech for FR, IT, ES, PT (Sec. 2.3). | Appendix exact window dates; M02 section "Ahead by result, not by design"; Verdict; audit verdict rule now (b) only; verification_status |
| 3 | accept | 0.6 is a ten-run spread of a Spanish visual-only model (Ma et al. Table 4). | M02 sentence reworded as indication, names the 5.6-point average gain |
| 4 | accept in part | Whisper-Flamingo is [concurrent] (2024-06) but its 0.76% appears in the arXiv revision of Nov 2024 (Sec. 4); the Interspeech version reports only 433 h rows. | Verdict sentence 1, standing basis, Appendix note, new reference |
| 5 | accept | Reading the 26 keyword-matched studies at the matching passage: 7 train a neural transducer (Makino 2019, Rose 2021, Rose 2022, Serdyuk 2021, Serdyuk 2022, SimulLR, LP Conformer); 19 mention or tabulate. Rose 2021 calls its single transducer loss "the CTC loss function" citing Graves 2012. | M06 Usual approach, Appendix, slots n=7 matched=7 confirmed, audit keys |
| 6 | accept | Table 5: V 47.7 to 45.9. | M06 closing sentence; Verdict says "0.2 points audio-visual" |
| 7 | accept | Table 1 non-English columns sum to 1,228. | M02 Usual approach |
| 8 | accept | MuAViC Sec. 4 evaluates "Whisper Large V2"; target says only "Whisper Large". | Different-scorers bullet |
| 9 | accept in part | The population is the published setting (share or transfer a model across languages); four entries are word-level, command or lip-to-speech systems whose cross-language step uses human labels, so the 15/16 labels hold. Afouras et al. 2020 added as an earlier English automatic-label design. | M02 Usual approach wording; Appendix justification; new reference; audit |
| 10 | reject | check_review.py counts the body including the rendered table: 6,946 before triage, 6,977 after (limit 7,000). | none |
