# Triage: decoding-semantics-from-natural-speech-using-human-intracranial-eeg (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Card 2024 (prior, medRxiv 2023-12) decodes word sequences in self-paced, unstructured conversation (notes p11, p12); a word decoder yields the target's labels. The verdict stays ahead, but only under rule (c), as a first demonstration of decoding a semantic label from distributed sEEG in self-generated speech. Card is named as the closest prior, and the population boundary is justified in the Appendix. Standing reworded to "first report of decoding word-embedding clusters from unscripted conversation". | Verdict, M04 section, Appendix boundary sentence, slots M04 note, verdict.json short/basis, M04 audit note, linkedin.txt |
| 2 | accept | Wang et al. 2011, EMBC: 4 ECoG subjects named pictures, and NB/SVM predicted semantic category (abstract, Europe PMC PMID 22255777; DOI confirmed; cited in the Nagata 2022 reference list). It is inside the inclusion rule as a prior using cued naming and experimenter categories. | Population 6; M04 counts listening 2 / covert 1 / naming 3 / conversation 0; M06 counts 5 of 6; slots n/matched; audits; extra.json; refs (wang2011decoding); Appendix recall note; linkedin |
| 3 | accept | medRxiv 10.1101/2023.12.26.23300110 v1 posted 2023-12-26 and v2 2024-04-10 (bioRxiv API). | refs.json card2024accurate first_public 2023-12 and note; notes p21 |
| 4 | accept | The supplement says only "stratified 5-fold split". Reworded to "almost certainly". Jamali's held-out-word test (notes p17) added as the design not kept. Goldstein is kept only for the frequency baseline. The filler point is not claimed as new. | Verdict, claims-outrun first bullet |
| 5 | accept | Clusters hold 2%–20% of words (Results); the paper states no balancing. | Questions (majority-class / frequency-weighted guesser) |
| 6 | accept | The M12 cell contradicted the body. | slots M12 choice: "fold grouping (by word type or segment) not stated" |
| 7 | accept | The window point was an inference marked with the calculation marker. Marker removed, reworded as an inference; overlap of 500 ms pre-onset windows added (notes s1). | claims-outrun window bullet |
| 8 | accept | Discussion: "a crucial first step" (notes t21). | Verdict first sentence; standing basis; linkedin |
| 9 | accept | There is no other result on the same task and condition. | slots M04/M06 sota set to "–"; the prose keeps the "only result (Appendix)" statement |
| 10 | accept | Follows from findings 1, 2 and 4. | linkedin.txt rewritten (none of 6, narrowed standing, "almost certainly", review link) |
