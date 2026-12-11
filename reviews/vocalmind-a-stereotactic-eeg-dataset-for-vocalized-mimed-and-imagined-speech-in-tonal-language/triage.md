# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target's DTW Correlation bullet cites Angrick 2021 (ref. 33) and uses the same warped Pearson measure; conditions differ | verdict.json standing (first of its kind), Verdict sentence 1, short |
| 2 | accept | arXiv 2602.01247 Appendix A, Table 2: DTW-PCC per sample 0.8184 / 0.8326 / 0.7928 (vocalized / imagined / mimed), F0 Corr 0.9438 / 0.9271 / 0.9204, on the VocalMind recordings | ref [3] added ([later]); Verdict, standing.today, M12 State of the art, slots M12 sota, notes h1-h3 |
| 3 | accept | Anumanchipalli 2019: random-sentence DTW null is for "kinematic state-space trajectories" (Fig. 4 legend); acoustic significance by electrode shuffling (Methods). Angrick 2021: "75 random words overlapped with the open-loop run". DTW-matched acoustic null 2 of 6, below the three-work rule | M12 verdict behind -> not reported; M12 usual approach, table count (decoder-level null 4 of 6), Appendix, audit slug keys, extra.json |
| 4 | accept | Angrick 2021 is Dutch, overt-trained transfer; 2602.01247 is the same recordings and measure | M12 State of the art and table cell now 2602.01247; Angrick called "nearest prior" |
| 5 | accept | Repetition across 20-word and 100-sentence item sets in one participant (Methods); whispered and imagined sEEG is the closest pairing (Angrick 2021 Results) | M04 section |
| 6 | accept | The paper does not state the temporal alignment of the vocalized target (notes t7, t11) | M11 section: departure stated, alignment marked as not stated; audit target_design |
| 7 | accept | Verwoert 2022 makes the speech-versus-silence point for vocalized linear reconstruction | M12 paragraph reworded, marked as the reviewer's inference |
| 8 | accept in part | Zenodo concept record: v1 deposited 2024-11-07, v2 2025-01-20; it is a data record, while the baseline and claims reviewed first appear in the article (2025-04-19) | Appendix dating: data date stated; the window follows the article; with the data date the cutoff moves to 2024-05-07 and no verdict changes (studies in between are overt only) |
| 9 | accept in part | (a) Crossref title of 10.1101/2024.08.21.608927 confirmed and corrected. (b) 10.21437/Interspeech.2026-2836 does not resolve, so the arXiv locator is kept | refs.json komeiji2024speech |
| 10 | accept | 2602.22597 reports area above chance of a top-k envelope rank curve, not a DTW correlation | Verdict names "sentence identification by envelope rank" and pairs it with the same-measure 2602.01247 value |
