# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Sec. V.C keeps SwinLip Sec. 4.3 values (100 epochs, batch 32, AdamW 1e-2, warm-up 8/12, 10k Noam steps, SWA 5/10); only three learning rates differ; Sec. VI keeps the kernel values | Verdict sentence 2; claims bullet "Uncredited source"; notes t33, p17 |
| 2 | accepted | Ma et al. 2022 Sec. 1: 92.8% single model, word boundaries, self-distillation; SyncVSR Table 1: 95.0% with word boundaries and audio-token targets | Verdict sentence 1; M06 State of the art; M12 State of the art; standing prior_best and today; slots M06/M12 sota; refs (SyncVSR added); notes m1, y1; audit read entries |
| 3 | accepted | Target p. 737 peak 4e-4; SwinLip Sec. 4.3 peak 3e-4 | "Uncredited source" bullet |
| 4 | accepted | Target p. 738: relocating hurt "even more"; SwinLip Table 6: 89.94% relocated, 89.38% removed | M06 evidence paragraph; notes t28, p15, p16 |
| 5 | accepted | p. 735 overview figure shows the 3D Spatio-Temporal Embedding Module, Swin stages 1-4 and the 1D Convolution Attention Module; "Table 1" (p. 733) absent | Verdict names the System Architecture figure; "Uncredited source" bullet; notes t31, t32 |
| 6 | accepted | Sec. IV.1-6 also gives generic convolution, RNN, LSTM, attention and CTC equations | M06 evidence: "each element of the Swin encoder" |
| 7 | accepted | Sec. IV (p. 733) states CTC alignment; Sec. V.C gives no sentence-level loss | Verdict sentence 3; notes t29 |
| 8 | accepted | SwinLip Sec. 5 excluded comparison studies with audio or distillation | "Visual-only and audio-visual" bullet; notes p18 |
| 9 | accepted | The audit labels front ends only; the population includes audio-visual LRW decoders | M06 Usual approach wording; slots M06 field |
| 10 | accepted in part | The SSRN preprint exists: doi:10.2139/ssrn.5055344, record created 2024-12-14, so December 2024 stands | refs.json note for SwinLip gives the SSRN DOI; date kept |
| 11 | accepted | ST3D Sec. 3 read: 3D convolution with a densely connected Swin Transformer | audit read_fulltext (slug key) and notes p19 |
| 12 | accepted | The open item was about the review process | extra.json verification_status rewritten as facts about the paper |

Counts: 11 accepted, 1 accepted in part, 0 rejected.
