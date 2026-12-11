# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Sec. II-A and III-A name Whisper medium as audio encoder and Llama 3.2-1B; only AV-HuBERT carries the LRS3 plus VoxCeleb2 pre-training (README). UASR-LLM uses WavLM-large and Qwen 2.5-7B (UASR-LLM Sec. IV-A). No Whisper hour figure stated. | Verdict sentences 1-2 and 4; M03 State of the art and evidence; verdict.json standing (task, today, basis) and position; slots M03 |
| 2 | accept | Llama-MTSK Appendix Table IV ("We employ Whisper medium and Llama 3.1-8B"), MS and MSS 1.6% at (16,5) on LRS3; MoME Table 6 gives 1.5% under the same condition, consistent with the MoME review's figures. | M06 State of the art line; slots M06 sota; M06 audit state_of_the_art (slug key) and two sota reads; MoME added to references |
| 3 | accept in part | The combination has no earlier design (0 of 564), but each half has earlier designs within its own component (M03: five; M06: two), so neither component meets rule (a) on its own; the reason is now stated. | M06 section, last sentence of Usual approach; slots M06 note; verdict.json position |
| 4 | accept | Table I LRS3: Llama-AVSR ASR(16) 2.0 against S 2.4 (and ASR(4) 1.1 against T and ST 1.2). | Claims section, first bullet |
| 5 | accept | Table V row (1, 1.5, 1): 2.7 4.4 26.8 28.3 2.6 4.0; Table I LRS2 Omni-AVSR-T 2.7 4.5 26.8 28.3 2.6 ... 4.0. Marked as the reviewer's inference. | Claims section, new bullet; Question 4; slots M11 note |
| 6 | accept | Crossref for 10.21437/Interspeech.2020-3003 gives pages 3510-3514. | refs.json, .bib, References |
| 7 | accept | The paper reports no run count (notes t26). | Verdict last sentence; LinkedIn |
| 8 | accept | USR Sec. 5.1: "with semi-supervised fine-tuning (Section 3.2) when using extra unlabelled data". | M03 evidence; verdict.json standing basis |
| 9 | accept | Process note. | Appendix, M03 known-item recall |
| 10 | accept | Findings 1 and 7; Llama-MT is a per-rate multi-task baseline (Sec. III-A). | linkedin.txt |

Counts: 9 accepted, 1 accepted in part, 0 rejected. Gates after triage: check_review 0 FAIL, 1 WARN (reading budget); verify_quotes 53 found, 0 missing; audit_tally passes on both topics.
