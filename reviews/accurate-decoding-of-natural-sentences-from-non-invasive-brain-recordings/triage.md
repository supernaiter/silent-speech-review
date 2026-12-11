# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Published v1 (Nature Neuroscience, 2026 Jun 29) abstract: "a character error rate of 29%", best participants 18%; 19 MEG participants analysed. v1 reports no WER in either version. | Verdict sentence 1; verdict.json standing (first of its kind; prior_best 29% CER) and short; M03 State of the art; M03 table cell; linkedin.txt |
| 2 | accepted | The 29% prior leaves a 3-point margin across language, cohort, split and pipeline; Unlocking Non-Invasive Brain-to-Text trains on "a 50-hour MEG dataset collected from a subject" and Armeni (3 x 10 h). | M03 verdict re-based on a first demonstration (word-level typed-sentence decoding at about 10 h per participant across nine participants); depth priors named; "by result, same pipeline class" dropped; audit M03 updated |
| 3 | accepted | Sec. 2.1: the Fig. 1G sets come from SpanishBCBL and EnglishBCBL. | M03 paragraph: only Fig. 1F called internal |
| 4 | accepted | Table 1 reports best, median and worst of three subjects; Appendix .3 says fine-tuning "closes most of the gap". | Sentence removed for length; no claim about held-out generalisation remains |
| 5 | accepted | The concurrent paper states v2 "does not assume aligned windows". | Claims section quotes it; the segment-length point is marked as the reviewer's inference |
| 6 | accepted | Sec. 4.1: the hash split guarantees "zero text leakage between splits". | Verdict, M07 and linkedin.txt now say disjoint sentences of the same generator and style |
| 7 | accepted in part | Sec. 3 claims the first joint character, word and sentence training. BART on word-level EEG features (Wang and Ji) and CTC feeding pretrained language models (Lamprou and Moshfeghi 2025, Sec. 4.3) each cover part of it; none combines all three. | M07 paragraph credits the combination as new. The verdict stays standard because the combination's gain has no label-matched baseline and each part has precedents |
| 8 | accepted | Sec. 2.1 gives 0.25 and Fig. 3A gives 0.28 for the encoder alone. | M06 State of the art line; claims-section Inconsistency bullet; M06 table note |
| 9 | accepted | The date question is settled by the evaluator's arXiv record (submission received 2026-06-29, announced 2026-08-20). | verification_status open items replaced |
| 10 | accepted in part | The DOI 10.1038/s41593-026-02303-2 is the Nature Neuroscience version. | levy2025 now cites the journal title, volume and pages, with arXiv:2502.17480 as its preprint; first_public stays 2025-02 (preprint) |
| 11 | accepted | Crossref: 10.1609/aaai.v36i5.20472 is the AAAI paper. | refs.json, .bib, references |
| 12 | accepted | As in findings 1 and 6. | linkedin.txt rewritten |

Counts: 12 findings; 10 accepted, 2 accepted in part, 0 rejected.
