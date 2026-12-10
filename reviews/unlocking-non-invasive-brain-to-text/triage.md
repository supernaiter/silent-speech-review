# Triage of the evaluation: Unlocking Non-Invasive Brain-to-Text

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| F1 | applied | Table 5: alignment-free CTC decoding gives BLEU-1 .07–.08 against .07 random (Table 3); App. B: even spacing still "requires knowing the length of the target sequence". NeuGPT uses 4-s sliding windows without onsets (NeuGPT Sec. 3.1). | Verdict sentence 1; standing task and basis; short; M08 slot note; notes t96, g4 |
| F2 | applied | Table 6 row gives Gwilliams test Task 1; the Table 6 caption says test task 0 for the prior-work comparison. NeuGPT tests on "cable spool fort". The task-to-story mapping is not stated in the target, so it stays an open item. | Claims bullet 4; Questions; standing task; M11 slot note; extra.json verification_status; notes t97, g5 |
| F3 | applied | Each system against its own random baseline: target BLEU-1 .18 − .04, CER .71 − .91, BERTScore .79/.80 − .77 (Table 2); NeuGPT 12.92 − 5.86 BLEU-1; NeuSpeech CER 77.02 − 87.30; BERTScore gains at most .003 (NeuGPT Table 3). | Verdict sentence 1 (calc); standing paper and prior_best; short |
| F4 | applied | The Ridge and Parker Jones 2024 harmonisation gain (69.8% to 71.0% top-10) shows a pooling gain before the target, and the ranking rule is tested on two targets only. M03 is now standard; "first" and "dwarfs" are removed; the near-chance start (.122 against 4.0%) is stated. | M03 section and slot; Verdict; extra.json M03 topic; Claims bullet 3 |
| F5 | applied | Table 2: Beam+fill BLEU-1 .18 unpooled and .18 pooled, CER .71 to .72, against Sec. 4.2 "also improves WER". | M03 section; Verdict; M03 slot note; notes t98 |
| F6 | applied | Sec. 3.1 follows d'Ascoli in jointly encoding word-aligned segments; Table 3 greedy BLEU-1 .19 against .07 random. Word timing given during generation has a 2023 precedent (Wang et al. Sec. 4.2). Judged standard; standing set to "no shared measure", so no ahead slot is required. | Verdict sentence 2; M06 slot note; standing |
| F7 | applied | NeuGPT author list includes Parker Jones. | Claims bullet 4; refs.json NeuGPT note |
| F8 | partly | The like-for-like statement ("no later result on this split") and the 92-word benchmark are in the standing and the M07 section. For length, the Verdict keeps only the later joint-decoding finding. | Verdict sentence 3; standing today; M07 section |
| F9 | applied | Fig. 3A correlates four datasets. | M03 section ("r = .95, 4 datasets") |
| F10 | applied | 2609.40359 reports balanced top-1 among 50 words. | M12 section; M12 slot sota |
| F11 | applied | Sentence 4 "+.18" is the LibriBrain delta in Table 1. | Verdict last sentence |
| F12 | applied | The target gives no window length (Sec. 3.1; Table 8). The overlap is attributed to the d'Ascoli decoder and the later paper. | M12 section; Questions |
| F13 | applied | Quotes start mid-sentence in lower case, as in the Abstract and Sec. 2. NeuGPT has only random selection, so the Sec. 2 claim holds for it. | Claims bullets 1–2 |
| F14 | applied | Body 6,924 before the evaluation; now 6,648 after the additions above. The M07 method restatement, the Table 4 clause and duplicate Wang wording are cut. | Whole body |
| F15 | applied | NeuGPT Sec. 3.1 trains on MEG-MASC only, so one dataset is 19 of 26. The 55 candidates are the 20 keyword matches plus the shared population and the target's cited decoders. Recall is 2 of 2, and the two excluded same-group works are named. | Appendix M03; M03 audit; extra.json |
| F16 | applied | Two process entries are dropped; two open items remain. | extra.json verification_status |
| F17 | applied | 5 of 26 earlier decoders had a no-brain control. | M12 section; M12 slot note |

Counts: 16 applied, 1 partly, 0 rejected.
