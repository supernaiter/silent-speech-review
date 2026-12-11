Evaluator: a language model separate from the writer

# Evaluation: UltraUNet (arxiv-2509.23225; IEEE JBHI 2026, doi:10.1109/JBHI.2026.3691369)

Date: 2026-12-11. Files evaluated: `<slug>.md`, `verdict.json`, `<slug>.slots.json`, `<slug>.json`, the four audits, `claims.md`, `notes.json`, `plan.json`, `extra.json`. No `linkedin.txt` exists in the work folder, so there was nothing to check there.

Sources checked: the target v1 text in the wiki (`papers/arxiv-2509.23225/source/text.txt`, arXiv v1, 27 Sep 2025, the only arXiv version); the accepted journal version, open access (CC BY-NC-ND 4.0) at https://ira.lib.polyu.edu.hk/bitstream/10397/119937/1/Myrgyyassov_UltraUNet_Real-Time_Ultrasound.pdf, retrieved 2026-12-11, sha256 453920f9da5d8fe5f49597433897ded79b85fd940d0e140eede0f4b04299cce2 (stored only in the evaluator's scratch area, not in the work folder); the wiki texts of Wrench and Balch-Tomes 2022, Zhu et al. 2019, IrisNet 2019, Csapó and Lulich 2015 and DUALCO-TRAIN 2026; Crossref for the JBHI, Sensors, USE-Net, DAFT-Net and Interspeech DOIs; the arXiv API for 2003.08808, 2509.23225 and 2608.17983.

Checks that passed: all Table 1, 2, 3 and 4 values quoted (0.855/0.993, 0.853/1.010, 0.852/0.994, ±0.008, 250/90 fps, 4.454M/31.036M, 59.090M, 3.380/2.729, 0.529 TaL1), the §4.3 dataset swap (2.682 is Table 7's MTID test), the IrisNet 5.93m parameter count, Zhu's "around 0.7mm (an estimated 2.79px)", Csapó and Lulich's "30–100 fps" and seven tracers, the DUALCO-TRAIN inter-rater ranges (MTID 1.802–2.225 px, UXTD 1.966–2.149 px) and its 2.412 px / 0.760 Dice averages, and the <!--calc--> ratio (1.802/0.017 ≈ 106). Chronology labels are right: DUALCO-TRAIN (arXiv v1 2026-08-18) is [later] relative to 2025-09-27; no work falls in the ±6-month window. All DOIs match their titles, venues and years. `check_review.py`: 0 FAIL, 1 WARN (9 papers read besides the target). Body: 6,855 characters. No pipeline or banned wording before the Appendix or in the JSON fields. "No shared measure" is the right standing: no earlier or later paper reports on these MTID/UXTD splits and labels. DeepLabCut is correctly framed as the "closest comparable" in the standing, not as a matched prior.

## Findings

1. **Major: the review cites the journal article but judges arXiv v1, and the open journal version contradicts several of its positions.**
   - Text at fault: the header line gives the JBHI DOI first, and the reference says "Target; reviewed version arXiv v1". `extra.json` open_items says "The journal version was not compared with arXiv v1."
   - Evidence: the accepted JBHI version is open access (PolyU repository, above). It adds the following:
     - (a) "All images were annotated by two trained annotators under the supervision of an experienced sonographer … All annotations were manually reviewed" (Sec. III-A).
     - (b) Table IX, an architecture ablation that removes SE blocks, Group Normalization, summation skips and the reduced channel widths. Cross-dataset MSD goes from 2.682/4.911 (full model) to 3.688/6.661 without SE, with FPS of 290/270/220/100 against 250.
     - (c) Pairwise Wilcoxon signed-rank tests with Holm correction against UNet, Attention UNet and ResNet-50 FCN in both cross-dataset experiments.
     - (d) End-to-end pipeline speed of "181 ± 5 FPS over a 30-second continuous" run.
     - (e) An extra wUNet baseline.
   - As a result, these statements are false for the cited version:
     - "No ablation isolates SE, Group Normalization or summation skips" (M06)
     - "one annotation pass" (Verdict) and "One manual annotation" (M11 table cell)
     - "its ranking rests on three-run means without spread" (Verdict)
     - "How many people annotated…?" and the question on per-dataset spread
     - the M06 item under "What the field needs next"
   - Rules.txt requires the version check first and the target article itself.
   - Fix: rebuild notes from the accepted version and keep v1 numbers only for the standing at first public. Rewrite the sentences above:
     - M06: credit the ablation and note that it runs on the augmentation pipeline without histogram matching, with no repeated runs.
     - M11: two annotators plus review, but still no agreement measure.
     - Note the journal's internal inconsistency: its Wilcoxon paragraph labels "Experiment 1 (train: UXTD)", while Sec. IV-B defines Experiment 1 as train MTID. It also reports significant gains over ResNet-50 FCN in an experiment where FCN has the better average MSD.
     - M13: add the 181 ± 5 FPS end-to-end figure.

2. **Major: "one annotator" in `short` is unsupported even by v1.**
   - Text at fault (`short`): "one annotator, no agreement band".
   - Evidence: v1 §3.1 says only "All images were annotated under the supervision of a trained sonographer". The number of annotators is not stated. The journal version says two annotators.
   - Fix: "annotators' agreement never measured".

3. **Major: the DeepLabCut state-of-the-art line combines two different models.**
   - Text at fault (M06): "DeepLabCut keypoints (2022) reach 0.93 mm MSD on 25 unseen speakers … and run at 287 fps on a laptop RTX 2060 Max-Q at 320×240 input". The M06 and M13 table cells inherit this.
   - Evidence: Wrench and Balch-Tomes 2022 report the following:
     - Table 4: 0.93 mm is "DLC (ResNet50 conf 80%)".
     - Table 2: ResNet50 runs at 157 fps.
     - 287 fps is "DeepLabCut (MobNetV2_1.0)", whose MSD is 1.06 mm (Table 4).
   - Fix: "ResNet-50 keypoints reach 0.93 mm (at 157 fps); the MobileNetV2 variant runs at 287 fps with 1.06 mm". Keep the M13 comparison at 287 fps, but do not pair it with 0.93 mm.

4. **Major: the M06 and M13 state-of-the-art table cells are not results on the same task and condition.**
   - Text at fault: M06 cell "[[2]] (2022): 0.93 mm MSD, unseen speakers" and M13 cell "[[2]] (2022): 287 fps, laptop GPU".
   - Evidence:
     - The review's own M06 section says "neither gap can be stated on matched terms".
     - The standing is "no shared measure".
     - DeepLabCut uses mm on 320×240 keypoint splines with other test frames and labellers. UltraUNet uses px on 224×224 masks.
     - The speed figures come from different GPUs, input sizes, models and batching.
   - The rule (review-format and SKILL checklist) is that a state-of-the-art cell must be a result on the same task and condition, otherwise "–".
   - Fix: set both cells to "–" and keep DeepLabCut in the prose as the closest comparable. The M11 cell ("0.96 mm between two labellers") is a design benchmark on other data. Set it to "–" too, or reword it as a design ("inter-labeller band measured [2]") if the renderer allows.

5. **Major: the M11 "behind" in the Verdict rests on later work, and that comparison is not like-for-like.**
   - Text at fault (Verdict): "The reference (M11) is behind: one annotation pass with no agreement measure, while the group's own later inter-rater MSD on MTID, 1.802 to 2.225 px [4], is over 100 times the 0.017 px lead over U-Net". Also M11: "This undoes the Table 1 ranking … that paper warns a segmenter 'may have learned a contour preference' of the dominant annotator."
   - Evidence:
     - (a) The [later] label is correct, but a "behind" must rest on prior work. The Verdict sentence names none of the three priors.
     - (b) DUALCO-TRAIN measured inter-rater MSD on new 200-image test sets, using 50 images re-annotated by A2 and 15 by a sonographer. It also states that "the legacy MTID and UXTD annotations were produced by a different set of annotators than the ones used for our held-out test sets". So the band does not describe UltraUNet's test labels. The review's own open_items concede this, but the text says "on MTID" without the qualifier.
     - (c) A per-image inter-rater distance is not on the same scale as a difference of two models' means scored on the same labels. Label noise shared by all models does not by itself erase a paired difference. The in-paper fact already undoes the single-dataset ranking: the 0.017 px lead is smaller than the ±0.039/±0.053 spreads in Table 1.
     - (d) The quoted sentence describes DUALCO-TRAIN's own adapted model matching the inter-rater band ("consistent with the dominant annotation style in the training source"). It is not a warning about rankings.
   - Fix:
     - Rest the Verdict M11 sentence on the priors: Csapó and Lulich 2015 (seven tracers), Zhu et al. 2019 (three annotators), and Wrench and Balch-Tomes 2022 (two labellers, tracker error reported against the band).
     - Say that the yardstick is "best comparable work".
     - Undo the ranking with the in-paper spread.
     - Mention the later band only as context: "[later] new annotations of the same corpora by the same group differ by 1.8–2.2 px".
     - Mark the "over 100 times" comparison as an inference, or drop it, and drop or recontextualise the quote.

6. **Minor: the "7 of 12" CNN denominator leaves out trackers that the target itself cites.**
   - Text at fault (M06): "7 of 12 earlier ultrasound tongue trackers were CNNs, 4 predicting a mask and 3 keypoints". M13: "6 of 12 measured an analysis rate".
   - Evidence: the 7 CNNs check out: BowNet, Transfer Learning 2019, Dense U-Net, IrisNet (mask), TongueNet, DeepLabCut 2022 and Balch-Tomes 2024 (keypoints), all from 2019 or later. The Appendix lists seven trackers from the target's reference list that are outside the collection (DAFT-Net 2024, Karimi 2019, Laporte and Ménard 2018, Xu 2016 ×2, Li 2005, Akgul 1998) but leaves them out of every denominator. The writer lessons say to count cited studies even without a source text.
   - With them included:
     - CNN trackers: 8 of 19 (DAFT-Net is a U-Net with dual attention; all 8 are from 2019 or later).
     - Measured rate: 7 of 19, since DAFT-Net reports 29 FPS on 96×96 per target §2.2.
     - At 27 fps or more on a GPU: 6.
   - Fix: give both counts, or justify the narrower denominator in the Appendix. Better still, say "all 8 trackers since 2019 are CNNs", which is the real usual approach at the target's date. The verdicts do not change.

7. **Minor: the size of the unseen corpora is misstated.**
   - Text at fault (M12): "7 unseen corpora of 100–120 images in three languages (§3.1.3)".
   - Evidence: §3.1.3 says "six additional datasets, each having 100-120 annotated images". The seventh unseen set in each experiment is the other source corpus: UXTD (2,116 images) or MTID (1,611 images).
   - Fix: "7 unseen corpora (six of 100–120 images plus the other source corpus)".

8. **Minor: the M12 section and Verdict do not name the conclusion they undo, and "without spread" is the ritual point.**
   - Text at fault (Verdict): "its ranking rests on three-run means without spread". M12: "results are mixed: in Experiment 1 ResNet-50 FCN has the better average MSD".
   - Evidence: v1 §4.2 says UltraUNet "demonstrated superior average performance compared to other models in terms of contour precision (MSD)", and §5.2 says it "consistently outperforms or matches". Table 3 contradicts both (FCN 2.729 against 3.380). The authors themselves concede earlier in §4.2 that FCN is better on MSD in Experiment 1, and that should be credited. Rule 10 says M12 is raised only when it undoes a named conclusion. The journal version also adds Wilcoxon tests (finding 1). "The widest one-source test in this line of work" is a superlative without an Appendix reference in the same sentence.
   - Fix: quote the §4.2 and §5.2 claims, credit the authors' own concession, and drop "without spread". Write "the widest one-source test among the 12 earlier trackers (Appendix)".

9. **Minor: the comparison with recording frame rates is incomplete, and the journal's end-to-end figure is missing.**
   - Text at fault (M13): "Both rates exceed the 30–100 fps of ultrasound recordings [9]: headroom, not a new capability."
   - Evidence: Wrench and Balch-Tomes 2022 §3.1.2 give the UXTD and UltraSuite recordings, which UltraUNet uses, as 121 fps. Their discussion says DeepLabCut runs "faster … than real time even with ultrasound frame rates of 119 fps". The journal version reports 181 ± 5 FPS for the full pipeline.
   - Fix: "typical 30–100 fps [9], up to about 120 fps in UltraSuite [2]". Add the 181 ± 5 FPS end-to-end figure. The "standard" verdict stands.

10. **Minor: the "behind" rule asks for the yardstick to be named and for typicality to be acknowledged.**
    - Text at fault (M11): "M11 is behind: three earlier studies measure human agreement …". The usual approach says "6 of 12 … as this paper does".
    - Evidence: SKILL.md requires the text to say whether the yardstick is "best comparable work" or "typical of the field". Here the paper is typical of the field (6 of 12) and behind the best comparable work.
    - Fix: add "against the best comparable work; half the field also scores against one reference".

11. **Minor: the authors' own concession on accuracy should be credited.**
    - Text at fault (Verdict, M06): "its gain is compute, not accuracy".
    - Evidence: the journal version says it itself: "its primary advantage over UNet remains its 2.78× inference speed improvement (250 FPS) at comparable segmentation accuracy" (Sec. IV-B).
    - Fix: credit this to the authors with its location.

12. **Minor: the title of reference 4 does not match arXiv.**
    - Text at fault: "DUALCO-TRAIN: Cross-Dataset Ultrasound Tongue Segmentation under Extreme Data Scarcity."
    - Evidence: the arXiv API gives the title as "Dual Co-Train: Cross-Dataset Ultrasound Tongue Segmentation Under Extreme Data Scarcity" (2608.17983v1, 2026-08-18).
    - Fix: use the arXiv title in refs.json and the .bib.

Count: 12 findings (5 major, 7 minor).
