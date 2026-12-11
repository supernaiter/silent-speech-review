# Triage: LibriBrain100 (evaluation 2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted in part | MEG-XL Sec. 3: "We split sequences into train, validation, and test splits in the ratio 80:10:10", with the same stimuli kept in one split across subjects. Its released code hashes each sentence to assign the split, which is where "sentence-level" came from. The paper's own wording is used now. | Verdict, M12 section, verdict.json standing.prior_best, linkedin.txt |
| 2 | accepted | Sec. 4.1 compares with and without subjects 1-32 (0.519 vs 0.492, 2.7 points). The Fig. 2 caption states the Sherlock exception. | Claims bullet rewritten: like-for-like gap first, the Sherlock-only gap of 6.6 to 9.3 points given as a third condition, caption credited |
| 3 | accepted | Fig. 3 varies whether subject 0's data is included. | "Depth transfers: ..." |
| 4 | accepted | Sec. 3.3 loader example uses WordClassification(tmin=0.2, tmax=0.6). | M12 section |
| 5 | accepted | Format rule: a state-of-the-art cell holds only a result on the same task and condition. | M03 cell: competition 73.23% on its own split. 175-hour corpus removed from the State-of-the-art line. M12 cell gives the design without numbers. |
| 6 | accepted | Banned "classified from"; "2025-08 screen" is a process note. | Appendix, extra.json, slug-suffixed audit keys |
| 7 | accepted | The counted design is the absence of a brain-free input control. | M12 usual approach |
| 8 | accepted | App. F.2 gives the design aim. | Question rewritten |
| 9 | accepted | 78.6 h exceeds the 52.3-h deepest prior listening decoder; the 175-h EEG production corpus is earlier. | One sentence added before the M03 verdict |
