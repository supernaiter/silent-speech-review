# Triage: Deep word embeddings for visual speech recognition

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | The matched gain is real: 15.67% vs 17.03% (Table 3, Table 1), beyond SyncVSR's 0.1 spread. But it is spread over ResNet-18, pooling, dropout, batch normalization and Adam, and only two changes are isolated, on 350 words (Table 2). The ahead gate for M06 would also require citing all 17 earlier prior reads in the shared M06 topic table, and the writing rules say to lower the verdict in that case. The verdict stays standard; the text now credits the matched new best to the M06 chain. | Verdict sentence 3; M06 section; slots M06 note |
| 2 | accept | arxiv-1811.01194 Table 6: V15 11.92, V16 15.67, V17 frame removal 14.94; Sec. 6.5: "Several hypotheses can be postulated". | M07 section; ref 6 note; new question; notes l3-l5 |
| 3 | accept | The only matched comparison is 15.67 vs 17.03; 11.92 has no matched prior. | Verdict sentence 1; verdict.json short and standing.paper/today |
| 4 | accept | N5 vs N6 is an internal ablation, so rule (b) does not apply; ahead rests on (a). | M07 verdict sentence |
| 5 | accept | Pre-cut word clips are the usual M04 design (slots M04). | M07 usual-approach line |
| 6 | accept | Sen et al. is a different task and measure. | slots M03 sota set to "–" |
| 7 | accept | The wording now gives a design-count population; slots M03 matched = 11 of 11; the Appendix says the recall set is later work. | M03 usual approach; slots M03; Appendix |
| 8 | accept | Vid2speech Sec. 4.2: "the combination of the original video with reconstructed audio". | M03 usual approach; notes p11 |
| 9 | accept | Body trimmed to 6,960 characters after the edits. | throughout |
