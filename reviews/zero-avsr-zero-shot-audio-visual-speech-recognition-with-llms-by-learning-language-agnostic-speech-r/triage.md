# Triage of the evaluation

Accepted 20, partly accepted 1, rejected 0.

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| H1 | accepted | Sec. 5.2 trains eight leave-one-language-out models per framework (notes t29, t30); Table 4 adds 12 held-out runs (t39); v2 Sec. 5.5 adds Japanese CommonVoice (v5). "Shown once" was wrong. The verdict stays standard on a different reason: the recipe is MMS Zero-shot's (t5, c11, c12) and the one change, lip video, is shown only in v2 Fig. 4 for Spanish and Russian, comparable to audio in clean speech (v4, v12). | Verdict sentence 3; M06 body (repetition stated); slots M06 note; verdict.json short and position |
| H2 | accepted | Whole-collection term searches over source text: zero-shot-language and romanization terms (52 studies, 38 outside the 95, recall sample of 30, none in the population; the only outside hit in the population, Perception Point, was already listed); LLM terms with multilingual terms (56 studies, 35 outside the 95, sample of 30, none in the population; before 2024-09 SynesLM and VSP-LLM use an LLM only for translation). Every hit carries a decision. The absence claims (0 of 24 held-out, 0 Roman targets, 0 LLM at use time) survive. | Audits M06, M02 (`fulltext_pattern`, `recall_sample`, `recall_sample_check`), M07 (`recall_sample_check_<slug>`); Appendix M06, M07, M02 lines |
| H3 | partly accepted | SyncVSR was first public as arXiv:2406.12233 (2024-06-18): prior, date corrected. It trains separate models on LRW and CAS-VSR-W1K with no shared or transferred model, so it is excluded under a stated boundary (separate per-benchmark models test no cross-language step), as are arxiv-2402.13004 (separate English and Spanish models) and two other per-benchmark studies found by the term search. Added from the published M07 table: Tujia AV-ASR with Chinese transfer (doi-10.3390-s23042071) and Cantonese code-switched AVSR (arxiv-2207.02663), both prior. The Arabic/Japanese lip-password paper is Arabic only (the Japanese figures belong to a cited study); Afouras 2020 outputs a language label; both excluded. The published M07 table is now this review's M07 audit, unchanged except for appended candidates and keys suffixed with the review slug. Prior population 22 to 24; every count recounted (23, 15, 6, 2, 1, 18). | Appendix setting line; all audits; slots.json; extra.json; body counts |
| M1 | accepted | The target's Sec. 2.2 cites ASR2K and an allophone recognizer before MMS (t36). | Appendix M06 line: boundary for audio-only zero-shot-language ASR justified and the target's audio priors named |
| M2 | accepted | 40.6/19.5 is 2.08; 2.4 was the mean of per-language ratios; the MMS 2.5x uses a different protocol. | M06 body: per-language ratios 1.3–3.8 (inference); comparison with MMS removed |
| M3 | accepted | MMS conditions: CER, 100 unseen languages, lexicon decoding (c9, c11). | M06 state-of-the-art line |
| M4 | accepted | Fast Conformer Table 4: German 46.8 to 23.6 with generated transcriptions (c29). Language-selection step result: Afouras 2020, up to 84% over 14 languages with 30 s, chance 7% (c30, c31). | M02 and M07 state-of-the-art lines; slots; extra.json aligned with the audits |
| M5 | accepted | VSP-LLM puts the target language into the LLM instruction (c32). | M07 body; same-group priors 7 in the Appendix; slots M07 note |
| M6 | accepted | The six unaccounted priors use one joint model (SBL, Perception Point, MuAViC, XLAVS-R, ViSpeR, Cantonese AVSR); AV-HuBERT and Tujia output one language. 15 + 6 + 2 + 1 = 24. | M07 usual approach; Appendix M07 line; M07 audit suffixed keys |
| M7 | accepted | Unified model loses only to the GPT-4o-mini cascade and beats the same-LLM cascade (t21, v1, v2). | verdict.json short and position; Verdict clause removed (H1) |
| M8 | accepted | Fast Conformer 23.6 and mWhisper-Flamingo 20.4 are clean (c1, c7); Zero-AVSR test noise unstated (u4); Fast Conformer absent from Table 2 (t14–t17). | Verdict last sentence; M12 body |
| M9 | accepted | Table 4 row 2 holds 8 languages, 745 to 1,944 h, Russian 62.3 to 61.0 (t23). | Claims bullet on Table 4 |
| M10 | accepted | LipCH-Net is a Mandarin picture-to-pinyin-to-character cascade (c20). | Appendix M06 line (single-language precedent) |
| L1 | accepted | "pattern" replaced by "search terms" or "term search" in the body and in this review's JSON values. The Appendix keeps the tier word "slot-filled" required by the gate. | Draft Appendix; audits; plan; extra.json |
| L2 | accepted | The target's [9] is English-only Auto-AVSR; [23] and [29] are Yeo 2023 and Fast Conformer. Roman targets are tested only as text round trips (t9, t10). | M02 body |
| L3 | accepted | Limitation section is in arXiv v2 only (v6, v7). | M07 body location; "What the field needs next" adds tonal languages |
| L4 | accepted | Frozen module is the AV-Romanizer (t38) with the AV-HuBERT architecture (v13). | slots M03 choice; plan.json M03 |
| L5 | accepted | Fig. 4 covers Spanish and Russian (v12). | M06 body; slots M05 note |
| L6 | accepted | The thesis's multilingual experiment is MoHAVE. | Thesis excluded as a repeat report; [later] 1 |
| L7 | accepted | Sec. 5.1 groups by Roman output (t37). | Claims bullet on Table 2 |
| L8 | accepted | 0.8 is Fast Conformer's English-only LRS3 model (c5); the target uses LRS3 for English (v11). | Claims bullet on English |
