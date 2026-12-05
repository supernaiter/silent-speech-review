# Evaluator: a language model separate from the writer

Review: "Mutual Information Maximization for Effective Lip Reading" (Zhao, Yang, Shan, Chen; FG 2020, doi:10.1109/FG47880.2020.00133; arXiv:2003.06439v1, 13 Mar 2020). Evaluated 2026-12-05 against the target's full text, the named sources, the Crossref records of all cited DOIs, the sibling deformation-flow review of the same group and the published LRW word-accuracy topic table.

Summary: 1 major, 8 moderate, 9 minor findings.

## Confirmed without a finding

- Dating: first public 2020-03 (arXiv v1, 13 Mar 2020). Windows prior before 2019-09, [concurrent] 2019-09 to 2020-09 and [later] after 2020-09 are applied correctly to every cited work (Wang 2019-08 prior; Weng 2019-05 prior; Stafylakis et al. 2018-11 prior; Martinez et al. 2020-01, Zhang et al. and Xiao et al. 2020-03 [concurrent]; SyncVSR 2024 and SwinLip 2025 [later]).
- Population: 610 unique studies (193 / 33 / 383 / 1) and LRW / LRW-1000 subset 99 (17 / 12 / 70) sum correctly and match the sibling deformation-flow review.
- M02 counts: MI named in 18 of 193 prior decoders (mention count) = label MI used 5 (feature selection 4, MMI sequence training 1) + other MI use 5 + mention only 8, unclassified 0; 0 of 17 LRW / LRW-1000 priors name MI. Scanlon et al. (2004) selects visual features by "the MI between each individual spatial frequency component and the speech classes" (Sec. 1). Thangthai and Harvey (2017) use MMI, which "aims to maximize the mutual information between the distributions of observation and the reference word sequences" (Sec. 2). Neither is cited by the target.
- M06 quote: Wang (2019, arXiv 2019-08, prior) says the augmented Bi-ConvLSTM can "select important frames" (Sec. 3.2), with 83.34% on LRW and 36.91% on LRW-1000.
- M12 values: 84.33% = 15.67% error with word boundaries "Not used" (Stafylakis et al. 2018, Table 6, row V16); 84.07% (Weng and Kitani 2019, Table 2); 85.3% / 41.4% (Martinez et al., Table 1); 85.02% / 45.24% (Zhang et al., Tables I-II); 84.13% / 41.93% (Xiao et al., Table V); SyncVSR 93.2 ± 0.1 without and 95.0 ± 0.0 with word boundaries, "average of three random seeds" (Table 1, Sec. 3); SwinLip 48.09% LRW-1000 without word boundaries (Table 3); 38.19% LRW-1000 (Yang et al. 2019).
- Arithmetic: +1.19 and +1.08 on LRW (total 2.27); +0.34 and +0.10 on LRW-1000 (total 0.44); 6.7% relative error reduction; 84.41 - 84.33 = 0.08, about 20 of 25,000 clips; 2.19, 0.16, 8.79, 9.30 and 1.8 points are all correct.
- Findings checked against the text: "about 1.21%" in §IV-F against 1.19 points in Table III; POLITICAL / POLITICIANS in §IV-D against POLITICAL / POLITICS in Table II; 4 to 12 point per-class gains at 50 test clips per class (Stafylakis and Tzimiropoulos 2017, Sec. 3) correspond to 2 to 6 clips; the "unsupervised way" quote (§III-B) and "is not the best" (§IV-F) are exact.
- DOIs: all 12 DOIs resolve on Crossref to the stated title, authors and venue (target 00133, pp. 420-427; Xiao et al. 00132; Zhang et al. 00134; Thangthai 2017-106; Scanlon 2004-423; CVIU 10.1016/j.cviu.2018.10.003; SyncVSR 2024-432; SwinLip neucom.2025.130289; LRW-1000 FG.2019.8756582; Martinez et al. ICASSP40776.2020.9053841; Petridis et al. ICASSP.2018.8461326; Stafylakis 2017-85). The arXiv DOIs follow the arXiv pattern.
- Body length is 6,986 characters. No Japanese, Chinese or Korean text, no model names, and none of the listed banned phrases appear in the review, slots, verdict, extra, plan, refs, notes, audits or the appended table entries. The only phrase close to the banned list ("all inspected") is in an entry that was already published. Every published key of the LRW word-accuracy table equals its value on the current main branch after today's wording cleanup, with three exceptions: read_fulltext and used_by (appends only) and tally (see finding 12).

## Findings

### 1. Major: the review faults the target for omitting a result that its own stated condition excludes
- Location: M12 section ("Table III omits ... and the 84.07% of [10]"); Questions for the authors, item 4; reference 10 annotation ("not in the target tables").
- Evidence: the target restricts its state-of-the-art comparison to work "in the same condition of using no extra data or extra pre-trained models" (§I) and to methods "which also have no extra inputs except the visual information" (§IV-F). Weng and Kitani (2019) use optical flow as a second input and ImageNet and Kinetics pre-training (their abstract and method section; the review's own notes record this). Leaving that result out follows the authors' rule. Since 84.07% is below 84.41%, it also has no bearing on the claim. The 84.33% of Stafylakis et al. (2018) does meet the condition: it uses no word boundaries (Table 6, V16) and no pre-training. Note that the target describes that paper as one that "introduced additional word boundary information" (§II-A), which likely explains why it is missing from the table.
- Fix: remove [10] from the omission sentence and from question 4, or say that the authors' pre-training and extra-input condition excludes it. Keep the 84.33% point, and add that the target's §II-A describes [5] by its word-boundary variant while the 84.33% row uses none.

### 2. Moderate: the M06 usual-approach count misses a prior LRW attention decoder that the target itself credits
- Location: M06 "Usual approach" (14 of 17) and the M06 evidence paragraph; 13-components table M06 (pattern match 14); Appendix M06 ("used 3").
- Evidence: Chung et al. (2017, Watch, Attend and Spell; the target's ref. [5]) is a prior LRW decoder (76.2%, listed in the target's Table III). Its "attention vectors are used to select the appropriate period of the input visual ... sequences" (Fig. 1 caption), and it was evaluated on LRW (Sec. 5.3). The plan's own boundary rule says "attention decoders of sentence-level models count as used when the decoder is evaluated on LRW". The frame-weighting pattern does not match "attention mechanism" or "attention vectors", so this paper is missing from the 7 prior hits. The target also says "[5] employed the attention mechanism to select key frames" (§II-A). That makes the sentence saying the target cites Wang "only for its 2D and 3D features" one-sided: the authors do acknowledge attention-based key-frame selection before them.
- Fix: reclassify Chung et al. (2017). The likely result is used 4 of 17 and none 13 of 17; update the text, the table and the Appendix. Credit the authors' own §II-A acknowledgement of [5] before noting that Wang (2019) is not credited for frame weighting.

### 3. Moderate: same-group priors and same-group [concurrent] work are not reported
- Location: Appendix (shared-population entry); M06 and M12 sections.
- Evidence: the rules require the authors' own earlier papers to be counted as same-group priors. The sibling deformation-flow review of the same laboratory has a "Same-group priors" line. Here, same-group or same-institute priors in the LRW subset are LRW-1000 (Yang et al. 2019, sharing Yang, Shan and Chen), Wang (2019, ICT CAS) and Xiao (2018, "3D Feature Pyramid Attention Module", arXiv 1810.06178, ICT CAS). The last of these is one of the 3 prior frame-weighting users in the M06 count but is never named. Same-group [concurrent] work also includes Luo et al. (arXiv 2003.03983, 83.5% LRW), which the sibling review lists and this review omits.
- Fix: add a same-group line to the Appendix that names these works and their designs, including which of them weight frames. Name Xiao (2018) among the M06 users, and add Luo et al. to the [concurrent] list.

### 4. Moderate: a [concurrent] same-group comparison is made without its input condition
- Location: M12 section ("same-group work [13] 85.02% and 45.24%").
- Evidence: 85.02% and 45.24% are "Face (Cutout) 112 × 112" results (Zhang et al., Tables I-II). The target uses an 88 × 88 mouth crop. The like-for-like values in the same tables are 83.30% (LRW, mouth 88 × 88) and 38.64% (LRW-1000, mouth 88 × 88). The review's notes already hold 83.30%, and the sibling review reports "83.30% and 38.64% (mouth crop)".
- Fix: name the face-crop and Cutout condition, or give the mouth-crop values. On LRW the mouth-crop value puts the target 1.11 points above, not 0.61 points below (inference).

### 5. Moderate: the LRW-1000 state of the art leaves out a higher value from a source the review already cites
- Location: M12 "State of the art"; table M12; Verdict.
- Evidence: SyncVSR Table 1 gives 58.2 ± 0.0 on CAS-VSR-W1K (LRW-1000), and its table does not say whether word boundaries were used. This review's own topic records note the value ("CAS-VSR-W1K / LRW-1000 58.2%, boundaries not stated"). The sibling review reports it next to SwinLip ("48.09% without and 59.41% with word boundaries ... 58.2% with audio-token targets, boundaries not stated"). The review gives only 48.09%.
- Fix: add SyncVSR's 58.2% with its condition (audio-token targets in training, three seeds, boundaries not stated) and SwinLip's 59.41% with boundaries. This keeps the M12 line consistent with the sibling review.

### 6. Moderate: the M02 "standard" verdict does not say which rule decides it
- Location: Verdict, sentence 2; M02 section, closing "Verdict: standard".
- Evidence: the Verdict states a design absence (0 of 193) and then calls M02 standard without naming the rule. The LMIM effect does repeat across two datasets (+1.19 on LRW, +0.34 on LRW-1000), and the `ahead` rule accepts repetition across datasets. The verdict can still be defended: the design class of training against the label with mutual information has 5 prior instances, the per-patch form follows the estimator's source (finding 7), that source was not read in full, and neither gain has a spread, with the LRW-1000 gain only 0.34 points.
- Fix: add one sentence giving the reason. For example: standard because label MI was already a training criterion (5 of 193), the estimator and its per-patch form come from the cited source, and the two-dataset gains have no spread, with the LRW-1000 gain at 0.34 points.

### 7. Moderate: the verdict partly rests on a source read only in its abstract, which leaves out its closest point
- Location: Verdict ("the estimator is Deep InfoMax's [2]"); M02 evidence paragraph; verification_status open item on Deep InfoMax.
- Evidence: Hjelm et al. (2019) define a local objective that maximizes the average MI between a global representation and every local patch of the feature map. The target presents per-patch maximization as a departure: "unlike most existing work [11], [27], we perform maximization of the MI on each patch of the feature maps rather than the whole feature maps" (§III-B). It does not credit its own ref. [9] for that. The review relies on the abstract only, so it misses this point. Separately, the target attributes the Jensen-Shannon estimator to both [9] and [14] (f-GAN; §III-B), not to Deep InfoMax alone.
- Fix: read Deep InfoMax Sec. 3 (local and global objectives). State that LMIM is the local objective with the word label in place of the global feature, and quote the §III-B "unlike most existing work" sentence as an overreach. Write "the Jensen-Shannon estimator the target takes from [9] and [14]".

### 8. Moderate: the absence claim lacks the usual full-text step
- Location: Verdict ("0 of 193, Appendix"); Appendix M02; the M02 and M06 topic audits.
- Evidence: both new topic audits have no fulltext_pattern and an empty recall sample. The 0 of 193 count comes from a design pattern applied to the 610 lip-reading decoders only. The sentence is correctly limited to "lip-reading decoder". However, the rules ask for the full-text step and recall sample over the whole wiki whenever an absence is claimed, and label-conditioned MI estimators may exist in other signal types (EMG, EEG, ultrasound) before 2019-09.
- Fix: run the MI-objective pattern as the full-text step over the whole wiki and read the recall sample. Alternatively, justify the narrower lip-reading boundary explicitly in the Appendix, as the published reviews require for a narrower setting.

### 9. Minor: the "unsupervised" bullet leaves out the authors' stated meaning and their disclosure
- Location: Where the claims outrun the evidence, bullet 2.
- Evidence: the full sentence is "The MI-based constraint is a promising tool for learning good features in an unsupervised way, because we never need any extra data to train it" (§III-B). The same section and Fig. 3 openly describe concatenating the one-hot label with each patch. The wording is a misnomer the text itself corrects; nothing is hidden.
- Fix: quote the sentence in full, and frame the point as wording that conflicts with the method described in the same section.

### 10. Minor: authors' own explanations are not credited
- Location: M06 section (LRW-1000 gain of 0.10); Where the claims outrun the evidence, bullet 3.
- Evidence: the authors explain the smaller GMIM gain on LRW-1000 themselves: "the number of useless frames in each word sample in LRW-1000 is smaller than LRW" (§IV-F). They also say the front end was fixed "for the sake of fairness" during GMIM training (§IV-E).
- Fix: report both before criticising the GMIM comparison.

### 11. Minor: the population count differs between the plan and the M02 audit
- Location: plan, M02 inclusion rule; M02 topic audit, inclusion rule ("606 unique").
- Evidence: the Appendix, the component-review JSON, the dated counts in every audit and the sibling review all give 610. The M02 audit will be published as a new topic table with the 606 figure.
- Fix: change it to 610 in both places.

### 12. Minor: a published field of the reused LRW word-accuracy table is overwritten
- Location: the reused M12 topic table, tally.
- Evidence: on the current main branch tally.read is 2 and tally.read_prior lists 17 pids in their original order. The local copy has read 22 and a re-sorted list of 19 pids. The two earlier merges that reused this table (deformation-flow, learn-without-pains) left tally unchanged. All other published keys are identical; read_fulltext and used_by are pure appends.
- Fix: restore the published tally before merging, and record this review's tally under a key suffixed with the slug, as was done for the dated counts.

### 13. Minor: the appended read entry for the 2017 ResNet-LSTM paper uses a second pid
- Location: appended M12 read_fulltext entry for Stafylakis and Tzimiropoulos (2017); Appendix M12 read list.
- Evidence: the published table records this paper under its merged pid, and the new entry uses another wiki version of the same paper. The quote "83.0% work accuracy" is exact; the typo is in the source. The Appendix M12 read list omits [7], although this review appended a read entry for it.
- Fix: use the merged pid, and list [7] under M12 or drop the appended entry.

### 14. Minor: "Grayscale" has no support in the target
- Location: 13-components table M05 ("Grayscale 88x88 mouth crop"); row en.sensor.
- Evidence: the target says only that frames are "cropped or resized to 88×88" (§IV-B). Grayscale is never mentioned, and no code was read.
- Fix: write "88x88 mouth crop (LRW) or resized mouth region (LRW-1000); colour handling not stated", and add the point to the Questions.

### 15. Minor: the Verdict's state-of-the-art sentence leaves out the deciding condition
- Location: Verdict, last sentence.
- Evidence: SyncVSR's 93.2% uses audio-token targets in training and is the mean of three seeds. The target uses no audio. The M02 section gives this condition, but the Verdict does not.
- Fix: add "with audio-token targets in training, mean of three seeds".

### 16. Minor: priors from the target's own reference list are not named
- Location: Appendix M02 ("Estimator source named by citation: [2]").
- Evidence: Zhu et al. (2018, arXiv 1812.06589) maximizes MI between the word distribution and facial and audio distributions in talking-face generation. The authors call it the work with "a bit relation with our work" (§II-B). It is not in the wiki, and the review's notes record it. f-GAN (Nowozin et al. 2016, ref. [14]) is the second source of the estimator.
- Fix: name both in the Appendix, described through the target's citations and labelled as such.

### 17. Minor: some comparisons and references are incomplete
- Location: M12 ("sits below the 83.0% ResNet and LSTM of [7]"); References 3, 9 and 15.
- Evidence: [7] uses ResNet-34 on 112 × 112 landmark-aligned crops with a per-time-step loss. The target uses ResNet-18 on 88 × 88 crops, so the backbone difference should be named. Crossref gives pages 3657-3661 for Thangthai and Harvey, pages 6548-6552 for Petridis et al., and volume 639, article 130289 for SwinLip; the review's references leave these out.
- Fix: name the backbone and crop for [7], and add the missing bibliographic fields.

### 18. Minor: verification_status contains process notes
- Location: component-review JSON, verification_status.open_items.
- Evidence: "was not compared with arXiv v1", "checked from the abstract only" and "first-commit date unchecked" are process narration in a field that will be published. The rules ask for the version check first. The fixed version is arXiv v1, which is the same paper, and the review's first line cites the FG DOI and pages.
- Fix: settle the Deep InfoMax item (finding 7). Write the version state as a fact ("numbers from arXiv v1; FG 2020 pp. 420-427 cited for locator"), and drop the code-date item, because no code-derived condition is used.
