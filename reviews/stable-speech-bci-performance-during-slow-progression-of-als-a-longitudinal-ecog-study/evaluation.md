Evaluator: a language model separate from the writer

# Evaluation: Stable speech BCI performance during slow progression of ALS (doi-10.21203-rs.3.rs-9156039-v1)

Sources checked: target JATS text and XML (PMC13042181, Research Square v1, posted 2026-03-25; figure references taken from the XML `xref`s); Wyse-Sookoo 2024 text and PDF (Figure 5 rendered at 300 dpi from `papers/doi-10.1088-1741-2552-ad5c02/source/paper.pdf`, p. 8); Moses 2021, Luo 2023, Metzger 2023, Silva 2024 and Willett 2023 / Card 2024 texts at the passages that matter; Jude 2026 (Cell Reports; bioRxiv 2025-08-13, so prior) and Card 2026 (Nature Medicine, later) for timing; both audits, notes.json, claims.md, plan.json, verdict.json, slots.json.

What holds: target numbers (65.90%, 95% CI 64.20–67.59; 55.67%, 53.99–57.34; −0.0193%/day, P = 2.10e-4; −0.0074%/day, P = 0.231; Δ = 8.8%, Fig. 5C; 554-day test period; 40/10-day split; 60 ventral electrodes; 6 sessions excluded; 166 sessions) all match. Figure labels 5A/5B/5C are right. The 2024 values quoted from its text (CV 20/32.5/27.5/40%; +4.5 LDA, +0.1 NCA; days 341–393; k = 30; 40 sessions, 200 repetitions per syllable) are right. Metzger 2023 freezing at day 40 / 19 sessions, and Silva 2024 48 days, are right. DOIs, volumes and pages for refs 1–7 are right, including the bioRxiv first-public DOI for Wairagkar 2025. Chronology labels are right. There is no Japanese, and no banned or pipeline wording before the Appendix or in the JSON. The "prep" hits are "preprint", and the "wiki" hits in the JSON are only `wiki_commit`. `short` has 191 characters and no slot codes. The body is inside the gate's limit once links count as [n]. No later or stronger result on this task exists in the collection, so "today: 65.9% stands" is correct.

## Findings

1. **major: the prior best is understated, so every lead figure is off.**
   Text at fault: "held-out sessions near 40% at days 341–393" (Verdict; same in `standing.prior_best`); "about 40% at days 341–393 (2024, Fig. 5a)" (M06 State of the art; table; slots M06 `sota`); "The lead is about 26 points, a 65% relative gain<!--calc-->"; "both above the 2024 centre near 40%"; "the classifier's share of the 26-point gain"; `short` "versus about 40% before".
   Evidence: in Wyse-Sookoo 2024 Fig. 5a, the four 12-class boxes are not all centred near 40%. LDA with the 6–10-month set, the best held-out combination, has a median of about 43–44% and sessions from about 37% to 54%. Fig. 5d's LDA regression line runs from about 44% to 42% over days 341–393. The text agrees: moving to the 6–10-month set "increased the 12-class classification accuracy by 4.5%" for LDA, from an LDA 0–5 box near 39–40%. Across all four boxes the sessions span about 30–54%, not "roughly 35–55%". notes.json entry p4 ("centred near 40%, for all four model/training-set combinations") is the source of the error.
   Fix: use "about 43% (LDA, 6–10-month window; read from Fig. 5a/5d)" as the prior best throughout. The lead becomes about 22 points, about 50% relative<!--calc-->. Change the session range to "about 30–54%". Update `short`, `standing.prior_best`, the M06 lines, the table cell, slots M06 `note`/`sota` and the What-next bullet.

2. **major: the standing compares across protocols and leaves out what decides the comparison.**
   Text at fault: "against a best earlier 12-class value of 40% (cross-validated)" (Verdict); `standing.prior_best` "40% cross-validated 12-class accuracy (NCA, 6-10-month training set)"; `basis` "comparable training data".
   Evidence: the 40% is 40-fold cross-validation inside the 6–10-month training window (Sec. 3.3.1). It is not a held-out later-day value, so it is a different protocol from the 65.9%, and the rules forbid that comparison. The comparison that is actually close is held-out 2024 LDA 6–10 (about 43%, days 341–393) against the target's late model (months 7–11 → 12–25). The two pipelines differ in ways the standing does not name:
   - channels: 68 (both grids) in 2024, 60 ventral electrodes here;
   - epoch: 0–3.5 s in 2024, 3 s with baseline normalisation here;
   - test set: 20 sessions over 52 days in 2024, months 12–25 here;
   - model selection: 2024 tuned k on the first test session (day 341), which is selection on test data; the target uses 10 validation days.
   The 2024 authors also say plainly that they did not try to maximise accuracy: "the main focus of this study was to monitor signal stability, so we have chosen to focus on decoding stability rather than achieving the highest possible accuracy" (Sec. 4, Discussion). In the same passage they mention neural networks as a likely improvement. The review never credits this. It matters for how much "new best" means, because the only prior number comes from a baseline that was deliberately not optimised.
   Judgement: "new best" is justified. The target's mean (65.9%) is above every individual 2024 12-class session (the highest is about 54%). The protocol differences that favour one side mostly favour 2024: a longer test span here, and test-day k-tuning there. The basis still has to say this rather than imply the protocols match.
   Fix: drop the cross-validated 40% from the Verdict and `prior_best`. Put "about 43%, held-out days 341–393, read from Fig. 5a". In `basis`, name the four differences above and credit the 2024 authors' statement with its location. Keep `at_publication: "new best"`.

3. **major: the gain is attributed to the classifier alone, against the review's own caveat.**
   Text at fault: "The gain belongs to the classifier (M06, ahead on result): a neural network replaces the linear and nearest-neighbour decoders of 2024" (Verdict).
   Evidence: the two studies differ in channel set, epoch, normalisation and selection rule as well as classifier (finding 2). The target has no same-split linear or kNN baseline. The M06 section admits this ("with no linear baseline on the same splits, the share of the residual and attention blocks is open"), and the What-next bullet asks for exactly that baseline, so the Verdict sentence overstates what the evidence supports.
   The `ahead` verdict itself survives the recency confound the review raises. The late-model pairing is matched in window (months 7–11 against 6–10, both after the 6-month rise), and the target's test span after training is longer. Recency therefore works against the target in that pairing and cannot explain the lead.
   Fix: "The gain comes with a new decoding pipeline whose main change is the CNN (M06, ahead on result); no same-split linear baseline separates the classifier from the changes in channels and epoch." In the M06 section, add one sentence that the recency confound does not apply to the late-model pairing, and why.

4. **minor: the repetition offered for `ahead` is not a matched repetition.**
   Text at fault: "It repeats in two independently trained models, both above the 2024 centre near 40%."
   Evidence: the early model's 55.67% averages months 7–25, starting right after its training and validation days. The 2024 0–5-month model was tested only at days 341–393, 6–13 months after its window. This is the recency confound the review raises itself, applied to this pairing, and it favours the target. Both models also come from the same participant, data and pipeline, and seeds are unstated (the review's own question). The SKILL lets a lone run stand for `ahead`, so the verdict holds, but the sentence claims more than it shows.
   Fix: "The lead rests on the late model, whose window and test lag match the 2024 6–10-month model; the early model's 55.67% is not lag-matched to the 2024 0–5-month model, and run-to-run spread is not reported."

5. **minor: a confidence interval is called day-to-day spread.**
   Text at fault: "beyond the day-to-day spread of both studies (95% CI 64.20–67.59% here; ...)".
   Evidence: the target's interval is a 95% CI of the mean over test days, not the spread of the days themselves.
   Fix: "the target's mean lies above every 2024 12-class session (highest about 54%, Fig. 5a)".

6. **minor: the M03 count is right, but its two members are not alike, and the target is set beside them as if it were.**
   Text at fault: "Comparing training windows on the same later days was done by 2 of 17 earlier decoders (Appendix): the 2024 study ..., and Moses 2021 with week ranges tested on weeks 79–81"; "In 2024 the later window added 4.5 points (LDA) and 0.1 (NCA); here it adds 8.8 points (Fig. 5C)."
   Evidence:
   - The count holds. Luo 2023 (one training window, days 77–120), Metzger 2023, Silva 2024, Willett 2023 and Card 2024 do not compare training windows.
   - Moses 2021 Fig. 4 is a weaker match. Its week ranges are scored by 10-fold cross-validation on weeks 79–81, and its finding is that accumulated data helps ("classification accuracy increased when the data set ... contained data recorded throughout the study period"). It does not test separate fixed windows at a lag.
   - Wyse-Sookoo 2024 is the only prior that tests separate fixed windows on identical held-out days.
   - The target does not do this. It tests its two models on different periods (months 7–25 against 12–25), and the test days behind Δ = 8.8% are not stated. So 8.8 is not like-for-like with the 2024 same-day 4.5/0.1, and on this design the target falls short of its 2024 predecessor. It is not `behind`, because only two priors meet the condition.
   Fix: describe Moses 2021 as "cross-validated, accumulating week ranges", and say in M03 that the target, unlike 2024, does not hold the test days fixed. Drop the side-by-side 4.5/0.1 against 8.8, or label it as being on different test sets.

7. **minor: an assumption behind a calculation is not stated.**
   Text at fault: "the late one about 3 points<!--calc-->".
   Evidence: 0.0074%/day × about 400 days. The paper gives the late model's test period only as months 12–25, not in days. Over 554 days the drop would be about 4.1 points.
   Fix: "about 3 points over months 12–25 (about 13 months)<!--calc-->".

8. **minor: one M03 classification is borderline.**
   Text at fault: Appendix "6 one fixed decoder tested at least one month after training", which includes Wairagkar 2025.
   Evidence: the passage the writer read says the day-165 decoder was used "over the next month". That spans up to one month, not at least one month after training.
   Fix: either move Wairagkar 2025 to the within-days/weeks group (the counts become 5 fixed and the usual-design count changes accordingly), or cite the passage that shows a gap of a month or more.

Count: 8 findings (3 major, 5 minor).
