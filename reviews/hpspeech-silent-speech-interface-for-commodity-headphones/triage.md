# Triage: HPSpeech evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | EarSSR Sec. VI-A: a microphone attached to the front of the earphone's speaker, using the earphone's own speaker; first online 2024-01-22, so concurrent. A later paper (arXiv 2512.16518, Sec. 2.1) describes EarCommand's emitter as a custom earbud. The ahead claim is narrowed to over-ear headphones sensing the jaw joint outside the ear canal. | Verdict, M05 section, standing basis, slots M05 note, audit (EarSSR read entry, EarCommand hardware note), Appendix |
| 2 | applied in part | The QuietSync abstract (ICMI 2024, doi 10.1145/3678957.3685720) gives 94.2% on 12 commands for 9 participants. Dash 2025 (Sec. 1) puts the headphone form at about 80%, user-dependent; the evaluator's "about 80% for ExG alone" misreads that passage. Both figures are given with their sources. | Verdict, State of the art, standing today, refs, audit population |
| 3 | applied | JawSense (HotMobile 2021, ear-worn jaw sensing, 9 phonemes) is added as a prior. The 2022 jaw-motion demonstration is MobiSys 2022 (doi 10.1145/3498361.3538665, not SenSys); it has the same authors and design as MuteIt and is counted with it. Population is now 7 prior, 0 of 7. | Usual approach, Appendix, audit |
| 4 | applied | Sec. 1 priority claim credited. EchoWhisper (IMWUT 2020) used the smartphone's own speaker; cited. | M05 section |
| 5 | applied | The abstract's "modified commodity hardware" is credited, and "with and without active noise cancellation" is identified as naming the headphone models (Sec. 3.2: ANC not on). | Where the claims outrun the evidence |
| 6 | applied | The Nyquist sentence now covers 44.1 and 48 kHz and credits the authors' own link between the mismatch and the ANC interference (Sec. 4). | Where the claims outrun the evidence |
| 7 | applied | `short` rewritten without the unmatched lead. | verdict.json, row |
| 8 | applied | EchoSpeech abstract: 4.5% WER is on 31 isolated commands. | M05 section, notes c1 |
| 9 | applied | Sec. 3.1-3.3, 2.1: the en fields are filled. | row en fields |

Counts: 8 applied, 1 applied in part, 0 rejected.
