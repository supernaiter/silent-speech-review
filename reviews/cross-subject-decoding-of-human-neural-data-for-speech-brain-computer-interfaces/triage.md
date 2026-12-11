# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | reject | The 5.68% ensemble of Feghhi et al. appears in arXiv v2 (Nov 2025); v1 (Jul 2025) does not report it, so at the target's first public (2026-03-02) it is [concurrent], not prior. The best prior '24 result remains the 5.8% top entry (Willett et al. 2024, Sec. 1). | standing.basis notes the 5.68% as concurrent |
| 2 | accept in part | Feghhi et al. Table 1: "Baseline Unidirectional GRU ... 11.12±0.13" with OPT 6.7B rescoring (App. E). The listed 11.06% matches this reproduction of the causal GRU; the target's own model is bidirectional (Sec. 2.2). The OPT-125M point is kept as a separate note. | Verdict last sentence; claims bullet 1; M12 note; Questions bullet 1 |
| 3 | accept in part | Makin et al. 2020, Results/Fig. 3a: pretraining on participant b lowers participant a's WER by about 17%, on closed sets of 30-50 sentences. Added as the closest earlier sentence-level design and deciding prior; `ahead` kept for open-vocabulary intracortical pooling. Singh et al. 2025 not added: its journal version (2025-10) is within the window and no earlier preprint date was established. | Verdict sentence 2; M03 section; Appendix; References; M03 audit |
| 4 | accept | BIT App. H: the 6.67% row "uses a single RNN encoder with a 5-gram LM"; Table 2 lists "RNN + Ensemble 3.09%". | Verdict sentence 1; standing |
| 5 | accept | Levin et al. and Fogg et al. use other BrainGate participants. | M03 section |
| 6 | accept | Levin et al. posted 2026-01-14 (concurrent). | M03 audit read entry role set to concurrent; read_prior in JSON |
| 7 | accept | Burchi & Timofte Sec. 2 credit Nozaki et al. (acoustic ASR). | M06 section; Appendix inclusion rule; M06 audit |
| 8 | accept in part | Kunz et al. (Cell 2025) fit decoders "separately for each behavior for each participant array" on a separate inner-speech recording set; excluded from the benchmark-recordings population with the reason stated, so counts are unchanged. | Appendix M03; M03 audit decisions |
| 9 | accept | The topic table has a decision for every candidate (0 unclassified). | Appendix M03 |
| 10 | reject | The first-public v1 PDF (bioRxiv, sha256 3151e110..., retrieved 2026-12-11) Table 1 prints the same rows, including "16.1 14.54 / 10.3" and "9.1 6.67 / 5.9"; source hash recorded in extra.json. | none |

Counts: 5 accepted, 3 accepted in part, 2 rejected.
