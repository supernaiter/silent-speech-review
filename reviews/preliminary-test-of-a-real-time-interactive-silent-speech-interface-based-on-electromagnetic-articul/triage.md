# Response to the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | ICPhS 2011 proceedings PDF (sha256 beff424e...): one silent training pass and one silent test pass over 60 phrases, DTW, playback "after a delay of a few seconds"; Table 1 57/60, 60/60, 50/60. Target Sec. 1 cites it. | Verdict sentence 1; standing set to "level with the best", prior_best Denby ICPhS 2011; new reference; Saitoh moved to the M13 paragraph |
| 2 | accept | Fagan 2008 and Gilbert 2010 abstracts (PubMed 17600751, 20863739) state DTW against recorded templates; target Sec. 1 lists Wang 2009, 2012a, 2013c as offline or simulated online; Sec. 4 cites SVM (Wang 2013c) and HMM papers; Zlokarnik 1995 and Frankel and King 2001 are not in the target's references | Population rebuilt to 12 (M13, M06) and 7 (M12); counts, slots matched/n, Appendix and audits updated; Gilbert 2010 added as reference |
| 3 | accept | Target Sec. 1: electromagnetic sensing "only tested using offline analysis"; Gilbert 2010 abstract: recorded utterances | Verdict sentence 2 bounded to articulograph or implanted magnets, 0 of 12; short rewritten |
| 4 | accept | LipLearner: encoder pre-trained on large datasets; Voice2Lip registration; 422 ms = 250 ms features + 172 ms classification; 30 user-defined commands | M13 State of the art line, standing.today, M13 cell relabelled; M06 cell set to "–" |
| 5 | accept | ICPhS 2011 gives n/60 per speaker, a laryngectomee, retest after 0, 2, 3 weeks (Table 2) | M12 State of the art line and cell |
| 6 | accept | Saitoh Sec. 4.2: tr 0.161 s, tv 2.15 s; ten registered samples per phrase (Sec. 4.1); speaking mode not stated | M13 paragraph; Saitoh removed from the standing |
| 7 | accept | 0.79 s is CPU time per word on recorded sequences (Wang 2012 Sec. 2.2) | Claims bullet now compares with Saitoh 0.161 s and Denby "a few seconds" |
| 8 | accept | Target Sec. 4: "did significantly reduce" with no test; accuracy decrease without x; "more subjects are needed" | M12 paragraph and Verdict sentence 4; caveat credited to the authors |
| 9 | accept in part | Saitoh Sec. 3.5: voice withheld until the user confirms; Sec. 3.4 register mode adds samples. M09 set to standard with the field naming the live prior's confirmation step; M10 usual approach set to the live register mode. No `behind` for M09: one live prior, fewer than 3 | slots.json M09, M10 |
| 10 | accept in part | The Speech Communication 2013 paper reports the experiments of Hofe 2010 Interspeech (journal version), so it is merged with that study rather than counted separately; the Interspeech 2013 multi-speaker paper stays as a distinct study | Appendix setting sentence; audits `merged_journal_versions` |
| 11 | accept | Body was 7,031 characters including the table after the fixes | Trimmed; body 6,863 characters |

Counts: 9 accepted, 2 accepted in part, 0 rejected.
