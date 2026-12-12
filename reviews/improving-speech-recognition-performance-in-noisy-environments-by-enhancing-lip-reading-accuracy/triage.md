# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | 24.5% is copied from the baseline paper's Table 8, the target's test babble is its own (Sec. 4.3.2), and its audio-only row differs at 5 dB (7.2% vs 6.8%). "Nominally ahead in noise, behind on clean" is not an allowed standing category, so `at_publication` is now "new best" with the reservations in the basis | Verdict sentence 1, verdict.json standing and short, linkedin.txt |
| 2 | accept | Interspeech 2023 ran 20-24 August 2023, after the window that ends 11 August 2023. Windows are now day-precise in the boundary months. Arxiv 2308.08488 and both Interspeech 2023 entries (M06), and 2308.07593, 2308.09311 and both Interspeech 2023 entries (M02), are moved to later | Verdict, M06, References label, Appendix windows and bins, audits, extra.json |
| 3 | accept | Ma 2022 decodes with a Transformer LM (Sec. 3.5); the mean is 29.5 +- 0.4 | M02 state-of-the-art line (mean, "not matched on the language model"; 11.4-point gap removed), table cell, next-steps item |
| 4 | accept | Ma 2021 Table 2: 42.4% is the "+ Conformer encoder" ablation row and 37.9% is the reported result. Table 3: AV 4.2% is LRS2-only and 3.7% is with LRW pre-training | M02 evidence paragraph; ref. ma2021conformers added |
| 5 | accept | CroMM-VSR (IEEE TMM, doi 10.1109/TMM.2021.3115626, online 2021-10) is cited by arxiv-2208.04498 (ref. 26). Added outside the collection: 11 prior, memory 3 | M02 usual approach, Appendix, M02 audit, slots |
| 6 | accept | Target ref. 18 is Sterpu et al. ICMI 2018 (doi 10.1145/3242969.3243014) | Appendix outside-collection list, M06 audit |
| 7 | accept | Column order and the 97% audio-only value show the header lost its minus sign | Claims bullet rewritten |
| 8 | accept | Whisper trained on 680k hours (Sec. 1). Table A3 gives AV 0 dB values of 12.9, 16.4 and 11.9 | Verdict sentence 1, M06 state of the art, M06 audit note |
| 9 | accept | Yang Table 4: fusion choice spans 19.5-25.9% at 0 dB | M06 state of the art, worded as a suggestion |
| 10 | accept | Pan Sec. 4.3: human noise appears only in Fig. 3 | Claims bullet rewritten |
| 11 | accept | Process notes removed from verification_status | extra.json |
