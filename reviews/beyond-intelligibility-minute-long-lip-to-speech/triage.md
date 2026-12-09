# Response to the evaluation: Beyond Intelligibility: Minute-Long Lip-to-Speech

Accepted 16, partly accepted 1, rejected 0.

| # | Decision | Reason (checked against the source) | Where applied |
|---|---|---|---|
| 1 | accepted | Table 6 no-LLM row: Fi-loss 9.4 and C 2.33, against AlignDiT 9.8 and 2.61 (Table S31); only WER and Fl are worse. With Auto-AVSR, the lip reader of AlignDiT, the cascade leads (15.14% against 16.11%, Sec. M). | Verdict sentence 3 ("matches"); M06 paragraph rewritten, "adds no content gain" removed, location now Tables 6, S31; slots M06 note; linkedin.txt; notes t50, t77 |
| 2 | accepted | LipGER corrects audio ASR N-best lists. Liu et al. 2025 (arXiv 2506.02012), read: context-aware decoding gives the LLM the transcript of the preceding 30-s segment (Sec. 2.2), the closest prior to passage context. Benster et al. 2024 (MONA LISA, arXiv 2403.05583), read: LLM rescoring of beam outputs in EMG silent speech, which replaces [4]. | M07 Usual approach; slots M07 note now cites Liu et al.; refs (LipGER and the EMG preprint no longer cited); M07 audit read_fulltext and usual-approach entry; notes c13, c14, c16 |
| 3 | accepted | 15.53% is the per-utterance prompt with the 2nd–5th candidates and score gaps (Table S16) given to a hosted LLM. VALLR 18.7% with an LLM (Table 9; VALLR Sec. 5) added as the comparator. "web-trained" is not in the paper and is dropped. | M07 State of the art; notes t75, c15 |
| 4 | accepted | M06 (LipVoicer conditions on lip-read text) and M12 (SLD-L2S scores meaning-level similarity) are not new. The M12 verdict now rests on prior content scoring in ASR and NLP (Table 4; Fl follows G-Eval, Sec. 4). | Verdict sentence 2; M12 verdict sentence; slots M12 note; notes t80, t81 |
| 5 | accepted | The appended M06 entry stored 0 for lipread_text_to_tts. The count was rerun over the same 165-study population with the same regex: 14 prior, 1 [concurrent]. Counts and the 14 pids are now stored in the M06 entry. | M06 audit dated counts and design_checks; extra.json; Appendix M06 line |
| 6 | accepted | Table 6 note: LipVoicer cannot keep pace (RTF 13.0), so its streaming row ignores the deadline. AlignDiT is set aside for lateness (Sec. M). The space was paid for by finding 7. | First claims-outrun bullet; notes t76 |
| 7 | accepted | The authors report the about-39 figure and its 0.3-point resolution themselves (Sec. E). The leads exceed it with Holm-adjusted tests (Sec. 6.4). | Bullet deleted |
| 8 | accepted | Table S15: on the 60 held-out clips, 17.48% without the LLM and 11.99% with it. | Fourth claims-outrun bullet; notes t70, t71 |
| 9 | accepted | Sec. G: the open-weight 35B model lowers WER by 1.3–1.5 points against 4.1–5.5, and the authors state that correction depends on the strength of the LLM. | M07 evidence paragraph; notes t72–t74 |
| 10 | accepted | Three earlier designs from the same group: Kashiwagi et al. 2023 (arXiv 2305.14203, read), Yoshinaga et al. 2023 (arXiv 2306.06495) and Mitsumori et al. 2025 (Interspeech). None is lip-to-speech, and Kataoka has no earlier speech design. No verdict changes. | Appendix same-group line; refs; notes c17 |
| 11 | accepted | In SLD-L2S Table 1, 0.8306 belongs to V2SFlow and 20.62% to LipVoicer. | M12 State of the art; slots M06 and M12 sota cells |
| 12 | accepted | Fi-loss 9.4 is in Table 6. The LLM-written edits are in Sec. D (test in Sec. 6.2). The per-length statement is in Sec. B.7. The recognizer-data caveat is the authors' own (Sec. M). | M06 paragraph; claims-outrun bullets 2, 3 and 5; notes t9 location fixed; notes t79 |
| 13 | accepted | MISP-Meeting (2025) predates the one-minute audio-visual test unit under the one-setting rule. | M11 verdict sentence; slots M11 note |
| 14 | accepted | The script identifier was a process note. | extra.json and row verification_status.quotes |
| 15 | partly accepted | The 20 of 542 figure is a keyword upper bound before any design check, and the body keeps it. The Appendix now states this and adds the checked 7 of 539 from the Read My Lips review ([concurrent]) and the 50 of 382 non-acoustic text decoders in the llm-transcript-correction table. The body was not changed to the checked figure because this review did not repeat that design check. | Appendix M07 line; M07 audit usual-approach entry |
| 16 | accepted | FlexLTS (cited by the target as [59], EMNLP 2026) is [concurrent]. It is in the Appendix only, so the body length is unchanged. | Appendix M06 line; M06 audit design_checks |
| 17 | accepted | Sentence 3 follows finding 1, and sentence 2 now names LLM correction with passage context in lip reading. | linkedin.txt |

Length: the cuts suggested by the evaluator were applied: the seed question, the 39-responses bullet, a shorter streaming addition, and the dropped EMG clause. "31% lower (inference)" was also removed, and the Verdict ratio sentence was shortened. The body is 6,980 characters.
