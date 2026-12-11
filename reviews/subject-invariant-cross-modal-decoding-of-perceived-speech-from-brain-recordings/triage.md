# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Confirmed: CPSD Table V gives Brainmagic 17.4→52.7, 20.8→39.1, 17.7→39.2 Top-10 under pooling, and CPSD-MD exceeds leave-one-out CPSD by 1.7, 2.5 and 6.1 points (Sec. IV-F7). SICMD §3.3.1 reports multi-subject training steps but no accuracy. fMMF trains on one listener. Rule (b) is not met. M03 changed to ahead under (c), first demonstration (0 of 9 earlier two-modality decoders adapt to a held-out participant with its own data), and the review states that the gain is not credited to the recipe. | Verdict; M03 section; slots M03 note and sota; verdict short and standing; claims section |
| 2 | accept | Confirmed: arXiv 2506.03214 v1 (2025-06) records fMRI and MEG of the 12 SMN4Lang listeners and fuses modality features by weighted averaging in a multi-subject text decoder. Test narratives are held out; no listener is held out. Added to the M05 population (9 studies, pooled 3). The absence claim holds. arxiv-2505.10356 was rechecked: "unimodal" there refers to stimulus representations, so its exclusion stands. | M05 audit; M05 section; Verdict; claims section; refs; Appendix |
| 3 | accept | Confirmed: CPSD Sec. IV-D partitions source and target subjects' data by the same method, with non-overlapping stimuli. The leakage point is reworded as a reporting gap, and the question asks whether the CPSD split was carried over. | Claims section; Questions; linkedin.txt |
| 4 | accept | Confirmed: CPSD's encoder follows Brainmagic (Sec. III-B2), not ConvConcatNet. The two-by-two and interaction claim is dropped and replaced by the statement that the rows differ in encoder as well as training regime. | M03 section; linkedin.txt |
| 5 | accept | §3.2 gives only "test sample size ... 128". The Verdict now reads "128-segment test set (§3.2)", and fMMF's 128 negatives are attributed to its abstract. | Verdict; standing task; claims section |
| 6 | accept in part | Training asymmetry added to Verdict sentence 1, standing.task and basis. ConvConcatNet's own paper (target ref [7], IEEE TNSRE 2026) could not be located. The target's Table 1 lists ConvConcatNet at 68.9%, below fMMF, so the standing is unchanged. The gap is recorded in verification_status. | Verdict; verdict.json standing; extra.json open_items |
| 7 | accept | Full author lists added (11 for Spalding, 16 for Wilson). The reference list now prints "et al." and the .bib lists all authors. | refs.json; md references; bib |
| 8 | accept | M02 note changed to "From fMMF". The verification_status "reading" entry was removed. | slots.json; extra.json; row |
| 9 | accept | Confirmed: Qin Sec. 5.3 text claims a 4.6/4.5-point lead, but Table 6 gives 47.2 vs 47.3 and 36.5 vs 36.6. The review now names Table 6 and notes the text's claim. | M05 section; notes p21 |
| 10 | accept | linkedin.txt rewritten: the two-by-two claim is removed, the training-data asymmetry is stated, and leakage is phrased as an unreported detail with the CPSD protocol. | linkedin.txt |

Counts: 9 accepted, 1 accepted in part, 0 rejected.
