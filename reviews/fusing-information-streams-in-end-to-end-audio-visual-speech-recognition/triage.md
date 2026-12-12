# Triage: Fusing Information Streams in End-to-End Audio-Visual Speech Recognition

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Sec. 2.1.3 lists DeepXi SNR, f0, delta f0, POV, 5 MFCCs, face-detector confidence and six AUs (AU12-AU26) | Claims section, reliability-set bullet |
| 2 | accepted | The 3.7% "None" value is Table 10 of the later paper | Same bullet, citation added |
| 3 | accepted | Later paper Sec. 6.2: "an additional audio-only model was trained on the LRS2 corpus"; only the 4.2% model has noisy rows | Audio-only bullet reworded |
| 4 | accepted | Later paper Tables 8 and 10 repeat the target's Table 2 | State of the art line and M06 table cell lead with clean LRS2 1.5%; noise figure labelled as the authors' republished number |
| 5 | accepted | Audit design_counts: neural fusion of encodings 21 of 97 is the end-to-end default | slots.json M06 field and matched (21) |
| 6 | accepted | Wand and Schmidhuber 2020 is Interspeech, October 2020, within the window | M06 section, [concurrent] label inline |
| 7 | accepted | Target Sec. 5: context vectors combined (seq2seq) and encoder outputs concatenated (CTC) | Usual approach line |
| 8 | accepted | Body states the speech-feature point as an inference | verdict.json short |
| 9 | accepted | Later paper Table 8 has the same identical -3/0 dB values | Table 2 bullet |
| 10 | accepted | Target Sec. 4.1 names MUSAN for training noise only; test noise source unstated | slots.json M11 choice |
