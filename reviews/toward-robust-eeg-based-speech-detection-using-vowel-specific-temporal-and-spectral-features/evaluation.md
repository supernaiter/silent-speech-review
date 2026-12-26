**Publication recommendation: Revise before publication.** The numerical comparisons are internally consistent, and the central argument for prospective testing is defensible. The main weaknesses are the unsupported assessment of historical standing, the characterization of the state of the art, and an inadequately documented connection between the recording datasets.

## Claim audit

| No. | Claim | Where checked | Assessment | Note |
|---|---|---|---|---|
| 1 | Li et al. report 34.95% for four-way imagined-vowel classification. | [2], Dataset and Abstract, claim 1 | Insufficient evidence | The percentage, imagined condition and four vowels are supported. The excerpt does not explicitly establish four-way classification or identify the metric. |
| 2 | Li’s result cannot establish a ranking against whispered-word vowel detection. | [1] II-A, [2] Dataset and Abstract | Correct | Different speech conditions and classification tasks preclude a direct performance ranking, assuming the stated task definitions. |
| 3 | The opening sentence establishes standing at publication and today. | Verdict, opening sentence | Insufficient evidence | It excludes one unsuitable comparator without identifying the strongest matched predecessor or establishing that no comparable result exists. |
| 4 | Full-montage /o/ accuracy rises from 62.28% to 69.40%. | [1] III-B, II-A, claim 2 | Insufficient evidence | Both numbers and the 127-channel analysis are quoted. The excerpt omits the vowel, metric and feature labels connecting them. The increase is 7.12 percentage points. |
| 5 | The authors predefine a localized subset of approximately 22 electrodes. | [1] II-C, claim 3 | Insufficient evidence | The localized subset and approximate count are explicit. “We defined” alone does not establish that selection preceded inspection of performance data. |
| 6 | Spectral /o/ accuracy is 69.40%, 70.00% and 68.82% for 127, 64 and approximately 22 channels. | [1] III-C, II-A, II-C, claim 5 | Insufficient evidence | All three values and channel counts appear. The quoted fragments omit the explicit mapping, vowel and feature condition. |
| 7 | The 64-channel layout has the highest estimate, and the smallest layout retains much of the full-layout accuracy. | [1] III-C, claim 5 | Correct | Given the reported mapping, 64 channels gain 0.60 percentage points and approximately 22 lose 0.58 points against 127. This is descriptive evidence only. |
| 8 | Trials were pooled across participants for trial-level ten-fold validation. | [1] II-D, claim 7 | Correct | Both statements are explicit. The protocol does not establish performance on unseen participants. |
| 9 | The target includes 17 participants over two recording days. | [1] II-A, claim 9 | Correct | Both quantities are explicit, including two days per participant. |
| 10 | Spectral comparisons across layouts have no significant differences, with all p-values above 0.2. | [1] III-C, claim 10 | Insufficient evidence | The significance statement and threshold match. The excerpt does not identify the comparisons covered by “all.” |
| 11 | Twenty percent of trials contain /u/. | [1] II-A, claim 11 | Insufficient evidence | The fragment is consistent with 20% for the last vowel listed. It omits the full sequence and denominator needed to establish trial prevalence. |
| 12 | Always predicting absence produces 80% accuracy. | Claim 12, calculation | Correct | Conditional on 20% positive prevalence, \(1-0.20=0.80\). |
| 13 | The always-absent detector’s positive detections would be useless. | Where the claims outrun the evidence, second paragraph | Wrong | It produces **no positive detections**. Positive-class recall is zero, and precision is undefined unless a scoring convention assigns it a value. |
| 14 | Temporal-to-spectral /u/ F1 rises from 9.79% to 35.29%. | [1] III-B, claim 13 | Insufficient evidence | The metric, feature conditions and values match exactly. The excerpt omits the vowel identifier and F1 averaging convention. The increase is 25.50 percentage points. |
| 15 | Seven of eighteen historical studies used a data-driven filter, establishing the usual M05 approach. | M05, Appendix, claim 14 | Insufficient evidence | The tally matches. Seven of eighteen is 38.9%. This establishes a recurring approach, but its status as the predominant approach requires competing category counts. |
| 16 | Li et al. measured channel importance through perturbation-induced accuracy changes. | [2] §3.3, claim 4 | Insufficient evidence | Original and perturbed accuracy are explicit. The excerpt does not identify the perturbed unit or the importance calculation. |
| 17 | Li et al. represent the closest design comparison and M05 state of the art. | M05, [2] §3.3 | Insufficient evidence | Perturbation-based attribution does not itself demonstrate competitive performance with a reduced physical montage. Neither comparative priority nor current leadership is established. |
| 18 | Five of eighteen studies left selection independence unclear, establishing the usual M12 approach. | M12, Appendix, claim 16 | Insufficient evidence | The tally matches, at 27.8%. Unclear reporting is a reporting limitation, not an evaluation design. |
| 19 | The cited preprint reports a stratified 70% training and 20% testing split. | [3] III-A, claim 6 | Insufficient evidence | Both percentages match. Stratification is absent from the quote. The remaining 10% is undocumented in the supplied excerpts, although the percentages themselves are not contradictory. |
| 20 | Reference [3] is the 2024 preprint of the 2025 paper cited for the target recordings. | [1] II-A, [3] III-A, claim 6, References | Insufficient evidence | The target quote contains “[17]” without its bibliographic entry. No supplied evidence connects that reference to [3] or establishes the 2025 publication. |
| 21 | Reference [3] describes ten participants and three collection days. | [3] II-A, claim 8 | Correct | Both numbers match. The quotation establishes three collection days overall, without explicitly establishing attendance on all three days by every participant. |
| 22 | The cohort discrepancy may reflect expanded recruitment or different session selection. | [1] II-A, [3] II-A, M12 | Correct | Reasonable hypotheses, explicitly presented as possibilities. Their relevance depends on establishing the recording-source relationship in claim 20. |
| 23 | The two Appendix searches report 37/7,329 and 37/6,960 pattern matches. | Appendix, claims 14 and 16 | Correct | Both match the supplied tallies. Identical numerators are not an inconsistency. |
| 24 | The review establishes that reduced electrode count preserves practically useful performance. | Verdict, M05, evidence limitations | Insufficient evidence | The point estimates support prospective investigation. They do not establish noninferiority, wearer-level consistency or performance with a physically reduced cap. The review acknowledges most of these limitations. |
| 25 | All applicable components merit `standard`. | Component table, Verdict, Appendix | Insufficient evidence | No supplied evidence establishes a matched historical benchmark or decisive design precedent. There is also insufficient evidence to require an `ahead` verdict. |

## Required fixes, ordered by impact

1. **Correct the opening assessment of historical standing.** The existing sentence establishes that one comparator is unsuitable. It does not establish where the target stood at publication or where it stands today. A defensible replacement using the supplied evidence is:

   > The available comparisons do not establish the historical or current ranking of Kim and Lee’s whispered-word vowel detector. Li et al.’s 34.95% imagined-vowel result concerns a different task [1], [2].

   A stronger standing claim requires a matched predecessor and current benchmark.

2. **Replace the unsupported state-of-the-art designations.** M05 describes a relevant attribution method. M12 describes a dataset-related evaluation protocol. Neither comparison establishes current best performance or methodology. Identify these as design and evaluation comparisons, and explicitly state that no matched benchmark has been established.

3. **Substantiate the connection between the recording datasets.** Supply the bibliographic identity of the target’s reference [17], its relationship to [3], and evidence for the claimed 2025 publication. Until then, the difference between 17 participants over two days and ten participants over three days is a difference between reported protocols. It cannot establish a discrepancy in shared recordings.

4. **Strengthen the evidence for the central numerical comparison.** Include the relevant table headers, row labels or complete sentences for claims 2, 5, 10, 11 and 13 in the supplied claim table. In particular, establish the mapping between channel counts and accuracies, the vowel-specific conditions, the prevalence denominator and the F1 definition. None of the quoted numerical values is demonstrably incorrect.

5. **Quantify and limit the electrode-reduction inference.** The strongest confound is the difference between reducing channels in an existing recording and deploying a physically reduced recording system. Pooled participant evaluation adds a separate generalization limitation. The review recognizes both, but the Verdict should make the numerical basis explicit:

   > For /o/, reducing the analyzed montage from 127 to approximately 22 channels lowers spectral accuracy from 69.40% to 68.82%, a difference of 0.58 percentage points [1]. This warrants prospective testing of a smaller array.

   The approximately 83% reduction in channel count is substantial. The absence of statistically significant differences does not establish equivalence.

6. **Correct the majority-class baseline explanation.** Replace “Its positive detections would be useless” with “It would miss every /u/ occurrence.” Establish that the reported F1 is positive-class F1 before interpreting the improvement specifically as minority-class performance.

7. **Recast the usual-approach claims.** Describe M05 as a documented approach used in seven of eighteen studies. Describe M12 as a reporting limitation observed in five of eighteen studies. The current M12 formulation does not supply a typical validation design against which the target can be assessed.

8. **Distinguish fixed selection from independently predetermined selection.** A fixed montage prevents participant-specific refitting only if its selection procedure is genuinely independent of the scored data. The supplied quotation establishes a defined subset but does not establish when or how it was chosen.

9. **Reassess the component verdicts after establishing historical standing.** The present evidence does not justify upgrading a component to `ahead`. If matched historical evidence establishes that this was the best result at publication, the all-`standard` assessment must be revised accordingly.

## Items that remain unverified

- The complete bibliographic metadata of all three references, including the DOI, author lists and publication-version relationships.
- Whether a stronger or more recent matched comparator exists. No additional paper with a verifiable year, metric, value and locator is established by the supplied excerpts.
- Whether the target authors already acknowledge the limitations concerning unseen participants, equivalence testing and physical montage reduction.
- Whether the listed full-text readings occurred. The quotations demonstrate relevant passages, while reading coverage is a separate matter.
- The target’s complete binary-label construction and the conditions underlying the statistical tests.

The listed reference years are chronologically consistent with the target’s stated 2026 publication. No later work is visibly misrepresented as prior work. There are no explicit first, only or zero-match novelty claims requiring correction.

## Scores

| Dimension | Score | Rationale |
|---|---:|---|
| Procedure | **6/10** | The numerical evidence and search tallies are traceable, but several quotations omit decisive conditions. Historical standing and comparator selection remain insufficiently established. |
| Final text | **7/10** | The central recommendation is proportionate to the observed results. The unsupported benchmark designations, recording-source connection and majority-class baseline statement require correction before publication. |
