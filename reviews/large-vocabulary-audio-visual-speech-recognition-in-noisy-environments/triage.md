# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Wand and Schmidhuber 2020, Sec. 4: a network is trained on the "output logits of the single-modality networks, whose weights are frozen"; Talle and Wichert 1999: "combination of the class hypothesis of the trained MLPs for each channel by means of a single layer perceptron". Both are word-level, small-vocabulary, without reliability input. Absence check widened to logits, class hypotheses and output scores: 7 hits, each read at the passage. | Verdict, M06 section (closest and earliest priors named), slots M06 note, short, Appendix, audit design_counts and fulltext_step; verification_status notes Meier et al. 1996 as an open comparison |
| 2 | accepted | Table III (every SNR and clean), Table IV (15.28 vs 19.44), LSTM-DFN 20.29, 512-cell BLSTM 16.14 (Sec. VI). | M06 section: repetition sentence |
| 3 | accepted | Perception studies, corpora, visual-only, lip tracking, enhancement and generation records were among the 130. 23 removed, 7 versions merged; 100 prior remain. | Audit candidates, Appendix, slots n/matched, extra.json |
| 4 | accepted in part | One label per study now; usual approach = fixed or tuned stream weights 33 of 100, neural encoder fusion 24 (default among 2018-2021 systems); 19 remain not determined and are reported as such. | Usual approach line, table, Appendix, audit |
| 5 | accepted | The None model is a separately trained later model; wording changed to "which suggests". | M06 section |
| 6 | accepted | Sensors 2022 Table 7: RA 13.82 (***), all but image distortion 13.75 (***); Sec. 6.1 "image distortion estimates were actually detrimental". | Verdict |
| 7 | accepted | Ma et al. 2021 Sec. 3: transformer LM trained on LibriSpeech, LRS2 and LRS3 transcriptions, shallow fusion. | Verdict; notes s12 |
| 8 | accepted | Raw body was 7,030 characters. Trimmed to 6,995 raw (6,740 by the gate). | Whole body |
| 9 | accepted | Clean-LRS2 value removed from the M06 state-of-the-art cell and line; it stays in the standing. | slots M06 sota, M06 State of the art line |
| 10 | accepted | Wand 2020 named as closest decision-level prior; the Petridis 2018 sentence dropped for length (representation-level, outside the boundary). | M06 section, references |
