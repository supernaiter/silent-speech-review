Evaluator: a language model separate from the writer

# Evaluation: speech-decoding-from-eeg-signals (wiki pid ijacsa-160485-eeg-decode)

Work dir: /home/user/lw/speech-decoding-from-eeg-signals/ (local fallback). Target source: wiki `source/sc_text.txt` (thesai.org version of record, IJACSA 16(4), sha256 7f1c9cd5...), the same article the review cites. Gate run here: check_review.py 0 FAIL, 0 WARN, body 6,802 characters.

Checked and correct (no finding): the Table III values (CNN-LSTM windows 0.92/0.92/0.93, +delta 0.92/0.93/0.94; XGBoost 0.52->0.77, 0.19->0.76, 0.49->0.76); the delta effect on the CNN-LSTM of at most 0.01 F1; the confusion-matrix counts 689 (digit 0) and 700 ("tiger"); the 75% window overlap (24 of 32 samples); the § II.A claims of transfer learning, data enhancement and real-time operation; the authors' own caveats (still participants, 50+ participants, § IV.F) are credited to them. The four band edges and the delta finding match Tripathi 2022 Sec. III.A and Sec. IV exactly (delta < 4 Hz, theta 4-7, alpha 7-15, beta 15-31; "the low frequency δ band contains the most information"); Tripathi is absent from the target's reference list. Tripathi's delta-alone accuracies 0.8433/0.8511/0.8396 (Tables I-III) are right. The M12 premise holds: Table II gives 230 recordings per category (23 x 10) and § III.B resizes each sample to 1280 points, i.e. one 10 s recording per class per participant at 128 Hz. Park and Lee (split before segmentation, 73.09%, six classes) and Panachakel and Ganesan (augmentation only on training data) match their texts. The 3-of-6 count is arithmetically right on the stated population. All nine DOIs and both arXiv ids match their titles, years and venues; NetTraST (IJCNN, 2024-06-30) is correctly prior; Elwasify (2026-03-30) and Trier (arXiv v1 2026-09-24) are correctly [later].

## Findings

1. **Major. The standing omits the paper's own objects accuracy, which is level with the prior best.**
   Text at fault (Verdict, sentence 1; `standing.basis`): "the paper's own accuracy curves level off near 90% (digits) and 92% (characters) (§ IV.B, § IV.C)" and "stood below the best earlier accuracy ... 97.2%, 97.3% and 96.6% for NetTraST".
   Evidence: § IV.D, same figure series: "By the end of training, the model achieves an impressive accuracy of around 97%" for objects. 97% is at or above NetTraST's 96.6% on objects, and the objects macro F1 (0.94) is within 3 points of it; on balanced 10-class data macro F1 and accuracy are close (Elwasify et al. report balanced accuracy tracking accuracy within 0.3 points). The review quotes the two curves that support "below" and drops the third that does not. The curves are also not clearly test or validation figures (§ IV.C: "achieving an accuracy of around 92% by the end of training" follows a sentence about the training curve), so they are weak evidence either way.
   Fix: either cite all three curve values (about 90%, 92% and 97%) and write "below the best on digits and characters, level with it on objects, on a different measure", or drop the curve clause and rest the standing on F1 vs accuracy with the mismatch stated. Mirror in `standing.at_publication`/`basis`, `short` ("0.92-0.94 F1 vs 96.6-97.3% accuracy" is fine; "Below the best" should become "Below the best on two of three categories" or similar).

2. **Major. The prior best rests on a paper the review did not read, reported second-hand, with its split unknown.**
   Text at fault: Verdict "97.2%, 97.3% and 96.6% for NetTraST [3] [4]"; M06 State of the art "NetTraST (2024), 97.3%, 97.2% and 96.6% accuracy ... [3]"; table M06 SOTA cell "[3] (2024): 97.3/97.2/96.6%".
   Evidence: Gallo and Corchs has no source text in the collection (`verification_status.open_items`; M06 audit `read_fulltext` has no Gallo entry); the numbers come from Elwasify et al. Sec. 2 / Table 12, which also re-ran NetTraST under its own 90:10 random split of overlapping windows and got 94.14% on the 30-class task, with 43.39% once windows were non-overlapping. Rules: "Do not rest a verdict on a paper you have not read"; SOTA lines must state the deciding conditions. Against the best read prior on the same tasks (Tripathi 2022: 85.93/87.27/87.51%; Kumar and Scheme 2021 CNN+LSTM+MV 85.1/90.1/89.4% via Tripathi Table IV), the paper's 0.92-0.94 F1 would sit above, so the whole "below" standing depends on the unread paper.
   Fix: read NetTraST (IEEE Xplore abstract/PDF or any open copy) to confirm the 10-class per-category values and their split; until then say in the body "as reported by Elwasify et al. [4], random split of overlapping windows" and name the condition in the SOTA cell. If the protocol cannot be confirmed, `at_publication` should be "no shared measure" with the read priors and NetTraST given as context.

3. **Major. The 67.03% comparator is misdescribed as a 30-class accuracy.**
   Text at fault (Verdict last sentence; `position`): "than Kumar et al.'s 67.03%, a 30-class two-level accuracy (§ IV.F)".
   Evidence: 67.03% is the mean of Kumar et al.'s per-category fine-level random-forest accuracies 66.9% (characters), 68.5% (digits), 65.7% (objects) (Tripathi Table IV; Elwasify Sec. 2): (66.9 + 68.5 + 65.7) / 3 = 67.03 <!--calc-->. Fine-level classification is within a category (target § II: "identifies the class within the category"), i.e. the same ten-class tasks the paper scores. The target's own phrase "30 classes" means 30 classes over three 10-class problems. The real mismatch is metric (accuracy vs macro F1) and split, not task size; the review's wording suggests a task mismatch that does not exist.
   Fix: "than Kumar et al.'s 67.03%, the mean of their three ten-class random-forest accuracies (§ IV.F), a comparison that ignores the 85-97% reported on the same tasks since 2021 and uses another metric and split".

4. **Minor. The windows are Kumar and Scheme's, not Tripathi's.**
   Text at fault: Verdict "a 1D-CNN-LSTM on band-filtered 32-sample, stride-8 windows ... is the uncited design of Tripathi 2022"; M06 "repeats Tripathi's windows, four band edges and delta finding".
   Evidence: Tripathi Sec. III.A: "As in [11], the EEG signals were divided into 250 ms duration (i.e. 32 samples) with a sliding increment of 64 ms (i.e. 8 samples)", [11] = Kumar and Scheme 2021; Elwasify also uses this windowing "to maintain consistency with prior work". The band edges, single-band CNN-LSTM design and delta finding are Tripathi's (confirmed). The M06 evidence paragraph already says "the windows of Kumar and Scheme", so the Verdict and Usual-approach line contradict it.
   Fix: "repeats Kumar and Scheme's windows and Tripathi's four band edges, band-wise CNN-LSTM and delta finding".

5. **Minor. M12 state of the art cites a different task and misses the relevant later evidence on the same recordings.**
   Text at fault: M12 "**State of the art:** ... 49.03% trial-wise accuracy on the coarse three-class task, chance 33%"; table M12 SOTA cell "[8] (2026): 49.03%, 3 coarse classes, held-out subjects"; `standing.today` second clause.
   Evidence: format rule 4 (SOTA cells only for the same task and condition, else "–"); the target's task is ten-class per category. Elwasify et al. [4], already cited and read, report on these recordings 95.25% (30 classes) with non-overlapping windows assigned to separate folds (Strategy 2) and 78.86% (30 classes) with the test subject held out after 20% calibration from that subject (Strategy 3), and show NetTraST falling from 94.14% to 43.39% and 28.41%. That is direct evidence for the review's leakage argument ("a random split puts the neighbours of every test window in training") and a better "today" anchor than a 3-class score.
   Fix: put "–" in the M12 SOTA cell (or state the 30-class condition explicitly), and add one sentence citing [4]'s non-overlapping and LOSO-with-calibration results as the measured size of the overlap effect on this dataset. Keep "no ten-class score with recordings or subjects held out" only if worded as ten-class per category without calibration.

6. **Minor. The test fraction is inferable and can sharpen M12.**
   Text at fault: "neither split ratio nor held-out unit is given".
   Evidence: 1280-sample recordings with 32-sample windows at stride 8 give 157 windows per recording, 3,611 per class; 689 correct digit-0 test windows imply at least 19% of windows tested, consistent with an 80:20 window split as in Tripathi <!--calc-->.
   Fix: keep "not stated" and add "the confusion counts imply roughly a fifth of the windows were tested<!--calc-->", which strengthens the window-level reading.

7. **Minor. Two of the three CNN+recurrent designs are taken from a one-word table entry.**
   Text at fault: M06 "a CNN followed by a recurrent layer, in 3 of 6 ... Jolly et al. (GRU)".
   Evidence: Tripathi Table IV lists Jolly et al. as "CNN,GRU" and Kumar and Scheme as "CNN+LSTM+MV"; neither source was read, and "CNN,GRU" does not state that the GRU follows the CNN. The count is correct on its own population but its design label is stronger than the evidence.
   Fix: write "CNN and recurrent layers (as Tripathi's Table IV lists them)" or read Jolly et al. for the order.

8. **Minor. An internal inconsistency in the paper is left unused.**
   Evidence: § IV.A says the CNN-LSTM "outperforms the XGBoost classifier consistently in precision, recall, F1-score, and accuracy", but Table III reports macro F1 only; the digits F1 (0.92) exceeds the ~90% accuracy curve (§ IV.B). Both bear on whether the headline numbers are test results.
   Fix: add one line to "Where the claims outrun the evidence" and, optionally, a question asking which split Table III and Figs. 7-12 use.

9. **Minor. Audit roles are swapped.**
   Text at fault: M06 audit `read_fulltext`: the target `ijacsa-160485-eeg-decode` is labelled role "prior" and Elwasify `doi-10.1038-s41598-026-39395-6` role "target".
   Fix: label the target entry "target" (or drop it) and Elwasify "sota"/"later".

Format: English only; no banned or pipeline words before the Appendix or in verdict/JSON values found; `short` has no slot codes; M12 section names the conclusions it undoes ("far more able to generalize", "certain to perform better"); body 6,802 characters by the checker.

Count: 9 findings (3 major, 6 minor).
