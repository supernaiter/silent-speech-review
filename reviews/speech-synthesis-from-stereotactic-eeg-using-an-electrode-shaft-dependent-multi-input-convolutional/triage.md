# Triage of the evaluation

13 findings: 13 accepted, 0 rejected.

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | The M12 tally gives 7 of 11 for any decoder-level null and 2 of 11 for a retrained time swap (Angrick 2019, Angrick 2021). | Verdict now reads "a decoder-level null as in 7 of 11 earlier decoders (Appendix), here a retrained time swap"; verdict position, row text and claim row 3 follow. |
| 2 | applied | Chen et al. 2025 (Results): the ECoG-grid result "is from a different patient cohort consisting of 43 participants"; "the decrease in PCC is significant with P = 0.035. However, the differences in STOI+ and MCD are not statistically significant." | M05 state of the art now says "in one pipeline but different cohorts", gives P = 0.035 and says STOI+ and MCD do not differ significantly; Verdict and the claims-outrun bullet now say later work partly supports "on par"; table cell adds "STOI+ no gap". |
| 3 | applied | Chen et al. 2025 (Discussion): "The SwinTW removes the grid-based operations in the 3D Swin Transformer model used in our prior study". | M06 state of the art now says "replace grid-based operations with electrode coordinates". |
| 4 | applied | Target Sec. I: "we base our investigations on a decoding approach similar to [15]". | M06 usual approach keeps 0 of 11 and says in the same sentence that the count excludes the group's Neurocomputing 2019 decoder, which the target calls the model for its design (Sec. I); Appendix and the appended table entry say the same. |
| 5 | applied | Target Sec. I: "sEEG recordings have so far received very limited attention for speech-related BCIs" and the perceived-speech study [14]. | The first claims-outrun bullet now credits the Introduction's wording and its perception citation before naming the uncited sEEG synthesis study. |
| 6 | applied | Verwoert et al. 2022 (Technical validation): the speech-versus-silence finding is followed by "The spectral variations within speech are not captured by the linear regression approach." | Verdict now attributes the effect to a [concurrent] same-group linear baseline; the M12 body says "its linear baseline's correlations". |
| 7 | applied | Anumanchipalli et al. 2019 test their null by electrode shuffling on measures other than spectrogram correlation. | M12 usual approach now says "an acoustic metric"; the appended M12 table entries use the same wording. |
| 8 | applied | The open item described access to the cited paper rather than the paper itself. | verification_status now states only the open question about the Neurocomputing 2019 design; the design-source field reads "cited by the target (Sec. I) as the basis of its design". |
| 9 | applied | The Appendix phrase described the review's own collection. | Appendix now says the Neurocomputing 2019 paper "is not among the 11; the target calls its design similar (Sec. I)". |
| 10 | applied | The appended per-review tally entries repeated whole-years values, including an unconfirmed state of the art. | The appended tally entries now carry this review's counts at the target's time (5 of 8, 10 of 11, 7 of 11) and its confirmed state of the art (Chen 2025, Berezutskaya 2023); published keys and earlier entries are unchanged. |
| 11 | applied | The source has "has therefore not been harnessed" and "on par with previous results" in lowercase. | Both bullets now open with a lead-in so the quotes keep their original case. |
| 12 | applied | Berezutskaya et al. 2023, Fig. 6 caption: "results per behavioral participant on data of each HD ECoG subject". | M12 state of the art and table cell now name the listener test. |
| 13 | applied | Angrick et al. 2020 (Sec. 2.1): "an electrode grid with 56 channels, a strip with 4 channels and 4 depth electrodes". | M05 usual approach now says "one with added depth contacts"; the appended M05 tally carries the same note. |

To stay within the length limit, the claims-outrun bullet on shaft prioritization was removed (the Verdict keeps the point, with Sec. I), and three sentences were shortened.
