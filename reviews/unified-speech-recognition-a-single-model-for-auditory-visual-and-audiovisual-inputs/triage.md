# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| F1 | applied | Lohrenz et al. (2022) test LRS3 lip reading over "5 different random seeds" (App. A.5), and u-HuBERT reports mean and SD over five fine-tuning runs (App. B.4). A recount over full texts with appendices finds 2 of 124 prior LRS3 studies with run spread. | M12 Usual approach, table row (matched 122), Appendix M12, appended M12 table entries; Lohrenz et al. added as a reference |
| F2 | applied | The abstract claims state of the art without qualification. Sec. 5.2 says USR "approaches top results". The Table 5 note says the leading labels include ASR transcriptions. | Verdict sentence reworded ("the unqualified abstract claim ... is contradicted ..., as the body concedes"); verdict short text |
| F3 | applied | Table 4 lists Lip2Vec at 26.0%, below BRAVEn's 26.6%. | Verdict |
| F4 | applied | 86 of 648 is a minority mention count. | M03 Usual approach ("often") |
| F5 | applied | Table 15 gives a 0.40-point SD for Base at 30 h. The Table 2 gaps are 2.9 and 7.8 points. App. D.1 reports thresholds "consistent across a range". | M02 discussion |
| F6 | applied | USR 2.0 reports mean and SD over three seeds (Table 13). | M12 State of the art line and table cell |
| F7 | applied | App. H cites [16] (u-HuBERT) as previous practice without error bars, yet u-HuBERT reports five-run spread. | New claims-outrun item |
| F8 | applied | USR 2.0's 17.6% uses no external LM. | Verdict last sentence |
| F9 | applied | The target itself says u-HuBERT trails separately fine-tuned models (Sec. 1). | M03 discussion credits the authors |
| F10 | applied | App. K states that semi-supervised training alone surpasses the self-supervised baseline. | M03 discussion credits App. K |
| F11 | applied | Sec. 4.1 attributes the unshared results to optimisation challenges. | M03 discussion credits Sec. 4.1; the remaining point is that separate models normally use the remedies |
| F12 | applied | Makino et al. and u-HuBERT are single-model designs outside the pattern. | Appendix M03 |
| F13 | applied | BRAVEn (ICASSP 2024, pp. 11431-11435, doi 10.1109/ICASSP48485.2024.10448473) is a main comparator. | New reference; cited in Verdict and Appendix |
| F14 | applied | The ICASSP 2024 title is "Conformer is All You Need for Visual Speech Recognition", doi 10.1109/ICASSP48485.2024.10446532. | Reference entry |
| F15 | applied | The NeurIPS 2022 title is the u-HuBERT title, doi 10.52202/068431-1538, vol. 35, pp. 21157-21170. | Reference entry; the arXiv title is kept in the note |
| F16 | applied | The un-suffixed top-level state-of-the-art key in the reused modality-dropout table was new. | Removed; only the slug-suffixed entry remains, and published keys are unchanged |
| F17 | applied | The date-unresolved bin holds 38 LRS3 studies, of which 1 reports run spread; the [concurrent] bin holds 38, of which 3 report run spread. | Appendix M12 and appended M12 table entry |
| O1 | rejected | The SynthVSR DOI in published reviews was corrected outside this review. This review does not cite SynthVSR. | None |

Further cuts to stay within the length limit: the claims-outrun item on sharing under pseudo-labelling (its point remains in the Verdict), a duplicated quotation in M12, the M13 next-step item, and the question on Table 15 seeds.
