# Triage: Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target Sec. 3.2 (one 80/10/10 split, repeated-sentence handling unstated) vs Liu 2018 Sec. 3.2 (ten sentence-disjoint splits); Sankar 2022 Sec. 3.4 shuffling bias 8.3-12.2 points | standing set to "no shared measure" with the suggested basis; Verdict sentence 1; short |
| 2 | accept | EcoCued Sec. V-A and Table IV; CMML Table 1 (238 distinct sentences, 193/45); EcoCued JLF rows equal 100 minus target Table 1 | standing today; Verdict; M03 state of the art (the "1.0 point below" comparison removed); "character (phoneme) error" wording in text, slots and audit key |
| 3 | accept | Afouras Fig. 1 caption, Zhao Sec. 1 (both 2019-11, prior); target Table 2 teacher-term deltas | M03 verdict changed to standard in text, slots and extra.json; Verdict |
| 4 | accept | Sankar 2022 Table 1 ("No" shuffling, 74.2) and Sec. 3.4 (64.9% vs 74.2%) | M12 section; the 77 vs 77.1 cross-front-end comparison dropped |
| 5 | accept | Target Table 1 (64.4 to 74.2); the ±2.3 interval is per system | M12 rewritten as suggested; "two named conclusions" and "size of the lead" removed |
| 6 | accept | Aboutabit 2006 Abstract (vowel discrimination from lip parameters); Aboutabit 2008 Sec. 2 (mono-Gaussian classifier) | M03 usual approach (4 HMM, 2 vowel classifiers); Appendix; slug-suffixed prior-time tally and usual-approach keys of the topic table |
| 7 | accept | Target Table 2 | Verdict |
| 8 | accept | CMML Table 2 (JLF + COS + CTC 33.5/68.2 vs CNN + CTC 35.6/41.9) | Verdict ("never rerun" on French); M03 evidence; claims bullet scoped to French |
| 9 | accept | Target Sec. 1 contribution 1 is scoped to cued speech; Sec. 2.3 "a novel sequence-level knowledge distillation strategy" | M03 verdict paragraph |
| 10 | accept | Target Sec. 3.1 (LIA_PHON and eSpeak for teacher data) | slots M11 |
| 11 | accept | Evaluation-protocol slot has no matched result | slots M12 sota set to "–" |
| 12 | accept | Both precedents 2019-11; Li et al. 2019 uses an audio-visual student | Appendix and slug-suffixed inclusion rule: "two earliest lip-only audio-teacher designs" |
| 13 | accept | Sankar 2022 Sec. 3.4 "as it seems to be the case" | claims bullet ("probably used a shuffled split") |
| 14 | accept | Target Sec. 3.1 (350 h French, 1,118 h English) | slots M13 note |
