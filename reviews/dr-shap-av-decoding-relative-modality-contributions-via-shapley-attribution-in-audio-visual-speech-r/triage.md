# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Wand 2018 Table 2: the left half comes from systems trained per noise level (Sec. 4.2); in the one-model, all-noise-level half, audio saliency rises from 1.49 to 1.61 and video from 5.45 to 6.20; Sec. 5: "The acoustic saliencies, however, behave differently." | Verdict sentences 1 and 3; M06 evidence; standing.prior_best and basis; short; linkedin.txt; notes p9-p12 |
| 2 | accept in part | Buitrago v1 is dated 2026-09-25, 13 days outside a day-level window. The project dates works and sets the prior / concurrent / later windows by month (first_public YYYY-MM; the reference builder labels 2026-09 against 2026-03 as concurrent), so the [concurrent] label stays for consistency with every other review. The wrong year (2025) on the candidate row is corrected, and the day is recorded in the audit and refs. | audit candidate row and notes; refs.json first_public 2026-09-25; label unchanged |
| 3 | accept | Eq. 6 takes absolute values in both the numerator and the denominator for both modalities, so 39-46% is not an upper bound; harmful influence is a hypothesis. | Verdict sentence 4; claims "Absolute values" bullet; linkedin.txt softened to "may partly reflect" |
| 4 | accept | Lin & Harte Sec. IV.A: AV-RelScore is lowest on LRS3 (2.3 dB); Auto-AVSR is lowest on LRS2 (3.7 dB) with 2.5 dB on LRS3; the gain is re-based at 0 dB. | M06 section; notes p13; DOI added (finding 10) |
| 5 | accept | The marker is kept only for arithmetic (27-37%); the inference sentences are reworded without it. | Verdict sentence 4; claims bullets |
| 6 | accept | Sec. 1 and Sec. 2.1 call Shapley values performance-agnostic. | "Shares against necessity" bullet credits the authors; notes t32 |
| 7 | accept | Pre-training explanation in Sec. 4.2 ("likely"), duration explanations in Sec. 4.5 ("We hypothesize"). | "Mechanisms" bullet; notes t33, t34 |
| 8 | accept | Sec. 1 gives 38-46% without "most models"; Sec. 4.1 gives 39-46% "for most models"; Auto-AVSR is near 57%, and Whisper-Flamingo is at 88.3% on LRS2 (Table 1). | "Absolute values" bullet; notes t35 |
| 9 | accept | Follows from findings 1 and 3. | linkedin.txt rewritten; opens with the title |
| 10 | accept | doi.org resolves 10.1109/ICASSP49660.2025.10888423 to IEEE Xplore document 10888423. | refs.json, md, bib, refs.json output |

To keep the body under 7,000 characters, the "Approximation check" bullet and one question were cut; the M06 evidence sentence and two "needs next" items were shortened.
