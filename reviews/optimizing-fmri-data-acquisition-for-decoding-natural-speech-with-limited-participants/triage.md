# Triage: optimizing-fmri-data-acquisition-for-decoding-natural-speech-with-limited-participants

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Tang et al. Results/Fig. 1: decoded time-points "could be identified from other time-points (mean percentile rank = 0.85–0.91)"; ED Fig. 7b gives the identification rank against training data. Same-data ranking score, not top-10@2000. at_publication kept as "no shared measure" (the only allowed value that fits), with prior_best and basis naming the identification rank. | Verdict s1; M06 Appendix line; verdict.json standing; notes p20, p21 |
| 2 | accept in part | CCN 2024 paper (Aug 2024) confirmed: Tang and Huth are prior. The Current Biology text says cross-participant decoders beat within-participant ones "when trained on less than 2 hours of story data from the goal participant". So the result bounds the deep-phenotyping advice; it does not run against it. "Slight improvements" is the target's wording. | ref 10 → prior (first public 2024-08); M03 usual approach; Verdict s5; Appendix; M03 audit (population 35, design label); notes p23, p24 |
| 3 | accept | Tang and Huth vary the alignment stimuli (story or movie). Wang et al. 2024 (arXiv 2403.11517, vision) converts without shared stimuli. Neither varies the share of training stories inside one pooled decoder, so `ahead` stands, bounded to "inside one pooled decoder". Same-group priors (Thual 2022, Thual 2023, Aggarwal 2024) are listed as excluded. Known-item recall for the overlap keywords: 1.0 (Tang and Huth). | M03 section; Appendix; M03 audit recall_sample, population |
| 4 | accept in part | `<!--calc-->` removed and the sentence worded as an inference. Antonello et al. 2023 is not in the collection and was not read, so it is not cited. | M03 section |
| 5 | accept | BrainLLM: "28 participants in the Narratives dataset"; 345 is the dataset size. | M03 section; notes p22 |
| 6 | accept | Wang and Ji (AAAI 2022, arXiv 2112.02690) added as a reference. | M03 usual approach; refs |
| 7 | accept | Target Sec. 4: "contrasts with some findings in other neuroimaging domains". | Verdict s3; notes t51 |
| 8 | accept | arXiv API: 2403.17516 comment "Accepted to NAACL 2024 main conference"; 2405.07840 author "Che Liu", no journal reference. | refs zhao2024mapguide, chen2024bpgpt |
| 9 | accept | 4.5 h appears in the Fig. 5 caption; about 4 h of training data per standard-data participant (Sec. 3.1). | M03 section |
| 10 | accept | Trimmed; body 6,990 characters. | whole body |

Counts: 8 accepted, 2 accepted in part, 0 rejected.
