# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | arXiv v1 PDF (6 May 2025): lip reading 22.0% (Table 1), 0 dB babble 4.4% Large and 38.17% frozen Whisper (Table 2), no Whisper-Flamingo row in the clean table (Table 4). | Verdict, standing, short, claims bullet on version changes, Questions, LinkedIn; v1 entries in notes |
| 2 | accept (option ii) | The target names no test babble source; its zero-shot Whisper 34.2%/6.4% differs from Whisper-Flamingo's 42.3%/5.2% (beam 1); Whisper-Flamingo spans 11.9-16.4% across babble sources (Table A3). | M06 set to standard; "close to matched" removed; unmatched condition stated |
| 3 | accept | AD-AVSR Table 1 tabulates AVEC at 5.0% and AV-RelScore at 6.2% on LRS2 at 0 dB; AVEC trains with NoiseX babble (Sec. 3.5). | Verdict, M06 section, Appendix; AVEC and AD-AVSR added to references |
| 4 | accept | USR no-LM 16.0% (Table 6); USR 2.0 12.6% with 656 labelled hours (Table 8). | M02 state of the art (gaps 4.5 and 6.0), M03 cell |
| 5 | accept | USR v1 is 4 Nov 2024, concurrent under the month window; the target cites USR in Table 3. | Claims bullet reframed as internal inconsistency |
| 6 | accept | Clean 1.27% uses Whisper* with frozen backbone and a 10M adapter (Sec. 4.2.2). | M06 usual-approach paragraph |
| 7 | accept | Whisper-Flamingo Sec. 8.3 says "A potential reason". | Sentence and Table 8 clause removed |
| 8 | accept | Sec. 5.1 states alignment holds "even when only using" the generative loss. | M02 section credits the authors |
| 9 | accept | Verdict and M02 section disagreed. | Verdict now carries the reservation on the 0.26-point noisy gain only |
| 10 | accept in part | The target positions its loss against SyncNet (Sec. 2.1); named via that location. Frequency word "a few" removed; no count given. | M02 usual approach |
| 11 | accept | The paper claims the noisy result only against audio-only Whisper (Sec. 4.2.1). | Verdict wording |
| 12 | accept in part | With M06 no longer ahead, no ahead or absence claim remains, so no recall sample is required; known-item recall kept. | None needed |
| 13 | accept | USR 2.0 reports LRS2 1.3% audio-visual and 12.6% visual-only. | 9 later studies; "checked" removed from the text; audit updated |
| 14 | accept | Sec. 2.3.2: CoGenAV replaces AV-SepFormer's "default 512D visual encoder"; margin over AvSepChain 0.3 dB SDRi. | Claims bullet; LinkedIn |
| 15 | accept | LinkedIn repeated superseded figures. | linkedin.txt rewritten |

Counts: 13 accepted, 2 accepted in part, 0 rejected.
