# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | The target reports only validation MSE; Berezutskaya 2022 reports Pearson r on another film with pooled subjects, and its direct decoder gave "only unintelligible noise" (Sec. IV.B). | standing set to "no shared measure"; Verdict sentence 1; short; M04 State of the art; linkedin.txt |
| 2 | accept | Subject 13 is worst under both decoders and subject 55 beats it under both (Tables 1-2); the reversals are among prime subjects. Sec. 4.1 calls validation MSE performance "on unseen data", which the 2D-CNN checkpoint selection on that split undoes. | Verdict sentences 3-4; M12 section; M12 slot note; linkedin.txt |
| 3 | accept | Bellier et al. 2023 (pmc-10427021-brain2music): heard song, ECoG, HFA 70-150 Hz, linear and MLP decoders, correlation on held-out 15-s excerpts; first public as bioRxiv 2022-01, so prior. It was missing from the candidates. | audit decisions and design counts (12 prior, 11 classified, 8 intracranial; film 1 of 11; 8 of 8; linear 6, network 5 by headline decoder; similarity 10 of 11); text counts; slots n/matched; refs; Appendix |
| 4 | accept | First public 26 February 2024. | Appendix window and audit window stated by day |
| 5 | accept | Li 2026 Results give "Mel spectrum R²=0.824"; output passes through a pretrained speech-synthesis pathway; preprint 25 September 2025. | Verdict, M06 State of the art, standing.today, reference note |
| 6 | accept | The 2D-CNN notebook holds out one 20% block (about 36 s) for validation and evaluation. | M04 evidence |
| 7 | accept | No calculation supports the low-frequency dominance; it is an inference from the falling iEEG spectrum. | M06 evidence, calc marker removed, worded as likely |
| 8 | accept | Different film, pooled subjects, metric the target lacks. | M04, M06, M12 state-of-the-art cells qualified as "Other film"; M04 State of the art line |
| 9 | accept | Follows from 1-3 and 5. | linkedin.txt rewritten from the corrected Verdict; link unchanged |

Counts: 9 accepted, 0 accepted in part, 0 rejected.
