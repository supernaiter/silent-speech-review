# Evaluator: a language model separate from the writer

Review evaluated: "Exploring ROI size in deep learning based lipreading" (Koumparoulis, Potamianos, Mroueh, Rennie, AVSP 2017, doi:10.21437/AVSP.2017-13). Date: 2026-12-06.

Summary: 20 findings: 0 high, 6 medium, 14 low. No finding overturns a verdict. M05 standard and M12 standard both hold.

## What was confirmed

- Table 3 column order. In the printed table, "LHF" sits one line above the fourth column, and the cell line reads +40px, +80px, +120px. The fourth column holds a value only at 90×90 (6.964). With this reading, 5.072 is the +80px 60×60 cell, which matches the Abstract and §4.2 ("The best result of 5.07% WER is obtained by the +80px ROI at a 60×60 resolution"). It also gives 1 − 5.072/6.964 = 27.2%, the paper's 27%.
- Recomputed figures:
  - Matched 90×90: LHF 6.964 against +80px 5.913 is 15.1% lower, and against +120px 5.505 is 20.9% lower.
  - +120px against LHF at 90×90: 1.459 points.
  - +80px from 5.072 to 8.702: 71.6% relative.
  - Gaps: +120px over +80px at 90×90 is 0.408; the spread at 48×48 is 0.384; +80px over +40px at 60×60 is 0.800.
  - Test set: 22.6% of about 6.7k utterances is about 1,514.
  - Significance threshold scaled by binomial error: about 0.53 points at 30% WER and about 0.49 at 45%. The "roughly 0.5" figure is robust and is labelled as inference.
- Low-resolution cells: the change of pooling layers for ROIs of 32 pixels or less is in §3.1.
- 2003 study [6]: SI 37.3%, MS 29.5% and SA 17.6% (Fig. 4; 37.31/29.46/17.64 in Table 2). The studio set has 5403 train, 663 check and 623 test utterances. The MS paradigm is defined in §4.1 ("separate data from all subjects are used for both training and testing").
- 2005 study [5]: "for the particular test set size, a difference of about 1.6% in WER is significant at the 5% level", with 623 studio test utterances.
- Other priors:
  - Noda 2015: 43.15% to 47.91% mean phoneme rate, and the word-level effect "not prominent".
  - Bear 2014: "a minimum four pixels across the closed lips". The target does not cite it.
  - Vid2speech: "Face region error is 40% lower than mouth region". First public 2017-01, so it is prior.
  - Cox 2008: mouth-only AAMs "always lead to a higher classification performance than full-face models".
- State-of-the-art values:
  - Zhang 2022, LRS3 at 433 h: face 34.6% against lip 40.3% with lip targets; 57.1% against 57.8% from scratch.
  - SyncVSR: 93.2 ± 0.1 on LRW, averaged over three random seeds.
- DOIs. Each resolves to the right paper:
  - 10.21437/AVSP.2017-13
  - 10.21437/Eurospeech.2003-410 (Potamianos & Neti, pp. 1293–1296, correct)
  - 10.1007/s10489-014-0629-7
  - 10.1109/ICIP.2014.7025274
  - 10.1109/FG47880.2020.00134
- Reused topic tables, compared with the published main branch:
  - Every published key is unchanged.
  - The read_fulltext lists keep their published entries as an unchanged prefix (M05: 13 to 16 entries; M12: 52 to 55).
  - used_by gains only this review's slug.
  - All other additions are new keys with this review's suffix.
- Mechanical checks:
  - Body length: 6,991 characters.
  - Gate: 0 FAIL and 1 WARN, a read-budget warning caused by the reused tables.
  - All 81 checkable quotes were found in their sources.
  - No Japanese, Chinese or Korean characters.
  - No tooling model names.
- Window and priors:
  - Concurrent window 2017-02 to 2018-02 is correct for a 2017-08 target.
  - No CNN-based coverage comparison before 2017-02 turns up among the published RoI-selection table's priors, the target's own references (Noda 2014 Interspeech uses one 32×32 input), or the concurrent set.
  - Consistent with the published RoI-selection review: Cox 2008, JSALT 2000, Vid2speech and Zhang 2022 are characterised in the same way, with the same numbers.
  - No conflict with the published Matryoshka review, which cites the group's later 2020 work only for M06.

## Findings

### 1. Medium: same-group ROI prior in the target's own reference list is not named, and the authors' acknowledgement is not credited
- Location: Verdict (sentence 1); M05 evidence paragraph; Appendix M05.
- Evidence:
  - §1 of the target: "This has certainly been demonstrated within the traditional speech modeling paradigm in our earlier work [28, 29]."
  - [28] is Potamianos & Neti, "Improved ROI and within frame discriminant features for lipreading", ICIP 2001, pp. 250–253, doi:10.1109/ICIP.2001.958098. It is an earlier ROI study by the same senior author.
  - The review names [29] (its [5]) only as a front-end and significance source. It never names [28], and it counts region-coverage comparisons as 2 (JSALT 2000, Cox 2008) without it.
  - The Verdict says "coverage had been compared with HMMs" as if this were the reviewer's finding, although the authors concede the HMM-era point themselves and limit their claim to "within the deep learning framework" (Abstract).
- Fix:
  - Credit the authors first, for example: "The authors themselves note that ROI effects were shown with HMMs in their earlier work [28, 29] (§1) and confine the gap to deep learning."
  - Name the ICIP 2001 paper as a same-group prior. Label it as cited by the target in §1 for ROI effects, with no classification of its design, and keep it out of the coverage count unless its design is confirmed.

### 2. Medium: JSALT 2000 numbers are given without the conditions that limit them
- Location: M05 evidence paragraph ("64.00% WER for whole-face against 58.14% for mouth-RoI features"); "Two prior AAM-HMM studies".
- Evidence:
  - Table 3.2 of the report gives "lattice rescoring results on a subset of the SI test set", and its footnote states that these results "cannot be interpreted as visual-only recognition, due to the rescoring of the noisy audio-only lattices".
  - The face side uses AAM features and the mouth side uses DCT features with LDA/MLLT, so region and feature type change together.
  - All AAM variants were worse than random-noise features (61.37%).
  - "AAM-HMM" therefore mislabels the mouth side of JSALT.
- Fix: write "Two prior HMM studies compared coverage, both favouring the mouth: whole-face AAM against mouth DCT features in noisy-audio lattice rescoring (64.00% against 58.14% WER, feature type confounded) [2]; full-face against mouth-only AAMs [3]."

### 3. Medium: the M12 table cell attaches the wrong design to its count
- Location: 13-components table, M12 row ("SI and SD both named, of 178 prior (pattern match 74)"); the slots field for M12; the appended M12 usual-approach design.
- Evidence: 74 is the number of prior decoders that name speaker-independent testing. The body says so correctly ("speaker-independent testing named by 74 of 178 prior decoders, speaker-dependent by 55"). The number naming both partitions is at most 55 and is not reported.
- Fix: change the field to "SI named (mentions), of 178 prior", keeping matched 74, or report the count of papers that name both partitions.

### 4. Medium: "seen speakers" and "same subjects" are stated as facts the paper does not give
- Location: Verdict (last sentence, "multi-speaker testing on seen speakers"); M12 usual-approach paragraph ("same subjects, separate data"); M05 state of the art ("seen speakers"); verdict short and position text.
- Evidence:
  - The target says only "multi-speaker training/testing experimental paradigm, partitioning the corpus at a 77.4 / 22.6% ratio" (§4.1).
  - Seen speakers follows from the 2003 definition of the multi-speaker paradigm [6].
  - The review's own Questions ask "Are any test speakers unseen in training".
- Fix: attribute it each time, for example "multi-speaker testing, which in the group's earlier definition uses the same subjects in training and test [6]", or add "(inference)".

### 5. Medium: the authors' explanation for the +120px 90×90 cell is not reported before it is criticised
- Location: M05 ("Placement matters more than size"; "the wider +120px ROI is best"); Verdict.
- Evidence:
  - §4.2: "in the latter case, a better result is achieved by the higher resolution ROI (90×90 pixels) vs. the 60×60 one. This is probably due to the fact that the system 'focuses' on the more central parts of the ROI at a resolution similar to the best operating point of the +80px setting."
  - The authors thus already read the 90×90 row as a mouth-scale effect, which bears directly on the review's "placement matters more than size".
  - The +120px-against-LHF contrast also changes vertical extent and aspect (LHF comes from the face box), not only placement.
  - "Placement matters" rests on one unrepeated pair of cells.
- Fix:
  - State the authors' explanation first.
  - Then say what the review adds: at matched 90×90, +120px is best and LHF worst by 1.46 points, with similar width ratios (2.12, 2.18; §2.2). Present this as a contrast of placement and height, not a settled ranking.

### 6. Medium: "most neighbouring cells" holds only under one reading of "neighbouring"
- Location: Verdict ("most neighbouring cells differ by less than the roughly 0.5-point sampling threshold"); verdict short ("most cell gaps are within test noise"); verdict position.
- Evidence:
  - Ranked within each row, 5 of 7 adjacent gaps fall below 0.5: 0.41, 0.08, 0.14, 0.30, 0.08.
  - Taken as printed, horizontally and vertically, only 5 of 16 adjacent gaps fall below 0.5 points.
  - Most of the vertical steps in the +80px column (0.84, 1.57, 0.95, 0.77) exceed the threshold.
- Fix: write "within each row, 5 of the 7 gaps between rank-adjacent coverages are below the roughly 0.5-point threshold (inference)". Adjust verdict.short to match, for example "most coverage rankings within a row are within test noise".

### 7. Low: "at WERs near 30%" is attributed to [5], which does not state it
- Location: M12 evidence ("for 623 test utterances at WERs near 30% [5]"); the matching notes entry condition.
- Evidence: [5] gives the 1.6-point figure "for the particular test set size" with no operating WER. Its Table 2 studio WERs range from 28.2% to 62.7%. The scaled threshold changes little: about 0.53 points at 30% and 0.49 at 45%.
- Fix: "for its 623 test utterances, where its best WERs were 28–34% [5]", or move "near 30%" into the (inference) clause. The scaling inference itself is fair and correctly labelled.

### 8. Low: the 48×48 row differs in coverage as well as resolution
- Location: M05 resolution paragraph; "Where the claims outrun the evidence"; Questions.
- Evidence: §2.2 resamples ROIs to 96×96, 64×64 and 48×48, and in "the first two cases, we select the inner 90×90 and 60×60 pixels". The 90×90 and 60×60 rows therefore see 93.75% of the ROI side, while the 48×48 row sees all of it. The 32, 24 and 16 cells state no crop. Resolution comparisons that cross the 48×48 row also move coverage by about 6% per side, in addition to the pooling change (§3.1) that the review already notes.
- Fix: add one clause next to the pooling caveat, and add a question on whether the low-resolution cells are cropped.

### 9. Low: the count of four resolution priors includes one non-resolution design and mislabels another
- Location: Appendix M05 ("plus [8] and two DCT-window studies"); body ("Four prior studies compared resolution").
- Evidence:
  - Lee & Kim (Eurospeech 2001) compare a 16×16 DCT with 8×8 DCT blocks of one 16×16 mouth window. That is a feature-block comparison, not input resolution.
  - Vanegas et al. (IEICE 2000) compare pixel-averaging block sizes (5×5 against 10×5). That is a resolution-like design, but it is not DCT.
- Fix: recount, for example to "three, of which one with a CNN", or relabel as "a DCT-block study and a subsampling-block study", and keep the inclusion rule's boundary consistent.

### 10. Low: [6] is called the source or introduction of the corpus
- Location: Appendix M05 ("Same corpus (introduced in [6])"); reference 6 note ("source of the studio corpus").
- Evidence: [6] §3 describes the set as "A 50-subject subset of this database (STU)" of the IBM ViaVoice audio-visual corpus, "used in this work as a reference". The target cites [30] for the corpus.
- Fix: "Same corpus (described in [6])", and in the reference note write "corpus description cited by the target as [30]".

### 11. Low: the 2005 ROI coverage is stated more firmly than the source states it
- Location: M05 usual approach ("a 64×64 ROI of mouth and nearby lower face [5]").
- Evidence: [5] §2: "a two-dimensional ROI that contains the speaker's mouth and possibly neighboring parts of the lower face, such as the cheeks and jaw".
- Fix: "a 64×64 mouth ROI that may include cheeks and jaw [5]".

### 12. Low: the contrast with the check set does not say what the check set was for
- Location: M12 usual approach ("with a held-out check set [6]") against "without held-out set (§4.1)".
- Evidence: in [6] §2 and §4.1, the held-out set is used for "optimizing parameter λ" of the audio-visual stream weighting. It is not used to select a visual-only model.
- Fix: "a held-out check set (used for fusion weights) [6]". The point that the target picks its best cell on test data stands on its own.

### 13. Low: the M12 verdict gives no reason
- Location: M12, final sentence ("Verdict: standard.").
- Evidence:
  - Two earlier read works meet a condition the target does not: [6] reports speaker-independent results on the same corpus, and Cox 2008 holds out speakers.
  - Speaker-independent testing is named by 74 of 178 and spread by 56 of 178 (mention counts). Neither practice is the majority.
- Fix: add one clause, for example "standard: fewer than half of prior decoders name speaker-independent testing (74 of 178) or spread (56 of 178), so the omissions are typical of the field."

### 14. Low: "Resolution agrees with [4]" overstates the agreement
- Location: M05 resolution paragraph.
- Evidence: Noda et al. found a phoneme-level gain from 16×16 to 64×64, but at word level "the effect of the different input image resolutions is not prominent", with 16×16 and 64×64 tying at about 22.5%.
- Fix: "agrees in direction with [4] at phoneme level; [4] found no word-level effect".

### 15. Low: one sentence on the paper's "high-resolution" wording is a partial misreading
- Location: M05 ("90×90 (5.913%) is worse than 60×60, against the stated 'benefits of high-resolution video input' (§4.2)").
- Evidence: §4.2 ties that phrase to the extra lower +80px resolutions ("Few more ROI resolution values are considered in the +80px setting") and calls 60×60 "the optimal 60×60-pixel setting" in the same paragraph. The conflict is with the Abstract's "at a relatively high resolution" only if 90×90 counts as high.
- Fix: "90×90 (5.913%) is worse than 60×60, which the authors call optimal (§4.2); the gain is from 16 to 60 pixels, not above."

### 16. Low: "The best cell is chosen on test results" is worded as a reported fact
- Location: M12 evidence paragraph.
- Evidence: §4.1–4.2 describe no selection set and no selection rule. The paper does not say how the best cell was chosen.
- Fix: "No selection set is described (§4.1–4.2), so the reported best cell is the best test cell."

### 17. Low: the state-of-the-art lines leave out conditions, and three references lack their published versions
- Location: M12 state of the art; table M12 sota cell ("3 seeds, ±0.1"); references 7, 9 and 11.
- Evidence:
  - The SyncVSR value is LRW top-1 accuracy on 500 words without word boundaries. The table cell names neither the dataset nor the metric.
  - Published versions exist:
    - Zhang et al., ICMI 2022, doi:10.1145/3536221.3556571.
    - Ahn et al., Interspeech 2024, doi:10.21437/Interspeech.2024-432.
    - Ephrat & Peleg, ICASSP 2017, doi:10.1109/ICASSP.2017.7953127.
- Fix:
  - Add "LRW, 500 words, no word boundaries, top-1 accuracy" to the M12 state-of-the-art line.
  - Change the table cell to "LRW 93.2 ± 0.1%, 3 seeds".
  - Add the published DOIs next to the arXiv ids. This is optional for consistency with the published RoI-selection review, which also cites the preprints.

### 18. Low: the Appendix names two of the three whole-face decoders, and the connected-digit count has no tier or period
- Location: Appendix M05 ("fed to the decoder by 3 [3], [2]"; "0 of the 44 studies naming connected digits"); M05 state of the art.
- Evidence:
  - The third whole-face decoder, a hue-histogram study, is not cited.
  - The count of 44 is not split by period and is not labelled as a mention count.
- Fix:
  - Write "3, including [3], [2]".
  - Write "0 of 44 studies naming connected digits (mention count, all periods) report a later result on this corpus".

### 19. Low: the population is inconsistent with the published RoI-selection review and not explained
- Location: Appendix population sentence; M05 usual approach.
- Evidence: this review counts 178 prior decoders before 2017-02. The published RoI-selection review counts 172 prior decoders before the later 2019-09 cutoff. A reader will see the earlier cutoff with the larger population.
- Fix: add one clause, for example "a wider filter than the reused topic table (decoders lacking task terms in their records added), hence 178 before 2017-02 against 172 before 2019-09".

### 20. Low: process wording in JSON fields and appended table entries
- Location: verification_status (extra and review JSON), the notes target-read field, the Appendix M05 count sentence, and the appended M05 and population entries in both topics; the same wording appears in the plan population.
- Evidence: these phrases describe how the review was produced, not the field.
- Fix: verification_status states the Table 3 column order (+40px, +80px, +120px, LHF; LHF has a 90x90 value only, consistent with the 27% figure); the Appendix gives the input-resolution comparison count and "whole face fed to the decoder by 3"; appended entries and plan read "decoders with lip reading, VSR or AVSR as task or title" and "44 studies naming connected digits".
