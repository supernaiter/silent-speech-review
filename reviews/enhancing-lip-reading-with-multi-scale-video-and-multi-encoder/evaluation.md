Evaluator: a language model separate from the writer

# Evaluation: enhancing-lip-reading-with-multi-scale-video-and-multi-encoder (arxiv-2404.05466)

Sources checked: target text (arXiv v2, 30 Apr 2024; v1 first public 2024-04-08 per arXiv API), Zhang et al. 2025 (arxiv-2502.05758, Table 5, Sec. 5.1, 5.3.4), CNVSRC 2023 system (arxiv-2401.06788, v1 2024-01-07), MISP 2022 system (arxiv-2303.06341, v1 2023-03-11), Ma et al. 2022 (arxiv-2209.01383), Ma et al. 2021 (arxiv-2102.06657), Martinez et al. 2020 (arxiv-2001.08702), Crossref records for all six DOIs. check_review.py: 0 FAIL, 1 WARN (read budget), body 6,979 characters.

Points the caller asked about:
- (1) Standing. The numbers are right: leaderboard in Zhang et al. Table 5 lists SparkFly (Wan and Ye) 77.6, OneTakeLove (this paper) 78.2, baseline 99.7; Zhang's M1+M2+M3+M4 is 77.3 ± 1.5, and Table 5's caption says "± indicates 95% confidence intervals" (bootstrap, Table 3 caption). Zhang Sec. 5.3.4 states "statistical analysis at the 95% confidence level revealed no significant differences between our approach and the top-performing teams." So the intervals are real, but they belong to Zhang's systems only; no interval exists for 78.17 or 77.6, and an unpaired interval of a third system is not a test of the 0.6-point gap. "Level with the best" is defensible only as "not separable from the winner", and it omits the training-data difference that decides the comparison (Finding 1, 2).
- (2) Components repeating the authors' systems: confirmed. CNVSRC 2023 fused (ROVER) systems on crops of 48 to 112 pixels and on E-Branchformer, Branchformer and Conformer encoders with a ResNet3D front end (Table 1, Sec. 2-3); MISP 2022 used a 5-layer ResNet3D visual front end, a 12-layer Branchformer visual encoder and ROVER over ASR/AVSR systems (Sec. 2.3, 3.1). The [concurrent] label on CNVSRC 2023 is correct (3 months before the target). The weak point is not the "standard" verdicts but the claim that face-box sizing is "the one new element" (Finding 3).
- (3) linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/enhancing-lip-reading-with-multi-scale-video-and-multi-encoder (correct slug) and matches the review, including the errors in Findings 4 and 7, which must be fixed there too.

## Findings

1. **major** — Standing and state-of-the-art cells omit the training-data condition.
   Text: Verdict "the best today is their [later] 77.3%, whose 95% confidence interval of ±1.5 points on the same set spans all three"; verdict.json `standing.today` "[later] 77.3% ±1.5 (95% CI), four-system lip and face ensemble"; M05/M06/M07 state-of-the-art lines and table cells.
   Evidence: the target trains only on ChatCLR Task 2 training and development data (Sec. 3.1: "All ALR systems in this paper are built with the training and development dataset released by the ChatCLR Challenge Task 2"). Zhang et al. pretrain on LRS3 (about 438 h) and CN-CVS (about 308 h) with audio-visual self-distillation and fine-tune on ChatCLR plus CN-CVS (Sec. 5.1, model list); the winner's title states audio-visual pretraining and cross-lingual fine-tuning. Rules require the deciding conditions (extra data, speaker dependence) in standing and state-of-the-art lines. With them, the standing changes meaning: the paper is within 0.9 points of a system using about 750 h of external video, using challenge data alone.
   Fix: add the condition in the Verdict first sentence, `standing.basis`/`today` and the three state-of-the-art lines, e.g. "77.3% ±1.5 with LRS3 and CN-CVS pretraining and speaker adaptation (2025) [3]; the paper uses challenge data only". Say whether the winner used external data only as an inference from its title, or cite its paper.

2. **minor** — "within error bars of the best" overstates what the intervals show.
   Text: verdict.json `short` "within error bars of the best"; Verdict "whose 95% confidence interval of ±1.5 points on the same set spans all three"; `standing.at_publication` "level with the best".
   Evidence: the only error bars are Zhang's, for Zhang's systems (Table 5); neither 78.17 nor 77.6 carries an interval, and no paired test was run. Zhang's own sentence (Sec. 5.3.4) is the statement to credit.
   Fix: `short`: "Second in the 2024 ChatCLR lip-reading challenge (78.2% vs the winner's 77.6% character error), a gap no reported test resolves; ..."; set `at_publication` to "second; not separable from the winner" (or keep "level" and put this sentence in `basis`); in the Verdict credit the no-significance statement to Zhang et al. instead of deriving coverage from one system's interval.

3. **major** — Face-size normalisation is the field's default, not "the one new element".
   Text: Verdict "The one new element, sizing each crop from the speaker's face box, is not compared with the fixed-pixel crop it replaces (Table 1)."; M05 **Usual approach** "197 of 199 ... feed one fixed facial region per system ... One of the two that compare coverage crops face regions after a similarity-transform alignment that already removes face-size differences [6]".
   Evidence: the review's own [7] states "The size and rotation differences are removed through registering the faces to the mean face in the training set. A bounding box of 96 × 96 is used to crop the mouth ROIs" (Ma et al. 2022, pre-processing). The same registration-then-fixed-crop pipeline is in Ma et al. 2021 (arXiv 2102.06657: "a similarity transformation. A bounding box of 96× 96") and Martinez et al. 2020 (arXiv 2001.08702: "aligning each frame to a reference mean face shape"). So the usual fixed region is already scale-normalised to the face in the mainstream English pipeline; the target's per-speaker mean-box scaling (Eq. 1) is a cruder substitute (no rotation, one scale per speaker sequence) for a standard step, replacing the fixed-pixel crop of its own CNVSRC 2023 system. The missing control is face-box scaling against landmark registration, not only against a fixed-pixel crop.
   Fix: M05 Usual approach: "Most sentence-level decoders register faces to a mean face before a fixed mouth crop, which removes face-size differences [7] (and the 2021/2020 pipelines above, added as references); the paper replaces registration with a per-speaker face-box scale." Verdict: drop "one new element"; say face-box sizing substitutes for standard registration and is tested against neither registration nor a fixed crop. Same in `position` and linkedin.txt if the sentence is kept there.

4. **major** — The encoder-ranking gaps are quoted selectively.
   Text: Verdict "the encoder ranking rests on gaps of 0.04 to 0.42 points without repeated runs"; M12 note "Encoder conclusions rest on gaps of 0.04 to 0.42 points (Sec. 3.3.1)"; slots M06 note; linkedin.txt "the encoder ranking rests on gaps of 0.04 to 0.42 points without repeated runs".
   Evidence: Sec. 3.3.1 / Table 1: Branchformer vs E-Branchformer is 0.42 (scale 0.6), 0.04 (1.0) and 1.05 (1.5); Branchformer vs Conformer/Transformer is 1.27 to 3.41 at all three scales. Only the Branchformer-over-E-Branchformer order rests on sub-half-point gaps, and even that has a 1.05 gap at 1.5. The Branchformer-family-over-Conformer/Transformer ranking holds at three scales.
   Fix: "Branchformer edges E-Branchformer by 0.42, 0.04 and 1.05 points at three scales, one run each; the lead of both over Conformer and Transformer (1.27 to 3.41 points) is consistent across scales." Apply in Verdict, `position`, M12 note, M06 note and linkedin.txt.

5. **major** — "Fusion is the paper's largest effect" is contradicted by the paper's tables.
   Text: M07 "Fusion is the paper's largest effect: 3.39 points below the best single system".
   Evidence: data augmentation gives 3.61 points (Table 2, A1 87.45 to A2 83.84) and widening the crop from scale 0.6 to 1.5 gives 4.31 points (Sec. 3.3.2, S4 to S14), both larger than 3.39.
   Fix: "Fusion gives 3.39 points over the best single system, less than crop widening (4.31) or augmentation (3.61), but it is the gain repeated across four fusion groups (1.98 to 2.72)". The Verdict's "best-supported" wording can stay.

6. **minor** — The Dev-column bullet overstates contamination.
   Text: "Checkpoint averaging and the language model use the development set, and fine-tuning adds 90% of it (Sec. 3.2), so the Dev column of Table 1 is not held out."
   Evidence: S14 Dev is 76.21 in Table 1 and A3 (before fine-tuning) is also 76.21 in Table 2; Sec. 3.2 says the averaged pre-fine-tuning model is "the decoding model on the development set". The Dev column therefore predates fine-tuning; the remaining issues are checkpoint selection by development loss and an LM trained on development text.
   Fix: "Checkpoints are averaged by development loss and the language model is trained on development text (Sec. 3.2), so the Dev column is not held out; Eval is the only clean column."

7. **minor** — Abstract bullet: truncated quote and a criticism the review's own counts contradict.
   Text: "\"Current mainstream lip-reading approaches only use a single visual encoder\" (Abstract): as the Appendix counts show, the authors' CNVSRC 2023 system already fused ..."; linkedin.txt "the abstract still presents single-scale, single-encoder lip reading as the mainstream".
   Evidence: full sentence: "Current mainstream lip-reading approaches only use a single visual encoder to model input videos of a single scale." The review's own counts (197 of 199 one region; 192 of 199 one output) support "mainstream". The Appendix counts do not show the CNVSRC system; reading [4] does. The overreach is "novel" plus the absence of any credit to [4] in the abstract.
   Fix: quote the sentence in full; keep only the "novel" overreach and the missing credit; replace "as the Appendix counts show" with a citation of [4] Table 1. Adjust linkedin.txt ("the abstract calls the multi-scale extraction novel without crediting the group's CNVSRC 2023 system").

8. **minor** — The "21.52%" bullet is near-vacuous.
   Text: "\"21.52% reduction in CER\" (Abstract): 99.7% minus 78.17% is 21.53 points, an absolute drop, not a relative one"; linkedin.txt "The \"21.52% reduction\" is an absolute drop in points, not a relative one."
   Evidence: with a 99.7% baseline the relative reduction is 21.6%<!--calc-->, so the two readings differ by less than 0.1 and the paper never says "relative". The substantive point is that a reduction from a 99.7% baseline says little; the meaningful comparisons are with the other teams.
   Fix: drop the bullet and the linkedin sentence, or replace with "The 21.52-point reduction is measured from a 99.7% baseline that is near chance; the team comparison is the informative one."

9. **minor** — M06 usual approach uses all-years mention counts.
   Text: "among the 199 earlier decoders, recurrent encoders are named by 126, Conformer by 39 and the Branchformer family by 1"; table cell "Recurrent encoder named by 126; Conformer by 39 (126)".
   Evidence: the rule is to judge the usual approach at the target's time; the 199 span work back to 2016 when LSTMs dominated, and the target itself (Sec. 1) says Conformer has become "the mainstream choice for visual backbone". Mention counts across all years make recurrent encoders look like the 2024 default.
   Fix: give the counts for the window before the target (e.g. 2021 to 2023-10) next to the all-years counts, and make the table's usual approach "Conformer or Transformer" if that is what the window shows; keep the denominator.

10. **minor** — Unpaired interval used to judge paired encoder gaps.
   Text: "With single-system intervals of about ±1.3 points on this set [3], sub-half-point gaps are unlikely to be resolved without repeated runs".
   Evidence: ±1.3 is a bootstrap interval of one system's CER (Zhang Table 5); a paired bootstrap of two systems on the same 2.41 h set has a narrower interval. The conclusion may hold but does not follow from the cited interval.
   Fix: word it as an inference about run-to-run variation ("no repeated runs or paired test supports a 0.04-point ordering"), and do not derive it from the ±1.3.

11. **minor** — Process wording before the Appendix.
   Text: M05 "197 of 199 earlier lip-reading and audio-visual decoders with source text feed one fixed facial region".
   Evidence: "with source text" is a collection/process qualifier (rule 8 and the writer lessons ban this class of wording before the Appendix).
   Fix: "197 of 199 earlier lip-reading and audio-visual decoders (Appendix) feed ...".

Citations: all six DOIs match title, venue and year in Crossref; arXiv ids 2404.05466, 2401.06788, 2303.06341, 2502.05758 match their titles; [concurrent]/[later] labels correct by first-public date. No later ChatCLR Task 2 result better than 77.3% was found in the collection.

Count: 11 findings (4 major, 7 minor).
