# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | LCB-NET (arXiv 2401.06390, Abstract: "simultaneously model audio and long-context biasing" from video slides) and SlideAVSR/DocWhisper (arXiv 2401.09759, Abstract: "refer to textual information from slides") are prior use-time text designs in the 440-study population. Neither gives a lip-only recognizer a transcript of preceding discourse. | Denominator renamed to visual or audio-visual recognition studies in Verdict, M06, M07 and the Appendix; usual-approach sentence names both [12][13]; M07 audit notes and read entries; `ahead` narrowed to lip-only recognizers; linkedin.txt |
| 2 | accept | CNVSRC 2024 Table 5 gives the T1 open-track best as 30.06% (T170) and the fixed-track best as 30.46%. The target uses an external Qwen2.5 and PaddleSpeech ASR (Sec. 3.1, footnote 2). | Verdict sentence 1; verdict.json `today`, `basis`, `task`; M06 audit |
| 3 | accept | GUA-Speech (arXiv 2312.07254) reports 38.09% Eval in the fixed track with a CTC plus bi-transformer decoder; NPU-ASLP-LiAuto uses joint CTC/attention. That makes 5 of 5 earlier published systems on the set. | M06 usual approach and state of the art (38.09% comparison); slots n=5, matched=5; refs; Appendix; M06 audit |
| 4 | accept | LipGER is Interspeech 2024 (prior) and is lip-conditioned LLM correction of an audio recognizer. The other date-unresolved hits in both M07 topics were dated from their venues; none is a design for a lip-only recognizer. | Appendix second-pass topic; both M07 audits |
| 5 | accept | The test set is identified by clip count only, and the paper gives 10 h against the official 8.41 h. The M11 cell is filled. | Verdict sentence 1 reworded; M11 set to standard with the note "Hours misreported"; question kept |
| 6 | accept | The context comes from raw broadcast audio outside the released data (Sec. 3.1); [3] concerns withheld evaluation audio. | Verdict sentence 4 |
| 7 | accept | Footnote 1, attached to Sec. 2.4, says context types made "not much difference" but gives no types or numbers. | M07 section; notes t25 location corrected |
| 8 | accept | The rendered slot name is "Lexicon and LM". | M07 heading |
| 9 | accept | Omni-AVSR Sec. III says performance improves with larger LLMs, with higher gains for VSR. | M06 state of the art |

Totals: 9 accepted, 0 accepted in part, 0 rejected. Gates after triage: check_review 0 FAIL, with only the read-budget WARN (body 6,944 characters); verify_quotes 61 found, 0 missing; audit_tally exit 0 for all three audits.
