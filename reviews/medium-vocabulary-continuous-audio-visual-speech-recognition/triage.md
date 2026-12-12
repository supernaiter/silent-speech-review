# Triage: medium-vocabulary-continuous-audio-visual-speech-recognition

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | accepted | Potamianos et al. 2001 Sec. 4: "The effective SNR gain drops to about 4 dB for HiLDA and to 4.5 dB for concatenative feature fusion" for HMMs trained at 19.5 dB; the 6 dB figure is for matched training; noise is speech babble. Thesis Sec. 7.3.4 gives 2.5 dB with consonant weights. | Verdict last sentence rewritten with conditions on both sides, "small" dropped; standing.today; notes s5; audit read entry |
| 2 | accepted | Table 4: audio weight 1.0 row is 85.56 / 80.28. | Claims section, clean-speech bullet |
| 3 | accepted | Rule: judge the design, not results. | M06 verdict reason now rests on the three earlier viseme-unit designs; vocabulary size stated as a task property; Verdict sentence 2; slot note |
| 4 | accepted | JHU 2000 report Table 5.5: "DMC: 43 phonemic-acoustic + 13 visemic weights" in N-best rescoring on the 10,400-word task. | M06 usual approach; notes p9; audit read entry |
| 5 | accepted | Target is 2002-09; the 2001 date belongs to the comparator. | Both State of the art lines |
| 6 | accepted | §1 says "most results presented so far are limited to isolated word recognition". | Claims section, task-scale bullet quotes it |
| 7 | accepted in part | The target's citation of Verma et al. 1999 names no vocabulary size, so task scale stays unclassified; the IBM ICASSP 2001 papers are not in the collection. | Appendix states Verma's vocabulary is unstated and the ICASSP 2001 IBM recognizers are excluded from the count; audit note |
| 8 | accepted | The design attribute of the decoder is the lip-stream unit. | M06 table cell: lip stream in audio units or whole words, 24 of 27 |
| 9 | accepted | Process notes in JSON. | extra.json open_items rephrased as gaps in the paper |
