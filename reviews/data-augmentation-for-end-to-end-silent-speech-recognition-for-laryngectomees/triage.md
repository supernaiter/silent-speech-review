# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Kim et al. 2017 tested patients only (Sec. III), used a bigram phoneme LM, a phrase list shared with healthy training speakers and silent articulation (Sec. II); the target's healthy-only TEP value is 84.76% (Fig. 2a); no earlier EL value. | standing set to "no shared measure"; Verdict sentence 1, short, State of the art line; "does not beat 56.0%" removed from the M03 reason |
| 2 | accepted | Kimura et al. 2020 apply time warp, frequency mask and time mask together (Sec. 4.1) with no ablation. | Verdict sentence 2 credits SpecAugment as a whole; M03 reason likewise |
| 3 | accepted | Sec. 5.2 says it is unknown whether the methods work on ultrasound; Sec. 1 cites Kimura et al. for image-based augmentation. | New bullet in "Where the claims outrun the evidence" |
| 4 | accepted | The paper gives no run count, seeds or spread (Sec. 4-5, Fig. 2). | Verdict, claims bullet and M12 cell now say no repeated runs or spread reported |
| 5 | accepted | Sec. 3.2: settings found on healthy validation data. | Question rewritten to cite Sec. 3.2 and ask about patient tuning |
| 6 | accepted in part | 364 are screened records including non-decoders; Ji et al. 2018 (Sec. 3.5) report extensive augmentation in Xu et al.'s ultrasound classifier. | Text and Appendix call 364 screened records; Jan-Feb 2022 handling stated; Xu et al. counted as a fourth earlier study, cited through Ji et al. 2018; no decoder-only denominator computed |
| 7 | accepted | Audit gives 3 of 364 confirmed. | slots M03 matched 3, n 364, field "Unperturbed recordings" |
| 8 | accepted | SSR7000 carried no judgment. | Removed from M03 text, Appendix and references (kept as a concurrent candidate in the topic audit) |
| 9 | accepted | DOI 10.1109/SLT48900.2021.9383622 resolves to SLT 2021, pp. 606-612; Halpern et al. appeared at Interspeech 2022. | refs.json venues updated; first-public dates unchanged |
