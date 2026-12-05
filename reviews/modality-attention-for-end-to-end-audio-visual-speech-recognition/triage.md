# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | The 0 is a pattern count for attention over the modalities; on reading, 4 of the 41 stream-weight hits learn or adapt weights (Abdelaziz and Kolossa 2014; Lee and Park 2008, Sec. 3; Miyajima et al. 2000, title; Potamianos and Neti 2000, Abstract) | Verdict sentence 2; Appendix M06 prior line; verdict.json; M06 audit usual-approach note and read outcome |
| 2 | applied | 37 of the 41 stream-weight hits and 3 of the 4 degraded-video hits carry no design class | Appendix population, M06 and M12 lines ("not assigned"); "0 unclassified" removed |
| 3 | applied | Sec. 2.4 names refs. 27 and 28: Kim and Lane, Interspeech 2017 (prior) and Braun et al., Interspeech 2018 ([concurrent]); DOIs confirmed | M06 paragraph; Appendix M06; references |
| 4 | applied | Whisper-Flamingo Table 3: LP Conformer 1.9% (100k h, no audio-only value) and VIT 3D 2.9% against 6.1% (90k h), same NoiseX babble set | M06 state-of-the-art line gives both with conditions; Serdyuk kept as the best with a same-recipe audio-only value; "no learned modality weights" clause removed; table cell and audit metric |
| 5 | applied | USR 2.0: three seeds only in App. Table 13 (clean, low-resource); Table 1 babble 10 to -5 dB, "None of the methods saw noise-augmented samples during training" | M12 state-of-the-art line, table cell, audit metric, reference note |
| 6 | applied | Abstract and Sec. 4 name LAS as the baseline; Sec. 3.3 reports 33.8% for WLAS | Verdict now states the share (33.8 of 36 points with concatenation) and credits the authors; the "claims outrun" bullet removed |
| 7 | applied | Sec. 3.3: "MDATTMC models continue to reduce CER in all SNR except 0dB"; Table 2 clean/10/5 dB values | Verdict last sentence credits the authors and frames matched-SNR training as a known-SNR assumption; M12 paragraph gives the clean, 10 and 5 dB wins |
| 8 | applied | Process narrative in verification_status | verification_status reduced to a factual line; Hori source recorded as URL, retrieval time and SHA-256 in component_review |
| 9 | applied | Hori et al. weights depend on the decoder state (Sec. 4, Eqs. 25-28); the target's scorer is a per-modality LSTM (Sec. 2.2, Eq. 10) | Verdict wording ("weighted per-modality context vectors by a softmax at each decoder step"); M06 paragraph states the scorer difference; notes c1 location and quote |
| 10 | applied | "folders", "scanned", "(reference list)" are process wording | Appendix M06; appended M06 audit notes ("a citation only", "across all ledger studies", "dated later from the text", "not among the ledger studies") |
| 11 | applied | "we keep video signal unchanged" is in Sec. 3.2 | Verdict cites Sec. 3.1-3.2; verdict.json position copied from the final Verdict |
| 12 | applied | Counts include related-work mentions | M12 "test" changed to "name"; M12 tier label made the same as M06 |
| 13 | applied | Sec. 3.2 gives one schedule for all models; only the three-stage WLAS procedure is unconfirmed for MDATT | Claims bullet reworded |
| 14 | applied | MDATT-MC CER 6.85% to 13.65% (Table 2); averaging stated in Sec. 3.3 | Claims bullet uses MDATT-MC CER (about 2 times, inference) and credits the authors' statement on averaging |
| 15 | applied | Sec. 3.1 gives broadcast television news, about 100 speakers, about 150 h; it does not say private or Mandarin | "Chinese broadcast corpus (about 150 h, no stated release)"; "private" removed |
| 16 | applied | The O(2Td) quote was in t5, the AV Align sentence in t6 | Text fields of t5 and t6 swapped; claim row maps to t5 |
| 17 | applied | Papers read but missing from the Appendix lists | Appendix M06 adds WLAS (prior) and Yu et al. 2021 ([later]); M12 adds Petridis et al. 2018 ([concurrent]); AV Align sentence and reference dropped to keep the body under 7,000 characters |

Counts: 17 applied, 0 rejected, 0 unverified.
