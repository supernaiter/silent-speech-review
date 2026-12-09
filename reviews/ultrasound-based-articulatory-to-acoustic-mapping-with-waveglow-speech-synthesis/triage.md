# Triage of the evaluation (16 findings)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Hueber & Bailly 2016 Sec. 4.1.3: perceptual tests used speaker A only; 10 listeners; two sets of 15 sentences; MLSA with white-noise excitation; notes c9 corrected, c23-c25 added | M12 State of the art; Appendix M12; notes.json |
| 2 | applied (option a) | Any-signal setting, consistent with the published 2019 continuous-vocoder review; Taguchi & Kaburagi 2018 read (30.1% listener WER, 65 mngu0 sentences, five listeners per sample, Sec. 4.2) and cited as best comparable; ultrasound subset stated as 3 of 15, 1 scored from image-driven synthesis | Verdict; M12 section; Appendix M12; verdict.json; M12 audit (slug keys, read_fulltext) |
| 3 | applied | p = 0.037 is a significance level and both Conformer arms share mel + HiFi-GAN; M06 state of the art now Tongue2Speech with its conditions; Conformer reference dropped | M06 State of the art; slots M06; extra.json; M06 audit slug key |
| 4 | applied | Tongue2Speech Sec. 5-6: Whisper Medium, one male TaL1 speaker over six sessions, Day 1 excluded; M12 state of the art is now listener-based (Taguchi 2018), the ASR figure labelled as a proxy | M06, M12 sections; slots; extra.json |
| 5 | applied | Notes t21 records only that baseline smoothing is not described | Claims bullet 2 reworded; question kept |
| 6 | applied | 2019 Fig. 3: 55.03 copy-synthesis vs 18.59 all-predicted, so the mapping dominates; ceiling inference replaced by "cannot be split" | Claims bullet 2 |
| 7 | applied | Count now 3 of 15 ultrasound priors (confirmed), any-signal 17 stated separately | M12 Usual approach; slots M12 (matched 3); extra.json; M12 audit slug key |
| 8 | applied | M08 state of the art now an F0 result on the excitation step: 10.49 Hz F0 RMSE, 10.32% v/uv error, EMA 2018 (Taguchi Table 1), as in the published 2019 review | M08 section; slots M08; extra.json; M08 audit slug key |
| 9 | applied | Sec. 4 "By informally listening"; reworded as the authors' informal report | Verdict; verdict.json |
| 10 | applied | "term search" replaced by "keyword match"; "text layer", "no source available", "no source text" removed | Appendix; extra.json; audit slug keys |
| 11 | applied | Range is for WaveGlow-EN (0.27/0.01) | M06 paragraph |
| 12 | applied | Table usual-approach cells now "..., of 15 prior" with the confirmed count | slots M06, M08, M12 |
| 13 | applied | Six same-group priors named | Appendix M06; extra.json lineage |
| 14 | applied | "Cross-signal example" | Appendix M06 |
| 15 | applied | Sessions not stated in Sec. 2.1 | row en.session "Not stated (setup in Csapó et al. 2017)" |
| 16 | applied | Verdict M12 sentence now cites the best comparable work [Taguchi 2018]; verdict.json, row and .md Verdict identical | verdict.json; Verdict |

Counts: 16 applied (one by option choice), 0 rejected, 0 unverified.
