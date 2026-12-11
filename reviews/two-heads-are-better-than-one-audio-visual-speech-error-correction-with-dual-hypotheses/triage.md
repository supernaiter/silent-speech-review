# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Dissertation Table 6.2 "GER AV ... 9.0(−33.8%)", Table 6.3 "GER AV ... 3.7(−7.5%)" confirmed; notes s6, s7 added | M07 closing sentence rewritten (13.6 to 9.0, 9.0 to 7.9, 3.7 to 3.4); "gain belongs to the second stream" limited to the zero-shot Whisper head; Verdict standing sentence and `standing.today` name the 9.0% one-list result |
| 2 | accept | Dissertation Sec. 6.2.2 "we use Llama-3.2-3B in this case" (notes s8); target Sec. 5.3 12.3% with Llama-3.2 (t31) | M07 state of the art names Llama-3.2-3B and 12.3% here (13.2% with TinyLlama); Verdict says "with a larger LLM" |
| 3 | accept | App. B.3: baselines trained on SNR ≥ 0 dB only (t17) | Verdict and M07 no longer say "label-matched"; Verdict states the training difference; slots M07 note |
| 4 | accept | UADF abstract "late fusion solution termed Uncertainty-Aware Dynamic Fusion" (notes p10) | M07 usual approach distinguishes embedding-space (LipGER, AVGER) from token-level late fusion (UADF) |
| 5 | accept | Target Table 3a RobustGER 24.5% (t39); arXiv 2401.10446 (ICLR 2024) confirmed | One sentence in M06; reference hu2024robustger added; M06 verdict unchanged |
| 6 | accept | Audit labels: 234 of 237 no LLM second pass, 217 of 237 no reliability estimate | slots `field` and `matched` rewritten; audits' usual_approach updated to the majority design |
| 7 | accept in part | The 21 keyword matches split 12 / 7 / 2 (non-decoders excluded before the 237); the audit label of 8 also holds the false match on the LLM keyword (arxiv-2409.12319) | Appendix and audit note explain the 7 versus 8 difference |
| 8 | accept | recall_check: phrase missed LISA, LipGER, UADF, AVGER | Appendix sentence replaced: absence rests on the 237 labels; phrase search matched 0 of 4 known systems; audit recall_check updated |
| 9 | accept | Sec. 4.1, m_i ∈ {Clean, Noisy, Mixed} (t14) | M06 text and slots choice |
| 10 | accept | Table 3a footnote and App. B.3; RobustGER 24.5 | Verdict names 23.3% as the strongest reimplemented baseline; LipGER dropped from the standing sentence; `standing.prior_best` reworded |
| 11 | accept | As finding 1 and 2 | linkedin.txt sentence rewritten |

Counts: 10 accepted, 1 accepted in part, 0 rejected. Findings version pages 544–564 added to the target reference.
