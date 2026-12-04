# Evaluator: a language model separate from the writer

Target: Alharbi & Alotaibi, Life (Basel) 14(11):1501, doi:10.3390/life14111501 (Crossref published-online 2024-11-18; first public 2024-11, concurrent window 2024-05 to 2025-05). Checked against the full text (pmc-11595501-eegdl, Tables 1-9 recomputed), the three audits, extra.json, slots.json, verdict.json, row.json, plan.json, refs.json, notes.json and the wiki source texts named below. Body is at 6,991 of 7,000 characters, so every fix below has to free the same number of characters it adds (the M06 "Usual approach" paragraph and the Appendix have the most room to trim).

Summary: 20 findings (High 4, Medium 5, Low 11).

Verified correct: Table 9 values (TSP 2024: 76 / 59.7 (3-class); target 77.8 / 59.5 (3-class) / 44.7 (5-class); Lee 2021 48.10 five-class on BCI); Saha Interspeech Table 2 CNN 64.48 vs CNN+LSTM 65.89; Lee 2020 Table II 59.47 and EEGNet 58.27; Lee 2021 5-fold over 70 trials per class (56/14); Jeong 2022 82.6% is five-class Track 3 on the released test trials (10 per class); 77.8% is the maximum of 30 pair-by-model means, and the BiLSTM mean over ten pairs is 75.13%; LSTM leads BiLSTM on Thank You-Hello (76.3 vs 75.7) and Help Me-Hello (73.0 vs 72.4); the binomial bound P(X>=19 of 28)=0.0436 gives 67.86%, and 19 of 150 BiLSTM cells are strictly below it; 3.4 / 7.1%, 14.8 / 24.8%, 37.9 points, +1.8 / -0.2 points. The leakage reasoning holds (one map sequence per trial, fixed /255 scaling). Quotes "over k-fold cross-validation because the dataset size was small" (Sec. 2.2) and "could reduce spatial information capture" (Sec. 5) match exactly. Crossref confirms the DOIs and pages of the target, Saha ICASSP 2019, Saha Interspeech 2019, Lee 2021 and Jeong 2022. The grep for banned wording, model names and Japanese/Chinese text in the review, compact.md, claims.md, the .bib, extra.json, refs.json, row.json, verdict.json, plan.json and the three audits finds nothing, except the item in finding 20.

---

## 1. M05 "a-priori anatomical subset in 0 of 51" is false, and the Verdict contradicts it
- Severity: High
- Location: M05 "Usual approach"; Verdict, last sentence ("a standard a-priori choice"); Appendix M05; slots.json M05; audit `at_target_time_...a_priori_region_subset: 0`.
- Evidence: The Verdict calls the frontal montage "a standard a-priori choice", but the M05 section says no prior study used one. The count is a regex failure. Imagined-speech EEG decoders in the wiki that restrict the montage a priori to language or frontal regions:
  - Torres-García et al. (doi-10.5220-0003769603700373): "channels F7, FC5, T7 and P7 are of interest because they are the nearest to Geschwind-Wernicke's model areas".
  - doi-10.1007-s11571-019-09558-5 (2020): "The frontal and temporal lobe electrodes were analyzed exclusively, as these lobes are related to Broca's and Wernicke's area".
  - isca-li20ma_interspeech (2020): Broca's, Wernicke's and motor-cortex electrode configurations.
  - arxiv-2203.15250-eegbands (2022): "8 channels corresponding to the frontal lobe", used separately for classification.
  - The target's own refs. 27 and 28, which it cites for the frontal choice ("as previously demonstrated in our study [16] and in others [27, 28]", Sec. 2.2). Ref. 27 (Einizade 2022) is in the wiki as doi-10.1016-j.neuri.2022.100091.
  - The published table components/M05/attention-weight-eeg-channel-subset.json already counts `anatomical_prior_subset 5`.
- Fix: Recount a-priori region subsets with a working pattern (Broca/Wernicke/frontal-lobe channel lists) and report n of 51. Name one or two read priors, plus refs. 27 and 28 described through the target's citation. Keep "standard", which is now supported. Tripathi 2022 gives an anatomical-subset comparison the review lacks: frontal-only vs all 14 channels, 74.0% vs 85.9% (digit, delta+beta+gamma) and 78.7% vs 87.3% (character), Tables I and II. That is a different dataset (14-channel Emotiv) and an 80/20 split, so it has to be labelled as such. With it, the review can say more than "the montage's share of the gap is unknown".

## 2. Missed: two word pairs share identical LSTM and StackLSTM columns
- Severity: High
- Location: "Where the claims outrun the evidence"; "Questions for the authors".
- Evidence: In Table 4 (Thank You-Yes) and Table 5 (Help Me-Yes), the 3DCNN+LSTM and 3DCNN+StackLSTM columns are identical for all 15 subjects: 30 of 30 cells, with averages 74.1 and 71.0 in both tables. Only the BiLSTM column differs. Subject 1 reads 68.57 / 65 in both, subject 8 reads 87.14 / 79.64 in both, and so on. No other column pair in Tables 2-5 shares more than four values. Identical per-subject results for two different word pairs and two models are implausible, so these values are probably a copy error. That puts the Table 4/5 LSTM results, and the "BiLSTM leads" comparisons on those two pairs, in doubt.
- Fix: Add one bullet ("Tables 4 and 5 report identical LSTM and StackLSTM values for all 15 subjects on Thank You-Yes and Help Me-Yes (inference: copy error)") and one question to the authors. Recompute "best of 30 means" and the BiLSTM-vs-LSTM bullet with this caveat.

## 3. "One unrepeated 80/20 split" is stated as fact and contradicts the review's own inference
- Severity: High
- Location: Verdict ("one unrepeated 80/20 split per subject"); Appendix M12 ("single unrepeated split 0"); row.json `key_result` ("single 80/20 split per subject").
- Evidence: The paper says only that the maps "were divided into two segments; the first (80%) ... the second (20%)" (Sec. 2.2). It does not say whether the split was repeated. The review itself infers, correctly labelled, that each cell "appears to average ten undescribed evaluations". If those ten evaluations were re-splits, the split was repeated. "Unrepeated" therefore asserts a run count the paper does not give, and it conflicts with the inference.
- Fix: Write "one 80/20 split per subject; repetitions, seeds and split procedure not described" in the Verdict, the Appendix and row.json. Keep the ten-evaluation reading only as the labelled inference.

## 4. The authors' TSP 2024 study is concurrent, but the review treats it as an earlier precedent
- Severity: High
- Location: Verdict ("the authors' own earlier CNN"); M06 "Usual approach" ("though the authors' own TSP 2024 CNN on stacked maps (its ref. 16) does"); M06 body ("its own earlier study"); extra.json and M06 audit note ("precedes it"); M05 audit note.
- Evidence: The target's ref. 16 is Alharbi & Alotaibi, "Imagined Speech Recognition and the Role of Brain Areas Based on Topographical Maps of EEG Signal", TSP 2024, doi:10.1109/TSP63128.2024.10605970. Crossref gives published 2024-07-10, and the target dates the conference 10-12 July 2024. That falls inside the concurrent window (2024-05 to 2025-05), so the work is [concurrent], not prior. The review never labels it [concurrent], and it uses it to qualify the topographic-input novelty ("0 of 51 ... though ... does").
- Fix: Label it [concurrent] wherever it appears and cite the DOI (described through the target's citation and Table 9). Describe it as the authors' own concurrent CNN-only result, not as a prior that removes novelty. The +1.8 / -0.2 comparison can stay as the authors' own reported numbers (Table 9).

## 5. The M06 CNN-plus-recurrent count misses prior work: not "3, all Saha 2019"
- Severity: Medium
- Location: M06 "Usual approach"; Appendix M06 ("CNN plus recurrent decoder: 3 prior").
- Evidence:
  - arxiv-2203.15250-eegbands (Tripathi, arXiv 2022-03, in the wiki) classifies envisioned/imagined-speech EEG with a 1D CNN-LSTM. Its own code repository is named "ImaginedSpeechRecognition".
  - Its comparison table cites Kumar & Scheme, "A deep spatio-temporal model for EEG-based imagined speech recognition" (ICASSP 2021), as CNN+LSTM, with "CNN alone 71.0% ... CNN+LSTM 87.1%" in the first task column. That is a recurrent-addition comparison much larger than Saha's +1.4 points, and Kumar & Scheme make the same spatio-temporal claim as the target.
  - The same table lists Jolly et al. 2019 (CNN, GRU).
  - The population pattern (imagined/covert/inner speech) misses "envisioned speech".
  - The three Saha 2019 items (ICASSP, Interspeech, arXiv 1904.04352) come from one group on one dataset with overlapping hierarchical CNN+LSTM designs. The review does not say whether they are distinct designs or several reports of the same experiment.
- Fix: Count at least 4 distinct prior CNN+recurrent imagined-speech EEG designs. Name Tripathi 2022 (read) and Kumar & Scheme 2021 (described through Tripathi's citation, labelled). State whether the Saha items are deduplicated. The verdict stays "standard", and is better supported.

## 6. Lee 2020's protocol is misdescribed, which breaks consistency with the CNN-SNN criticism
- Severity: Medium
- Location: Verdict ("under per-subject cross-validation"); M06 body ("Like for like"); M12 "Usual approach" ("rotate per-subject 5-fold cross-validation [4] [3]"); refs.json note for lee2020lengthwise.
- Evidence: arxiv-2012.03632, Sec. III: "Test dataset is not available at this point ... Therefore we used validation dataset as a test dataset. We applied 5-fold cross-validation, training dataset consists of 48 trials per class and the validation dataset consists of 12 trials per class." The 5-fold rotation is inside the 300 released training trials, and scoring uses the 50 released validation trials as a fixed test set. Medians of 62 and 70 are multiples of 2%, which fits a 50-trial test. This is the same validation-as-test protocol the review holds against the [later] CNN-SNN ("uses the validation subset as test"). Only Lee 2021 (5-fold over all 70 trials per class, 56/14) matches the target's pool and ratio.
- Fix: Describe Lee 2020 as "5-fold training folds, scored on the 50 released validation trials". Restrict "like for like" to Lee 2021, and treat Lee 2020 and EEGNet as near-comparable. Make the CNN-SNN remark consistent: both use the validation subset as test.

## 7. M12 "behind": the rule-of-three population includes a review, the tier is mislabelled, and Shah 2024 is left undated
- Severity: Medium
- Location: M12 Verdict line ("all three earlier studies"); Appendix M12; slots.json M12 (`matched_tier: pattern match`); M12 audit note.
- Evidence:
  - (a) Jeong 2022 is the organisers' review. The population rules exclude reviews, and the 82.6% belongs to an unnamed competition entry. It works as a state-of-the-art reference, but it is not a comparable decoder paper for the rule.
  - (b) Lee 2021 entered as a known item outside the Track 3 pattern (audit note), so "pattern match 3" is wrong.
  - (c) doi-10.1016-j.imu.2024.101491 (Shah et al., Informatics in Medicine Unlocked vol. 47) is set aside as "2024, month unresolved". Crossref's record was created 2024-04-04, so it was most likely online before 2024-05, which makes it prior. It uses Track 3 data with 10-fold cross-validation ("average accuracy of 73% in a 10-fold cross-validation scheme"), and its Table 2 reports channel selection on the same data (backward selection, 19 channels, 75.2%, vs all 64 channels, 71.2%).
- Fix: Resolve Shah 2024's online date from the publisher page. If it is prior, the rule is met by three decoder papers (Lee 2020, Lee 2021, Shah 2024), with Lee 2021 read and named as the best comparable work. Say so explicitly, keep Jeong as the state-of-the-art reference, and set the tier to "read and classified" instead of "pattern match". If the date stays unresolved, label it that way in the text and explain how the rule is still met.

## 8. The population boundary is inconsistent: the rule says before 2024-05, the counts stop at 2023
- Severity: Medium
- Location: Appendix M06 ("19 dated 2024 not counted"); extra.json and M06/M05 audit notes ("first public by 2023").
- Evidence: The plan and audit inclusion rule say "first public before ... 2024-05". The counts drop all 19 studies dated 2024 instead of placing them by month, so January-April 2024 priors are lost. Shah 2024 (finding 7) is one example.
- Fix: Date the 19 studies to the month. Move those before 2024-05 into the prior denominators for M06, M05 and M12, and list the rest as [concurrent] or date unresolved.

## 9. Novelty and absence claims skip the full-text step and ignore precedents from other signals
- Severity: Medium
- Location: M06 ("topographic-sequence input is new in the population"; "0 of 51 ... topographic maps"; Appendix "3D CNN on EEG 0"); plan.json `setting`.
- Evidence: All three audits have `fulltext_pattern: null` and `recall_sample: []`, and M06 known-item recall is 0.33 (both Saha items were missed by the pattern). The rules require the full-text step for absence claims. The rules also say novelty is judged with precedents from any signal unless a narrower boundary is justified. A 3D CNN followed by a recurrent layer over image sequences is the standard lip-reading and ultrasound design: LipNet (arxiv-1611.01599, 2016: spatiotemporal convolutions plus BiGRU) and doi-10.14232-phd.11818 (2023 thesis: 3D-CNN + BiLSTM on ultrasound tongue sequences). plan.json gives no reason to restrict to EEG.
- Fix: Run the full-text pattern and recall sample for the topographic-input and 3D-CNN claims. Add one clause saying the 3D-CNN + recurrent stack is established for image-sequence silent-speech decoding (LipNet 2016), so what is new is only its use on EEG topographic sequences. Alternatively, justify the EEG-only boundary explicitly.

## 10. "Mostly" overstates 25 of 51
- Severity: Low
- Location: M06 "Usual approach".
- Evidence: 25/51 is 49%, it is an upper bound, and the categories overlap (CNN 11, recurrent 7 of the same 51). "Mostly" is not supported.
- Fix: "the most common single design, a shallow classifier on hand-crafted features (25 of 51, pattern match, upper bound)". This is also shorter.

## 11. The cell-granularity count is wrong (443, not 445)
- Severity: Low
- Location: "Where the claims outrun the evidence", third bullet; notes.json question answer; claims.md row 22.
- Evidence: Rounding k/280 to two decimals, 7 of the 450 Table 2-5 cells do not fit: Table 2 subject 11, 76.06 (twice); Table 4 subject 2, 84.67 and 75.21; Table 4 subject 9, 62.93; Table 5 subject 10, 81.73; Table 5 subject 14, 69.94. All Table 6 cells are multiples of 1/700 and all Table 7 cells are multiples of 1/420, as stated.
- Fix: "443 of 450". The sentence is already labelled inference with "appears to", which is correct.

## 12. The binomial bound and the ten-evaluation inference pull in different directions
- Severity: Low
- Location: "Where the claims outrun the evidence", fourth bullet.
- Evidence: 67.9% (19 of 28, P=0.0436) is correct for one evaluation on 28 trials. If, as the previous bullet infers, a cell averages ten evaluations on different trials, the one-sided 5% bound over 280 predictions is 55.4% (155 of 280), and far fewer cells fall below it.
- Fix: Add "for a single evaluation of 28 trials (inference)", or give both bounds in a few words.

## 13. The M05 state-of-the-art line has no result
- Severity: Low
- Location: M05 "State of the art".
- Evidence: The rules require a result on that slot's step, with its deciding conditions. The line names CSP-based selection (2020) without a number or conditions.
- Fix: Use Shah 2024 (same Track 3 data, 10-fold: 19 channels by backward selection 75.2% vs all 64 channels 71.2%, Table 2), with its date status labelled. Alternatively, use Tripathi 2022's frontal-only vs all-channel comparison, labelled as a different dataset.

## 14. verdict.json and row.json are older than the review's Verdict
- Severity: Low
- Location: verdict.json `position`; row.json `expert_take_long`.
- Evidence: The JSON text differs from the published Verdict. It has "followed by an LSTM" where the review has "then an LSTM". It lacks "(Table 9)", "under per-subject cross-validation", "a standard a-priori choice" and "(Sec. 2.2, 5)". It has "no chance level, no spread" where the review has "chance level or spread".
- Fix: Regenerate both from the final Verdict after the fixes above.

## 15. The benchmark-claim quote is trimmed
- Severity: Low
- Location: "Where the claims outrun the evidence", first bullet.
- Evidence: The source reads "our study represents a significant improvement in performance, as measured by average accuracy, in comparison to other leading methods" (Sec. 4). The review capitalises "A" and replaces "as measured by average accuracy" with an ellipsis. The rules ask for claims to be quoted in full.
- Fix: Quote the full clause from "a significant improvement" to "leading methods".

## 16. "The same maps" goes beyond the target's description of TSP 2024
- Severity: Low
- Location: Verdict ("own earlier CNN on the same maps").
- Evidence: The target says only that the TSP study used "a single image consisting of sixteen EEG topographic brain maps" (Sec. 1). That study examined the role of brain areas, so its electrodes or maps need not match the 15 frontal channels used here.
- Fix: Write "on stacked topographic maps of the same dataset", which also frees characters.

## 17. The authors' own hedge on BiLSTM is not credited
- Severity: Low
- Location: "Where the claims outrun the evidence", last bullet.
- Evidence: Sec. 3.1 does claim BiLSTM leads "in all cases", so the bullet is correct. But the Discussion narrows this to "across nearly all word pairs" (Sec. 4), and the review does not mention that. With finding 2, two of the BiLSTM-vs-LSTM pairs also rest on duplicated LSTM columns.
- Fix: Add "(Sec. 4 says 'nearly all')" or similar.

## 18. The Saha recurrent-gain figure lacks its conditions
- Severity: Low
- Location: M06 body ("CNN alone 64.48% against CNN+LSTM 65.89% (Table 2)").
- Evidence: The figure is a mean over binary phonological-category tasks on KARA ONE. The review states neither the task nor the class count, and the rules require the deciding conditions for a stated result.
- Fix: Add "(KARA ONE, mean of binary phonological tasks)".

## 19. M12 known-item recall uses a seed outside the population
- Severity: Low
- Location: Appendix M12 ("Known-item recall 0.33"); M12 audit `known_item_recall.missed`.
- Evidence: One of the three seeds is arxiv-2307-14389-diffe (Diff-E). It uses a private 22-subject, 13-class dataset, not Track 3 ("Our method was tested on a non-public dataset"). The recall of 0.33 therefore includes an invalid seed.
- Fix: Drop Diff-E from the seeds and recompute: 1 of 2 with Lee 2021, or more if Shah 2024 is added as a seed.

## 20. Process wording in a file that will be published
- Severity: Low
- Location: notes.json `questions[...].answer` ("writer's calculation from Tables 1-7"). notes.json is published under the review's process/ folder.
- Evidence: Role and process wording in a published JSON field. extra.json correctly says "reviewer's calculation".
- Fix: Change it to "reviewer's calculation".
