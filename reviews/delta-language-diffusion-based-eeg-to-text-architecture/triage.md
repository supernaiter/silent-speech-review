# Triage: DELTA: Language Diffusion-based EEG-to-Text Architecture

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | GLIM (arXiv 2505.17099v1, 2025-05-21) checked: noise input test per run (Sec. 4.1), split on unique texts (App. A.4), no teacher forcing. Under the month-level ±6-month window used across reviews (and by the reference builder), 2025-05 is the boundary month of a 2025-11 target, so GLIM is counted as [concurrent], not prior. It is added as a reference and named in M12 and the Appendix, but it is not counted toward the prior population. Checking the same population also found BrainECHO (arXiv 2410.14971, 2024-10), which passes Gaussian noise tests; it is a prior, so 3 of 20 earlier decoders have an input control. | Verdict, M12, Appendix window and counts, refs, audits |
| 2 | accept | Makin (ECoG) and Tang (fMRI) are outside the declared EEG population. The behind rule is now met within EEG: Yin et al., Jo et al. and BrainECHO, with Jo et al. as the best comparable work. Makin and Tang are removed. | Verdict, M12, Appendix, refs, M12 audit |
| 3 | accept | Jo et al. arXiv v4 (2405.06459) Table 2 checked: BART 13.69...108.43, Pegasus 8.47...99.69, T5 16.64...111.13. These are identical to two decimals to the target's word-level rows. | Verdict, M12, Questions, ref 4 note, linkedin |
| 4 | accept | Sentence-disjoint values added: Yin 14.02 (7.91 below the headline), GLIM 7.84 and SemKey 8.98 (SemKey Table 2). standing.today now gives 8.98 standard BLEU-1 next to the noise result. | Verdict, M12, verdict.json standing |
| 5 | accept | Yin Table 6 leaky splits without teacher forcing range from 19.47 to 22.02. | M12 |
| 6 | accept | The arXiv journal_ref field reads "EMNLP 2025 main conference". | refs.json / bib |
| 7 | accept | The arXiv title is "Are EEG-to-Text Models Working?" (2024-05-10); the note now names both versions. | refs.json note |
| 8 | accept | SemKey uses Flan-T5-Large with about 799M parameters in total (implementation details). The M06 state of the art is now 8.98 standard BLEU-1 on a sentence-disjoint split; the noise result is kept for M12 only. | M06 section, slots M06 |
| 9 | accept | SEE (2024-09, cross-modal codebook in BART) and BrainECHO (2024-10, codebook over a Mel-spectrogram space, Whisper) checked and added. Codebook-based designs are now 3 of 20; the diffusion-decoder absence still holds (0 of 20). | M06, Appendix, audits |
| 10 | accept in part | "pattern match" is now "keyword match". The stored 0.89 is kept, but explicitly labelled as referring to the shared table's own earlier population, because the gate reads it from the published table, which is append-only. This review's own recall (0.5) is stated as its own. | Appendix |
| 11 | accept | Changed to "condition without word fixations (sentence-level features)". | M12, claims bullet, needs-next |
| 12 | accept | The LinkedIn post now bounds the novelty to the earlier EEG text decoders we found and uses the two-decimal wording. | linkedin.txt |
| 13 | accept | `short` now names the shared-sentence split condition. | verdict.json short |

Counts: 11 accepted, 2 accepted in part, 0 rejected.
