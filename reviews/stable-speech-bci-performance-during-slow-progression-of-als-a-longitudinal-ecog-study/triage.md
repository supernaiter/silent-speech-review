# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Wyse-Sookoo 2024 Fig. 5a/5d: LDA with the 6-10-month set has median about 43%, sessions about 37-54%; all 12-class sessions about 30-54%. Entry p4 corrected. | Verdict, M06 State of the art and lead (about 22 points, about 50% relative), What-next bullet, slots M06 note/sota, short, standing.prior_best, M06 audit state_of_the_art |
| 2 | accept | The 40% is 40-fold cross-validation inside the training window (Sec. 3.3.1). Sec. 2.7 confirms 68 channels and 0-3.5 s epochs, and k tuned on the first test session; Sec. 4 says the focus was decoding stability, not the highest accuracy. | Cross-validated value dropped from Verdict and prior_best; basis names the channels, epoch, test span and selection differences and credits the 2024 statement; at_publication stays "new best" |
| 3 | accept | Pipelines differ in more than the classifier; there is no same-split linear baseline. | Verdict sentence rewritten; M06 section states that recency does not explain the late-model lead |
| 4 | accept | The early model is not lag-matched to the 2024 months 0-5 model; seeds are not reported. | M06 paragraph |
| 5 | accept | 64.20-67.59% is a CI of the mean, not day-to-day spread. | M06 paragraph now compares the mean against every 2024 session (highest about 54%) |
| 6 | accept | Moses 2021 Fig. 4 uses 10-fold cross-validation on accumulating week ranges. Only Wyse-Sookoo 2024 tests separate fixed windows on identical days; the target tests its models on different periods. | M03 section: 1 of 17; 8.8 not set beside 4.5/0.1 as like-for-like; Verdict wording on Moses 2021; Appendix design labels; M03 audit note; slots M03 note |
| 7 | accept | The late model's test period is given only as months 12-25. | M03 calculation now says "over months 12-25 (about 13 months)" |
| 8 | accept | The Wairagkar 2025 fixed decoder was tested "over the next month", with a decline after about 15 days. | Reclassified as a fixed decoder tested only within the following month; fixed-for-at-least-a-month count 6 to 5; usual-design count unchanged (11 of 17) |

Counts: 8 accepted, 0 accepted in part, 0 rejected.
