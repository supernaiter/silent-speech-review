# Triage of the independent evaluation (16 findings)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | STAR Methods, Session Design: T16's 125,000-word decoder retrained on cued sentences after decoding them; T16 retrained only in those evaluation blocks | Verdict last sentence; claims bullet 1; question 1; verdict.json position; row expert_take_long |
| 2 | applied | Results: "This differs from current state-of-the-art BCIs that use only attempted speech"; STAR Methods: imagery-naive "commonly used in previous studies" | M03 Usual approach; table M03 (matched null); M03 audit usual_approach |
| 3 | applied | Moses 2019 Results: real-time speech event detection separating question perception from answer production; no imagined speech, perception given its own class. M03 verdict ahead kept | M03 Usual approach and verdict paragraph; Appendix M03; M03 audit read_fulltext; reference added |
| 4 | applied | verdict.json mixed WER with accuracy and repeated #1 | verdict.json position regenerated; row rebuilt by fill_row |
| 5 | partly applied | Card Results: Copy Task WER 9.8% (95% CI 4.1-16.0%); 2.5% by session 15. Inference label and conversion dropped. Identity of Card's participant with T15 is not stated in the Card source text read, so the review keeps "the same group's ALS participant" | Verdict; verdict.json |
| 6 | applied | Proix Methods: "study 1: 4 participants" | M03 Usual approach |
| 7 | applied | Crossref: medRxiv 10.1101/2022.11.02.22281775 "Online internal speech decoding from single neurons in a human participant" (2022-11-05); journal version 2024-05-13 is within the concurrent window | M04 deciding priors; reference 2 note |
| 8 | applied | Tang 2023 Results (imagined stories, fMRI, offline); Metzger 2022 Introduction (real-time spelling from silent speech attempts) | M04 paragraph; Verdict; Appendix M04 (count relabelled, readings added) |
| 9 | applied | M04 and M09 pattern populations contain non-imagined and lip-reading hits | Verdict wording "pattern-matched prior decoder studies"; Appendix M04 and M09 population notes |
| 10 | applied | bioRxiv v1 reports imagery-silenced training with 10 seeds; STAR Methods: final 30 sentences per participant | M03 State of the art; table M03 |
| 11 | applied | STAR Methods: block-wise mean subtraction; interleaving preserves mean differences | claims bullet 5 rewritten |
| 12 | applied | STAR Methods sessions t15.2024.12.15, t16.2024.12.18, t15.2025.01.05 | Verdict; verdict.json |
| 13 | applied | Metzger 2022 Results: spelling started by a detected silent attempt; ended by attempted hand movement | M09 Usual approach; table M09 SOTA cell; M09 verdict reason; Appendix M09 |
| 14 | applied | Crossref: NeuroImage 269:119913 (2023) | reference 11 (bioRxiv kept as preprint) |
| 15 | applied | verification_status described internal workflow | extra.json verification_status |
| 16 | applied | arXiv 2511.21740 posted 2025-11; ICLR 2026 | M04 State of the art "(arXiv 2025)" |
