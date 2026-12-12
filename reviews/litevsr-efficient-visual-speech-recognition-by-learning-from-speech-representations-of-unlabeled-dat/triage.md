# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | u-HuBERT Table 3: LRS3 V-WER 39.4 with a head fine-tuned on LibriSpeech audio only, 1,759 h unlabelled LRS3+VoxCeleb2-En, no external LM (Sec. 5); arXiv v1 14 July 2022, prior. No LRS2 number. | Verdict sentence 1; verdict.json standing (at_publication "below the best", prior_best, today, basis) and short; M02 result paragraph; audit matched_prior |
| 2 | accepted | u-HuBERT (Tables 2-3) outputs text from video through a head fine-tuned on audio only, so it is a label-free route, not "requires transcribed video". Synonym search added ("zero-shot modality transfer", audio-only training, unimodal labelled data): 4 more records, all decided. | Counts 12 of 16 and 4 label-free routes in the text, slots, Appendix, audit design_counts / usual_approach / recall_sample; `ahead` now rests on design only (frozen external ASR split at an intermediate layer with its unchanged head; u-HuBERT named as closest prior); result argument limited to LRS2 |
| 3 | accepted | follows from 1 | verdict short; linkedin.txt rewritten (Lip2Vec described as released four months before LiteVSR, LRS2 and LRS3 standing split) |
| 4 | accepted | Lip2Vec arXiv v1 11 Aug 2023; LiteVSR2 Table 1 gives 40.6 / 47.4 label-free (arXiv v1 11 Sep 2024) | Verdict sentence 1; State of the art line adds LRS2 40.6 (LiteVSR2, [later]) |
| 5 | accepted | u-HuBERT Table 15 columns are AV clean, AV noisy, A clean, A noisy, V; V spread is ±0.29 and ±0.12 | M02 text "0.12 to 0.29"; notes u1; audit run_spread |
| 6 | accepted | Sec. 4.1: 16 days for sub-50% LRS2 with unlabelled data only | Verdict sentence credits the authors' Sec. 4.1 and carries the calc marker |
| 7 | accepted | Month rule (2023-06 vs 2023-12) makes OpenSR [concurrent] | refs note changed to "Concurrent by month" |
| 8 | accepted | u-HuBERT Table 3 zero-shot result | "first attempt" bullet and Verdict cite u-HuBERT |
| 9 | accepted | body kept under the cap | trimmed M02 paragraphs and claims bullets; body 6,983 characters |
