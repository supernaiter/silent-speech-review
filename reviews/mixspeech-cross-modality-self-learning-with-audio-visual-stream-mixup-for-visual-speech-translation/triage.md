# Triage: MixSpeech evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Prajwal et al. Table 4 gives LRS2 22.6% (p15); Ma et al. Table 3 gives CMLR 8.0 CER with LRW+LRS2+LRS3+AVSpeech pretraining (p16). LRS2 25.5 is Ma et al.'s best run, mean 25.8 ± 0.4, so "level with" understated the gap. | Verdict sentence 2; M12 text; standing.prior_best in both verdict files; M12 audit best_prior; refs (prajwal2022subword); linkedin.txt |
| 2 | accept | RAVEn (arXiv 2022-12, concurrent) Tables 1-2: 24.4% at 433 h and 24.8% at 30 h on 1,759 h, no LM (p17, p18). | M12 text; M12 audit concurrent_reference; refs (haliassos2023raven); Appendix M12 Read list |
| 3 | accept | USR 2.0's 17.6% uses public data without an external LM (s2); SynthVSR reports 16.9% with an LM and synthetic video (s5). | Verdict sentence 3; M12 state of the art and slot; standing.today; refs (liu2023synthvsr, DOI corrected) |
| 4 | accept | M08 audit: 9 prior keyword matches decided at the passage, 451 with no translation term in the main text; "all transcribe" was not checked per study. | M08 usual approach, slot field and tier; extra.json; M08 audit usual_approach; Appendix M08 |
| 5 | accept | Target Sec. 2.1 cites [54, 57] as visual speech translation (t47); both are talking-face generation or dubbing with no lip input. | M08 text; Appendix M08; M08 audit note |
| 6 | accept | No later AVMuST-TED result found; VSP-LLM Table 2 gives 22.7 En-Es on MuAViC (s4). | Verdict sentence 1; linkedin.txt |
| 7 | accept | Sec. 4.5 and Fig. 3 report the φ sweep on En-Es only (t18). | Verdict; linkedin.txt |
| 8 | accept | The paper states no run count; absence of repeated runs is what is known (t32). | M02 text ("with no repeated runs reported"); linkedin.txt |
| 9 | accept | USR 2.0 Table 2: 21.5% at 433 h labelled, 1,759 h total (s6), later than and below AV-HuBERT's 26.9. | M02 state of the art and slot; extra.json; M02 audit state_of_the_art; Appendix M02 Read list |
| 10 | accept | AV-HuBERT, Ma et al. and Prajwal et al. compare at stated training hours and all beat or match the target; AV-HuBERT, the best comparable, was read. | M12 verdict behind in text, slot and extra.json; M12 audit design_rule_check; Appendix M12 |
| 11 | accept | Sec. 4.6 gives the En-Es row 2-3 difference as +0.6 (t22) and as -0.4 (t48); Table 4 shows 17.5 and 18.1 (t20, t21). | New bullet in "Where the claims outrun the evidence" |

Totals: 11 accepted, 0 in part, 0 rejected. Standing unchanged: first of its kind for video-only translation; lip reading now behind on LRS3, LRS2 and CMLR.
