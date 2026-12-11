# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | arXiv:2510.08618v1 (8 Oct 2025, [concurrent]) Appendix C, Table 6: VAPO-7B 1.298, VAPO-3B 1.548 CER on ChineseLips; split not stated; trained on synthetic SlideASR-S. Standing at publication stays "new best" against prior work. | Verdict sentence 1; M06 and M07 State of the art; table cells; verdict.json short, standing.today; refs (hu2025vapo); notes v1-v4; linkedin |
| 2 | accept in part | VAPO Table 6 gives untuned Qwen2.5-Omni-7B 2.243 and 3B 1.937 without context against the target's 11.71 (Table 2); split and normalisation differ or are unstated, so stated conditionally. Removed the "rich context degrades" bullet that relied on 11.71; kept the 0.78-point margin over the dataset baselines (not dependent on 11.71) and dropped the 1.67 comparison. | New claims bullet; Verdict sentence 3 ("a figure from the authors' own scoring"); new question to authors |
| 3 | accept | VAPO Sec. 1: think block with slide OCR before the transcription, GRPO on Qwen2.5-Omni. [concurrent], so M06 stays ahead against prior work. | M06 section; Appendix population (3 concurrent) and M06 count; both audits; extra.json |
| 4 | accept | SKILL.md step 4: ahead is judged against prior work; the ablation shows contribution only. | M06 verdict sentence; slots M06 note |
| 5 | accept | Chinese-LiPS Sec. IV-C: in the lip setting only the gated cross-attention layer of Whisper-Flamingo is fine-tuned; training of the 2.99 row is not stated. | Verdict sentence 1; claims bullet 1; standing.prior_best; notes c1, c2, c9 |
| 6 | accept | Target Sec. 1: the homophone sentence cites [17-21]; slide datasets [15, 16] are called "confined to highly constrained scenarios". | M07 section |
| 7 | accept | Table count must be the usual design's count. | slots M06 matched 12, field reworded |
| 8 | accept | Best now on the same task is the [concurrent] VAPO 1.30 (split not stated). | slots M06, M07 sota |
| 9 | accept in part | arXiv comments: LCB-net "Accepted by ICASPP 2024" (ICASSP, not ICME as the evaluator recalled); EVA "accepted by IEEE Spoken Language Technology Workshop 2024"; SlideAVSR "3rd Workshop on Advances in Language and Vision Research (ALVR 2024)". SynesLM has no venue on arXiv or in its text; left as arXiv preprint. | refs.json, .bib, references |
| 10 | accept | Standing sentence fixed; "we classified" removed; OCR-only generalisation corrected. | linkedin.txt |

Counts: 8 accepted, 2 accepted in part, 0 rejected.
