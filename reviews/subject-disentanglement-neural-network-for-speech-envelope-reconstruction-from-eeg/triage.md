# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | ADT paper names HappyQuokka as the 2023 winner with stacked transformers; HappyQuokka arXiv 2305.06806v1 read (pre-LN FFT, pre-conv). VLAAI describes Thornton's EEGNet CNN and de Taillez-based FCNN. Recount: 7 prior (4 in collection, 3 without source text); stacks 6 of 7, transformer 1 of 7, pooling/up-sampling encoder-decoder 0 of 7. Xu 2022 not classified, Monesi 2020 outside the rule. | Verdict, M06 section, M06/M12 table rows, M06 audit slug keys, Appendix, extra.json |
| 2 | accept | Population is keyword-selected studies that address identity, not a field-wide sample. Rule rewritten; HappyQuokka (subject conditioning) added: 13 prior, removal 5, conditioning/adaptation 2, neither 6. | Verdict, M03 usual approach, M03 row, audit, Appendix |
| 3 | accept | GRID WER is another task. M03 sota cell set to "–"; State of the art line now the envelope held-out-subject result (0.1301), Wu presented as closest precedent. | M03 section, slots, audit |
| 4 | accept | First page and Crossref: Yixiang Niu, Ning Chen, Hongqing Zhu, Zhiying Zhu, Guangqiang Li, Yibo Chen. | refs.json, .bib, notes c1 |
| 5 | accept | Wu Sec. 2.3 Eq. 12 (vCLUB + JSD), Stage I joint multi-task training; 2024-03-24 to 2024-12-03 is eight months. | Verdict, M03 section, verdict.json, notes p9/p10 |
| 6 | accept | Date basis stated; FESDE (HiFi-GAN speech decoder, Sec. 2.1.2) named as [concurrent] up-sampling encoder-decoder. | Appendix, M06 section, refs |
| 7 | accept | Crossref BIBM record lists Lei Xie. | Title line, refs.json, linkedin.txt |
| 8 | accept | Prior best now cited to HappyQuokka itself (0.1895 +/- 0.0869, 0.0976 +/- 0.0444, Sec. 4); Bollens kept for today. Matched anchor added: HappyQuokka's VLAAI run 0.1614 on challenge data versus the authors' about 0.142; challenge-corpus identity kept as a question. | Verdict, standing basis, M06 section, Questions |
| 9 | accept | Sec. III-A does not say VLAAI was retrained; wording changed to "the authors' VLAAI run" and training details noted as absent. | Verdict, M06 section, slots note |
| 10 | accept | Reason given: generic encoder-decoder shown once without capacity-matched comparison or repeated runs; standard kept. | M06 section |
| 11 | accept | Note changed to "excluded from the count". | refs.json, Appendix |
| 12 | accept | DAT/DAN/WGAN whisker minima at 0.100 (notes t7); "range and floor", box medians vs violin means stated. | Verdict, M12 section |

Counts: 12 accepted, 0 in part, 0 rejected.
