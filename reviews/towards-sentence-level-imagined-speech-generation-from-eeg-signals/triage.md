# Triage: towards-sentence-level-imagined-speech-generation-from-eeg-signals

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Audit M06: all 7 token generators are silent-reading studies (Krishna: sentences shown on screen, read in the mind); both classifiers are imagined speech; imagined subset 1 of 3 generates. | Verdict, M06 usual approach (concedes the contrast for imagined speech except Krishna), Appendix, audit note, slots M06 note, linkedin.txt. Verdict stays standard. |
| 2 | accept | Table 2 gives a validation score on a random 80:20 split, so held-out trials are not missing. Krishna Sec. 6: 92.55% WER on a held-out fourth subject (checked, notes p16). | M12 verdict sentence: rests on 3 sentence-disjoint priors (Wang and Ji best); Krishna's held-out subject added; audit label updated. |
| 3 | accept in part | Sec. 3.2 does not name the split unit. Sentence overlap holds (30 sentences, random 80:20); subject overlap is inferred from the Abstract "both training & evaluation purposes" (notes t28). | M12 paragraph (Abstract cited, marked as inference); Verdict mentions sentences only; linkedin.txt. |
| 4 | accept | arXiv 2512.22146 Results: imagined-speech WER 0.4346 +- 0.0525 (4-s condition); Methods: random 2:1:1 split with every class in each split, subject-specific (notes p17-p19). [concurrent] (2025-12). | Standing "today", Verdict first sentence, M06 state of the art, M06 table cell, audit M06 state_of_the_art, refs (park2025eegvoice). |
| 5 | accept | Sec. 3.2: 2750 points; downsampled to 250 Hz; 2750/250 = 11 s = whole trial. Reference 29 title checked in the target's reference list (notes t32, t33). | Verdict confound sentence; claims bullet (calc marker; Valle et al. named through the target's reference 29). |
| 6 | accept | EEG2TEXT is a later prior describing Wang and Ji's design. | M06 usual approach: "as in the later prior EEG2TEXT". |
| 7 | accept | Sec. 4.2 places masked accuracy under the masked-representation stage; the stage attribution was an inference. | M12 paragraph reworded. |
| 8 | accept in part | Sec. 4.2 "reduces with the increasing complexity" while 8 of 4/8/16 heads is chosen (t29): added. Duplicate worst configuration (40.30% vs 40.12%, t30, t31) is recorded in notes; not added to the text, for length. | Claims bullet on ablations. |
| 9 | accept | Own bullet already shows the first-demonstration claim contradicted by Krishna et al. and Chisco. | Verdict last sentence. |
| 10 | accept | A held-out validation score exists. | verdict.json short: "no generated sentence scored". |
| 11 | accept | Wording in Appendix and JSON. | Appendix "Counts:", "keyword matches over the collection"; extra.json open items rephrased. |
| 12 | accept | M04 cell is filled and the window finding stays in the text; M13 reports nothing. | Slots: M04 standard, M13 not reported. |
| 13 | accept | Crossref: Sci. Rep. 16, article 350. Kim note doubled the [concurrent] label. | refs.json (pages 350; Kim note changed). |

Counts: 13 findings; 11 accepted, 2 accepted in part, 0 rejected.
