# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target Sec. 6.3 tunes the LDA cutoff on the 12 development (trial) sessions, which are the sessions of Telaar et al. 2014 (Sec. 4.1, 12 sessions, 4 speakers). Held-out comparison derived: (61 x 22.82 - 12 x 20.88) / 49 = about 23.3% against 23.8% (Table 2), assuming one recipe in both 2014 papers. | Verdict sentence 1 (held-out figure first, tuned trial figure labelled), verdict.json short and standing, extra.json verification_status |
| 2 | accept | Wang and Hahm 2015 (Interspeech) is the silent EMA study; Wang, Hahm and Mau 2015 uses MOCHA-TIMIT EMA from audible speech. | Verdict citation changed to Wang and Hahm 2015; verdict.json position |
| 3 | accept | Repetition is 49 evaluation sessions of 7 speakers (Table 1), one corpus, no repeated trainings. | M06 section, first sentence of the verdict paragraph; notes c2 |
| 4 | accept in part | Benster et al. 2024: ensemble of 10 models through a fine-tuned LLM, one-speaker open-vocabulary Gaddy corpus (Sec. 4). The "about 20 h per speaker" figure was not confirmed in the source and was not added. | Verdict sentence 1, M06 State of the art line, standing.today; notes s2 |
| 5 | accept | 120 leaves and 12 LDA dimensions come from Wand et al. 2014 Secs. 5.1-5.2; TD5/TD10 from footnote 2; 22 from Sec. 6.1. | Baseline-strength item now lists all four differences and cites Wand et al. 2014 |
| 6 | accept | Body trimmed: removed the 12.5% comparison sentence, the third next-step item and shortened two sentences; now 6,896 characters. | Body |
| 7 | accept | No evidence of intent; the baseline is a changed recipe. | verdict.json short now "baseline weaker than the group 2014 one" |

Also applied: pages 3167-3171 added to Wand et al. 2018 (evaluator's cosmetic note).
