# Triage: text-extraction-and-translation-through-lip-reading-using-deep-learning

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | accepted | VSP-LLM (arXiv 2402.15151, 2024-02, [concurrent]) Table 2: on MuAViC with video input, the cascade (AV-HuBERT + MT) scores 22.4 BLEU En-Es and end-to-end AV-HuBERT 21.7; VSP-LLM scores 22.7 (Sec. 4.3.1). | Verdict and M08 rewritten: the behind verdict now rests on the missing translation score, and the cascade-versus-end-to-end question is stated as open with both results. VSP-LLM added to the State of the art line, the standing `today`, the M08 table cell, refs (Findings of EMNLP 2024, doi:10.18653/v1/2024.findings-emnlp.666), notes v1-v4 and the audit's read entries. |
| 2 | accepted | MixSpeech Table 2: the cascade at 12.7/11.3/11.5/13.2 against end-to-end AV-HuBERT at 14.2/12.6/12.9/14.8; the cascade's lip reader is AV-HuBERT. | Text now reads "an end-to-end AV-HuBERT model" and "the kind of cascade". |
| 3 | accepted | LipNet Sec. 1: "95.2% sentence-level word accuracy" on the overlapped-speakers split. | Verdict, the headline bullet and the standing now say "word accuracy on GRID sentences"; note l1 re-quoted. |
| 4 | accepted | Crossref: ACL 2023 (Volume 1: Long Papers), pp. 8590-8604, doi:10.18653/v1/2023.acl-long.479. | Ref entry updated; the verification_status line about the arXiv version was removed. |
| 5 | accepted | Target reference [11] is "Adversarial attacks against lipnet" (SPW 2020), and Table I cites nothing. | Table I bullet now reads "neither the table nor the reference list cites LipNet; the only entry naming it is a 2020 attack on LipNet (reference 11)"; note t20 added. |

Counts: 5 accepted, 0 accepted in part, 0 rejected. Gates: check_review 0 FAIL / 0 WARN (body 6,632 characters); verify_quotes 32 found, 0 missing; audit_tally passes.
