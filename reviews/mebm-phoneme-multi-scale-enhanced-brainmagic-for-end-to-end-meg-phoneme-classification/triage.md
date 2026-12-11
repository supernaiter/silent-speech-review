# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | The organisers' report gives the reference model 44% on the competition holdout where the entry scored 60.4% (Sec. 3.3, "well above the reference baseline (44%)"); the June 2025 60.39% names no split (arXiv:2506.10165, Table 2). The matched prior result is 44%. | Verdict sentence 1; standing (at_publication "new best", prior_best, basis); short; linkedin.txt |
| 2 | accept | Table 1 row "w/o Conv. Attention" is the temporal aggregation after fusion (Sec. 2.1), not a branch. | Verdict; linkedin.txt |
| 3 | accept | Sec. 3.2 says "peak decoding accuracy of up to 72% on the first half"; the point is metric (accuracy vs macro-F1) and an undefined partition. | Claims section, third bullet; Verdict wording "decoding accuracy"; linkedin.txt |
| 4 | accept | Neither the paper nor the report states whether the team ensembled or why the second half dropped (Elvers et al., Sec. 3.4.2, 4.4). Both sentences reworded as possible explanations. | M06 section; claims section, third bullet |
| 5 | accept | LibriBrain's main phoneme model is unweighted ("our model does not predict the less frequent phonemes", Sec. 4.2) and it attributes the class-weighted loss to the competition reference; both reports describe one group's reference recipe. Counted once (1 of 1). | Verdict; M03 usual approach; slots M03 (n=1, matched=1); M03 audit usual_approach and design counts; Appendix; extra.json |
| 6 | accept | Jayalath et al. 2024 adapt the SEANet encoder implementation (Sec. 3) without the spatial-attention module. | Appendix M06 line; M06 audit note |
| 7 | accept | PMLR v276 page title "Proceedings of the NeurIPS 2023-2025 Competition Track"; author forms Hsu, C.-C. D. and King, J.-R. | refs.json container; reference list initials |
| 8 | accept | MEGConformer Sec. 6 and the organisers' Table 1: Standard track, 100-repetition averages, five-seed majority vote; year 2025 kept, from MEGConformer's first public version (Dec 2025), as in the MEGState review. | slots M06 state-of-the-art cell; audit state_of_the_art metric |
| 9 | accept | Verkhlyutov et al. 2023 (doi-10.1101-2023.06.22.546174-megcov) and Jia et al. 2025 (arXiv:2506.12817 and its journal version) are in the collection; both decode words or sentences and are excluded. Three records added (two versions of Jia et al. merged by title): 75 records, 60 excluded; no design count changes. | Audits (candidates, screen); Appendix |

Counts: 9 accepted, 0 accepted in part, 0 rejected.
