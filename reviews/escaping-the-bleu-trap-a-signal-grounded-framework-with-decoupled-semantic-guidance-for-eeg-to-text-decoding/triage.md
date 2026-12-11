# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | v1 Sec. 3.3 (reread): "This metric evaluates whether the predicted EEG embedding can successfully retrieve the correct text from a pool of distractors"; v3 Sec. 3.3 encodes generated and ground-truth texts. The v1 and v3 numbers measure different things. | Verdict sentence 1; standing.task, paper, basis; Appendix window paragraph; notes v1f |
| 2 | accept | Same passage: v1 scores the EEG embedding, so the collapsed rerun's 43.6% is not a scorer fault in the text-output sense. | Verdict last sentence; versions bullet; question rewritten (how was EEG-to-Text scored in v1); LinkedIn |
| 3 | accept | v3 Table 5: w/o Q-K-V 39.8%, w/o Topic 43.7% (notes t35, t37) against GLIM 42.4%. | M06 evidence paragraph; ahead stated on the v3 seven-seed result |
| 4 | accept | GLIM Table 4: 12 ZuCo 1.0 and 18 ZuCo 2.0 readers; 21,786/26,586 = 81.9% non-movie pairs. Code labels topic with a zero-shot classifier (notes c1). | Topic bullet (78% by sentence, about 82% by pair); Verdict wording "corpora's names, assigned by a text classifier" |
| 5 | accept | v1 Sec. 3.3: "we conducted multiple experimental runs and reported the average accuracy" (over negative draws). | "one trained model each, no spread"; standing.paper |
| 6 | accept | v1 Table 1 caption: GLIM from its official public checkpoint. | standing.basis; versions bullet |
| 7 | accept | Thought2Text is image-viewing EEG, outside the stated rule. | Moved out of the population: M06 counts 11/4/0/2/1 of 18; M12 BLEU 13 of 18, noise 3 of 18, teacher-forced 3 of 18; slots, audits, extra.json, Appendix |
| 8 | accept | Jo et al. Table 2: "Random Random 11.8" = trained and tested on random input (notes xj2). | M12 usual approach |
| 9 | accept | Crossref: 10.18653/v1/2025.findings-naacl.207 resolves to Thought2Text, pp. 3747-3759. | refs.json: DOI added; Jo et al. preprint title noted; duplicate "Concurrent;" removed from Brain-CLIPLM note |
| 10 | accept | The citation-stripping step removed the comma before "at". | Stripping fixed; position regenerated; verdict.json and the slug copy identical |

Counts: 10 accepted, 0 accepted in part, 0 rejected.
