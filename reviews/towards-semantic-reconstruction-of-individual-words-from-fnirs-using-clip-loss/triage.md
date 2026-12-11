# Triage: towards-semantic-reconstruction-of-individual-words-from-fnirs-using-clip-loss

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | The averaged-trial matching test on the Cao data is shared with Cao et al. 2021; the label now reads "first of its kind" for the single-trial headline, and the shared test is stated with Cao's own means. | verdict.json / slug.verdict.json standing; Verdict sentences 1-2 |
| 2 | accept | Cao et al. 2021 read (open-access copy): Table 5 per-subject scores give means 0.55 between, 0.51 within, 0.52 leave-one-category (reviewer arithmetic); Table 10 gives 0.58 / 0.52 / 0.53 over 5 subjects. Target Fig. 1 grey bar for between-category is 0.52. | Verdict; standing prior_best; "Where the claims outrun" bullet replaced; question changed; notes c1-c2 |
| 3 | accept in part | Posso-Murillo et al. 2025 named as deciding prior with what its abstract gives (per-subject results only, 80% for one subject); M12 state of the art reworded to "highest reported mean" with p = 0.055; contrastive 0.59 tied to the target's 0.57 run of that decoder; squared-error attribution now rests on the target's Sec. 1 sentence (notes t97). Cao's leave-one-category test added to the M12 counts. Not applied: per-subject win counts, which add length without changing a position. | M06 and M12 sections; Appendix; audits; notes r1, c3, t97 |
| 4 | accept | Nathan 0.49 vs 0.38 (Table 2) gives a 0.11 lead; range 0.01-0.11 now used. | short; Verdict; claims bullet; slots M06 note; linkedin.txt |
| 5 | accept | Fig. 1 rendered: the leave-two-out contrastive T5 bar (0.59) carries a star; Sec. 3.1 gives p = 0.055, marginal by Sec. 2.4.3. | "Where the claims outrun" new bullet; notes t96 |
| 6 | accept | Cao et al. and Zinszer et al. read; "plotted" and "through their abstracts" wording removed; Zinszer classified as a closed set (same 8 words, leave-one-subject-out); open_items reduced. | Verdict; Appendix; extra.json; audits; notes z1 |
| 7 | accept | Wording corrected ("two earlier decoders on the Cao data, one by the same group"; "none of the 12 earlier decoders reports single-trial retrieval"). | M06 and M12 sections |
| 8 | accept | p = 0.055 added to the M12 cell and state-of-the-art line. | slots M12; M12 section; Appendix |
| 9 | accept | LinkedIn sentence fixed and "single-trial" restored; margins updated. | linkedin.txt |
| 10 | accept | Sereshkeh year unified as 2019 (online 2018) in the Appendix; arXiv title of d'Ascoli et al. noted in the reference. | Appendix; refs.json |
