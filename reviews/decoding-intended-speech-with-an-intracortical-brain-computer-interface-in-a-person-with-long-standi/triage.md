# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Card 2024 Results: "decoded his attempted speech with a word error rate of 0.44%" (50 words, day 1); Willett 2023 Results: 9.1% on the 50-word vocabulary. Both prior, same task and metric, different participant condition. | Verdict sentence 1; standing.prior_best; short; linkedin.txt |
| 2 | accept in part | (a) Card 2025/2026 Abstract: 99.2% word accuracy, 125,000-word copy task (first public 2025-07, [concurrent]); 0.8% word error is own calculation. (b) Fogg 2026 Results: T17 single-user 65.6%, multi-user 23.1% WER offline ([later]). The 42.8% overlap-controlled value (Table S6) is not in the extracted text and is not used. | Verdict sentence 2; standing.today; M13 State of the art; M13 table cell; What the field needs next (M13); refs card2025, fogg2026; audit state_of_the_art and read_fulltext |
| 3 | accept | Vansteensel 2016 and Chaudhary 2022 are implanted non-speech BCIs in locked-in patients that produce sentences. | "speech decoding" in Verdict, short, linkedin.txt; both named in the Appendix as excluded |
| 4 | accept in part | Sarmah 2013 Abstract: "subject (ER)". All four locked-in studies concern one man. Ganesh 2022 is kept: it adds a new phone-classification analysis and a second (intact) participant, so it is a distinct design, not a reanalysis only. | Appendix wording; M13 usual approach ("one locked-in man"); sarmah2013 cited; extra.json verification_status |
| 5 | accept | Card 2024: arrays in 6v, area 4 and 55b. The target has two 6v and two 55b arrays. | M05 usual approach and state of the art; M05 table cells |
| 6 | accept | Kunz 2025 Cell version adds T17 (2025-08). | M05 text names it as the same group's concurrent paper on this participant; kunz2025 first_public set to 2025-08 so it is labelled [concurrent] |
| 7 | accept | Fig. S3 shows drift across days only; Fig. 4A day-75 gain has no matched counts. | Claims-outrun "Feedback" item reworded as "could"; day-75 evidence added; Verdict sentence reworded |
| 8 | accept | The Summary concedes the gap to dysarthric users only. | M13 State of the art paragraph |
| 9 | accept | Introduction cites refs 13-26 as articulator-based speech decoding; the Discussion claim cites a review (ref. 45). | Claims-outrun "Locked-in priority" item (Brumberg first, internal inconsistency); Verdict sentence 4 |
| 10 | accept | A cell for a different condition breaks the same-condition rule. | M13 table cell now the same-participant 23.1% offline result, labelled offline and multi-user |
| 11 | accept | "125,000 word vocabulary" appears only in bioRxiv v1. | Verdict first mention; standing.task; M07 note |
| 12 | accept | `short` must lead with standing. | verdict.json and the verdict copy |
| 13 | accept | The array layout differs (finding 5). | linkedin.txt rewritten |
