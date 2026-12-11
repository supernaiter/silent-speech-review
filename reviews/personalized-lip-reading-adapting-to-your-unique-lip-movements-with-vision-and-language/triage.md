# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | arXiv v1 (2024-09-02) Abstract: "enables the validation of adaptation methods in wild, sentence-level lip reading for the first time"; v1 Baselines: "first work to explore ... at the wild sentence level"; v1 has no LIP-RTVE citation (no match in v1 text). Spanish [6], [2] and Chinese [3] results predate it. | verdict.json standing.at_publication "no shared measure", basis rewritten; Verdict sentence 1; claims bullet 1 rewritten on v1 terms; linkedin.txt |
| 2 | accept | Fig. 1 caption places LoRA only in the visual front-end and back-end; Method trains an input prompt with the LLM frozen; only the implementation-details sentence names LoRA in the LLM, plausibly the L LoRA baseline (Table 3, +4.7M). | Verdict sentence 5; claims bullet 3 ("as Fig. 1 draws" removed); question kept |
| 3 | accept | arxiv-2302.05907 Sec. 1: "the model by only updating the liner classifier" (frozen encoder, closed command set). | M03 usual approach (8 of 9 + 1 classifier head); ahead bounded to language model or open-vocabulary decoder alone; audit design_labels and usual_approach (slug keys), slots note and matched 8, notes p13, ref added |
| 4 | accept | Full contribution 1 joins vision- and language-level adaptation; as written it is not refuted. | claims bullet 1 now aims at the v1 claim; contribution 1 credited as a conjunction |
| 5 | accept | Text says only "tested on the S1 speaker"; test-clip reading inferred from the 42.2% baseline = S1 test WER (Table 4); the used setting is not the best in Table 5; Table 5 is v2 only. | claims bullet 5 reworded as inference; objection rests on the 1.0-point lead with no spread |
| 6 | accept | LIP-RTVE [2] reports WER; only CAS-VSR-S68 [3] uses CER. | M03 State of the art line |
| 7 | accept | He et al. 2024 is ICASSP 2024, inside the 2024-03 to 2025-03 window; arxiv-2502.05758 (2025-02) is Chinese target-speaker adaptation. | Appendix labels; audit design_labels |
| 8 | accept | Introduction: "employing both padding prompts (Kim, Kim, and Ro 2022) and LoRA (He et al. 2024) ... different from previous speaker adaptive lip reading methods solely relying on prompt or LoRA". | Verdict sentence 3 "as the authors state (Introduction)" |
| 9 | accept | "full text" is banned in published JSON values. | extra.json verification_status.target_read rewritten (propagated to the row JSON) |

Counts: 9 accepted, 0 accepted in part, 0 rejected.
