Evaluator: a language model separate from the writer

# Evaluation: Dual-Stream Former (doi-10.3390-ai6090222)

Files evaluated: dual-stream-former-...md, verdict.json, .slots.json, .json, .audit/ (M06, M12), claims.md, notes.json, plan.json. Source: wiki papers/doi-10.3390-ai6090222/source/sc_text.txt (the published AI 6(9):222 article, 9 September 2025; no arXiv preprint found by title search). Comparators read: arxiv-2505.04394 (SwinLip), arxiv-2508.02460 (InfoSyncNet), doi-10.3390-s25082366 (ST3D), doi-10.3390-s22207738 and doi-10.3390-s22082938 (Jeon and Kim 2022), doi-10.3390-e27111121 (MVIB-Lip), plus the published SwinLip review and both topic tables on origin/main.

## What holds

- Standing "no shared measure": correct. No other system reports on this corpus and the paper reports no LRW or LRW-1000 result. Context numbers check out: SwinLip 59.41% vs its ResNet-18 baseline 55.16% on LRW-1000 with word boundaries (SwinLip Table 3, same Bi-GRU back end; Table 10); InfoSyncNet 60.72% LRW-1000 and 91.98% LRW (its Table 3); ST3D 56.1% (Sensors, 8 April 2025). Dates: SwinLip SSRN 14 Dec 2024 (prior, about 8.9 months before 9 Sep 2025, so "nine months" is fair); ST3D 2025-04-08 and InfoSyncNet 2025-06-30 (IJCNN date in Crossref; arXiv v1 is August 2025) are both inside the ±6-month window, so [concurrent] is right either way. No later LRW-1000 result above 60.72% found among the concurrent/later decoders in the population (MVIB-Lip reports 42.1%).
- M06 standard relative to SwinLip: sound. SwinLip already combines Swin windowed attention with Conformer blocks (Abstract: "integrating modified Convolution-augmented Transformer (Conformer) temporal embeddings"), and uses a Conformer back end for LRS2/LRS3. The target changes only the front end in Table 3 (Conformer + decoder fixed in all eight rows), Swin vs ViT is 3.46% vs 4.05% (0.59 points, 14.6% relative), no run spread. Not best of its time on any shared measure, so no `ahead` is owed.
- M12 count: 7 of 9 matches the audit (test kept apart 2: acisc-6479124-inlip, Turkish 2024; training/validation or train/test only 2; not stated 5). Duplicate records (cloudlip/s22082938, mavsr/s22207738, the two Turkish records) are merged correctly.
- Statistics: the core claim holds. With 9 degrees of freedom, p = 1.1129 × 10−70 needs t ≈ 1.5 × 10^8 (checked), and p = 5.6875 × 10−59 needs t ≈ 7.6 × 10^6. The smallest p does go with the smallest d (ViT, 1.89). The bootstrap interval [3.70, 4.41] is 0.71 wide; ten participants with SD 1.79 give about 2.1 by percentile bootstrap (2.2 normal), so "a third as wide" is right.
- Other numbers and quotes verified: 4.06% (SD 1.79%), 0.60 above the headline; validation repetitions 21-30, 51-60, 81-90 (Sec. 4.3); "are processed by the Conformer" (Sec. 3); "for both the Korean and English language tasks" (Sec. 3); "preliminary internal experiments" (Sec. 5.3); "synergy" (Sec. 6); "marginally lower accuracy" (Sec. 5.3); 1920 × 1080 to 88 × 88 grayscale (Sec. 4.2); leave-one-speaker-out as future work (Sec. 4.5); SwinLip cited only in the reference strings [1,4,6,7] and [5–7] (Sec. 1).
- Format: English only; no pipeline words before the Appendix or in verdict.json/JSON values; body 6,874 characters by check_review (0 FAIL; only the read-budget WARN); `short` has no slot codes; Verdict 5 sentences; state-of-the-art cells all "–"; M12 section undoes a named conclusion ("participant-wise statistical significance", Sec. 1).
- Citations: all eight DOIs resolve to the stated titles, authors, venues, volumes and pages (Crossref); arXiv ids match the wiki folders.

## Findings

1. **Major. Same-group precedent for the corpus and the split is missing.**
   Text at fault: M12 "Of 9 earlier self-recorded word lip-reading studies (2016 to 2024), 7 keep no test set apart ..." and the Verdict/M12 framing of "the authors' unreleased 185-word corpus".
   Evidence: two of those 7 are by the target's first author and are not named. Jeon and Kim, Sensors 2022, 22(20):7738 (doi:10.3390/s22207738) recorded 40 participants (20 male, 20 female) with a head-mounted 1920 × 1080 webcam, 100 repetitions per class, 53 classes, 216,000 clips, and used the identical 7:3 split: "the validation dataset comprised utterances 21–30, 51–60, and 81–90". Jeon and Kim, Sensors 2022, 22(8):2938 (doi:10.3390/s22082938) recorded 40 participants repeating 20 keywords 100 times. The target cites neither, yet calls its data "a new high-resolution dataset" (Sec. 1) that "far surpassed the scale of all the prior datasets" (Sec. 4.1). The rules require naming same-group priors; here they show the tuning-split headline is the group's established protocol and that the corpus is probably an extension of a 2022 recording (same speaker count and gender balance, device and repetition scheme).
   Fix: in M12, name both as same-group priors among the 7 ("including both of the first author's 2022 studies, one with the same repetition-index split [n]"); add to "Where the claims outrun the evidence" that the "new" dataset shares design, speaker count and split with the uncited Sensors 2022 corpus; add a question asking whether the 40 speakers and the 53 classes of 2022 are reused. Add both to References.

2. **Minor. The phoneme-group discrepancy is reported incompletely and located imprecisely.**
   Text at fault: "Phoneme groups: Sec. 5.3 gives labiodentals 14.08% to 8.55% and alveolars 10.64% to 6.82%; Table 5 gives 15.70% to 9.25% and 11.24% to 6.39%, and bilabials 9.44% to 5.26% ..."
   Evidence: bilabials also differ: the opening paragraph of Sec. 5.3 (after Table 4) gives "9.49% (CNN) to 6.28% (transformer)", Table 5 gives 9.44 and 5.26. Three of four groups disagree (diphthongs agree at 16.60/10.39). Both sets are inside Sec. 5.3: the later paragraphs of Sec. 5.3, the Abstract and Sec. 6 follow Table 5.
   Fix: "The opening paragraph of Sec. 5.3 gives bilabials 9.49% to 6.28%, alveolars 10.64% to 6.82% and labiodentals 14.08% to 8.55%; Table 5, the later paragraphs, the Abstract and Sec. 6 give 9.44% to 5.26%, 11.24% to 6.39% and 15.70% to 9.25%." Keep the "marginally lower accuracy" point as a separate clause.

3. **Minor. The p-value range for ten participants assumes an effect size the paper does not report.**
   Text at fault: "a paired t test over ten participants has nine degrees of freedom, and at d = 1.89 to 2.41 it gives p near 10−4 to 10−5".
   Evidence: Sec. 4.4 defines Cohen's d with pooled standard deviations, not the paired d of the differences; p from 2.1 × 10−4 to 3.3 × 10−5 follows only if the two are equal. The conclusion does not depend on it (t above 10^8 is needed regardless).
   Fix: "if d were the paired effect size, it would give p near 10−4 to 10−5; whatever the correlation, p = 1.1129 × 10−70 needs t above 10^8<!--calc-->."

4. **Minor. "The tests fit utterances" is asserted, not shown.**
   Text at fault: "The tests fit utterances, not participants<!--calc-->".
   Evidence: with the reported d values the three p-values would need about 209, 138 and 175 paired units respectively (own arithmetic); none equals 10 participants, 100 words-by-repetitions per participant or 1,000 utterances, and they are not mutually consistent. The arithmetic shows only that the unit is not ten participants.
   Fix: "The unit cannot be ten participants and is not stated<!--calc-->, so ..." and keep the question to the authors.

5. **Minor. "185-word corpus" misdescribes the vocabulary.**
   Text at fault: Verdict "the authors' unreleased 185-word corpus"; table M01 "185 words"; verdict.json `short` and `standing.task`.
   Evidence: Sec. 4.1: "185 independent classes comprising letters, digits, and words".
   Fix: "185-class (letters, digits and words)" or "185-item".

6. **Minor. Wrong table for the parameter count.**
   Text at fault: "Swin-B in a 168.6 M-parameter model (Table 1)".
   Evidence: Table 1 lists layers and output shapes only; 168.6 M is in Table 3 (and Sec. 5.2).
   Fix: "(Tables 1 and 3)".

7. **Minor. M12 population window does not reach this target's prior cutoff, and it is clustered.**
   Text at fault: M12 "Of 9 earlier self-recorded word lip-reading studies (2016 to 2024)"; Appendix "first public 2016-01 to 2024-10".
   Evidence: the topic table was built for a target first public in 2025-04; this target's prior window runs to 2025-03-09, so studies first public 2024-10 to 2025-03 were not considered. Also, 3 of the 9 come from one group (Shashidhar R / Rudregowda: Research Square 2021 x2, Acoustics 2023) and 2 from the target's first author, so the 7 reflect few labs.
   Fix: extend the population to 2025-03-09 (or state in the Appendix that no candidate in 2024-10 to 2025-03 met the rule, with the search), and add to the Appendix how the 9 are spread across groups.

Count: 7 findings (1 major, 6 minor).
