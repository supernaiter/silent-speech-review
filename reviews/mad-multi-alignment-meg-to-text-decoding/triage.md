# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Makin et al. 2020 (Results): the encoder is trained "to emit values close to the target MFCCs", an auxiliary loss discarded at test, for an ECoG text decoder of read-aloud sentences. This is the same training-only design in another signal. Rule (c) does not apply because MAD's transfer is not shown above chance. | M02 is now standard; Verdict sentence 3, M02 section, Appendix (any-signal item), slots, audit recall sample (same design in any signal: 1) |
| 2 | accept | Krishna et al. arXiv 2001.00501 Sec. 3 uses "data set A and data set B used by authors in [2]", the spoken-sentence EUSIPCO data, so it is production. | Excluded in both audits; the prior text population is now 3 (text labels only 2, LM embeddings 1; M12: seen text 2, held-out with a null 1); one-lab caveat added; reference dropped; slots n=3, matched=2 |
| 3 | accept | Jayalath Fig. 2 aligns segments to word onsets. The Table 6 caption and table give opposite validation and test tasks. Jayalath and Parker Jones 2026 (Abstract) find word-onset gains "largely reproducible without any brain data". | standing.today and Verdict now anchored on NeuGPT 12.92 (no timings; CER 99.8 vs 87.30); M12 SOTA cell changed to NeuGPT; Jayalath kept with both caveats; "same split" dropped |
| 4 | accept | v1 and v2 Table 2: RS 5.86, NeuSpeech 5.49, noise 3.87 and the teacher-forced rows are identical; every Table 4 BLEU-1 changed (e.g. Le+Lt 6.15 to 4.35, B+Lo 1.13 to 0.67). | Verdict sentence 4, outrun bullet 1, first question, M12 slot note |
| 5 | accept | Sec. 3.1 "with its encoder fine-tuned efficiently using AdaLoRA" vs Tr = B in Tables 2 and 4. | M03 slot; outrun bullet; question 2 |
| 6 | accept | Jayalath Table 2 row "Random [14] .87 .06 .07 .84"; their own .04 baseline picks random words (Table 3 caption). | M12 State of the art line now gives 0.06 for random sentences; .04 removed from the standing |
| 7 | accept | v1 Sec. 1: "representing the initial implementation of translating raw MEG waves into text for unseen content". Wang et al. used word timings (Sec. 4). | Verdict sentence 1 and standing.basis credit the claim to the authors and qualify it as "unseen text without word timings" |
| 8 | accept | v1 Sec. 6 names the "triplet loss"; v1 Table 4 has Le 10.09 vs Le+Lt 6.15. | M02 section quotes the named loss and adds that v1's own Table 4 contradicts it |
| 9 | accept | Wang et al. Sec. 3.4 already used language-model-only nulls on held-out data. | M12 section states the reason for standard |
| 10 | accept | Sec. 4.5 also rests the claim on the Table 4 rows that add Lt. | M02 section now says it "rests on these rows and on NeuSpeech" |
| 11 | accept | Banned wording "term search". | Appendix now says "keyword matches ... studies" |
| 12 | accept | Crossref: ICASSP 2024, pp. 2190-2194, doi 10.1109/ICASSP48485.2024.10448281. | refs.json entry for Wang et al. (venue, DOI, pages; arXiv id and first public 2023-09 kept) |

Counts: 12 accepted, 0 accepted in part, 0 rejected. The standing stays "first of its kind" with the narrower qualifier; M02 changed from ahead to standard.
