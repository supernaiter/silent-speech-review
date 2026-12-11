Evaluator: a language model separate from the writer

Target: arXiv:2609.29820v1 (24 Sep 2026), wiki pid arxiv-2609-29820-strictimg (source text checked; sha256 8c5c8774… is shared by the four target folders, and arXiv lists one version only, so the folder titled "A Transparent Baseline…" is the same file, not a different version). Files evaluated: the review .md, verdict.json, slots.json, the review .json, the two audits, claims.md, notes.json, and linkedin.txt. Comparators checked: Elwasify et al. 2026 (wiki pmc-13039726-imdl, PMC XML dates), Sarmiento et al. 2021 (wiki pmc-8512781-vowels), Jolly et al. 2019 (arXiv:1911.12152, fetched), arXiv:2610.20954 and arXiv:2511.13739 (abstract pages, checked for later work on the same recordings: neither uses them). DOIs checked: all five journal/conference DOIs match title, authors, venue and year; arXiv:2609.29820 matches title and authors.

## Findings

1. **major: the concurrent "grouped folds" result is quoted as subject grouping, and it is not.**
   Text at fault (M12 section): "On the same recordings a transformer fell from 94.14% under a random split to 43.39% under grouped folds [[4]] [concurrent], which supports the paper's premise." linkedin.txt: "A concurrent study on the same data saw a transformer fall from 94% to 43% once subjects were grouped."
   Evidence: Elwasify et al., Strategy 2: "ten-fold cross-validation is performed using sample-level grouping … However, subject leakage persists as subjects distribute across all folds"; Sec. 4.2 calls it the case "when temporal leakage is eliminated". The writer's own notes entry c3 records "GroupKFold with subjects spread across folds". The 43.39% therefore measures removal of window/temporal leakage, not subject leakage, so it does not support the target's subject-independence premise as stated, and the LinkedIn sentence is factually wrong.
   Fix: say "fell from 94.14% under a random split to 43.39% when windows were grouped so that no sample is shared across folds (subjects still in both sets) and to 28.41% under leave-one-subject-out even after calibration on 20% of each test subject's data [4] [concurrent]". In linkedin.txt: "…saw a transformer fall from 94% to 28% when tested on held-out people, even with some calibration data from each one." (28.41% is in Elwasify Table 8/9, "NetTraST … 28.41% ± 4.89"; it needs a notes entry.)

2. **major: concurrent evidence on subject identity is missed, and it contradicts the target's re-indexing.**
   Text at fault: "Subject identity. … subject-wise grouping depends on this alignment, which the paper does not check (§II-C)." and the Verdict clause "subject identity across the class directories rests on an unchecked re-indexing".
   Evidence: Elwasify et al. (Dataset section) read the same folders as "EEG recordings from 25 participants; … The Characters subset includes recordings from 23 participants (excluding subject IDs 23 and 24), the Digits subset includes 23 participants (excluding subject IDs 2 and 18) … subject ID 15 contains recordings for only 29 classes and is therefore excluded. Consequently, 20 participants have complete recordings across all 30 classes". So the only other subject-wise study on these recordings treats folder IDs as person IDs, while the target (§II-C) shifts the digit indices to close the gaps. Under the target's shift, digit folders 3–17 and 19–24 are assigned to different people than under Elwasify's reading <!--calc-->; at most one reading is right, and a wrong one places one person's digit trials and another category's trials in different folds, i.e. subject leakage inside "subject-wise" folds. The 29-class subject also conflicts with the target's "690 (23 × 30)" and "without removing or modifying any trials".
   Fix: in "Where the claims outrun the evidence", replace "which the paper does not check" with: "The concurrent study on the same recordings reads the folder numbers as person identities, counts 25 people and only 20 with all 30 classes, one of them (ID 15) missing a class [4]; the target's shift of the digit indices (§II-C) assigns most digit folders to different people. One of the two readings mislabels subjects, and under the wrong one the subject-wise folds leak." Add a question: "How does the 690-recording count reconcile with a subject that has 29 classes [4]?" Add notes entries for the quoted passage.

3. **major: the 11-point gain is credited to the features while the two pipelines also differ in filtering.**
   Text at fault: Verdict "the features, where log band power beats statistical features by 11 points under identical folds"; M06 "The 49.03% against 37.97% comparison is label-matched: same subjects, folds, voting and classifier (Table I)".
   Evidence: §II-D: the Kumar pipeline applies only a 5-point moving average; §II-E: the spectral pipeline applies a 50 Hz notch and a 0.5–60 Hz Butterworth band-pass before features. Drift and line noise enter directly into the statistical features "sum" and "signal energy" (§II-D), so the comparison changes preprocessing and features together. The authors' conclusion (§V, notes t24) that "frequency-domain representations offer more robust and transferable information" is the conclusion this confound weakens; the review endorses it instead.
   Fix: M06: "Same subjects, folds, voting and classifier (Table I), but not the same filtering: only the spectral pipeline is notch- and band-pass-filtered (§II-D, §II-E), so the 11 points belong to preprocessing plus features, not to features alone." Verdict: "…the features plus filtering, which together beat…". Add to "What the field needs next" (M06): statistical features computed on the band-passed signal.

4. **minor: the prior population is thinner than the dataset's literature, and the table renders a contradictory count.**
   Text at fault: "(2 of 2, Appendix)" for both components; table cells "Band-filtered windows into a CNN-LSTM (2 of 2 prior on the dataset) (0)" and "Pooled train/test split with no held-out subjects (2 of 2 prior on the dataset) (0)".
   Evidence: at least four earlier decoders on these recordings exist outside the population: the dataset paper [2], ThoughtViz 2018, Gallo and Corchs 2024 [3] (all cited by the target) and Jolly et al. 2019 (arXiv:1911.12152, §IV: "If it is not specified, we reserve 25% of data for testing", ThoughtViz split; random forest and GRU encoders); the M12 audit itself lists Kumar and Scheme 2021 (ICASSP) as cited by a prior. Jolly 2019 is a pooled-split decoder, so the M12 usual design gets stronger (3 of 3 read), but the M06 "usual approach = CNN-LSTM" does not hold once the random forest [2], CNN (ThoughtViz), GRU (Jolly) and transformer [3] decoders are counted. Separately, slots.json sets `matched: 0` while naming the usual design as 2 of 2, so the rendered "(0)" contradicts the cell text.
   Fix: set `matched: 2` (or 3 with Jolly) for M12; for M06 rephrase the usual approach as "no common design; deep networks on filtered windows (CNN-LSTM, CNN, transformer) after the dataset paper's statistical features with a random forest", with the count over the enlarged set, and set `matched` consistent with it; list Jolly 2019 and Kumar and Scheme 2021 in the Appendix.

5. **minor: the band-ranking contrast compares different tasks.**
   Text at fault: "on held-out subjects alpha alone gives 46.67% (Table III), whereas under a pooled split alpha and theta contributed least [[5]]."
   Evidence: Tripathi 2022 ranks bands for ten-item classification within each category (notes p2, p3); the target ranks them for the three-category task. Split and task both change, so the contrast does not isolate the split.
   Fix: "…whereas for ten-item classification within each category under a pooled split alpha and theta contributed least [5]; task and split both differ."

6. **minor: inference stated as fact on normalization.**
   Text at fault: "so a new user must first supply unlabelled trials covering all classes."
   Evidence: §II-C defines µ and σ as "the subject-wise mean and standard deviation of the given feature" and does not say which windows enter them; the review's own Question 2 asks exactly this.
   Fix: "so a new user must first supply unlabelled recordings for these statistics, presumably covering all classes <!--calc-->." or drop "covering all classes".

7. **minor: `short` and the Verdict call the earlier scores "pooled-split" when their split is unknown.**
   Text at fault: verdict.json `short` "far below earlier pooled-split scores"; Verdict "moving this benchmark from pooled splits to subject-wise folds".
   Evidence: the 85.20% [2] and ~97% [3] are the scores the reader will compare against, and their split is unstated per the target (§I; the review's own open item says both are taken from the target). Only [5] and [6] are confirmed pooled.
   Fix: `short`: "far below earlier scores whose splits are unstated or pooled". Verdict: "from unstated or pooled splits to subject-wise folds".

8. **minor: LinkedIn overstates the alpha result.**
   Text at fault (linkedin.txt): "alpha power carries most of the signal".
   Evidence: alpha alone 46.67% vs full 49.03% (Table III); the authors say "a limited subset of frequency bands, particularly alpha and delta captured most of the discriminative structure" (§V).
   Fix: "alpha power alone reaches 46.67% against 49% for all five bands".

9. **minor: calibration amount wording.**
   Text at fault: "after fine-tuning on 20% of each test subject's trials [[4]]" (Verdict, M12, standing.today).
   Evidence: Elwasify §3.3: "a calibration phase is performed using 20% of the subject's data", with 20 subjects (19 for training); the unit is windowed data, not trials, and the LOSO set is 20 people, not 23.
   Fix: "after calibration on 20% of each test subject's data, over 20 subjects [4]".

## Checks that passed
- Standing: "first of its kind" is supported at first public: no earlier subject-held-out result on these recordings was found (Jolly 2019 and ThoughtViz use dataset/pooled splits; arXiv:2610.20954 and 2511.13739 use other corpora). Elwasify et al. (epub 30 Mar 2026, received 20 May 2025, no preprint found) is 5.8 months before 24 Sep 2026 and correctly [concurrent]. No `ahead` or `behind` verdicts to test.
- Numbers checked against the source: 49.03 ± 4.18, 37.97 ± 3.79, p = 0.018, 46.67, 52.83, 85.20, ~97%, 14 channels, 200 trees, 1 s windows, 0–24/0–22 indices, 690 recordings; 78.86% (Elwasify Table 8/9); 50.08% inter-subject on five vowels with 15 subjects (Sarmiento §4.3). 11.06 points / 29% relative is correct and marked <!--calc-->.
- Authors' own caveats (occipital involvement, closed-eyes alpha, minimal artifact removal, no significant difference among band sets) are credited to them.
- Format: English only; body 6,834 characters before the Appendix; no pipeline words before the Appendix; `short` has no slot codes; no M12 seed ritual; State-of-the-art cells are "–" throughout, which is right since no matched result exists; References and DOIs correct (Kumar et al. issued online 2017, issue 2018, given as 2018 with vol. 22(1) 185–199, acceptable).

Findings: 9 (3 major, 6 minor).
