# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target reference list [1]-[26] has Ma et al. as [12] and GusLip as [26]; SIFLip (arXiv:2506.07572) is absent. | Verdict sentence 3, verdict.json position; Questions unchanged |
| 2 | accept | Ma et al. Sec. 3.7 (prediction of pre-trained ASR/VSR representations) and Suppl. S5 (Mandarin LM on CMLR + news2016zh). No LM-free CMLR test figure exists in the paper (Table S21 is validation beam size only). The suggested "far exceeds any LM gain" clause was not adopted, being unsupported. | Verdict sentence 1 and 3; M06 and M12 state-of-the-art lines; M12 10.7% sentence; slots M06/M12 sota cells; verdict.json prior_best; audits and extra.json metrics |
| 3 | accept in part | The two earlier designs without a cascade (Dai et al., CNVSRC T238) use syllables or phonemes, no visemes; claim narrowed to these two read priors rather than "none of the 32" (other 30 were not read for this point). "Dropping branches at inference" removed. | M06 paragraph 2 |
| 4 | accept | Dai et al. Abstract: pre-training and fine-tuning framework. | Class renamed "phonetic supervision of the visual encoder without a cascade (joint or pre-training)" in M06 text, Appendix, audits, extra.json |
| 5 | accept | LipFormer Table IV holds the same LipNet, CSSMCM, LCSNet and LipFormer values; LipFormer is the target's [25]. | M12 usual-approach paragraph; notes l3, l4 |
| 6 | accept | Target Table VI: CSSMCM 137.2 ms, CT-MIR-Net 160.9 ms. | Claims-outrun latency bullet; note t9f |
| 7 | accept | Both papers read at the abstract passage only. | Appendix M06 "read at the matching passage"; audit read_fulltext locs |
| 8 | accept | Crossref: 10.1109/ICME55011.2023.00447 (ICME 2023, Dai et al.); 10.1145/3784833.3784842 (ICCIP 2025, AlignVSR). | refs.json, bib, References |
| 9 | accept | "Label-matched" replaced by a plain description. | M06 paragraph 3 |
| 10 | accept | Review counts give direct characters as usual (22 of 32). | linkedin.txt first and second paragraphs |

Counts: 9 accepted, 1 accepted in part, 0 rejected. Gates after triage: check_review 0 FAIL 0 WARN (body 6,964); verify_quotes 57 found, 0 missing; audit_tally exit 0 for both audits.
