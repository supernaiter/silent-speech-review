# Evaluator: a language model separate from the writer

Review: lipgen-viseme-guided-lip-video-generation-for-enhancing-visual-speech-recognition.md (with compact.md, claims.md, notes.json, slots.json, verdict.json, refs, extra.json, both audits).
Target checked against: papers/arxiv-2501.04204/source/text.txt (arXiv v1, 8 Jan 2025), and the source texts of SyncVSR, Ma et al. 2022, Cheng et al. 2020, SynthVSR, He et al. 2023, plus the candidates named below.
Date: 2026-12-10.

Findings: 22 (Major 3, Moderate 9, Minor 10).

## Checks that passed

- DOIs: all eight resolve to the cited works, including the target (10.1109/ICASSP49660.2025.10889163: Hao, Zhou, Li, Zhang, Xie, Wu, Yin, pp. 1-5) and SynthVSR (10.1109/CVPR52729.2023.01803, pp. 18806-18815).
- Dates and labels: first public 2025-01 (arXiv v1). Prior means before 2024-07. SyncVSR (arXiv 2406.12233, 2024-06) is prior, so "seven months earlier" is correct. AudioVSR (EMNLP 2024-11) is correctly labelled [concurrent]. No [later] work is cited.
- M03 counts: 1,039 → 647 prior → 144 removed (99 + 29 + 12 + 4) → one merge → 502. Nine prior inclusions: 5 lip or face video, 1 re-rendered, 3 generated features. The 493 matches the audit.
- Numbers checked against the sources:
  - Cheng et al.: +0.30 (82.78 → 83.08) and +9.52 (69.86 → 79.38), Table 1.
  - He et al.: LRS2 visual-only WER 61.60 → 73.00, Table 2, greedy decoding.
  - SynthVSR: 36.7 → 28.4 at 438 h without an LM.
  - SyncVSR: 93.2 ± 0.1 and 95.0 ± 0.0, three runs.
  - Ma et al.: 92.8 single and 93.4 ensemble; 1.7 points from boundaries.
- Arithmetic is correct: 2.3, 2.9, 3.3 of which 1.0, and 1.3 / 80.5 = 1.6% relative.
- Quotes "additional 0.4% improvement over the prior state-of-the-art", "achieving new state-of-the-art performance", "relative improvement of 1.3%" and "a 3% performance improvement over the baseline" are exact.
- The 92.4% for cro-TSM is correctly marked as the value the target reports.
- The 0.2-point step is matched: Table III, 91.8 → 92.0, same configuration plus generated data. The review states the unequal data amount.
- M02 sums: 161 + 61 + 21 = 243; 95 included (68 + 9 + 12 + 6) and 148 excluded. SBL is rightly included (LRW top-1 87.32). Auto-AVSR is rightly excluded under the stated rule.
- Format and wording:
  - `matched` is null for M07 and M12.
  - `short` is 195 characters with no slot codes and the standing first.
  - The first Verdict sentence carries the standing with numbers.
  - No Japanese, no model names, no "single run".
  - Pipeline vocabulary appears only in the Appendix and the References links.
  - M12 has no section.

## Findings

### 1. Major: the viseme absence claim is wrong as worded
- **Location:** M02 Usual approach: "none uses visemes (Appendix), which appear only outside this group, for Persian [10]". The same claim is in the Appendix ("viseme labels 0") and the extra.json design_counts.
- **Evidence:** Viseme training targets in English, and on LRW clips, existed before 2025-01:
  - Sahrawat et al. 2020, "Notic My Speech" (arXiv 2006.08599), trains a 14-class viseme recogniser on LRW ("The output size of the network is 14 for visemes", Sec. 3.4; datasets "OuluVS2 [2] b) LRW [11] c) LRS3", Sec. 4). It reports viseme error rate on LRW (Table 3).
  - Fenghour et al. 2020, IEEE Access, doi:10.1109/ACCESS.2020.3040906, uses a viseme classifier on LRS2.
  - Peymanfard et al. 2021, "Lip reading using external viseme decoding" (arXiv 2104.04784; same group as [10]), works on English LRS2/LRS3.

  The M02 audit excludes Sahrawat et al. with the reason "not an LRW decoder". That reason is wrong: the study is out of scope only because it reports no word top-1. The audit also has `fulltext_pattern: null` and no recall sample behind the absence claim. No LRW or LRW-1000 word classifier with a viseme auxiliary loss and a reported top-1 turned up before 2025-01. LinProVSR (AAAI-26) is [later] and sentence-level.
- **Fix:**
  - Rewrite the sentence as: "None of the 68 reports word accuracy with viseme targets (Appendix). Viseme targets were already trained on LRW clips by Sahrawat et al. 2020 (viseme error rate only) and on English sentences by Fenghour et al. 2020 and Peymanfard et al. 2021."
  - Correct the exclusion reason in the audit.
  - Run the full-text and recall-sample step, or bound the claim to the 68.
  - The `standard` verdict gets stronger, not weaker.

### 2. Major: the M02 population of 68 (59 word-only, 8 audio-derived) includes studies that fail its own rule, and duplicates
- **Location:** M02 Usual approach, the table cell "(59)", the Appendix, slots.json, extra.json and the audit candidates.
- **Evidence:**
  - Kim et al. 2022, Nat Commun 13:5815 (doi-10.1038-s41467-022-33457-9), is a strain-gauge silent-speech interface. It is not a video decoder; it borrows 100 LRW words as its vocabulary.
  - Ryumin et al. 2023, Sensors 23(4):2284, is counted twice (doi-10.3390-s23042284 and pmc-9967234-mobileav).
  - MobiVSR (arXiv 1905.03968) and its Interspeech 2019 version are counted separately.
  - Auto-AVSR was excluded as "LRW only for pre-training". Yet several studies that use LRW only for pre-training, or only as a frozen feature extractor, and report no LRW top-1 are included:
    - Ma et al. 2021, Conformers (2102.06657).
    - Pan et al. 2022 (2203.07996).
    - Ma et al. 2022, multilingual VSR (2202.13084), counted among the 8 audio-derived.
    - Dai et al. 2023 (2308.08488): MISP CER, LRW-pretrained front end. Its frame-level syllable targets would make it "phonetic units" if it qualified.
    - Wu et al. 2021, cocktail-party AVSR (isca-wu21e_interspeech): "A lip-reading model was trained on LRW dataset", used only as a feature extractor.
- **Fix:** Re-decide these candidates and recount 59/68/8. Update the text, the table, the Appendix, slots.json, extra.json and the row. The usual approach (word labels only) will not change.

### 3. Major: missed M12 point that undoes two named conclusions (λ chosen on the reported LRW set)
- **Location:** M02 section ("TAFM 0.4 more (Table III)"), the Verdict, and the claims section.
- **Evidence:**
  - Table III reports λ = 0.05 / 0.1 / 0.2 as 92.6 / 92.8 / 92.5 on "the LRW dataset". Sec. III-D discusses the λ choice from this table, and no validation split is named anywhere.
  - The headline 92.8% and the TAFM "+0.4" are therefore the best of three settings on the reported set.
  - With λ = 0.05 the lead over the reported 92.4% cro-TSM value falls to 0.2, and with λ = 0.2 to 0.1.
  - This is exactly the case where M12 changes a conclusion: the claimed 0.4-point lead and the TAFM gain.
- **Fix:**
  - Add a bullet under "Where the claims outrun the evidence", citing Table III and Sec. III-D.
  - Add a question on which split chose λ.
  - Qualify "TAFM 0.4 more".
  - Consider M12 `not_reported` (selection data not stated).

### 4. Moderate: the Table II gain of 1.3 points is credited to generated data without matched sides
- **Location:** M03 body: "On their pose-transformed test the gain is 1.3 points (80.5% to 81.8%, Table II)".
- **Evidence:** In Table III, "LipGen w/ LRW" precedes the VisLabel and TAFM rows. In Table II, the 81.8 row is "LipGen w/ LRW+SynData (ours)", the label used for the full model. The paper does not say whether the two Table II rows differ only by generated data.
- **Fix:** Say that the components in the two Table II rows are not given, so the 1.3 points are an upper bound for generated data.

### 5. Moderate: "undefined" overstates the gap
- **Location:** Verdict: "the undefined "LipGen w/ LRW" row (91.8%)".
- **Evidence:** The Table II caption defines the row's data: "LipGen w/ LRW is trained only on LRW". What is missing is how it differs from the Baseline: +2.3 on LRW (89.5 → 91.8) and +0.9 on the pose test (79.6 → 80.5).
- **Fix:** Write "whose difference from the baseline is never described (Tables II-III)". Add the Table II step of 0.9 points as the same unexplained gap.

### 6. Moderate: state-of-the-art cells mix boundary conditions without saying which is which
- **Location:** 13-components table, rows M02 ("95.0% / 93.2%"), M03 ("93.2% / 95.0%") and M12 ("95.0%, three-run mean").
- **Evidence:** The order is reversed between M02 and M03, and neither cell names the condition. The M12 cell picks the with-boundary value, although the target's boundary condition is unknown. This breaks the rule that a cell holds only a result on the same task and condition.
- **Fix:** Write "93.2% without / 95.0% with boundaries [2]" in all three cells, or "–" in M12.

### 7. Moderate: a system gap is presented as a supervision effect
- **Location:** M02 body: "Audio tokens carry information from the signal and sit 0.4 points (without boundaries) to 2.2 points (with them) higher".
- **Evidence:** SyncVSR differs in more than the target type: a Transformer back end, its own recipe, and a three-run mean (Table 1). The 0.4 also assumes LipGen used no boundaries. The sentence repeats the standing numbers.
- **Fix:** Cut it, or present it as a whole-system gap that the target type alone does not explain.

### 8. Moderate: "adds no information and can only regularise" is overstated
- **Location:** M02 body.
- **Evidence:** The word-to-viseme-set map is indeed fixed (Sec. II-B: CMU dictionary, then the phoneme-to-viseme mapping). But it injects dictionary knowledge of which of the 500 words share mouth shapes. That is the same kind of knowledge as SBL's phoneme targets, which the review itself names as the precedent. "Gives no signal for the confusions that limit word-level lip reading" also needs support. Kim et al. 2022 (arXiv 2204.01725, already in the population) is on homophenes. The paper's "bet/bat" and "choke/joke" examples are not LRW words.
- **Fix:** Write: "adds no information about the clip beyond the word label, only dictionary knowledge of shared mouth shapes; LRW homophenes receive identical sets (Sec. II-B, Fig. 3)".

### 9. Moderate: the standing is fair but loosely framed
- **Location:** Verdict sentence 1 and verdict.json `standing.basis`.
- **Evidence:**
  - "Below the best" holds under either boundary condition: 0.4 under 93.2 without, and 2.2 under 95.0 with.
  - With boundaries, LipGen is level with Ma et al.'s single word-label model (92.8%).
  - "From LRW data alone" is inaccurate. SyncVSR's targets come from vq-wav2vec (its text, the passage on "tokens from vq-wav2vec [49]"), which is trained outside LRW. LipGen likewise adds FFHQ/VGGFace faces and a pretrained generator.
  - The basis line "visual-only LRW training labels on both sides" hides these different extra resources.
- **Fix:**
  - Keep "below the best", but say it holds under either boundary condition.
  - Add: "if boundaries were used, it is level with the best single word-label model (92.8%) [3]".
  - Replace "from LRW data alone" with "from 157 h of LRW video, with audio tokens from a pretrained quantizer".
  - Name both sides' extra resources in `basis`.

### 10. Moderate: the claim table was not checked after the script filled it
- **Location:** claims.md.
- **Evidence:**
  - Rows 16-17 keep "?" candidates that point to unrelated entries (t2?, t34?, u6?; t3?, t4?, t5?).
  - Rows 2, 19 and 20 map the viseme and TAFM gains to t9 (the cro-TSM lead) instead of t29/t30.
  - Rows 1 and 22 lack s1/m1.
  - Row 3 gives location "Table III" for Table I values.
  - Row 9 maps the SynthVSR WERs to t11/t12 instead of v2/v3.
  - Row 10 lacks a1, row 13 lacks c1/c2, and row 23 lacks m3/m5/m6.
  - Row 6 maps to t20.
  - The sentence splitter breaks rows 4, 17, 22 and 24 at "(Sec.".
- **Fix:** Fill every row with the correct entry, quote and location.

### 11. Moderate: "the only entry" contradicts the section's own evidence
- **Location:** M03 State of the art: "on LRW, LipGen's 92.0% against 91.8% (Table III) is the only entry".
- **Evidence:** The same section cites Cheng et al.'s LRW result with re-rendered clips (82.78 → 83.08), and re-rendering is inside the topic's inclusion rule.
- **Fix:** Write "the only generated-face entry; re-rendered clips gave +0.30 [5]".

### 12. Moderate: M07 uses the lineage, not the field, as the usual approach; the section question
- **Location:** Table row M07 ("Boundary input in its lineage"); plan.json and extra.json list M07 as incidental.
- **Evidence:**
  - `not reported` is justified. The paper is silent on boundaries, its lineage ([10], [31]) uses them, Ma et al. measured 1.7 points, and the standing depends on it.
  - The published topic table components/M07/lrw-word-boundary-input.json gives "no word-boundary input at test" as the usual design.
  - No section is needed: the point is carried by the Verdict, the second claims bullet and the Questions.
- **Fix:**
  - Set the cell to the field's usual design (or "–").
  - Either cite that topic's count with `matched` set, or keep `matched` null.
  - List M07 as table-only rather than incidental.

### 13. Minor: a quote is not exact
- **Location:** Verdict: "Validated on multiple lip reading datasets" (Sec. IV).
- **Evidence:** The source reads "Our approach has been rigorously validated on multiple lip reading datasets".
- **Fix:** Quote it in lower case, or quote the full clause.

### 14. Minor: the title critique should cite Fig. 3
- **Location:** Claims section, "viseme-guided" bullet.
- **Evidence:** The critique holds: generation is "guided by audio and reference images" (Sec. II-A). But Fig. 3 labels its panel "Viseme-driven frames from a reference image", which is an internal inconsistency in the paper.
- **Fix:** Cite Fig. 3 as the place where the paper itself implies viseme-driven generation.

### 15. Minor: which Ma et al. row is meant is uncertain
- **Location:** Claims bullet 1: "Table I lists the latter at 92.1%, its row without self-distillation".
- **Evidence:** Ma et al. Table 3 has two 92.1 rows: "Ours (w/o S.D., Scratch)" with boundaries, and "Ours (Ensemble, LRS2&3+AVS)".
- **Fix:** Write "matching its 92.1% rows; its best single model is 92.8%".

### 16. Minor: own date arithmetic has no calc mark
- **Location:** Verdict: "public seven months earlier".
- **Fix:** Add `<!--calc-->` before the clause's full stop.

### 17. Minor: the He et al. condition is not named
- **Location:** M03 body: "raised visual-only LRS2 WER from 61.60% to 73.00%".
- **Evidence:** These are greedy-decoding values (Table 2). With an LM the change is 55.00 → 61.50. LRS3 shows the same direction (76.80 → 88.00).
- **Fix:** Add "greedy decoding".

### 18. Minor: "share the design" overstates the nine
- **Location:** Verdict ("generated training faces (M03) follow 9 earlier systems") and M03 verdict line ("9 earlier systems share the design").
- **Evidence:** Only 5 of the 9 generate lip or face video; 3 generate features for audio-visual recognition, and 1 re-renders real clips.
- **Fix:** Write "train on generated visual input"; name 5 for generated faces.

### 19. Minor: Appendix wording and a missing denominator
- **Location:** Appendix, M03: "9 prior included (...); 1 included as trained and tested on LRW".
- **Evidence:** The clause reads as a tenth inclusion. The total number of main-text matches decided is not given: 9 included, 6 named exclusions and 27 tool mentions in the audit.
- **Fix:** Write "of the 9, 1 trains and tests on LRW", and give the total number of matches decided.

### 20. Minor: process notes in JSON
- **Location:**
  - extra.json and <slug>.json `verification_status.baseline_value`: "that paper has no source text in the collection".
  - notes.json a1 and the M03 audit `read_fulltext_<slug>` give AudioVSR the role "prior" next to "timing: concurrent".
- **Fix:** Replace the first with "value as reported in the target's Table I". Give AudioVSR a role that does not say prior.

### 21. Minor: padding near the cap
- **Location:** Body (about 6,940 characters).
- **Evidence:**
  - The SyncVSR pair is restated five times in the prose: Verdict, M03 State of the art, M02 State of the art, M02 body, claims bullet 1.
  - Two sentences restate the method: "LipGen animates nearly 100,000 still faces with LRW audio (§II-A, §III-A)" and "LipGen maps each word to an unordered set ... (TAFM ...)".
  - The AudioVSR sentence carries no number.
  - The 1.3%-versus-1.6% point adds little.
- **Fix:** Cut about 600-900 characters there. This also makes room for findings 1, 3 and 4.

### 22. Minor: M13 generation cost
- **Location:** Table row M13: "generation cost not given", verdict `standard`.
- **Evidence:** The paper does not state the cost of 400,000 diffusion clips (u7), so the cell describes a gap in the paper while the verdict says the slot matches the field.
- **Fix:** Either `not_reported`, or drop "not given" from the cell.

## Summary of required fixes, by impact
1. Correct the viseme absence claim and name Sahrawat 2020, Fenghour 2020 and Peymanfard 2021 (finding 1).
2. Clean the M02 population and recount (finding 2).
3. Add the λ-on-test finding that undoes the 0.4-point lead and the TAFM gain (finding 3).
4. Qualify the Table II 1.3-point credit (finding 4) and the "undefined" wording (finding 5).
5. Make the state-of-the-art cells condition-explicit (finding 6). Fix "from LRW data alone" and add "level with Ma et al. single" to the standing (finding 9).
6. Fill claims.md (finding 10).
