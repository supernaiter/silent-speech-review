# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Walliczek et al. 2006 Sec. 2 ("eighteen vowels and twenty-three consonant phonemes", "recorded isolated and independently"); Maier-Hein et al. 2005 Sec. 2.2; Manabe et al. 2003 Sec. 4.1 ("We decided to take the latter approach") | Verdict; M06 usual approach and evidence (claim narrowed to continuous phone decoding; Sec. 1 "whole utterance" flagged); Appendix M06; slots M06 field and note; M06 audit population; verdict.json |
| 2 | applied | Jorgensen et al. 2003, NTRS copy Sec. II-B: three subjects (notes c26) | Verdict (four decoders); M12 usual approach and verdict, [9] added; slots M12 matched 4, 5 of 7 resolved; Appendix M12; M12 audit; verdict.json. Verdict unchanged (behind) |
| 3 | applied | As in 1: 41 isolated phonemes in Jorgensen and Binsted 2005 | M07 usual approach; table field; Appendix M07; M07 audit |
| 4 | partly applied | Wrench and Richmond 2000 Sec. 2.2: phone bigram over 460 sentences (notes c24); 55% is one speaker (Sec. 3.5). Triphones and test-fold weight tuning are stated for the acoustic baseline only, so not attributed to the articulatory system | Verdict; M06 evidence (bigram, one speaker, speaker-dependent); M07 verdict line; Appendix M06 and M07 |
| 5 | applied | Abstract, Sec. 4.1, Sec. 5 state that delay modelling helps (notes t32, t33) | Claims bullet 1 now credits the authors first; verdict.json position |
| 6 | applied | Benster et al. 2024 gives no sentence-disjoint statement; the benchmark is one speaker | M12 state of the art rewritten; table cell; "sentence-disjoint" removed |
| 7 | applied | All multi-speaker priors train and test each speaker separately on isolated items | M12 usual approach; Appendix M12 yardstick sentence; M12 audit boundary |
| 8 | applied | Benster et al. 2024: ensemble of 10 models with LLM rescoring; target 45.9 min training (Sec. 2.1) | M06 and M07 state of the art; table M07 cell "silent EMG" |
| 9 | applied | 0-ms assignment comes from Fig. 2 | Verdict "(Fig. 2, read from figure)"; en.key_result |
| 10 | applied | 18 is an all-years count including 2 priors | M06 verdict sentence dropped; Appendix note added |
| 11 | applied | Target ref. [5] is the HFCS 2003 version | References note on Manabe et al. 2003 |
| 12 | applied | Sec. 2.1: six pairs attached, EMG5 dropped; Sec. 4: channels 1, 2, 3, 4, 6 (notes t35, t28) | Table M05; en.sensor |
| 13 | applied | Uraga and Hain 2006, Interspeech 2006, monophone and triphone HMMs on MOCHA articulatory data (notes c25) | Appendix [concurrent] list; reference added |

Counts: 12 applied, 1 partly applied, 0 rejected, 0 unverified. Verdict changes: none.
