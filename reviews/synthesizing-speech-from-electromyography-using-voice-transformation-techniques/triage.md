# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | The Lam 2006 and Tsuji 2008 texts (and Bu et al. 2005) are not in the collection, so they stay characterized from Janke 2016 (Related Work, pp. 35-38) and the publisher abstract of Tsuji 2008 (phoneme classification for a synthesizer). The ahead verdict is now limited to sentence-level output: all three cited synthesizers stop at vowels, eight words or phonemes, which Janke's passages and the titles establish. Bu et al. 2005 is merged into the Tsuji line. | M08 section, Verdict, slots M08 note, M08 audit (population_decisions, read_fulltext p. 35), extra open items |
| 2 | accept | Janke 2016 p. 35 names Sugie and Tsunoda 1985; the article title gives a speech synthesizer driven by perioral EMG. The count is now 10 of 13 with three synthesizers. The silent-EMG "first" is dropped because the speaking modes of the cited synthesizers are not established. Janke's Morse 1986 and Jorgensen 2003 (word recognizers) are noted in the Appendix. | Verdict, M08 section, Appendix, slots M08/M06, all three audits, refs (sugie1985speech) |
| 3 | accept | The first Verdict sentence now says no later work reports a number under the paper's condition. GETS 11.89% is given with its silent, open-vocabulary, LLM-guided conditions and set against the paper's silent 79.8-94.90%. The M08 sota cell is now "–". | Verdict, M08 State of the art, slots M08, verdict.json standing |
| 4 | accept | Sec. 4.1.3 calls the 18.0% "an optimal EMG recognizer", and 5 of 7 sizes in Table 3 are below 18.0%. Mixture selection is removed as a reason. Added: no significance test, no evidence that the test conditions match, LM weight set within the testing process, and GETS Sec. 3 (8.93% recognition against 11.89% synthesis). | Verdict, claims section, notes s2 and t74 |
| 5 | accept | Sec. 4.1.3 caveat; F0/power is now credited to the authors. | Verdict, claims section |
| 6 | accept | Sec. 4.4: the ranges overlap and the authors give the EMG-PIT data-size caveat. Reworded and credited. | Verdict, M04 section, claims section |
| 7 | accept | Diener 2015 Sec. 5 reports 4.71. The M06 cell is now "–"; the text says 4.71 and 5.21 come from other sessions and are not comparable. | M06 section, slots M06, M06 audit, refs (diener2015codebook), notes d1 |
| 8 | accept | Gaddy and Klein Table 4 is closed vocabulary with human transcription. The M04 cell is now "–" and the text labels it. | M04 section, slots M04, M04 audit |
| 9 | accept | Table 2: 5 ms column 6.50-6.83. | M06 section |
| 10 | accept | Sec. 4.1.2 says the weight is set in the "testing process". Statement and question rewritten. | Questions |
| 11 | accept | Sec. 4 gives 38/12 distinct sentences, with disjointness not stated. Question added. | Questions |
| 12 | accept | The DOI record was created 2010-02-17, inside the window (2009-03 to 2010-03). Relabelled [concurrent], word level. | refs lee2010prediction, Appendix, M08 audit |
| 13 | accept | Body trimmed to 6,803 characters (script count). | whole body |
| 14 | accept | The process sentence is replaced by a population statement. | Appendix |

Counts: 13 accepted, 1 accepted in part, 0 rejected.
