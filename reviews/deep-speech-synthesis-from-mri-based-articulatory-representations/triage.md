# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Yu 2021 Table III gives 5.51 dB average MCD (3D-CNN+BiLSTM) and Table IV STOI 0.43, with image input and a neural vocoder; Csapó 2020 keeps the LP residual. | Verdict sentence 1; standing.prior_best and basis ("no ASR-based intelligibility score"). |
| 2 | accepted in part | Otani 2023 Sec. 5: WER 102.6% on USC-TIMIT M3, 0.7% on ATR 503; Sec. 4.2.2: deep-learning enhancer. Concurrent work does not change the standing at publication, so it is not in the standing sentence. | M06 evidence paragraph; M02 verdict paragraph; Appendix; new reference. |
| 3 | accepted in part | Otani 2026 Sec. 5 / Table 2: read-speech dWER 4.5-11.1% on held-out speakers. MRI2Speech left out: its scores are for predicted text or seen speakers through a text-to-speech voice. | Verdict sentence 2; M06 State of the art; standing.today; new reference. |
| 4 | accepted | Wu 2024 Sec. 4.1.2: 155 points, MRI at 100 Hz, audio at 16 kHz; its "Vocoder [4]" row is a re-run. | Verdict; M06 State of the art (MCD not comparable); claims bullet worded as an inference. |
| 5 | accepted | Tanji 2021 Sec. 4.4: "speaker-specific models were trained using 80% of the data"; Toutios 2016 trains no model. | M12 audit (slug keys), slots note, Appendix: per-speaker 3 of 5 trained decoders. |
| 6 | accepted in part | Verdict kept as ahead by design (rule a); one speaker and one run each stated in the Verdict and the slot note. Lian 2023 not added: it has no speech output, so it is outside the population. | Verdict sentence 3; slots M06 note. |
| 7 | accepted | Toutios 2016 Sec. 3: MFCC NRMSE "not at par with previous reports". | M06 evidence paragraph. |
| 8 | accepted | Target Sec. 3.4: the blend "yields more intelligible" models than enhanced audio alone, without numbers. | M02 State of the art. |
| 9 | accepted | Body was near the cap. | Cuts in the Verdict, M06 waveform paragraph, M02 and next-steps; body 6,927 characters. |
