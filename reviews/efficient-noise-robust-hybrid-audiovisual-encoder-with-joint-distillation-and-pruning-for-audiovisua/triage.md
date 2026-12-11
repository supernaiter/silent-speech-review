# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Li et al. 2023 Sec. 2.1: baseline teacher already "pre-trained on noise-augmented" data; its best student is a 6-block conformer trained from scratch (Table 1 row 3, Sec. 3.2), with a fine-tuned task-specific teacher (Sec. 2), two targets and 100k updates (Sec. 3.1). | Verdict sentence 3 ("initialisation, architecture and teacher"); claims section, Attribution item rewritten. |
| 2 | accept | Target Table 2: ID 3 682.0 vs ID 4 459.6 MFLOPs/frame; Li et al. 2023 Table 1 counts the same teacher at 875M, target Table 1 at 818.8. | M06 Design paragraph (IDs 3-4); claims section, Comparator and cost item adds the counting-convention point. |
| 3 | accept in part | Li et al. 2023 Sec. 3.1 averages over ten inference passes; Sec. 3.2 says all students exceed 40% at -5 dB babble (Figs. 3-4); target ID 4 32.4% at -5 dB (Table 2). Figure-level values were not read off the plots, so no cell count beyond the tabulated two is claimed. | Verdict sentence 4 (other paper, other protocol); claims section, Noise robustness item; M12 next-step item. |
| 4 | accept | AVEC Abstract 1.8% (with LM); DCIM-AVSR Table I 53M, 1.68% (1.62% with pre-training), GPT-small LM decoding; first public 2024-08 (prior). | Verdict sentences 1 and 5; reference added; verdict.json standing basis; Appendix read list; audit read_fulltext. |
| 5 | accept | The matched class has one earlier member (Li et al. 2023). | Verdict sentence 1 states it and gives the whole-system standing. |
| 6 | accept | Branchformer ±0.4 is a test-set bootstrap interval for a 2.1% model (Sec. 4). | Verdict sentence 2 reworded; notes that neither paper reports run spread. |
| 7 | accept | The 266 are sentence-level recognisers (Appendix). | Verdict sentence 2. |
| 8 | accept | The target's sentence concerns structured pruning of SSL models; the priors use unstructured sparsity. | M06 Design paragraph: "already go beyond with unstructured sparsity". |
| 9 | accept in part | The four compression seeds were identified by reading the population before the keyword candidate set was built, so they test that set; four further seeds (two word-level systems cited by the target, two audio-to-video distillation studies) were added: 8 of 8 found. | Audit known_item_recall; Appendix wording. |
| 10 | accept | Target Sec. 2-3.1: cosine-sigmoid + L1, four targets, teacher-copy initialisation follow DPHuBERT; Li et al. 2023 trained from scratch. | slots M02/M03 usual-approach cells and notes; M06 section closing sentence. |

Counts: 8 accepted, 2 accepted in part, 0 rejected. Standing class unchanged (new best in the matched class); whole-system standing added (behind compact recognisers at 1.6-2.1%). M06 verdict unchanged (ahead).
