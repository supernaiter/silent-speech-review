# Triage: neural2speech-a-transfer-learning-framework-for-neural-driven-speech-reconstruction

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Sec. 3.2.2 says only that both baselines were trained from scratch on the 20-min ECoG data; no waveform stage is described. | Verdict sentence 5, verdict.json position, M12 note, Baselines bullet, linkedin.txt |
| 2 | accepted | Berezutskaya et al. 2022 (Sec. III.A) used speech from a full-length film scored by Pearson correlation; Yang et al. 2015 likewise used continuous heard speech with correlation. Conclusion (no matched earlier result) unchanged. | Verdict sentence 1 (cites the already-cited Berezutskaya 2022), verdict.json standing basis, linkedin.txt |
| 3 | accepted in part | Metzger et al. labelled as sharing the senior author; the paper's own motivation (Sec. 2.1, same group's encoding result) is now stated. The Verdict boundary stays "intracranial", matching the topic population; widening it is not needed for the verdict. | M06 precedents paragraph |
| 4 | accepted | The target gives only the 70/20/10 proportions; "random" and identical test trials are not stated by it. | M06 State of the art, verdict.json standing task, M12 choice |
| 5 | accepted | Table 1 is on TIMIT test sentences, not the 599 stimuli; the bottleneck statement is now worded as an inference. | M03 last sentence |
| 6 | accepted | 768-dimensional output is in Sec. 3.1.2; layer used as target is unspecified. | M06 Usual approach location; new question for the authors |

Counts: 5 accepted, 1 accepted in part, 0 rejected. Gates after triage: check_review 0 FAIL, read-budget WARN only (body 6,993 characters); verify_quotes 52 found, 0 missing; audit_tally passes for both topics.
