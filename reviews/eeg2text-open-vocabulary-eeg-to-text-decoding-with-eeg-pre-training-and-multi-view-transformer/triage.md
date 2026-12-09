# Triage of the evaluation (17 findings)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | DeWave Sec. 3 ("Our self-supervised EEG wave encoder", self-reconstruction) and Table 3 (raw waves 20.51 vs 16.58 BLEU-1) confirm a prior self-supervised encoder on ZuCo; the target's Sec. 5 credits BrainBERT, BENDR and MAEEG only. | Verdict sentence 2; M03 Usual approach; Appendix (M03 entry, DeWave note); M03 audit; slots M03 note; notes d1, d2 |
| 2 | applied | DeWave Table 1: word-level 41.35 vs raw waves 20.51; target Sec. 4.1 describes DeWave inputs; target raw-EEG model 0.400 (Table 3). Also found: the target's DeWave ROUGE-1 row (F/P/R 0.288/0.337/0.306) equals DeWave's R/P/F (28.82/33.71/30.69), so recall and F are swapped. | Claims bullet 2 (new); Questions; notes d5, d6, t74 |
| 3 | applied | DeWave Sec. 4.1 "both ZuCo 1.0 and 2.0"; Sec. 5 and Table 1 caption state teacher forcing; Jo et al. do not test DeWave; target row reads 0.413. | M12 body; claims bullet 1 now cites DeWave; Appendix DeWave note; open_items; notes d3, d4 |
| 4 | applied | SemKey has no regional encoder. BrainStack (arXiv 2601.21148, 2026) is the one keyword match with the design; regional plus global experts 41.87% vs global only 35.50%, 24 silent words, 10 subjects, three seeds (Sec. 3.4, Table 3). Isolated words, so stated as the closest result. | M06 State of the art; table cell; M06 audit state_of_the_art and read_fulltext; refs; notes b1-b4 |
| 5 | partly applied | No legal open copy of the BigData version was found; arXiv v1 is the only arXiv version. SemKey Table 1 cites the BigData version with 45.20/29.10/19.70/14.10, equal to v1 Table 3. Header keeps the BigData citation; fixed_version states that locations refer to v1 and the headline row agrees. | extra.json fixed_version, verification_status |
| 6 | applied | Target Table 8 output "'s a a great romantic movie, but it is it the disaster movie one." against Jo et al. Table 3 teacher-forced output "'s a a bad good movie, but it is it bad bad. one." for EEG and random input. Marked (inference). | Verdict; M12 body; notes t73 |
| 7 | applied | This review's seed recall is 0.70 (7 of 10); the 3 missed items are a surface-EMG phonetic-feature study (two versions) and a visual-stimulation BCI, outside the population. Published 0.89 also given because the gate reads the top-level value. | Appendix M12 |
| 8 | applied | Target Sec. 5 describes MAEEG raw-EEG reconstruction; Krishna 2020 constrained VAE trains reconstruction jointly with the ASR loss. Boundary stated; joint losses excluded with reason. | M03 body; M06 body ("true of the 32 language decoders only"); Appendix window paragraph; M03 inclusion rule |
| 9 | applied | The 32 is the population without a keyword match. | Appendix M03/M06 ("no keyword match for the design"); audit usual_approach notes; extra tiers |
| 10 | applied | Table 7 "Only Global Transformer" 0.404 vs single-view pre-trained without image EEG 0.431 (Table 6); multi-view gain without image EEG 0.442 vs 0.431. | M06 body |
| 11 | applied | Notes n13 has "In rare cases"; the clause was dropped. | M03 State of the art |
| 12 | applied | Sec. 4.1 does not say whether baselines were rerun; equality of values is the evidence. | Claims bullet 1 "(values equal the original reports; inference)" |
| 13 | applied | Jo et al. Table 2 "Random Random" 11.8. | Verdict |
| 14 | applied | No earlier paper by the target's authors in the population. | Appendix; extra same_group_priors |
| 15 | applied | "88 folders" and "earlier screen" in the M12 audit population note replaced. | M12 audit screen key |
| 16 | partly applied | Rerun and DeWave numbers now in percent; the target's numbers stay in its printed fractions, stated once in M03 ("In the paper's fractions"); the Wang and Ji row given as 0.401 is no longer quoted in points. | Verdict; M03; M12 |
| 17 | applied | DeWave clause replaced; reading line updated. | extra.json verification_status |

Counts: 15 applied, 2 partly applied, 0 rejected, 0 unverified.
