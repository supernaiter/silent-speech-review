Evaluator: a language model separate from the writer

# Evaluation: combining-multiple-views-for-visual-speech-recognition

Sources checked: target text (wiki arxiv-1710.07168, arXiv v2; the AVSP alias isca-zimmermann17_avsp holds the proceedings text with the same Table 2 values, 83.1 and 83.3 both present), Petridis et al. 2017 (arxiv-1709.00443, Sec. 2, Tables 2, 3, 6, A2-A4, Sec. 4.1.2), Zimmermann et al. 2016 (arxiv-1710.07161, Sec. 4, Tables 1 and 3), Sepas-Moghaddam et al. 2021 (arxiv-2105.02802, Sec. 4.3, Table 3), the M05 audit, verdict.json, slots.json, linkedin.txt. DOIs checked against Crossref/doi.org and arXiv ids against the arXiv API.

## Findings

1. **major. M05 `ahead` rests on a deciding prior that was never read, and on a boundary drawn around the target.**
   Text: "The changed sensor component is ahead on design: none of 34 earlier lip-reading decoders that address camera views reported every combination of three or more simultaneous views (Appendix)." and "Verdict: ahead, by design, over 12 test speakers in one run".
   Evidence: the three prior decoders that fuse three or more views are Navarathna et al. 2013 (four car-cabin views), Lee et al. 2016 (five views) and the same group's 2016 paper (five views). The audit's read list (`read_fulltext_combining-...`) has neither Navarathna nor Lee; both are labelled `cited:` from descriptions only. Lee's design is corroborated by the read concurrent paper ("They just tested the combination of all 5 views", Sec. 2 of [4]), but Navarathna's is known only from the target's one-paragraph description (target Sec. 2), which says weights were tuned by "comparing ... the centre and the side views and the left and right views" — compatible with reporting view subsets. Navarathna is the only prior with four simultaneous views outside OuluVS2, so it is exactly the counterexample to hunt; rules.txt requires "the deciding priors read" for `ahead`. Separately, fusion of three or more simultaneous views, and of all five OuluVS2 views, was already published (2012-2016); what is new is the enumeration of every subset, an evaluation breadth shown once (one corpus, one run). writer_lessons: "A novel component shown once is 'standard'."
   Fix: read Navarathna et al. 2013 (Computer Speech & Language 27(4)) at its results tables. If it reports no three-view subsets, keep `ahead` but say it plainly as a first exhaustive comparison: "fusion of three or more views was not new (four views in 2012 [8], five in 2016 [2] [7]); the first complete sweep of all 26 subsets is", and state in the Appendix that Navarathna was read. If it cannot be read, downgrade M05 to `standard` (and adjust verdict.json position, slots M05, `short`, linkedin.txt).

2. **minor. The "best figure" is not the best figure.**
   Text (Verdict, also verdict.json `standing.paper`, `short`, linkedin.txt): "At publication its best figure, 83.1% ... with the frontal, 30° and 60° views fused (Table 2)"; M05: "fusion lifts the best single view from 75.6% to 83.1% (Table 2)".
   Evidence: Table 2, row 0°+30°+60°+90°, Rec column: sentence correctness 83.3, the highest value in the table; the paper's own Sec. 1 gives "up to 83% for the combination of the frontal, 30°, 60° and 90° side views" (the abstract names the three-view set). The review itself quotes 83.3% in the claims section.
   Fix: either use 83.3% (four views) as the best figure, with "13.5 points" below 96.8% <!--calc-->, or call 83.1% "the abstract's headline" rather than "best". Same change in `short`, `standing.paper` and linkedin.txt.

3. **minor. Standing is metric-mismatched and the body does not say so.**
   Text: "was below the best earlier results on those speakers, 86.4% from one view at test without external data [2] and 94.1% with BBC pretraining [3], as tabulated in [4]".
   Evidence: attributions are correct. Table 3 of [4] lists "CNN + LSTM, Cross-view Training * [19] ... 86.4" at 90° and "CNN pretrained on BBC dataset + DA + LSTM** [8] 94.1" (frontal), caption: "All works follow the established evaluation protocol where 40 subjects are used for training and validation and 12 for testing"; both are ACCV 2016 workshop papers (prior). The 40/12 split and test speakers therefore match. The metric does not: [4] reports 10-way classification accuracy, while the target decodes word sequences with silence allowed and says "we do not perform a simple 10-class classification" (Sec. 4.2.2). Table 3 of [4] itself enters this group's single views as 74.1/76.8/68.7/63.7/63.1, which are the word-correctness means of [7] (Table 1 of arxiv-1710.07161), not sentence correctness, so the concurrent table is not metric-matched either. verdict.json `standing.basis` states the difference; the body does not.
   Fix: add one clause to the first Verdict sentence, e.g. "(sentence correctness of word-sequence decoding against their closed-set classification accuracy; the gap to 94.1% exceeds any plausible metric effect)".

4. **minor. `standing.basis` misstates the later comparator's split.**
   Text (verdict.json): "Same 12 test speakers and 40/12 split on every side".
   Evidence: Sepas-Moghaddam et al. use "12 specified subjects for testing, 12 subjects for validation, and the remaining ones for training" (Sec. 4.3), i.e. 28 training speakers, with a 4-layer CNN "pretrained on the OuluVS2" from [22].
   Fix: "Same 12 test speakers on every side; 40 training and validation speakers in the target and [2] [3] [4], 28 training and 12 validation in [5]."

5. **minor. M06 "lower on word accuracy" contradicts the review's own finding.**
   Text: "on the best pair, frontal plus 30°, it is level (79.4% and 80.0% against 79.2%) and lower on word accuracy."
   Evidence: the Feat word-accuracy value 82.9 is the one the review shows to be swapped: the earlier paper's Table 3 gives 0°+30° SC 79.2, WC 82.9, WA 80.9. With WA 80.9, decision fusion (79.9 Grid, 80.8 Rec) is level, not lower.
   Fix: delete "and lower on word accuracy", or write "level on word accuracy once the swapped feature-fusion columns are restored (80.9% in [7])".

6. **minor. Fusion-level counts sum to eight over seven decoders without explanation.**
   Text (M06 and Appendix): "of the seven earlier decoders that fuse views, three concatenate features, two use multi-stream HMMs with stream weights, two rebuild 3D lip shape from two cameras and one trains a joint network".
   Evidence: 3 + 2 + 2 + 1 = 8 <!--calc-->; presumably Hueber et al. 2009 [10] is counted under both concatenation and multi-stream HMM (its reference note: "feature fusion compared with multi-stream HMMs").
   Fix: "(one decoder [10] tests both)".

7. **minor. A known two-view prior is missing from the population.**
   Evidence: Petridis et al. 2017 (read by the review) names "only three works which have attempted multi-view lipreading", the first being Lucey and Potamianos, "Lipreading using profile versus frontal views", IEEE MMSP 2006, pp. 24-28, which "concatenated discrete cosine transform features extracted from frontal and profile views and fed them to a Hidden Markov Model" (Sec. 2 of [4]). It is not among the 34 priors or the excluded list.
   Fix: add it as a prior two-view feature-concatenation decoder described through [4] (population 35; two views 5; concatenation 4; one view 27 of 35), or record an explicit exclusion reason. The verdicts do not change.

## Checked and correct

- Word accuracy > word correctness in 31 of 62 Table 2 cells where both appear: confirmed (5 single-view Feat cells, 12 frontal-pair cells, 12 other pair cells, 20 three-view, 10 four-view, 3 five-view = 62; exceedances: 4 of 4 Feat pairs, Feat five-view, 15 of 20 three-view cells, all 10 four-view cells, five-view Rec; none in two-view decision-fusion cells; no ties). Eqs. 4-5 imply accuracy ≤ correctness per speaker and hence for the mean. The earlier paper's 0°+30° values (WA 81%, WC 83%, Sec. 4 of [7]) are correctly quoted. Optional sharpening of the question to the authors: the pattern (all four-view cells, no two-view decision-fusion cell) points to a column exchange in the three- to five-view rows as well as in the copied Feat cells.
- 2.5-6.7 and 10.7 points (decision vs feature fusion), 13.7 points (96.8 − 83.1), 32 points (91.2 − 59.2), 0.28 points per utterance (1/360) all recompute.
- 96.8% (Sepas-Moghaddam 2021, Table 3, 0°-45°-90°) and 95.6% (s.d. 0.5, Petridis Table 6) are correct; no higher later multi-view OuluVS2 phrase result found in the collection.
- Prior/concurrent/later labels: AVSP 2017 (2017-08-25); Petridis arXiv v1 2017-09-01 [concurrent]; Lee 2016 and Chung and Zisserman 2016 (ACCV 2016 workshops, Nov 2016) prior; Sepas-Moghaddam 2021 and Kumar 2018 later. Correct.
- DOIs and arXiv ids for refs 1-5, 7-17 match titles, venues and years (Crossref; 10.21437/Interspeech.2009-226 and 10.1145/3240508.3241911 resolve to the right pages).
- Format: English only; no pipeline words before the Appendix; body 6,864 characters by the checker (0 FAIL, 1 read-budget WARN); `short` has no slot codes; no M12 section.
- linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/combining-multiple-views-for-visual-speech-recognition and matches the review text, apart from the 83.1% "best" figure (finding 2) and the `ahead` wording (finding 1).

7 findings: 1 major, 6 minor.
