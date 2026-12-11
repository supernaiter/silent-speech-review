Evaluator: a language model separate from the writer

# Evaluation: multi-task-corrupted-prediction-for-learning-robust-audio-visual-speech-representation (arxiv-2504.18539)

Checked against: the target text at papers/arxiv-2504.18539/source/text.txt (Tables 1-5, 10, 13, 14; Sec. 5.1-5.3; App. A.1-A.3, C.3, C.6, C.7); the later thesis papers/arxiv-2512.14083 (Table 6.1, 6.3); MoHAVE papers/arxiv-2502.10447 (Sec. 5.1, 5.3, Table 2); DualHyp papers/arxiv-2510.13281; the quoted passages of AV-HuBERT robust (arxiv-2201.01763), AV2vec (arxiv-2212.02782), MSRL (arxiv-2212.05301), Pachoud 2009; arXiv abstract pages (submission histories); Crossref for all six DOIs; the M03 audit JSON. Body before the Appendix: 6,898 characters.

## Findings

1. **Major. Standing "today" is wrong: a later same-protocol result beats 5.1%.**
   Text at fault: Verdict "no later system reports N-WER under this protocol, so 5.1% still stands"; component section "so no later N-WER result exists"; table cell M03 SOTA "[[1]] 5.1% N-WER"; Appendix "the first author's thesis repeats its tables"; verdict.json `standing.today` "5.1% ... no later N-WER result on this protocol"; audit `state_of_the_art` "no later result on this protocol"; linkedin.txt "no later system reports this measure".
   Evidence: the first author's dissertation (arXiv:2512.14083, submitted 2025-12-16, in the collection) does not only repeat the tables. Its Table 6.1 states "The experimental setup follows Table 3.1, using the object occlusion and noise for visual corruption" (Table 3.1 = the target's Table 1(a)) and reports new systems: MoHAVE decoder on the AV-HuBERT encoder without corrupted prediction, N-WER 5.0% (babble 8.9, speech 3.1, music 4.0, natural 3.7; C-WER 1.4), and CAV-MoHAVE (CAV2vec encoder + MoHAVE decoder) 4.9% (8.6/3.3/4.0/3.6; C-WER 1.5); CAV2vec is repeated at 5.1% with a 152M decoder against 681M for the MoHAVE rows. The thesis calls CAV-MoHAVE "the new state-of-the-art baseline".
   Consequence for M03: with the larger decoder, corrupted-prediction pre-training adds 0.1 point N-WER (5.0 to 4.9), is worse on speech noise (3.1 to 3.3) and on clean (1.4 to 1.5)<!--calc-->; a decoder change without any corrupted pre-training already beats CAV2vec's 5.1. This bears on the claim "the objective, not the augmentation, carries the gain" as a statement about the size of the gain at stronger capacity (the Table 14 control still holds at fixed decoder).
   Fix: standing today = "overtaken [later]: CAV-MoHAVE 4.9% N-WER on the same protocol (first author's thesis, 2025, Table 6.1; larger 681M MoE decoder, one run each), and the MoHAVE decoder alone reaches 5.0%". Add the thesis as a [later] reference; change Appendix "repeats its tables" to say it adds Table 6.1; update verdict.json `today`/`basis`, the M03 SOTA cell and slots.json `sota`, the audit `state_of_the_art`, `short` (drop nothing, but no implication of current best), and linkedin.txt "no later system reports this measure". Add one sentence in M03 that with the larger decoder corrupted prediction adds only 0.1 point. M03 stays `ahead` (by design at the target's time; later work does not change a prior-work judgment).

2. **Minor. MoHAVE (concurrent) uses the same metric name on a different protocol; the review should pre-empt the conflation.**
   Text at fault: standing `basis` names only DualHyp as a later near-miss.
   Evidence: MoHAVE (arXiv:2502.10447, v1 2025-02-11, within the ±6-month window, same group) reports "N-WER (Kim et al., 2024)" of 4.5% (LARGE) and 4.2% (with CMA) on LRS3 with MUSAN/LRS3 audio noise at -10 to 10 dB but clean video (Sec. 5.1, Table 2-3; no occlusion in its experiments). These numbers are lower than 5.1% but not comparable.
   Fix: in `basis` (and optionally the M03 SOTA line) add "[concurrent] MoHAVE reports 4.5% N-WER with clean video, a different condition".

3. **Minor. The strongest matched in-paper comparator is 5.8%, not 5.9%.**
   Text at fault: Verdict "a new best of 5.1% N-WER against 5.9% for AV-RelScore"; linkedin "against 5.9% for AV-RelScore".
   Evidence: Table 14, O/MS: AV-HuBERT and AV-data2vec uptrained on the same corrupted data both 5.8%. verdict.json `prior_best` names only AV-data2vec at 5.8 although AV-HuBERT ties.
   Fix: keep 5.9% as the best published-method rebuild but state the margin over the matched controls (5.8%, AV-HuBERT and AV-data2vec, Table 14); name both in `prior_best`.

4. **Minor. Question 2 is answered by the paper.**
   Text at fault: "Was the AV-data2vec row of Table 1 uptrained on clean or corrupted data?"
   Evidence: Table 14 "PT w/ corrupted data ✗" rows (AV-HuBERT 6.0/5.0/6.2/5.4/5.8/4.9; AV-data2vec 6.2/5.1/6.5/5.5/6.0/4.9) equal the Table 1 N-WERs and Table 2 averages, so the Table 1 baselines are the checkpoints without corrupted uptraining.
   Fix: delete the question, or replace it with one the paper does not answer (e.g. whether the Table 14 uptrained baselines were also given the AV-RelScore scoring module).

5. **Minor. Counterexamples to the "all audio-visual corruption" LRS2 claim are understated.**
   Text at fault: "in Table 10(a) AV-RelScore has 4.7% against 5.1% for park noise."
   Evidence: Table 10 has at least eight cells where a baseline beats CAV2vec: (a) park 4.7 vs 5.1, river 5.2 (AV-HuBERT) vs 5.7, cafe 5.8 vs 6.1, metro 3.8 vs 4.0; (b) station 5.0 vs 5.2; (c) park 4.6 vs 5.0, metro 4.0 vs 4.1, station 5.0 vs 5.4<!--calc-->. Likewise Table 1(c) speech 5 dB: AV-HuBERT 2.1 vs CAV2vec 2.3, a second high-SNR counterexample next to the 10 dB babble cell.
   Fix: "Table 10 has eight cells where a baseline is lower, e.g. park 4.7% against 5.1%"; add Table 1(c) speech 5 dB to the high-SNR bullet.

6. **Minor. arXiv dating is wrong.**
   Text at fault: Appendix "arXiv:2504.18539 followed in 2025-04"; Ref. 1 "arXiv:2504.18539 v2 (2025-04) is the camera-ready version".
   Evidence: arXiv submission history: v1 Thu 23 Jan 2025, v2 Wed 30 Apr 2025. Does not change the first-public anchor (2024-10 OpenReview) or the windows.
   Fix: "arXiv:2504.18539 v1 2025-01-23, v2 2025-04-30".

7. **Minor. Process note in JSON.**
   Text at fault: `<slug>.json` `verification_status.first_public_version`: "Open: compare Table 1 of the 2024-10 OpenReview submission with the camera-ready values used for the standing."
   Evidence: rules forbid process notes in JSON and require the standing at first public to use first-public numbers. arXiv v1 (2025-01-23) and v2 have identical file size (21,933 KB), suggesting the same tables, but the 2024-10 submission was not compared.
   Fix: compare the OpenReview submission (or at least arXiv v1) Table 1(a) with the values used; then remove the entry or record the result as a fact ("Table 1(a) values identical in the submitted version").

8. **Minor. Absence claim lacks the usual full-collection step and recall sample.**
   Text at fault: "none of the 171 earlier audio-visual recognisers corrupts the video inside self-supervised pre-training"; audit `fulltext_pattern: null`, `scope: "ledger"`, `recall_sample: []`.
   Evidence: rules require a whole-collection keyword search with a recall sample for novelty claims. My own whole-collection hunt (texts up to 2024 mentioning lips/audio-visual, pre-training and ≥4 occlusion/blur/pixelation/visual-noise terms, 59 papers) found no prior self-supervised AV or VSR model trained on corrupted video; the strongest hits are supervised (Watch or Listen), enhancement/separation, or concurrent/later (Lin & Harte 2024-12, thesis 2025). So the claim holds, but the audit does not show it.
   Fix: add a fulltext_pattern (occlu|blur|pixelat|visual noise|visual corruption|corrupted video) over the whole collection with a recorded recall sample; keep the claim bounded to "audio-visual recognisers" (visual-only lip-reading pre-training sits outside the population; say so in the Appendix).

## Checked and correct
- Table 1(a)/(b)/(c) N-WERs (5.1/5.2/5.1; AV-RelScore 5.9/6.1; AV-data2vec 6.2), 10 dB babble 1.7 vs 1.8, clean tie 1.5; Table 3 babble 8.9 vs 11.1; Table 13 8.8 vs 10.5; Table 14 gaps 0.5-0.8 points, 11-16% relative, baselines moved at most 0.5; Table 4 uMTL over AVCP 0.2-0.6, over mMTL +0.1 to +0.2 in four, tie in one, -0.1 in one; corruption 10-50%; 4 RTX A6000, 8-10 h.
- Quotes: "performs poorly", "suboptimal", "generally", "consistently ... superior performance across all visual and audio corruption levels", "outperforms the baselines across all audio-visual corruption", AV-HuBERT and AV2vec quotes, DualHyp fixed 50% occlusion (its Table 14), MSRL unseen DEMAND, Pachoud finger occlusion.
- M03 `ahead`: by design against prior work, plus matched result repeated across LRS3, LRS2 and random initialisation; no prior counterexample found (finding 8).
- All six DOIs match their titles, pages and years in Crossref; arXiv ids 2504.18539, 2510.13281 match titles; DualHyp author list correct; venues right.
- Format: English only; no banned pipeline words before the Appendix; `short` without slot codes; no M12 section; SOTA cells "–" except M03.

Count: 8 findings (1 major, 7 minor).
