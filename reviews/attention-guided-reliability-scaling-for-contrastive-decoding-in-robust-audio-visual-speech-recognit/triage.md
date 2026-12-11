# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | arXiv API: Audio-Aware Decoding (Hsu et al., arXiv:2506.07233, 8 Jun 2025; ASRU 2025, doi:10.1109/ASRU65441.2025.11434595) contrasts logits with and without audio; AVCD (Jung, Jang, Chung, arXiv:2505.20862, 27 May 2025) is training-free contrastive decoding for audio-visual LLMs using attention distributions. Both are prior. | Verdict sentence 2; M06 contrast section (nearest operations); Appendix; refs [4], [5]; linkedin.txt. "Ahead" is kept as a first demonstration within audio-visual transcription. |
| 2 | accept | ACL Anthology 2026.emnlp-main.1035 (doi:10.18653/2026.emnlp-main.1035), Da-Hee Yang and Joon-Hyuk Chang, EMNLP 2026, October 2026, pp. 23767-23778. No earlier preprint was found on arXiv. First public 2026-10 is within six months of the target (2026-08), so it is [concurrent], not prior. It has a different title, a two-author subset and a different gate (margin support, dispersion risk), and its abstract describes existing CD as fixed. It is therefore a separate same-group paper, not a later version of this work. | M06 contrast section; per-token scaling section (reduced coefficient sensitivity); Appendix (1 same-group [concurrent] design outside the 36); ref [10]; audit dated_population; linkedin.txt |
| 3 | accept | MMS-LLaMA: 0.72% at 1,759 h with beam size 5 (Sec. 4.2). Yang et al. Table 1: audio-only Whisper large-v2 at 0.54% against 0.56% audio-visual, 433 h. M2S-AVSR ([concurrent], arXiv 2026-06), same 1,759-h data without multi-view data: 0.68%. | Standing now 0.72% prior and 0.68% today; verdict.json standing and short; M06 state-of-the-art line and table cell; Yang 0.56% given with its condition |
| 4 | accept | Crossref doi:10.21437/Interspeech.2026-929, Interspeech 2026, issued 2026-09-27. The collection's Interspeech copy (isca-kim26h_interspeech) has the same Table 1-3 values. | Header line; ref [1] and bib; JSON target pid and fixed_version |
| 5 | accept | Target Sec. 1 cites adaptive CD [17] and AdaCAD [18]. | Per-token scaling section (divergence cue follows divergence-weighted contrast the authors cite; AVCD attention and entropy) |
| 6 | accept | Table 2: lambda 0.1 gives 0.0081 and the adaptive rule 0.0082 on clean. | Claims-outrun item 1 |
| 7 | accept | Recall sample run over the population (contrastive decoding, audio-aware decoding, guidance, subtraction of distributions, modality masking at inference, hallucination-aware decoding): prior 13 matches, 0 designs; [concurrent] 6, 0 designs. | Audit recall_sample; Appendix |
| 8 | accept | Script names and the note about the collection's DOI record are process notes. | verification_status reduced to human_verified and an empty open_items list |
| 9 | accept | Follows from findings 1-4. | linkedin.txt rewritten |

Counts: 9 accepted, 0 accepted in part, 0 rejected.
