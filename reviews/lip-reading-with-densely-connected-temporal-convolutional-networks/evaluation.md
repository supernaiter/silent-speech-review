# Evaluator: a language model separate from the writer

Review: lip-reading-with-densely-connected-temporal-convolutional-networks (Ma, Wang, Shen, Petridis, Pantic, WACV 2021; arXiv:2009.14233, first public 2020-09).
Checked against: the target source text (arxiv-2009.14233, cvf-ma21-dctcn), notes.json, both audits, the source text of every cited work, plus arxiv-1810.06990, arxiv-1908.11618, doi-10.1101-478644, arxiv-2003.03206 and the published reviews of the last two topics. Body 6,992 of 7,000 characters; each fix below names what to cut.

Count: 4 major, 1 moderate, 4 minor (9 findings).

---

## 1. Major: "the state-of-the-art claim holds only without word boundaries" is false

- Location: Verdict sentence 3; M12 paragraph 1 ("so 'new record' holds only without boundaries (inference)"); verdict.json `short` ("The LRW lead holds only without word boundaries"), which is copied into row `en.summary`, `expert_take_short` and `expert_take_long`.
- Evidence: arxiv-1811.01194 Table 6: "V15 Indicator variables 11.92", i.e. 88.08% with boundary indicators (notes p3). The target reports 88.36% without boundaries (Table 3, §4.3). 88.36 > 88.08, so the target's no-boundary result beats the best boundary-fed prior too, by 0.28 points. No prior LRW decoder in the 21-study subset reports a higher value with or without boundaries. The record claim fails only against [concurrent] boundary-fed or ensembled values (Feng 88.4% with boundaries [7]; same-group ensemble 88.5% [8]).
- Fix: Verdict s3 → "On LRW 88.36% beat every prior value, including the boundary-fed 88.08% of [[4]] by 0.28 points (inference); [concurrent] boundary-fed [[7]] and ensembled [[8]] values reached 88.4–88.5%." M12: replace "so 'new record' holds only without boundaries (inference)" with "0.28 points below the target (inference)". verdict.short → e.g. "Dense temporal convolution with SE (M06) is standard: new as a lip-reading back end, but its gain shrinks to ≤0.3 points at matched size. LRW record held over all priors; LRW-1000 did not." (188 chars). Rerun fill_row so the row and the long take match.

## 2. Major: "0 of 207" / "0 of 7388" dense temporal convolution misses dense spatiotemporal convolution priors, two of them in the target's own tables

- Location: Verdict s2 ("dense temporal convolution is new to lip reading (0 of 207 prior lip-reading decoders, Appendix)"); M06 Usual approach ("none used dense temporal convolution"); M06 paragraph 1 ("0 of 7388 unique studies before the target use dense temporal convolution; all 28 term-search hits are the target or works citing it"); Appendix M06 counts; slots M06 note.
- Evidence: the dense-term regex (`dc-tcn|densely[- ]connected temporal|dense temporal conv|…`) cannot match "DenseNet-3D", "D3D" or "densely connected 3D". Prior studies with dense connectivity over convolutions that span time:
  - arxiv-1810.06990 (Yang et al., LRW-1000 benchmark, 2018-10; target ref [52]; in the 21-study prior LRW subset): "we propose to transform the 2D DenseNet into a 3D counterpart … We named this model as D3D", dense layers of 3×3×3 Conv3D; 78.0% LRW, 34.76% LRW-1000 (Tables III–IV).
  - arxiv-1908.11618 (Wang, Multi-grained ST, BMVC 2019; target ref [47], listed in the target's Tables 3 and 4 as "ResNet34 + DenseNet3D"; also in this review's usual-approach pids): "a 52-layer 3D-DenseNet".
  - Across signals: Angrick et al., "Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks" (doi-10.1101-478644, bioRxiv 2018-11-27; JNE 2019, doi-10.1088-1741-2552-ab0c59): three dense blocks of 3×3×3 convolutions over 8 × 8 electrodes × 9 temporal offsets (§2). The published review speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks records its M06 as "3D DenseNet over grid x time", and the published multi-grained review counts "named 3D DenseNet 1" among prior LRW decoders. This review contradicts both.
  - Also, 7388 is the whole collection of all years, so "0 of 7388 unique studies before the target" puts the wrong denominator on a prior count.
- What still holds: no prior study uses dense connections in a 1-D temporal back end over pooled frame features with dilations, and the authors' "first" claim (§2.3, §5) is worded as "densely connected TCN", which survives. The novelty is narrower than the review states: dense connectivity over time was already in lip-reading front ends and an ECoG decoder.
- Fix: Verdict s2 → "dense connections in a 1-D temporal back end are new (0 of 207 prior lip-reading decoders, Appendix), though 3D DenseNet front ends [[D3D]] and an ECoG 3D DenseNet [[Angrick]] already densely connected convolutions over time". In M06 paragraph 1, name D3D (described through the target's citation [52]) and Angrick, and fix the denominator ("no prior hit among 7,388 studies scanned"). Appendix: add a "named 3D DenseNet" count (prior LRW 2 of 21: arxiv-1810.06990, arxiv-1908.11618; whole collection prior ≥ 1 outside lip reading: Angrick 2018) and state the boundary (1-D temporal back end vs spatiotemporal front end). To pay for the two new references: drop "Its Table 1 lists a DC-TCN model (MTLAM) at 91.7%." and the PD-over-FD bullet (about 170 characters).

## 3. Major: "none matches parameter count" is wrong; Panagos Table II has near-matched pairs, and the gap all but disappears

- Location: Verdict s4 ("but none matches parameter count"); M06 paragraph 1 ("not compared at matched parameter count in the paper or in the two re-tests"); verdict.short ("untested at matched size").
- Evidence: arxiv-2502.04834 Table II, one recipe, all from random weights (§IV-B), same Ghost front end in each pair:
  - ResNet (Ghost) + MS-TCN: 28.02 M, 87.69% vs ResNet (Ghost) + DC-TCN (Ghost): 29.48 M, 87.58% → DC-TCN 0.11 points lower at 5% more parameters.
  - ResNet (GhostV2) + MS-TCN: 39.07 M, 87.51% vs ResNet (GhostV2) + DC-TCN (Ghost): 40.53 M, 87.82% → +0.31 points.
  - With the same front end and the same back-end variant (both plain or both Ghost), DC-TCN leads by 0.43 to 0.98 points, always with 12.75–16.19 M more parameters. The review uses only the ResNet-18 pair (+1.23 points at 37.81 vs 25.06 M, i.e. 51% more parameters).
  The parameter values (52.54 M vs 36.4 M, 10.64 vs 10.31 GFLOPs, 44% more) are correct as given in Table II.
- Fix: Verdict s4 → "Later re-tests keep a 2.1-point [[5]] and 1.2-point [[3]] lead, but at near-equal size in [[3]] the gap is −0.11 to +0.31 points (Table II; inference)." Replace "again with more parameters (37.81 against 25.06 M)" in M06 with the two matched pairs, and the closing "not compared at matched parameter count … in the two re-tests" with "at matched size the gain falls to −0.11 to +0.31 points [[3]]". Add notes entries for the four Table II rows. This strengthens the capacity confound and the standard verdict. Roughly length-neutral if the "Ghost-module back ends under one recipe give 89.1% …" clause is shortened.

## 4. Major: LRW-1000 framing ignores the same group's earlier numbers in [8], which beat the target and give a higher MS-TCN baseline

- Location: M12 paragraph 1 ("On LRW-1000 the 2.25-point lead over 41.4% (inference) was overtaken within two months by [concurrent] [7], 48.0% …"; "[Concurrent] same-group self-distillation reached 87.9% single and 88.5% ensembled on LRW [8]"); Verdict s2 ("measured against a copied MS-TCN value").
- Evidence: arxiv-2007.06504 (Ma, Martinez, Petridis, Pantic; first public 2020-07, two months before the target; [concurrent], so not a missed citation), Table 2 on "the publicly available version of the database": "ResNet-18 + MS-TCN - Teacher 43.2", "Student 1 45.3", "Ensemble 46.6"; abstract: "we raise the state-of-the-art performance … on LRW and LRW-1000 to 88.5 % and 46.6 %". The target uses the same public pre-cropped version (§4.2). So (a) the same group's own retrained MS-TCN scores 43.2%, and against that the target's 43.65% leads by 0.45 points, not 2.25; (b) the target's LRW-1000 "new record" (§1 contributions; §5) was already beaten by its own group's single model (45.3%) before the target appeared; (c) Feng's 48.0% (2020-11) came later than [8], so "overtaken within two months by [7]" misorders events. On LRW, by contrast, [8]'s retrained teacher gives 85.3% ("ResNet-18 + MS-TCN - Teacher 85.3", Table 1), equal to the copied value, so the "copied MS-TCN value" criticism holds for LRW-1000 but not for LRW.
  Also checked: Zhang et al. face cutout (arxiv-2003.03206, 2020-03, target ref [54]) reports 45.24% on LRW-1000, but [8] marks it as using "the full face version of the database, which is not publicly available", so its omission from the target's Table 4 is defensible.
- Fix: replace the [8] sentence and the "overtaken" clause with: "Two months before the target, the same group's [concurrent] [[8]] reported a retrained MS-TCN at 43.2% and a self-distilled single model at 45.3% on the same public LRW-1000 (Table 2), so the lead over the group's own baseline is 0.45 points (inference) and the LRW-1000 record claim (§5) does not hold; on LRW the same retrained baseline gives 85.3%." In Verdict s2, keep "copied" for LRW-1000 only. Drop the Feng 48.0% clause or shorten it to "[[7]] later reached 48.0%" to stay within the length limit. Add notes entries for [8] Table 2 and Table 1 (teacher rows).

## 5. Moderate: the 14.6-point LRW-1000 gap to SyncVSR and the "4.8 points … without boundaries" line leave out the conditions that decide them

- Location: M12 State of the art ("58.2% on CAS-VSR-W1K (LRW-1000), three seeds; 4.8 and 14.6 points above the paper's 88.36% and 43.65% (inference)"); Verdict s6.
- Evidence: arxiv-2406.12233 Table 1. The CAS-VSR-W1K column has no boundary flag, and it mixes boundary-fed entries: it lists Feng et al. at 55.7, which is Feng's "+ Word Boundary" value (arxiv-2011.07557 Table 5). So SyncVSR's 58.2% has unstated boundary use. SyncVSR also trains on quantized audio tokens from the pre-trained vq-wav2vec (§4) and reports a mean of three seeds. The M06 line states these conditions; the M12 line and the Verdict drop them, and the 95.0% boundary value correctly stays apart. The LRW 4.8-point gap is like-for-like on boundaries but not on training targets.
- Fix: M12 SOTA → "…58.2% on CAS-VSR-W1K (boundary use unstated), mean of three seeds, trained with audio-token targets; 4.8 points above the target on LRW without boundaries (inference)", and drop "and 14.6". Verdict s6 → "Today [[6]], trained with audio-token targets, is 4.8 points higher without boundaries (inference)." Net length is about zero.

## 6. Minor: the Table 5 robustness critique uses the PD model only

- Location: "Where the claims outrun the evidence", bullet 2.
- Evidence: Table 5: FD 88.0 → 73.8 (drop 14.2) against MS-TCN 85.3 → 71.5 (13.8); the FD lead goes from 2.7 to 2.3. PD goes 3.1 → 1.8, as stated. Both TCN models lose slightly more than MS-TCN in absolute terms, so "superior temporal robustness" (§4.4) is still not shown. But FD keeps most of its lead, and quoting PD alone overstates how much the lead shrinks.
- Fix: add "(FD: 14.2 points, lead 2.7 to 2.3)". This is +40 characters, paid for by the cuts in finding 2.

## 7. Minor: the M06 verdict reason should state which `ahead` condition fails

- Location: M06 closing "Verdict: standard; new to lip reading and shown on two datasets, but transferred from other fields (§2.3) and not compared at matched parameter count …".
- Evidence: two datasets meet the repetition condition of `ahead`. "Transferred from other fields" is not a verdict criterion, since the comparison runs across all signals. What fails is the effect: at near-matched size the gain is −0.11 to +0.31 points (finding 3), the paper reports single values, and there are dense spatiotemporal priors (finding 2).
- Fix: "Verdict: standard; the effect is not shown at matched size (−0.11 to +0.31 points [[3]]), so the `ahead` rule fails despite two datasets." This is shorter than the current text.

## 8. Minor: process narration and a mislabelled denominator in the Appendix

- Location: Appendix M06 and M12 bullets.
- Evidence: "(published table reused)" twice, "recall sample of six [later] hits recorded in the audit", and "every prior and [concurrent] hit was classified, 0 unclassified" describe our own procedure, not the field. "Dense temporal convolution over the whole collection (7388 unique): 28 unique hits" is fine as data, but the body sentence that reuses it as "0 of 7388 … before the target" is not (see finding 2).
- Fix: delete "(published table reused)" and "recorded in the audit" and keep the counts as plain data. Recall-sample details belong in `component_review`. This saves about 70 characters.

## 9. Minor: bibliographic details

- Location: References / .bib.
- Evidence: (a) bib entry `stafylakis2018pushing` has `journal = {Computer Vision and Image Understanding 176-177}`; the volume belongs in `volume`. (b) Feng et al. [7] is listed as "arXiv preprint, 2020", but Panagos et al. cite it as IEEE ICME Workshops 2021, pp. 1–2. If a DOI exists, add the venue; the arXiv first-public month (2020-11) stays the date for chronology. (c) The WACV pages 2856–2865 agree with the DOI record. The open-access PDF prints 2857–2866, and notes.json `target.venue` still carries 2857–2866. The reference is right as it stands; only align the notes, nothing published.
- Fix: correct the bib field, add the Feng venue if confirmed, and align notes.json.

---

## Checked and holding (no change)

- Author order Ma, Wang, Shen, Petridis, Pantic matches the paper's first page and the DOI record. (Ma, Wang, Petridis, Shen, Pantic is the order of the 2022 ICASSP paper [5].) All six DOIs resolve to the right title, authors and pages.
- Window prior < 2020-03, [concurrent] 2020-03 to 2021-03, [later] > 2021-03, with [5] [later], [7] and [8] [concurrent] and [4] prior: correct.
- 88.36 / 88.01 / 43.65 / 43.11 / 41.4 / 85.3; 3.06 points and a 21% relative error cut; 2.25 points; 0.35 and 0.54 PD over FD: all match Tables 3–4.
- Table 2 best (88.01 FD, 88.36 PD at growth rate 128 with SE) equals the Table 3 values exactly. Tables 1–2 captions name no split, and checkpoints are chosen on validation (§4.2). The selection-on-test inference is sound.
- SE gains 0.29/0.41 (growth rate 64) and 0.37/0.23 (128) give the 0.23–0.41 range. "validated" is quoted exactly (§4.3).
- Table 5 PD 88.4 → 73.3 (15.1) vs MS-TCN 85.3 → 71.5 (13.8), lead 3.1 → 1.8: correct. The authors' variable-length-augmentation caveat (§4.4) is credited.
- Difficulty categories are "based on their classification difficulty in [26]" (§4.4), and Fig. 6 caption says "significant": correctly reported.
- AdamW (target §4.2) vs Adam (MS-TCN §5.1, weight decay 1e-4): correct. The target gives no weight decay, so question 4 stands.
- Squeeze-and-excitation prior 0 in lip reading holds. The nearest prior is Xiao 2018 3D-FPA (arxiv-1810.06178, prior LRW subset), whose pixel-level mask is "inspired by … SENet" but is not an SE block. [Concurrent] SE sits in front ends only (arxiv-2011.07557 SE-ResNet-18; isca-koumparoulis20-resource).
- Panagos Table II values 52.54 M vs 36.4 M, 10.64 vs 10.31 GFLOPs (44% more parameters), and 89.1% (37.81 M) vs 87.87% (25.06 M): exact.
- Stafylakis 2018: 11.92% (V15, indicator variables) and 15.67% (V16, not used), Table 6: exact. The target's Table 3 lists it at 84.3%.
- [5] §4: "By replacing DC-TCN with MS-TCN … drops by 2.1 %", from the boundary-fed best model (Table 1 caption): correctly conditioned.
- SyncVSR 93.2 ± 0.1 (LRW), 95.0 ± 0.0 (LRW WB): the 95.0% boundary value is kept apart from the no-boundary value, and the earlier with-boundary error is not repeated in the text. The published lrw-word-accuracy table's top-level `state_of_the_art` still carries 95.0 with timing "prior". That entry is append-only and not this review's to change, but it should not be copied.
- Same-group priors (MS-TCN, end-to-end AVSR, pose-invariant) are counted as priors.
- No Japanese, tool or model names, or banned terms in the published .md, slots, verdict, row, refs or bib, apart from the allowed [wiki: …] labels and `wiki_commit`. The row's `review_basis: "full_text"` is a schema enum shared by 307 published rows, so it is not prose.
- check_review.py: 0 FAIL, 1 WARN (read budget from reused tables), body 6,992 characters.
