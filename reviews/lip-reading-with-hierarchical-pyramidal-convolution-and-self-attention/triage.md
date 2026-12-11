# Triage: lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | SyncVSR Sec. 4 names vq-wav2vec tokens as targets; its Table 1 lists Training Strategy (DC-TCN, LRW video) at 90.4% without boundaries | Verdict sentence 1, both State of the art lines, Appendix standing line, verdict.json standing (task no longer says "trained on LRW only"; today gives 93.2% with audio-token targets and 90.4% from LRW video alone), slots M06/M12 sota cells; notes s4, s5 |
| 2 | accept | The reference notes had been copied from other reviews' perspectives | refs.json notes rewritten from this target's perspective for all 20 copied references; target citation numbers checked against arXiv v1 |
| 3 | accept | Margins over prior values are 1.15 (86.45 vs 85.3) and 1.30 (89.38 vs 88.08); 0.1 is SyncVSR's own standard deviation | M06 front-end section |
| 4 | accept | N7-N8 appear only in the Interspeech version | M06 front-end verdict line; slots M06 note |
| 5 | accept | 3D conv + ResNet named in 23 prior; single-scale count includes non-ResNet front ends | M06 front-end Usual approach line |
| 6 | accept | arxiv-2003.06439 Table III row is GLMIM (weighting with MI objective); Sec. IV-E reads weights as key frames without boundary input | Verdict sentence 3, consensus section; note p15 |
| 7 | accept | arxiv-1903.09616 and arxiv-1905.02540 share first author and the I3D Inception front end | "4 studies, 3 distinct designs" in text, Appendix, audit classified_on_reading, slots, extra.json |
| 8 | accept in part | arXiv:2006.08599 (12 Jun 2020) is prior by day count; the population is re-dated by day (prior 29, [concurrent] 9) and all counts updated (front end single-scale 25/29; learned time weighting 10/29, none 19/29). PyConv (20 Jun 2020) is prior by day, but the reference list labels by month only, so it is now named in the text with its arXiv id and date instead of a reference entry that would carry a wrong [concurrent] label | Appendix cutoffs and counts, both audits (slug keys), slots, extra.json window, refs.json (PyConv entry removed) |
| 9 | accept | arXiv v1 ensemble 88.6%; the single model is 87.9% in both versions | ref note now gives the 87.9% single model only |
| 10 | accept | arxiv-1810.06178 evaluates on GRID and LRW | ref note |

Totals: 9 accepted, 1 accepted in part, 0 rejected. The standing is unchanged: new best against prior work (86.83% vs 85.3%). Today's best is now stated with its condition. Gates: check_review 0 FAIL, with only the read-budget WARN; verify_quotes 44 found, 0 missing; audit_tally passes on both audits.
