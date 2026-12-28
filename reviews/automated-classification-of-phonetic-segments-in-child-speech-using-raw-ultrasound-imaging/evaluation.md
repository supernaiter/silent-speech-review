**Publication decision — Revise before publication.** The central conclusion that the two studies cannot be ranked directly is defensible. The main problems are the unsupported state-of-the-art designation, the evidence for the `behind` verdict, and several claims whose quotations omit the conditions needed to verify them.

## Claim audit

| No. | Claim | Where checked | Assessment | Note |
|---:|---|---|---|---|
| 1 | FusionNet achieves 82.32% speaker-independent precision. | [1] §4, Fig. 4, p. 4 | Insufficient evidence | The value matches. The quotation omits the metric and scenario labels. |
| 2 | ResNet50 has the highest speaker-independent precision in Fig. 3, approximately 66%. | [1] Fig. 3, accompanying text | Insufficient evidence | The visual estimate is identified as such. “Performed well” does not establish the highest ranking. |
| 3 | FusionNet substantially exceeds ResNet50 in reported precision. | [1] Figs. 3–4 | Correct | Conditional on the stated figure readings, the difference is approximately 16 percentage points. |
| 4 | The architecture combines image and local binary pattern branches. | [1] §§3, 3.2 | Insufficient evidence | The fragments support combining images and texture features, but do not establish the precise branch architecture. |
| 5 | Speaker-dependent and multiple-speaker precision are 91.88% and 92.12%, respectively. | [1] Fig. 4 | Insufficient evidence | Both values match. The quotation lacks the corresponding scenario labels and metric. |
| 6 | Section 3 does not identify the children assigned to each split. | [1] §3 | Insufficient evidence | The quoted generalization objective establishes intent, not the absence of split information. |
| 7 | Dental-alveolar images are a frequent source of errors. | [1] §4, Fig. 6, p. 5 | Correct | Supported by the supplied fragments and appropriately attributed to the authors. |
| 8 | The four classes represent places of articulation. | [1] §3.1, p. 2 | Insufficient evidence | “Four classes were determined” establishes the count but not the classification criterion. |
| 9 | Offline evaluation is the usual approach for this task. | M12, Appendix | Insufficient evidence | The 82 records represent 35.34% of 232 cross-modality matches. The tally establishes neither task-specific prevalence nor the most common split design. |
| 10 | Ribeiro et al. (2019) represent the current state of the art. | M12, [2] Table 1, Appendix | Insufficient evidence | One earlier comparator cannot establish the best result today. No evidence establishes its supremacy at publication either. |
| 11 | Ribeiro et al. reported 59.42% accuracy using raw images. | [2] Table 1 | Insufficient evidence | The number matches. The quotation omits the row label and metric header. |
| 12 | Ribeiro et al. reported 67.00% accuracy with speaker means. | [2] Table 1, §2.4 | Insufficient evidence | The number and mean-image description appear separately. Their association with the specific experimental condition needs the table labels. |
| 13 | Adding speaker means improved the reported score. | [2] Table 1 | Correct | Assuming the stated conditions, the difference is 7.58 percentage points, or approximately 12.76% relative improvement. |
| 14 | Ribeiro et al. used leave-one-speaker-out evaluation. | [2] §2.4 | Insufficient evidence | “Leave-one-out cross-validation” does not explicitly identify the held-out unit. The second fragment provides supporting context but is incomplete. |
| 15 | The speaker mean summarizes multiple images belonging to the same speaker. | [2] §2.4 | Insufficient evidence | A pixel-wise mean of all raw frames is supported. The quotation should specify whose frames and when they were obtained. |
| 16 | Using speaker means changes the information required at first contact. | [2] §2.4 | Correct | Reasonable inference. A speaker-specific mean computed across frames requires additional speaker information. The original acquisition protocol remains unclear. |
| 17 | The earlier corpus contains 58 children and the fusion experiment uses nine. | [2] §2.1, [1] §3.1 | Correct | Both counts match. Preserve the distinction between corpus size and the number of evaluated participants. |
| 18 | Different participant samples confound the comparison. | [1] §3.1, [2] §2.1 | Correct | A defensible inference. Identical held-out children would address participant composition, although other protocol differences could remain. |
| 19 | Precision and accuracy leave the papers' relative standing unresolved. | Verdict, [1] Fig. 4, [2] Table 1 | Correct | The supplied results do not establish superiority. Precision averaging and class distributions also matter. |
| 20 | The internal comparison does not isolate the contribution of texture. | Verdict, proposed experiments | Correct | The review recognizes the central attribution problem and proposes an appropriate capacity-matched comparison. |
| 21 | High dental-alveolar precision could coexist with many missed examples. | Where the claims outrun the evidence | Correct | This is a valid distinction between precision and recall. It is presented as a possibility, not an observed failure. |
| 22 | Reported precision does not establish diagnostic sensitivity. | Where the claims outrun the evidence, [1] §3.1 | Correct | Phonetic-group classification precision cannot establish sensitivity for detecting inaccurate speech production. |
| 23 | M12 merits a `behind` verdict. | Component table, M12 discussion | Insufficient evidence | The proposed reporting deficiency is inadequately substantiated, and the review does not explicitly name the conclusion that the deficiency invalidates. |
| 24 | The literature tally is 6,960 records, 232 matches and 82 offline labels. | Claim rows 3 and 12, Appendix | Correct | Internally consistent. The distinction between pattern matches and confirmed evaluation protocols is preserved in the Appendix. |
| 25 | References and chronology are accurate. | Heading, references [1]–[2] | Insufficient evidence | Names, identifiers and years are internally consistent. The 2019 comparator predates the 2024 target. External bibliographic accuracy and publication details cannot be established from the excerpts. |

## Required fixes, ordered by impact

1. **Correct the state-of-the-art designation and historical standing.** The evidence supports identifying Ribeiro et al. as an earlier relevant comparator. It does not establish that this was the strongest comparable result in 2024 or remains so today. The opening sentence appropriately avoids declaring a winner, but should delimit its evidence more precisely.

   Suggested replacement:

   > FusionNet reported 82.32% speaker-independent precision in 2024. The earlier 67.00% accuracy reported by Ribeiro et al. [2] does not establish FusionNet’s ranking at publication or today because the metrics and evaluation conditions differ.

2. **Substantiate or revise the M12 `behind` verdict.** The decisive issue is whether the reported experiment establishes performance on previously unseen children. Supply evidence about the actual split protocol and its omissions. Missing participant identifiers alone would not invalidate a properly specified speaker-disjoint evaluation. If the evidence remains insufficient, use `standard` and retain the reproducibility concern in the discussion.

3. **Strengthen the numerical evidence.** Include the relevant figure legends, scenario labels, table headers and row labels for 82.32%, approximately 66%, 91.88%, 92.12%, 59.42% and 67.00%. Establish how precision was averaged. In single-label multiclass classification, micro-averaged precision can equal accuracy, so the metric names alone do not prove numerical incompatibility.

4. **Clarify the strongest experimental confound.** The internal difference supports comparing complete systems. It cannot establish a texture-specific gain without controlling model capacity, training conditions and participant splits. The proposed experiment addresses this well. Make the limitation explicit beside the reported difference.

5. **Correct the interpretation of the usual-approach tally.** Describe the 82 offline labels as a cross-modality observation. Offline evaluation and speaker independence are separate properties, and the tally cannot establish how commonly test speakers contribute calibration data.

6. **Complete the supporting quotations.** Supply explicit passages for the phonetic grouping criterion, the two-branch architecture, the held-out unit in Ribeiro et al., and the source of the speaker-mean frames. Clarify whether those means included evaluation utterances or separate calibration recordings. That distinction directly affects the first-contact argument.

No numerical contradiction is established by the supplied excerpts. No unfair chronology, unsupported priority claim or misappropriation of the authors’ dental-alveolar observation was identified. The strongest earlier matched result, subsequent research, complete bibliographic metadata and any additional author-stated limitations remain unverified.

## Scores

| Dimension | Score | Reason |
|---|---:|---|
| Procedure | **6/10** | Traceable claim locations and consistent tallies, but too many quotations omit decisive experimental conditions. Historical and current standing remain unestablished. |
| Final text | **7/10** | The central inference is sound and appropriately cautious. The state-of-the-art designation and M12 verdict exceed the supplied evidence. |
