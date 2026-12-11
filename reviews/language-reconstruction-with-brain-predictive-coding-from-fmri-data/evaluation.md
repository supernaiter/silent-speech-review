Evaluator: a language model separate from the writer

# Evaluation: language-reconstruction-with-brain-predictive-coding-from-fmri-data (wiki pid acl2026-pred-fmri)

Sources checked: target ACL 2026 text (papers/acl2026-pred-fmri/source/sc_text.txt, sha256 matches extra.json); arXiv 2405.11597v1 PDF (19 May 2024) and the arXiv version history (v2 = 13 Apr 2026); Yin et al. arXiv 2312.10987v4 (papers/arxiv-2312.10987); EEG2Text arXiv 2405.02165 (papers/arxiv-2405.02165); the M06/M02 audits; citing-paper lists for 2312.10987 (Semantic Scholar) and OpenAlex/Crossref records for later work; Crossref/arXiv for every DOI/arXiv id in the references.

Verified correct: Table 1, 2, 4, 5, 6, 7, 9, 10 values quoted; side-network removal costs 6.65, 5.61, 9.79 (Narratives) and 7.04, 6.23, 6.33 (LeBel), so "5.6 to 9.8 in all six settings" holds; Fig. 7 cells (l=4,d=0 = 28.1; l=4,d=1 = 24.4; max 29.9 at l=2,d=3); Table 5 sub-2 spread 19.23-32.46 = 13.23; Table 1 LeBel mean 33.54; shuffled-input range 18.96-20.34; the Table 5 / Table 9 duplicated row (20.21 7.25 2.64 0.62 13.89 55.16 22.07) and the 83.52 vs 82.52 BERTScore; Yin et al. 22.83 / 16.85 (Table 6, split (f), L = 10); "solid evidence" (App. E) and the Limitations (ii) quote; v1 Narratives tables equal ACL Table 2/10. All 6 DOIs and 4 arXiv ids match titles, venues, years and pages. Body 6,984 characters (under the cap, barely); no banned words before the Appendix or in the JSON files checked; `short` has no slot codes. Concurrent label for 2312.10987 (v1 Dec 2023, 5 months before the target) is right.

## Findings

1. **major — Standing: a later same-protocol candidate is not addressed, so "still stands" is unsupported.**
   Text: "no later study reports this split (Appendix), so it still stands" (Verdict; also verdict.json `today`, Appendix "Standing check", M06 State of the art).
   Evidence: the citation list of Yin et al. 2312.10987 contains Lv et al., "An End-to-End Framework for Reconstructing Continuous Language from fMRI Data", IEEE BIBM 2025 (doi:10.1109/BIBM66473.2025.11356045, published 2025-12-15). Its abstract describes continuous-language reconstruction from fMRI with a pretrained language model and states "To prevent data leakage, both subjects and text stimuli are strictly separated between training and evaluation sets ... achieves significantly better performance than baseline models": the Yin et al. two-rule split, very likely on Narratives with PredFT/UniCoRN as baselines. It is not in the collection, and the Appendix check only covered studies in the collection ("the target and one [later] retrieval study").
   Fix: obtain Lv et al. 2025 (IEEE Xplore; author copy) and read its Narratives table. If it reports BLEU-1 on the Yin split at 40 frames above 27.80, change `today` and the first Verdict sentence to that result with its conditions; if it reports a different window or metric, name it as [later] in the Standing check with the conditions that differ. Until then, do not write "still stands"; write "best reported at first public; [later] Lv et al. 2025 report on a leakage-free subject- and stimulus-disjoint split [n]".

2. **major — The headline lead depends on a loss weight chosen per window on the reported test results; the review misses this and aims its M12 point at the wrong number.**
   Text: "No selection set is named for loss weight, prediction length or distance (App. A.2, A.4). For LeBel subject 2 the loss weight alone moves BLEU-1 from 19.23 to 32.46 ..." and the Verdict's "new best ... 27.80 ... against 21.76".
   Evidence: App. A.4 sets λ = 1 for 10 frames and λ = 0.5 for 20 and 40 frames; Table 4 shows these are exactly the best-BLEU-1 λ at each window (24.73; 25.98; 27.80). At 40 frames the other λ give 20.56 (λ=1) and 20.28 (λ=0.25), both below re-run UniCoRN's 21.76 (Table 2). So the 27.80 vs 21.76 standing rests on a per-window choice that matches the test-best cell. By contrast the LeBel rows use one λ (=1) for all three subjects (Table 5 λ=1 rows equal Table 1), and λ=0.5 would even give subject 1 34.97 > 34.95; the LeBel subject-2 spread is sensitivity, not evidence of selection. Also, App. A.2 does describe a validation set in the split ("training, validation, and test set"), so "no selection set is named" overstates; what is missing is any statement that λ, l, d were chosen on it.
   Fix: in "Selection on reported data (M12)" replace the first two sentences with: "The split has a validation set (App. A.2), but the paper never says λ, l or d were chosen on it. For Narratives, λ is set per window (App. A.4) to the value that is best on the reported test results in each case (Table 4); at 60 s the other λ values give 20.28 to 26.73 BLEU-1, two of them below re-run UniCoRN's 21.76." Keep the LeBel 13.2-point spread as sensitivity. Add to the first Verdict sentence: "and with a loss weight that matches the test-best value at each window". Make the named undone conclusion the headline lead (Sec. 4.2 "achieves the best overall performance") as well as App. E.

3. **major — M06 "ahead ... by matched result" contradicts the review's own M12 finding; and the at-worst-λ check shows the side-network gain is not robust.**
   Text: "Ahead by design and by matched result." (M06) vs "the gain is consistent in sign but not shown to exceed the tuning spread" (M12).
   Evidence: at the worst λ in Tables 4-5, PredFT with the side network is below the no-side-network model in 3 of 6 settings: Narratives 20 frames 18.33 vs 20.37; LeBel sub-1 27.26 vs 27.91; LeBel sub-2 19.23 vs 26.23. Furthermore the no-side-network model at 60 s (18.01) and at 15 s (18.08) is below PredFT's own shuffled-frame control (20.31; 19.92, Table 7), so the ablation baseline sits at or below the language-prior floor; the 5.6-9.8 gain is partly a weak-baseline effect. No seeds or repeated runs anywhere.
   Fix: rest M06 `ahead` on design only (first fused region-specific encoder among 32 prior decoders, rule c), drop "and by matched result", and add one sentence: "The ablation gain is not robust: at the least favourable loss weight the side network loses in 3 of 6 settings (Tables 4, 5), and the no-side-network model scores at or below the shuffled-input control at 15 s and 60 s (Table 7)<!--calc-->." Change slots.json M06 note accordingly.

4. **major — Shuffle control misread: it shuffles frame order, not brain input.**
   Text: "**Brain-driven share.** With fMRI frame order shuffled PredFT still reaches 18.96 to 20.34 BLEU-1 (Table 6, Table 7): brain input adds 4.8 points on Narratives at 15 s and 14.6 for LeBel subject 1".
   Evidence: App. E: "we randomly shuffle the order of the input fMRI images, and maintain all other hyper-parameters". The control keeps the same brain frames of the window, so the difference measures temporal alignment, not the brain's share; the true no-brain floor is unknown. The more telling fact is missed: several reported comparators sit at or below this floor (UniCoRN 18.02 at 30 s vs 19.53; no-side-network 18.01 at 60 s vs 20.31; Random ROIs 16.83, 16.11, 19.71), and re-run UniCoRN at 60 s (21.76) is only 1.45 above it<!--calc-->, which bears on finding 1/2.
   Fix: retitle "Order-shuffled floor" and write: "With frame order shuffled within each window PredFT still reaches 18.96 to 20.34 BLEU-1 (Tables 6, 7); ordered input adds 4.8 points on Narratives at 15 s and 14.6 for LeBel subject 1<!--calc-->. Re-run UniCoRN at 30 s (18.02) and the no-side-network model at 60 s (18.01) fall below this floor, so the baselines that define the lead are near chance."

5. **minor — Concurrent counterpart with fused region-specific encoders not named.**
   Text: M06 "none of 32 earlier brain-to-language decoders fuses region-specific encoders" and LinkedIn "no earlier brain-to-language decoder fuses region-specific encoders".
   Evidence: EEG2Text (Liu et al., arXiv 2405.02165, first public 2024-05-03, 16 days before the target) "encodes different regions of the brain with a different convolutional transformer" and fuses them (Sec. 3.4); it is in the M06 topic table this review reuses (`used_by`). Prior-only `ahead` still holds, but the M06 section should label it.
   Fix: add to M06: "[concurrent] EEG2Text fuses ten scalp-region encoders for EEG-to-text [n], so the design appeared twice within a month." Add the reference with its arXiv id. LinkedIn: "none of 32 earlier brain-to-language decoders".

6. **minor — Dates for LeBel results and the Fig. 7 grid are wrong.**
   Text: M06 State of the art "PredFT itself (2024): 27.80 ... and 34.95 for LeBel subject 1 at 20 s"; M02 State of the art "29.9 BLEU-1 (2024, Fig. 7)".
   Evidence: arXiv v1 (2024-05-19) is Narratives-only (abstract: "Experiments are conducted on ... Narratives"); the LeBel tables, Fig. 7 grid and Tables 5, 6, 9 first appear in v2 (2026-04-13) / ACL 2026. At that date the LeBel comparators (Tang 2023, BrainLLM, MapGuide) are prior and other 2024-2026 LeBel decoders are not checked.
   Fix: write "(2026)" for the LeBel and Fig. 7 values; in M06 State of the art keep only the Narratives value (same task/condition), or add "first reported 2026" for LeBel. Note in the Appendix Standing check that LeBel results date from v2 (2026-04).

7. **minor — The M02 d = 0 argument omits the attention mask.**
   Text: "With prediction length 4 and distance 0, so that the side target begins with words of the current frame ..."
   Evidence: Sec. 3.3 / Fig. 4: a token in frame t may attend only to side representations "after time step t". Even at d = 0 the main decoder therefore receives side features trained on later frames' heard words. The d = 0 result shows that decoding later frames works as well as an anticipatory target, which supports the review's conclusion, but the sentence as written suggests the side branch then carries only current information.
   Fix: append: "; because the mask lets each token see only later frames (Fig. 4), the side branch then supplies later frames' heard words rather than anticipated ones, and does as well." Also replace "the grid mean is 28.1" with "the subject-averaged cell is 28.1".

8. **minor — "twice the side-network gain" is ambiguous in the Verdict.**
   Text: "the loss weight alone moves one subject's BLEU-1 by 13.2 points, twice the side-network gain".
   Evidence: 13.2 is twice that subject's gain (6.2) but not the 9.8-point maximum the previous sentence cites.
   Fix: "twice that subject's side-network gain (6.2)<!--calc-->"; after finding 2, prefer the Narratives λ point in the Verdict.

9. **minor — Inference worded as fact.**
   Text: "Table 1 averages 33.54 BLEU-1, above every cell of the subject-averaged grid (maximum 29.9, Fig. 7), so the configuration was chosen per subject or in another run."
   Evidence: the grid and Table 1 may differ in λ or training run; the paper gives no l, d for Table 1. The conclusion is an inference.
   Fix: "so Table 1 cannot come from one shared (l, d) setting of the grid's runs; either l and d were set per subject or the runs differ."

10. **minor — UniCoRN listed among the 32 counted studies.**
    Text: "in 32 of 32 earlier brain-signal language decoders (Appendix), among them ... UniCoRN [[2]]".
    Evidence: the audit note says UniCoRN "is not in the collection" and is not one of the 32 screened pids.
    Fix: "in 32 of 32 earlier decoders, among them Wang and Ji [3] and Tang et al. [4]; UniCoRN [2] has the same single-encoder design."

11. **minor — Baseline protocol wording.**
    Text: "the re-run here gives 20.64 (Table 2) with no protocol stated".
    Evidence: App. A.4: "For baseline methods we strictly follow the settings in the proposed paper." The decoding mode (teacher forcing) is what is unstated.
    Fix: "with the original paper's settings (App. A.4) but no decoding mode stated".

12. **minor — LinkedIn text repeats the unsupported standing and over-general novelty.**
    Text: "When it appeared it gave the best reported BLEU-1 ... 27.80 ... against 21.76" and "no earlier brain-to-language decoder fuses region-specific encoders".
    Evidence: findings 1, 2, 5. The LinkedIn post otherwise matches the review's numbers (5.6 to 9.8; 1.8; 13.2).
    Fix: add "with a loss weight matched to the test-best value per window" after the standing; "none of 32 earlier decoders"; drop "still"-type claims until finding 1 is resolved; mention the concurrent EEG2Text if space allows.

Count: 12 findings (4 major, 8 minor).
