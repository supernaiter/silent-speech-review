# Triage: RaSSpeR (rassper-radar-based-silent-speech-recognition), 2026-12-11

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Eid and Wallace 2009 ran a ten-digit recognition test (Wagner et al. 2022, Introduction); Birkholz et al. 2018 distinguished German phonemes within sessions (Amini Digehsara et al. 2022, Sec. 1); Wang et al. 2016 appears in Hameed et al. 2022 ref. 22. All three are now counted as prior studies without source text, so there are 4 prior studies. Wang is labelled only on the sensor (Wi-Fi); the other designs not given in the describing passages are recorded as "not described". | Audits (3 new candidates, population counts, usual_approach n=2 of 4), slots n/matched, M05/M06/M12 Usual approach lines, Appendix, extra.json |
| 2 | accept | Wagner et al. 2022 (Introduction) describe Wen 2020 as qualitative CW interferometric 120 GHz measurements with no recognition experiment, while Lee et al. 2023 Sec. II calls it dual FMCW/CW. The two descriptions conflict, so FMCW is dropped from every Wen sentence. "Uncited" is now worded as the target not citing Wen. | Verdict, M05 body, slots note, verification_status open item |
| 3 | accept | With Wen excluded (no recognition), FMCW is used by 0 of the 4 prior recognizers, and the deciding prior (Shin and Seo 2016) was read in full. M05 is now `ahead` by design, repeated over 3 speakers; the text says the gain is in practicality, not accuracy. | M05 verdict (slots, text, extra.json), Verdict sentence 2, short |
| 4 | accept | The Table 1 caption confirms that M/SD pool three speakers. RF beats BAG for Speaker 2 (0.760 vs 0.740). Without Speaker 1, RF = 0.783 vs BAG = 0.781 (calc). "Fail" is changed to "not supported". | Verdict sentence 5, M12 body |
| 5 | accept | §2 reports 93.8% for the multimodal combination on the same corpus and 71.4% for Video+Depth; §5 gives 71.4% for Video; §2 states DTW and KNN. "No stated protocol" now reads "no speakers, sessions or splits stated". | Verdict, M12 body, claims-outrun bullet, notes t39-t41 |
| 6 | accept | Ferreira et al. 2022 §4.3: 80.50% (Speaker 1) and 81.80% (Speaker 4) besides 47.30% and 43.40%. | Verdict: "ranging from 43.40% to 81.80%" |
| 7 | accept | Lee et al. 2023 report 88.95% on 25 silent words, 4 native speakers, LOOCV (Sec. V-D, Sec. III-A, Sec. IV). This is now the matched later reference in the Verdict, the M05 SOTA line and the M05/M06 cells. The M12 cell is labelled "held-out sessions". | Verdict s1, M05 SOTA, slots, verdict.json standing.today, audits M05/M06 state_of_the_art |
| 8 | accept in part | The citing-paper wording is replaced by "labelled from later papers that describe them". The whole-collection totals stay because the Appendix gate requires them, but they are now labelled "Whole-collection totals, not design counts". | Appendix |
| 9 | accept | `short` now reads "never says whether words were mouthed or voiced". The §5 instruction to Speakers 2 and 3 is added to the bullet (paraphrased, §5), and notes t42 and e3 are added. | verdict.json short, claims-outrun bullet |
| 10 | accept | §4 labels 0.955 as the maximum for a specific k-fold iteration. | Bullet removed |
| 11 | accept | Shared folds are not stated (notes t32). "On the same folds" is dropped, and the question is now asked in Questions for the authors. | M12 body, Questions |
| 12 | accept | Passage reads are now marked `read_scope: passage` in the audits. Lee et al. 2023 is the M05/M06 SOTA passage, and Wagner et al. 2022 is added as a passage read. extra.json lists the passage reads. | Audits, extra.json, Appendix |
| 13 | no change | DOIs and chronology labels confirmed. | – |

Counts: 10 accepted, 2 accepted in part, 0 rejected, 1 no change.
