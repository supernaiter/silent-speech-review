# Evaluator: a language model separate from the writer

Review: Weng & Kitani, "Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading", BMVC 2019 (arXiv:1905.02540). Date: 2026-12-01.
Inputs checked: the review .md, claims.md, notes.json, extra.json, verdict.json, slots.json, the four audits; target text and rendered PDF p. 8-9 (Table 1, Table 2); full or targeted reading of arXiv 1903.09616, 1811.01194 (CVIU), 1810.06990 (v1, v2 and v6 from arXiv), the LRW paper (w2594690981-lrw), 1802.06424, 2406.12233, Cappelletta 2012, Shen 2010, Makkook 2007; Crossref for 9 DOIs; arXiv version histories of 1905.02540 and 1810.06990.
Gates as found: check_review 0 FAIL, 1 WARN (read budget); verify_quotes (run on a copy of notes.json) 58 found, 0 missing.

## Verified as correct (no action)

| Claim | Where checked | Result |
|---|---|---|
| Table 2 (e) 59.45, (f) 81.52, (h) 82.93, (j) 84.07, (c) 75.23, (d) 74.98 test; (f) 81.73 / (h) 82.17 val | rendered PDF p. 9, row labels and check-mark columns | correct; row (e) is grayscale I3D with no pre-training, (f)/(h) are Two-Round |
| 22.07, 2.55, 1.41, 0.44, 5.30, 1.07, 9.13 (inference) | arithmetic from Table 1/2 and SyncVSR Table 1 | correct |
| Table 1 lists [45] at 78.95 / 78.77 (the re-implementation); footnote 2 gives 83.0 and the skipped three-step training | PDF p. 8-9 | correct |
| Re-implementation: three 3D layers with 64, 64, 96 kernels (§3.1.2); original one layer of 64 3D kernels | target text l. 300; Stafylakis 2017 Sec. 3.1 | correct |
| Table 1 omits Petridis 2018 visual-only 82.0% although the target cites it as [31] (only for audio-visual fusion, §2) | 1802.06424 results table ("V (End-to-End) 82.0"); target l. 189 | correct, but it does not change the margin (82.0 < 84.07); see cut proposal |
| LRW paper: 3D VGG-M variants about 14 points behind 2D ("fall short ... by an average of around 14%"); EF-3 43.9%, MT-3 46.2% | w2594690981-lrw Sec. 3.1, 4.1 | correct (wording caveat in finding 12) |
| LRW-1000 D3D fully 3D DenseNet 78.0% vs 3D+2D 83.0% on LRW, and prior | arXiv 1810.06990 v1 (16 Oct 2018) already contains D3D and 78.0%; first public 2018-10 is before the 2018-11 cut-off | correct, prior |
| Cappelletta 2012, Shen 2010, Makkook 2007 use optical flow as the visual feature of their own recognisers | each source text (Sec. 4; Sec. 2.3; Sec. 5.5) | correct; the §1 sentence "no prior work has explored the use of optical flow for visual lipreading" fails |
| CVIU 84.33% = 100 - 15.67 (V16, no word boundaries, frames only, ResNet-18 front end); flow alone and frames+flow stacked as input channels gave no gain (Sec. 6.3, Table 4) | 1811.01194 Table 4, Table 6 | correct |
| SyncVSR 93.2 ± 0.1 on LRW without word boundaries (95.0 with), 157 h, mean of three seeds | 2406.12233 Table 1, Sec. 3 | number correct; conditions incomplete (finding 5) |
| DOIs: 10.1007/978-3-319-54184-6_6 (Chung & Zisserman, LNCS ACCV 2016, pp. 87-103), 10.1016/j.cviu.2018.10.003, 10.1109/FG.2019.8756582, 10.21437/Interspeech.2017-85, 10.21437/Interspeech.2024-432, 10.5220/0003731903220329, 10.1109/IPAS.2018.8708874, 10.1109/ICASSP.2018.8461326, 10.1109/ICASSP40776.2020.9053841 | Crossref | all resolve with matching titles and authors |
| Quotes "no prior work has explored the use of optical flow" (§1) and "with the two-round pre-training" (§7.2) | target text l. 120, l. 522 | exact |
| M03 verdict `standard` despite 0 of 173 priors using Kinetics | SKILL.md `ahead` rule (repetition required); published reviews use the same yardstick ("Verdict: standard; a new design, but one corpus and one run per split are not the repetition a stronger call needs"; "standard; ahead needs repetition across seeds, speakers or datasets, and there is none") | consistent; wording fix in finding 11 |

## Decisions requested by the caller

**Stafylakis et al. 2018 (CVIU): [concurrent] stands.** Crossref registers the DOI on 2018-11-01 (issue November 2018, no separate online date); arXiv v1 is 2018-11-03. The target's v1 is 2019-05-04 (arXiv history). At day level the CVIU paper is 6 months and 1-3 days earlier, at month level exactly 6 months; the SKILL window is stated in first-public months and the Appendix applies "prior before 2018-11" consistently, so [concurrent] is correct. If it had been prior, the target (84.07%) would have been 0.26 points (inference) below the best prior frames-only, no-boundary LRW result and the M12 position would have to say the state-of-the-art claim failed outright. As concurrent, it cannot be a missed citation, but the review may still say that the claim did not hold within the concurrent window (see finding 4).

**Weng 2019 (arXiv:1903.09616, 2019-03-22): a separate same-group study, not a version.** Different arXiv record, title and author list (single author vs. Weng & Kitani), RGB instead of grayscale input, 96x96 instead of 112x112 crop, Bi-GRU instead of Bi-LSTM back end, different numbers (82.07 vs 84.07), and the target does not cite it. It does, however, already contain the identical M03 recipe (ImageNet inflation of Inception-v1, then "a second round pre-training ... on Kinetics", l. 100-105) and the two-stream I3D with PWC-Net flow (l. 398-399). Labelled [concurrent] by date, which is right; findings 3 and 11 cover how the text describes it.

## Findings

### 1. must-fix: the §8 / combined "first" claim is reported as failing, but it survives
- Location: "Where the claims outrun the evidence", first bullet ('"First" claims (§1, §8): both fail on prior designs [2], [7]'); Verdict sentence 3.
- Evidence: §8 claims "the first word-level lipreading pipeline using the deep 3D CNNs (beyond three layers) and optical flow" (also §1, l. 123: "the first word-level lipreading pipeline with the use of deep 3D CNNs and optical flow"). This is a conjunction. [2] has deep 3D but no flow; [7]-[9] have flow but no deep 3D and are not word-level CNN pipelines. The Appendix numbers themselves show no prior with both (flow users are 2003-2012 HMM/feature systems; deep-3D priors are [2], [3]). What fails is §1 contribution (1) ("the first work which applies the deep 3D CNNs beyond three layers for word-level visual lipreading", refuted by [2] EF-3 on LRW) and the §1 sentence on optical flow (refuted by [7]-[9]).
- Fix: cite §1 contribution (1) and §1 l. 120 instead of §8; add that the combination itself had no prior (Appendix), with the concurrent [6] and same-group [10] as the only earlier flow-plus-CNN work on LRW. The M06 verdict stays `standard` (two-stream gain confounded with capacity, one dataset, no runs).

### 2. must-fix: M03 ImageNet absence and the table count are wrong
- Location: M03 Usual approach ("None of the 173 prior ... names ... ImageNet initialisation"); 13-components table M03 "(pattern match 173)"; slots.json M03 matched 173; Appendix M03 "ImageNet initialisation 0"; extra.json M03 note.
- Evidence: (a) Tian et al., "Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading" (arXiv:1701.04224, 2017-01; in the shared population as prior): "After the region is resized to 224x224 pixels, pre-trained VGG-16 [22] is the tool to extract the image features" (Sec. on video pre-processing). This is an ImageNet-pretrained visual front end on mouth crops; the regex missed it because "ImageNet" is not written next to "pre-trained". (b) Burton et al. 2018 [11] trains and compares decoders (CNN fine-tuned from ImageNet on TCD-TIMIT); it was excluded as a "survey" by title, while the LRW-1000 dataset paper was added on reading because it runs decoders. One inclusion rule must apply to both.
- Fix: state "Kinetics 0 of 173; ImageNet-pretrained front end 1 of 173 on reading [Tian 2017], plus [11] if included under the same rule as [3]"; M03 table count becomes the Kinetics-or-ImageNet complement (172 or 171 of 173, or 174 with [11] added), or present the column as "No Kinetics start, 173 of 173". The M03 position (Kinetics is new, ImageNet start is not) gets stronger, not weaker. Add Tian 2017 as a read prior (one passage is enough).

### 3. should-fix: the first author's preprint is described as "the same design" and its role is not stated
- Location: M06 paragraph ("the first author's preprint reported the same design at 82.07% [10]"); M03 paragraph ("The only earlier Kinetics use in lipreading is the first author's preprint [10] [concurrent]"); Appendix (no version decision).
- Evidence: see "Decisions" above: same front end and same two-round recipe, but RGB input, Bi-GRU back end, 96x96 crops (1903.09616 l. 394-399, Table 1).
- Fix: "the first author's earlier report (2019-03) of the same two-stream I3D and two-round recipe, with RGB input and a Bi-GRU back end, at 82.07% [10]"; in the Appendix, one clause: "[10] is a separate same-group study, not a version (different title, authors, input, back end, results)". In M03, the preprint also shows the pre-training effect a second time (scratch 57.45% vs pre-trained 77.52%, its Table 1), which is a second configuration on the same dataset, not the repetition the `ahead` rule needs; worth one clause if space allows.

### 4. should-fix: dating basis for [6] and the concurrent state of the art in M12
- Location: Appendix dating sentence; M12 paragraph.
- Evidence: Crossref 2018-11-01, arXiv 2018-11-03 vs target 2019-05-04; month-level window.
- Fix: in the Appendix, "[6] dated 2018-11 (Crossref, arXiv 2018-11-03)". In M12, one clause: "and the concurrent [6] reached 84.33% (inference) without word boundaries, so the claim did not hold even within the window". Not a missed citation, and not phrased as one.

### 5. should-fix: SyncVSR conditions are not like-for-like
- Location: M06 State of the art ("reaches 93.2% from frames alone (no word boundaries, mean of three seeds)"); M03 State of the art ("no external video pre-training"); Verdict last sentence ("uses neither flow nor external video pre-training").
- Evidence: 2406.12233 Sec. 2-3: training targets are quantized audio tokens from vq-wav2vec, a model pre-trained on external audio; 3D CNN + ResNet-18 + Transformer, 200 epochs, batch 384; result is a three-seed mean (± 0.1), the target a single unreported run count. Visual input only at test, and LRW only (157 h) for video, are correct.
- Fix: M06 line: "93.2% (no word boundaries, mean of three seeds), visual input at test but audio-token supervision in training". M03 line: "... with targets from a pre-trained audio quantiser (vq-wav2vec) and no external image or video pre-training". This matters for M03 because the slot is about external pre-training. Mark the 9.13-point gap as single run vs three-seed mean.

### 6. should-fix: authors' own credit to pre-training is presented as the reviewer's finding
- Location: M03 paragraph ("Pre-training is what makes depth work, a 22.07-point rise ..."); Verdict sentence 2 ("M03 carries the result").
- Evidence: the authors say it themselves: contribution (2) "we demonstrate that pre-training on the large-scale image and video dataset is important when training the deep 3D CNNs for lipreading" (§1); §7.2 "training a deep 3D CNN is much harder and can easily over-fit the LRW dataset, and thus the two-round pre-training is important"; §1 "the deep 3D CNNs with a large number of parameters will easily over-fit".
- Fix: "As the authors state (§1, §7.2), pre-training is what makes depth work ..."; keep the reviewer's own point, which is the confound (no shallow front end with the same external data, no ImageNet-only I3D row).

### 7. should-fix: the "flow versus grayscale" bullet is selective
- Location: "Where the claims outrun the evidence", last bullet.
- Evidence: the authors' "comparable" (§7.2) covers both pairs: (g) vs (b), flow trails grayscale by 1.54 points (77.23 vs 78.77); (h) vs (f), flow leads by 1.41. The signs flip, so "comparable" is a fair summary; quoting only the I3D pair implies flow is better.
- Fix: replace with "flow trails by 1.54 points with the shallow front end and leads by 1.41 with I3D (Table 2 g/b, h/f; inference), so no direction is shown; the checkpoint rule is not stated", or drop the bullet (saves about 200 characters).

### 8. should-fix: two-stream gain reported against the weaker single stream
- Location: M06 paragraph ("so the 2.55-point gain (inference)").
- Evidence: over the stronger single stream (h, flow I3D, 82.93) the gain is 1.14 points (inference); with the shallow front end (i) vs (b) it is 1.57.
- Fix: "1.14 to 2.55 points over the single streams (inference)".

### 9. should-fix: "pixel frames are the only input in 162 of 173" overstates the complement
- Location: M06 Usual approach; extra.json M06-flow usual_approach.design.
- Evidence: 162 is the complement of 11 flow mentions; many of those 162 prior systems use geometric, contour or DCT features, not pixel frames fed to a network.
- Fix: "162 of 173 prior decoders name no optical flow (complement, pattern match); 5 used flow on reading".

### 10. should-fix: process note in a JSON field
- Location: extra.json verification_status.paper_facts: "Table 2 configuration columns are checkmarks in the PDF layout; values per row are given in notes.json."
- Fix: drop the sentence or rewrite as a paper fact ("Table 2 gives configurations as check marks; the paper reports no run count, seed, optimiser, learning rate, epoch count or code link."). open_items are fine; once finding 4 is applied, drop the second open item.

### 11. should-fix: M03 verdict wording
- Location: M03 "Verdict: standard; one dataset, no run count."; Verdict sentence 3.
- Evidence: the published yardstick for a new but unrepeated design states both halves (see table above). The Kinetics step is new among 173 priors (Appendix), which the verdict line does not say.
- Fix: "Verdict: standard; Kinetics pre-training is new in lipreading (Appendix), but one dataset and no run count are not the repetition `ahead` needs."

### 12. minor: "fully 3D VGG-M variants"
- Location: M06 paragraph.
- Evidence: EF-3 is fully 3D; MT-3 has 2D conv1 towers and 3D convolutions from conv2 (LRW paper Sec. 3.1). Both have more than three 3D layers, which is the target's own criterion.
- Fix: "3D VGG-M variants (EF-3 fully 3D)".

### 13. minor: concurrent ImageNet count misses an LRW system
- Location: Appendix M03 "[Concurrent] 29: ... ImageNet initialisation 2 (used 2)".
- Evidence: cvf-zhang19-stfcsl (2019-10, LRW): "The model is pre- trained on ImageNet" (the line break defeats the regex); w2944749979-turkishcnn (2019-04) builds on ImageNet-trained AlexNet.
- Fix: re-read these two passages and update to 3-4.

### 14. minor: further prior optical-flow user and named precedents
- Location: Appendix M06 flow ("mention only 6").
- Evidence: Chitu & Rothkrantz 2011 (intech2011_avsr, prior hit): "We defined the set of features based on OFA and analyzed the performance of the lip reading system trained on our data corpus", which reads as own use, not a mention. The same chapter lists earlier OFA lipreading work (Mase & Pentland 1991; Iwano et al. 2001; Tamura et al. 2002; Yoshinaga et al. 2003). Shiraishi & Saitoh 2015 is the open item already noted.
- Fix: reclassify after reading the chapter's feature section (used 6, mention 5 if confirmed). No change to the position.

### 15. minor: wiki ids of [2]
- Location: refs.json chung2016lrw pid.
- Evidence: the paper also exists as doi-10.1007-978-3-319-54184-6_6 (the id the population uses).
- Fix: pid ["w2594690981-lrw", "doi-10.1007-978-3-319-54184-6_6"].

### 16. minor: "Late fusion"
- Location: M06 paragraph ("Late fusion helps").
- Evidence: §3.1.4: the two I3D feature sequences are concatenated before the Bi-LSTM, so it is feature-level fusion, not score fusion.
- Fix: "Feature-level fusion helps".

### 17. minor: "one run" in the table
- Location: 13-components table M12 and slots.json M12 choice ("LRW top-1, one run").
- Evidence: the paper does not state a run count; "one run" is an inference.
- Fix: "LRW top-1, no run count".

### 18. minor: read budget
- Location: extra.json papers_read_fulltext (13 besides the target; check_review counts 22 across reused audits).
- Evidence: most reads serve absence claims (flow priors, deep-3D priors, ImageNet prior). Martinez 2020 [14] is read only for an Appendix [later] value (85.3%) and an open item; it carries no position.
- Fix: optional. Drop [14] from the Appendix and references, or leave it; the WARN is otherwise due to reused tables.

### 19. minor: audit metadata
- Location: M06-flow and M03 audits read_fulltext: arxiv-1811.01194 and arxiv-1903.09616 have role "prior" with timing "concurrent".
- Fix: role "concurrent" (or "context") so the metadata matches the label.

## Character budget (body 6,995 / 7,000)

Additions from findings 1-9 and 11 come to about 600-700 characters. Proposed cuts (about 750):
- "Where the claims outrun" bullet 2 (Baseline) duplicates M12; shorten to "Baseline (Abstract): the 5.3-point gain is over a re-implementation; footnote 2 discloses 83.0%." (about -110).
- Bullet 1 after finding 1 becomes one short line pointing to M06 (about -40 net).
- Bullet 4 (flow vs grayscale): drop (finding 7) (about -200).
- M12: "Table 1 also omits the cited 82.0% of [12]." does not affect the margin; drop from the body and keep 82.0% only in the Appendix (about -45).
- Verdict: "(M06: two-stream 22-layer I3D on grayscale and optical flow)" and "(M03: ImageNet inflation, then Kinetics pre-training)" repeat the component sections and the table; shorten to "(M06, two-stream I3D with flow)" and "(M03, ImageNet then Kinetics pre-training)" (about -60).
- Appendix: remove [14] and its value if finding 18 is applied (about -40), and compress "Read in full" lists that repeat cited works within the same topic (about -150).
- "What the field needs next" M13 line is generic; drop it (about -60).

## Scores
- Procedure: 7/10. Ledger work, dating and source checks are careful; the ImageNet absence (regex miss, inconsistent inclusion of [11]) and the reading of the §8 claim are the real defects.
- Final text: 7/10. Numbers verified exactly against the rendered PDF; positions are clear. Needs the combined-claim correction, the SyncVSR conditions, and crediting the authors' own pre-training statement.
