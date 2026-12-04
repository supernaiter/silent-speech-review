# Evaluator: a language model separate from the writer

Review: speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning (Saha, Abdul-Mageed, Fels, Interspeech 2019; arXiv 1904.05746v1, 2019-04-08).
Date: 2026-12-04. Sources checked: wiki `isca-saha19_interspeech` and `arxiv-1904.05746` text and PDF (page 4 rendered for Fig. 4), `arxiv-1904.04358`, `arxiv-1904.04352`, `arxiv-2011.02195`, `doi-10.3389-fnhum.2024.1398065`, `doi-10.1007-s41133-016-0001-z`, `doi-10.1088-1741-2560-7-4-046006`, `doi-10.5220-0003769603700373`, `oa-W3088488915`; Crossref for every DOI in the reference list plus 10.1109/ICASSP.2019.8682330 and 10.1007/s10916-018-1137-9.

Counts: 2 high, 7 medium, 7 low (16 findings).

---

## 1. High: same-group [concurrent] ICASSP 2019 paper that the target says it extends is missing

- **Location:** M06 section (paragraph on the covariance "novel method"), Appendix shared-setting line ("[concurrent] include ..."), References, `extra.json` / audit `at_target_time_*` `concurrent` lists.
- **Evidence:** The Interspeech version (the one whose DOI and pages the review cites) states in §1: "In this work, as an extension of our previous work [16]", where [16] is Saha, Fels, Abdul-Mageed, "Deep learning the EEG manifold for phonological categorization from active thoughts", ICASSP 2019, pp. 2762–2766, doi:10.1109/ICASSP.2019.8682330 (Crossref: 2019-05), arXiv 1904.04358v1 dated 8 Apr 2019, wiki pid `arxiv-1904.04358`. That paper already has the whole phase one: channel cross-covariance, then CNN and LSTM, then deep autoencoder, then gradient boosting, on the same five KARA ONE binary tasks, with the same "1913 signals from 14 individuals" 80/10/10 shuffled split, plus a leave-one-subject-out comparison, and it also claims "subject-independent classification of phonological categories". The review names only the AAAI-19 abstract as same-group [concurrent] work. (The AAAI-19 dating is right: arXiv 1904.04352v1 is dated 8 Apr 2019, the conference was January 2019, and Crossref gives 2019-07-17. All of these fall in the 2018-10..2019-10 window.) No same-group prior before 2018-10 exists. `isca-saha18-*` are vocal-tract MRI papers.
- **Fix:** Add [concurrent] Saha, Fels, Abdul-Mageed ICASSP 2019 (doi:10.1109/ICASSP.2019.8682330; arXiv:1904.04358) to refs.json, the Appendix concurrent list and the audit concurrent lists. In M06, say that the target describes itself as an extension of this paper (§1). Its own increments are the TCNN in place of the LSTM, the voiced task and the token stage. Count it as [concurrent], never as a prior.

## 2. High: the held-out-subject "Ours" row (Table 4) is the CNN+LSTM+DAE model of [16], not the proposed CNN+TCNN+DAE network

- **Location:** M06 "State of the art" paragraph ("against the target's 75.55, 73.45, 85.23, 81.99 and 73.30% (Table 4)"), Verdict, M12 paragraph ("Table 4, which carries the subject-independent claim"), slots.json M06/M12 notes.
- **Evidence:** ICASSP 2019 (`arxiv-1904.04358`) Table 3 "Ours" is 75.55 / 73.45 / 85.23 / 81.99 / 73.30. This is identical to the target's Table 4. The surrounding sentence ("improvement of 18.91, 9.95, 67.15, 2.83 and 13.70 % ... standard deviation ... reduced from 22.59% ... and 17.52% ... to a mere 5.41%") is copied word for word. In ICASSP 2019 these LOSO values belong to the CNN-LSTM-DAE "Our Mixed" model. Its shuffled-split row (78.65 / 74.57 / 87.96 / 83.25 / 77.30) appears in the target's Table 2 as the "C-L-D" baseline, not as "Our model". The target never says which network produced Table 4. So the proposed CNN+TCNN+DAE network has no held-out-subject phonological result at all. Its only held-out evidence is the one-subject token confusion matrix (Fig. 4).
- **Fix:** In M06 and M12, state that the Table 4 values are the same as [16]'s CNN+LSTM+DAE leave-one-subject-out results (cite [16] [concurrent], ICASSP Table 3; target Table 2 C-L-D row). The comparison with Sharon and Murthy then measures that earlier network, not the proposed one. Add this to "Where the claims outrun the evidence" and add a question for the authors: "Which network produced Table 4?" This strengthens both the M12 position and the "does not hold" statement on subject independence. Shorten elsewhere to stay within 7,000 characters.

## 3. Medium: wrong range for the gains over Zhao and Rudzicz

- **Location:** "Where the claims outrun the evidence", bullet 3: "The gains of 18.91 to 67.15 points over Zhao and Rudzicz (§3.4)".
- **Evidence:** §3.4 lists "18.91, 9.95, 67.15, 2.83 and 13.70 %". The range is 2.83 to 67.15 (Table 4: /uw/ 81.99 − 79.16 = 2.83).
- **Fix:** "The gains of 2.83 to 67.15 points over Zhao and Rudzicz (§3.4)".

## 4. Medium: Nguyen et al. is not cited by the target

- **Location:** M06: "The covariance "novel method" (§4) follows Nguyen et al. and Mohanchandra and Saha, whom the target cites for another purpose (Appendix)".
- **Evidence:** The target's reference list ([1]–[28] in the Interspeech version, [1]–[27] in arXiv v1) has no Nguyen, Karavas, Artemiadis. Only Mohanchandra and Saha is cited ([11]). Nguyen et al. 2017 is cited in the same group's AAAI-19 abstract (`arxiv-1904.04352`, Introduction). "Follows" also implies a derivation the target does not state.
- **Fix:** "The covariance "novel method" (§4) was preceded by Nguyen et al. [2] and by Mohanchandra and Saha [3], whom the target cites only as handcrafted-feature work (§1); the same group's [concurrent] AAAI-19 abstract [9] cites Nguyen et al."

## 5. Medium: "no deep-network term" (12 of 12) contradicted by the target-cited KARA ONE priors the review itself cites

- **Location:** M06 "Usual approach": "12 of 12 classified prior studies carry no phonological-category term and no deep-network term (pattern match, 13 unique studies, Appendix)". Audit `design_counts_prior.deep_network_term: 0`.
- **Evidence:** The two KARA ONE priors the review cites as the benchmark both use networks and predict the same phonological categories. Sun and Qin 2016 [8] is titled "Neural networks based EEG-speech models". Zhao and Rudzicz 2015 [7] is described by Carvalho et al. 2024 (`doi-10.3389-fnhum.2024.1398065`, Discussion) as "using statistical and spectral features with a Deep Belief Network (DBN)". The ledger population leaves both out (audit note: "fall outside the inclusion rule"). Rezazadeh Sereshkeh's 2018 thesis (`oa-W3088488915`) reproduces the 2017 article "EEG Classification of Covert Speech Using Regularized Neural Networks" (see finding 6). The count is correct for the 12 ledger studies, but the sentence reads as a statement about the field.
- **Fix:** Limit the claim to the ledger population and add in the same paragraph: "the two KARA ONE priors cited by the target [7], [8] already predicted the same binary categories, with a deep belief network and with neural networks respectively, but used no second stage". Drop "and no deep-network term" or label it ledger-only.

## 6. Medium: population dating and classification can be resolved (Sereshkeh, Jahangiri, Torres-Garcia)

- **Location:** Appendix shared-setting line; all four audits `at_target_time_<slug>` (`date_unresolved`, `unclassified`); M06/M12 counts.
- **Evidence:**
  - `oa-W3088488915` (Rezazadeh Sereshkeh 2018 thesis) reproduces published 2017 articles (thesis text: "Rezazadeh Sereshkeh ... 2017. EEG Classification of Covert Speech Using ..." and "Online EEG Classification of Covert Speech ...", and "This chapter is reproduced from the following published article: (© 2017 IEEE ..."). Its designs were therefore first public in 2017, which makes it a prior. It also states a chance bound ("the upper limits of the 95% confidence interval of chance were 57.8% for the binary problems").
  - `doi-10.1007-s10916-018-1137-9` (Jahangiri and Sepulveda): Crossref published-online 2018-12-18, which makes it [concurrent], not date unresolved.
  - `doi-10.5220-0003769603700373` (Torres-Garcia 2012) has text in `source/bios_text.txt`. It is classifiable: 10-fold cross-validation per subject, chance stated ("chance for five classes, which is 20%"), DWT per-channel features, no phonological or covariance term.
- **Fix:** Recount with Torres-Garcia classified and the thesis as a prior: population 14 prior, 14 classified, 0 unclassified, 0 date unresolved. Add Jahangiri to [concurrent]. Rerun `audit_tally.py` and update the M06 and M12 counts in the text, slots.json and Appendix (expected: chance term 13 of 14, direct classification 14 of 14, covariance 2 of 14; recheck the trial-split and held-out-subject terms). The verdicts do not change.

## 7. Medium: the authors' own concessions are not credited

- **Location:** M12 paragraph and Verdict ("the binary tasks are unbalanced [5]"); Verdict sentence on "subject-independent".
- **Evidence:** The authors concede imbalance themselves: §3.4 "CNN, on the other hand, is heavily biased towards the class label from which it sees more training data." They disclose the shuffled split openly: §3.3 "we choose our 80%, 10%, 10% data splits after shuffling the data" (also §3.2). They also expect a drop on a new subject: §3.4 "a reduction in the accuracy is expected". The review gives imbalance only through a [later] paper and does not separate "the text reports it honestly, the abstract overstates" from concealment.
- **Fix:** In M12, credit §3.4 for the imbalance before citing [5]. In the Verdict, write that §3.2–3.3 state the shuffled split and the abstract's "subject-independent" wording overstates it.

## 8. Medium: state-of-the-art conditions for Sharon and Murthy are incomplete

- **Location:** M06 "State of the art"; Verdict ("under that protocol later work reaches 35.82%"); slots.json M06 `sota`.
- **Evidence:** In `arxiv-2011.02195`, BP(EA) is the best model trained with a CorrNet support view: "HL-projected CorrNet features of the analysis+spoken phase EEG, coupled with a GMM-HMM aligned DNN classifier performs best". The 11-prompt 35.82% was "trained and tested using this best performing model". Overt-speech EEG is therefore used at training time and only imagined EEG at test. Sharon and Murthy also note "(although number of subjects considered differs)". The numbers check out: 75.64/76.5/89.39/82.58/80.30, 35.82%, and gaps of 0.09–7.0 points against the Table 4 row. Like-for-like holds on test protocol (LOSO, 14 subjects) but not on training data. See also finding 2 on whose numbers Table 4 holds.
- **Fix:** Add "with spoken-phase EEG as a training-only support view" to the M06 SOTA sentence and to the slots.json `sota` cell.

## 9. Medium: the M12 chance-reference count is a mention count and also matches the target's own wording

- **Location:** M12 "Usual approach": "11 of 12 classified prior studies reference accuracy to chance (pattern match, Appendix)"; slots.json M12 `field`.
- **Evidence:** The Appendix inclusion rule says "a term in related work counts", so 11 of 12 is an upper-bound mention count, not a count of studies that reference their accuracy to chance. The target's own §3.4 ("beyond mere chance", "above-chance accuracy", Fig. 3 "performs above chance") would match the same pattern, so the count does not separate the target from the field. The verdict `behind` is still warranted under the rule. Three earlier ledger papers in the setting were read and state or test a chance level on their reported accuracies: Deng et al. 2010 (binomial bound n = 300, p = 1/3), Yoshimura et al. 2016 ("significantly higher than chance level") and Nguyen et al. 2017 ("in all cases significantly above chance level"). The best of them is named, and the target states no chance level for any accuracy (Tables 2, 4, 5).
- **Fix:** Write "11 of 12 classified prior studies carry a chance term (pattern match, upper bound; the target's §3.4 wording matches too)". Then state the rule: "Three read priors test or state a chance level on their reported accuracies [4], [10], [2]; the target states none for Tables 2, 4 or 5; yardstick: best comparable work."

## 10. Low: target reference numbers follow arXiv v1, while the citation is to the Interspeech version

- **Location:** refs.json / References notes: Zhao and Rudzicz "cited by the target as [16]", Sun and Qin "cited by the target as [17]".
- **Evidence:** In the Interspeech version (doi:10.21437/Interspeech.2019-3041, pp. 141–145, the version cited in the header) Zhao and Rudzicz is [17] and Sun and Qin is [18]. The arXiv v1 list has them as [16] and [17] and does not have the ICASSP [16] or the "extension" sentence. [11] and [15] are the same in both.
- **Fix:** Use [17] and [18] (Interspeech numbering), or write "[16] in arXiv v1". Also label both references "described through the target's citation and Sharon and Murthy's Table 1", as required for priors without a source in the wiki.

## 11. Low: priors in the target's own reference list are not named

- **Location:** Appendix (shared setting); M06 "Usual approach".
- **Evidence:** The target cites further prior imagined-speech decoders that are absent from the ledger population: DaSalla et al. 2009 ([5], [6]), Idrees and Farooq 2016 ([7]), D'Zmura et al. 2009 ([14]), Brigham and Kumar 2010 ([10]), Wang et al. 2013 ([12]) and González-Castañeda et al. 2017 ([13]), besides Zhao and Rudzicz and Sun and Qin. Kim et al. 2014 ([9]) is a perception study and falls outside the population. The target's §1 characterises them as "traditional signal processing or manual feature handcrafting along with linear classifiers (e.g., SVMs)", which supports the usual-approach position. Credible further priors in the setting, such as Chi 2011, Matsumoto and Hori 2014, Min 2016 (already in the population as `doi-10.1155-2016-2618265`) and Cooney 2018, do not change any verdict.
- **Fix:** Add one Appendix sentence naming the reference-list priors, described through the target's citation and labelled as such, with the target's §1 characterisation. State that they do not change the direct-classification usual approach.

## 12. Low: partition count lacks its tier and overreads the pattern

- **Location:** M12 "Usual approach": "Within-subject trial splits are the usual partition (9 of 12)."
- **Evidence:** The Appendix gives "trial-level split or cross-validation term 9 of 12 ... (pattern match, upper bounds)". A trial-level term does not establish a within-subject split.
- **Fix:** "Trial-level splits or cross-validation are the usual partition (9 of 12, pattern match, upper bound)."

## 13. Low: Mohanchandra and Saha use covariance for a PCA projection

- **Location:** Verdict ("earlier imagined-speech EEG decoders built features on channel covariance [2], [3]"); M06 covariance topic count "2 of 12".
- **Evidence:** In `doi-10.1007-s41133-016-0001-z` (Methods), the m × m covariance feeds a subspace method that "finds an orthonormal m × m matrix P that transforms X into Y" (principal features). This is a spatial projection, close to the CSP case that the inclusion rule excludes. Nguyen et al. 2017 is the clear covariance-descriptor prior.
- **Fix:** Either justify counting PCA under the rule or count Nguyen et al. alone (1 of 12 or 14) and phrase [3] as "covariance-based projection". The M06 verdict is unaffected.

## 14. Low: novelty wording in verdict.short

- **Location:** verdict.json / `<slug>.verdict.json` / row `en.summary`: "Phonological intermediate (M06) is new at the time but standard".
- **Evidence:** "New" is a novelty claim without the Appendix count. Concurrent work exists: Anumanchipalli 2019 is the deciding prior of the published articulatory-intermediate topic, and the ICASSP [16] shares phase one.
- **Fix:** "Phonological intermediate (M06) absent from the classified priors (Appendix) but standard: one split, no partition control. ..." (keep ≤ 200 characters).

## 15. Low: the Zhao and Rudzicz C/V baseline deserves its own note

- **Location:** "Where the claims outrun the evidence", bullet 3 ("the C/V baseline of 18.08% lies below any majority floor").
- **Evidence:** 18.08% is almost exactly the minority share of the C/V task over 11 prompts (2/11 = 18.2%, inference). Carvalho et al. 2024 report that Zhao and Rudzicz "achieved between 80 and 91% accuracy for ± uw and C/V problems". The 67.15-point gain rests on a baseline value that looks inverted or taken from a different condition.
- **Fix:** Optionally add "(close to the 2/11 minority share, inference)". This strengthens the point that the 67.15-point gain is not meaningful.

## 16. Low: earlier entries in the audit tables carry banned wording and non-English text

- **Location:** `M06-covariance-tangent-space-features-imagined-speech-eeg.audit.json` line ~2854 and `M12-imagined-speech-eeg-chance-reference.audit.json` line ~6548 ("triaged by hand"); `M12-imagined-speech-neural-test-partition-and-artifact-controls.audit.json` line ~4877 ("unread, not in the wiki", "triaged by hand") and one Chinese paper title.
- **Evidence:** All four occurrences are in `at_target_time_*` notes of earlier reviews, carried over from published topic tables. None is in this review's own keys, md, slots, refs, verdict, extra or notes. No Japanese, model names or process notes appear in any file of this review.
- **Fix:** No change in this review (append-only). Flag for a separate cleanup of the published topic tables.

---

## Checked and correct (no finding)

- **Split:** 53.36% comes from the shuffled 80/10/10 trial split of "1913 signals from 14 individuals" (§3.2, Table 5 "10% test data"). No aggregate LOSO token accuracy is reported. The Abstract says "subject-independent classification of 11 speech tokens" (quote exact).
- **Fig. 4 (PDF page 4 rendered):** left = covariance data, diagonal 20 of 132; right = phonological features, diagonal 73 of 132; 12 trials per row; "pit" label instead of "pot".
- **Majority floors (labelled inference):** bilabial, nasal and /iy/ are 4/11 positive (63.6%); C/V and /uw/ are 2/11 (81.8%). LOSO /uw/ 81.99% sits at the floor.
- **§3.4 "above-chance accuracy":** 78.32 and 56.66 are the Kappa column of Table 3 (C/V and nasal).
- **Number mismatches:** Abstract 83.42% (six tasks) vs Table 2 average 84.27% (five tasks). 11 presentations (§3.1) vs 12 per row (Fig. 4; Sharon and Murthy: "12 times each"). 1913 signals is not reconcilable with 14 × 11 × 11. C = 64 (§2.1) vs 61 × 61 (§3.2); 1,891 = 61·62/2 is consistent with 61 channels.
- **Zhao and Rudzicz subject count:** Sharon and Murthy Table 1 lists nS = 8 for [26] and 14 for the others.
- **Carvalho et al. 2024:** "most of which are unbalanced"; SI LOO "does not achieve significant above-chance performance levels"; SD median AUC 0.81–0.87 (Results).
- **"Repeated runs":** the review states no count ("no run count or spread"), which is acceptable.
- **Quotes:** all quotes in the body are exact ("brain imagery footprint", "novel method", "beyond mere chance", "above-chance accuracy").
- **DOIs:** all ten match Crossref (title, authors, venue, pages): Interspeech.2019-3041 pp. 141–145; 10.1088/1741-2552/aa8235 (2017-12-01); 10.1007/s41133-016-0001-z; 10.1088/1741-2560/7/4/046006; 10.3389/fnhum.2024.1398065; 10.21437/SMM.2020-5 pp. 21–25; 10.1109/ICASSP.2015.7178118 pp. 992–996; 10.1609/aaai.v33i01.330110019 pp. 10019–10020; 10.3389/fnins.2016.00175.
- **[later] labels:** Sharon and Murthy (2020-10) and Carvalho (2024-05) are [later]. No [concurrent] or [later] work is counted as prior.
- **Verdicts:** M06 `standard` is supported (one shuffled split, one held-out subject, no arbitrary-partition control; covariance preceded by Nguyen et al.). M12 `behind` meets the rule once finding 9 is applied.
