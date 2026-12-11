# Triage: Mind captioning (evaluation 2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | EmoMind Table 2 gives "MindCaptioning iterative [1] 0.642" but Appendix A.12 (Table 5) gives "MC iterative (cited) 0.970" against "Retrieval only (Stage 1) 0.951"; neither value's origin is stated. The target's matched comparisons (fig. S5B, fig. S6C,D) show gains on feature correlation and discriminability. | Verdict sentence 1; M07 State of the art ("unresolved"); "not accuracy" replaced; slots M07 sota "–"; verdict standing.today and short; audit M07 state_of_the_art and read_fulltext; notes s6; field-needs item on released outputs; linkedin |
| 2 | accept in part | v1 already compared with database search re-run on the same decoded features and reported higher feature correlation (fig. S5B). at_publication kept "no shared measure" (no published number on these data), basis rewritten. | Verdict sentence 1; verdict standing.basis; notes t29 |
| 3 | accept | Shen et al. 2019 (iterative image optimisation against decoded features) is this lineage's precedent; Zou et al. 2022 (Findings of ACL, doi 10.18653/v1/2022.findings-acl.54) fills single words with a masked LM from brain data. Neither is a sentence-level iterative edit search. | M07 evidence paragraph; claim restricted to sentence-level search; M07 Appendix "outside the population"; refs |
| 4 | accept in part | Matsuo 2018 (arXiv 1802.02210), Takada 2020 (ICIP, doi 10.1109/ICIP40778.2020.9191262), UniBrain (2308.07428), MindGPT (2309.15729) and DeWave (2309.14030) are prior multi-word language decoders absent from the population; labelled from abstracts and titles. Population now 40; zero counts hold. | M07 Usual approach now leads with 7 of 8 viewing-trained decoders; M04 counts 32 / 8 of 40; audits, extra.json, Appendix, refs |
| 5 | accept | Target Introduction: "decoded individual components in viewed (7-9), imagined (7), and dreamed (10)" content; Horikawa and Kamitani 2017 and Horikawa et al. 2013 decode to object labels. | M04 Usual approach; M04 Appendix boundary; refs; notes t31 |
| 6 | accept | No other result on recall-to-text; table cell set to "–". | slots M04 sota; M04 State of the art line |
| 7 | accept | fig. S6 caption: "higher raw scores on certain precision-oriented metrics (e.g., BLEU ... this may be due to their tendency to produce descriptions with less lexical and syntactic variability"; fig. S6 absent in v1. | Verdict last sentence; notes t30 |
| 8 | accept | Verdict already names discriminability and feature correlation. | linkedin.txt |

Counts: 8 findings; 6 accepted, 2 accepted in part, 0 rejected.
