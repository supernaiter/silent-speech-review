# Triage of the evaluation (2026-12-04)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | SALMONN arXiv v2 read: "The windowlevel Q-Former uses a variable number of textual tokens" (Sec. 3); "88 textual tokens ... for a 30-second audio" (Sec. 4). Target Sec. 3.2 credits SALMONN only for fixed-window compression and calls its allocation "novel". | Verdict sentence 3 reworded (credit stated exactly); M06 note in slots; notes s1, s2, x10; SALMONN added to the M06 audit read_fulltext (prior) and Appendix |
| 2 | applied | 2 of 427 is a minority design; the standard verdict comes from the second clause (difference not supported: one benchmark, no spread, no token-matched control). | Verdict sentence 4; M06 Usual approach line defines the population (decoder on full-rate features; LLM decoder 2 of 427); slots M06 field/note; verdict.json |
| 3 | applied | DoubleHelix v1 first page lists Ziwei Cheng, Zhenhua Tan, Zhuomin Zhu. | refs.json, .bib, References; the false open item removed from extra.json |
| 4 | applied (partly) | DoubleHelix changes fusion and gives no token rate; MoME reports one model for several token rates and up to 8x fewer TFLOPs (Sec. 4.5). DoubleHelix kept as best matched-backbone WER, now qualified (no token rate, no spread); MoME added for token rate. | M06 State of the art line; slots M06 sota; notes m3 |
| 5 | applied | SALMONN Sec. 2 names speech-recognition-based variable frame-rate reduction; target reference list cites Yu et al. 2024 (ICASSP, DOI checked on Crossref). | M06 paragraph 3; refs.json (yu2024connecting); Appendix boundary; notes s3, x14 |
| 6 | applied | Sec. 5.2.4 text: "reduces the WERs to 0.91% and 7.44%" for frequency 3; Table 5 lists 0.95 at frequency 3 and 0.91 at frequency 4. | Added to the inconsistencies bullet; M06 comparison now leans on Table 2 and labels the Table 5 row as frequency 4; notes x12 |
| 7 | applied | Tables 3 and 4 show the same run; the Noisy SNR of Tables 3–4 is unstated; Table 5 setup is inferred. | "Repeats" sentence dropped from M12; inconsistencies bullet says "the frequency-5, no-predictor run of Tables 3–4"; new question on the SNR of Tables 3–4 |
| 8 | applied | Llama-AVSR: "0.77% when using 433 and 1756 hours" (LLaMA 3.1-8B); Whisper-Flamingo uses Whisper-Large, beam 1; target uses LLaMA 3.2-3B, beam 5. | M12 paragraph and Verdict sentence 5 state the differing decoders and beams; notes l3, w5 |
| 9 | applied | Banned or process wording confirmed in the heading, verdict.json, row, extra.json open items and the appended audit inclusion rule. | Heading renamed; verdict.json reworded; open items restated as facts; "read as snippets" removed from plan.json and this review's appended audit key only |
| 10 | applied | Sec. 4.1: "1 hour for evaluation". | Slots M11: "LRS3 test, 1 h; utterance count not stated" |
| 11 | applied | 2.24T to 1.44T saves 0.80T; fusion 0.43T, Q-Former and predictor 0.37T (inference). Sec. 1 credits LLaVA-Mini pre-fusion; Sec. 4.2.1 pads audio to 30 s. | M06 paragraph 2 rewritten; verdict.short no longer says "mostly via fusion"; notes x11, t17 |
| 12 | applied | Sec. 5.2.1: baseline re-implemented "using Llama 3.2 3B instead of LLaMA 3.1 8B". | M06 paragraph 2; notes x13 |
| 13 | applied | Crossref confirms VSP-LLM 10.18653/v1/2024.findings-emnlp.666, Whisper-Flamingo 10.21437/interspeech.2024-322, Auto-AVSR 10.1109/ICASSP49357.2023.10096889; SALMONN first page: "Published as a conference paper at ICLR 2024". | refs.json, .bib, References |
| 14 | applied | MoME Sec. 4.5 / Table 5: 6.74 s against 12.75 s for 23 s of speech on an NVIDIA L40. | Slots M13 sota; Appendix M13 line; notes m2 |
| 15 | applied | MoME Sec. 2: "require retraining for each specific token rate to match the desired GPU memory usages". | M06 paragraph 3 quotes the condition |
| 16 | applied | "copied rows" was unclear. | Slots M12 choice: "No spread reported; comparator rows mixed across models" |

Applied 15, partly applied 1, rejected 0. No verdict changed: M06 stays standard (now on the second clause of the rule), M12 standard, M13 standard.
Gates after triage: check_review.py 0 FAIL, 1 WARN (read count from reused published tables), body 6,974 characters; verify_quotes.py 104 found, 0 missing; audit_tally.py both audits pass. compact.md regenerated.
