# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Feng and Nie (arXiv:2503.22697, 2025-03) map fMRI to sentence-level embeddings with a Vec2Text decoder and use text-embeddings-ada-002 (Introduction; Methods). Li et al. (arXiv:2601.20447) run Neuro2Semantic on scalp EEG as a baseline (Sec. 3.4). | Verdict; M02 ("Three close priors", novelty reworded to MEG, listened speech and selection tests); Appendix design priors; audit recall note, candidate reason, read entry; refs (feng2025brain2text); slots M02 note |
| 2 | accept | Table 3 labels the 0.190 BLEU-1 rows "d'Ascoli et al." under "Word-level decoding with word-aligned supervision". The concurrent [12] abstract says such gains are "largely reproducible without any brain data" (22.0% vs 22.3%). | Verdict attribution and citation; new claims bullet; verdict.json prior_best; refs (dascoli2025towards) |
| 3 | accept | [12] Sec. 1 reports 65.6% WER with one observation (36.6% with five) on a core subset of clinically motivated sentences, LibriBrain100 subject 0. | M02 State of the art; verdict.json today and basis; Verdict now reads "no prior, concurrent or later work" |
| 4 | accept | Fig. 8 prints length bias 0.521/0.903/-0.550 against Table 1 0.432/0.819/0.569; Fig. 2 marks 0.897 against 0.888; Fig. 9 fits are 0.902/0.993/0.333. | New claims bullet; question to the authors; the length-bias sentence was dropped from M02 |
| 5 | accept | Eq. 1 is a sigmoid SigLIP loss described as independent pairwise classification, not InfoNCE. | M02 sentence reworded |
| 6 | accept | arXiv journal_ref for BrainECHO (Findings ACL 2025) and BrainLLM (Commun. Biol. 2025); the NAACL, ICASSP and Science Advances DOIs resolve. | refs.json and the rebuilt bib/references; first-public dates unchanged |
| 7 | accept | The Appendix split has 5 of 16 decoders that select or score rather than generate. | M07 usual approach reworded |
| 8 | accept | The rendered cell read "(of 16) (8)". | slots M02 field reworded |
| 9 | accept | verification_status held process notes. | extra.json, <slug>.json rewritten as facts about the paper |
| 10 | accept | Follows findings 1 and 4. | linkedin.txt |

Totals: 10 accepted, 0 accepted in part, 0 rejected. Gates after the fixes: check_review 0 FAIL / 0 WARN (body 6,852 characters), verify_quotes 58 found / 0 missing, audit_tally passes.
