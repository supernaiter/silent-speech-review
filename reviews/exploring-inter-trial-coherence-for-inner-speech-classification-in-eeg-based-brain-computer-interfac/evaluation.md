Evaluator: a language model separate from the writer

# Evaluation: Exploring inter-trial coherence for inner speech classification (Lopez-Bernal et al., J. Neural Eng. 21:026048, 2024)

Sources checked: target text (papers/doi-10.1088-1741-2552-ad3f50/source/text.txt, IOP PDF, sha256 4747d178...), Gasparini et al. arXiv 2210.06472v1, Wei et al. Research Square rs-2287259/v1, Van Dyck and Van Hulle Research Square rs-9694892/v1 (Table 4), Abdalla et al. Open Research Africa 8:26 v3, Radwan et al. Front. Hum. Neurosci. 2025 (pmc-11802819-stochovf), the work-dir audits, and DOI lookups. Gate re-run: check_review.py 0 FAIL, 1 WARN (read budget, 9 besides the target), body 6,715 characters.

## Points the caller asked about, confirmed

- **Leakage claim.** It matches the paper. Sec. 2.3.2 computes ITC "between all the trials of each word, session, and subject", chooses the 1.5-3.5 s window from those maps, picks the top-15 points per channel, and takes the circular mean of "approximately 20 phase values (one per trial)" per word and session. Sec. 2.3.3 then scores "each trial of every word" against the 60 template points. Only after that does Sec. 2.4 say "we evaluated their accuracy using a 5-fold cross-validation approach". Nothing says the templates, points or window are refit inside folds, and k = 9 was picked from "several experiments" on "the studied trials" (Sec. 3). The review's reading is correct. Only its wording in one place goes too far (finding 6).
- **36.12% as the best prior with a stated partition.** This holds. Gasparini's Table 2 gives an average of 36.12% (BiLSTM, raw data, all channels), per subject, with the sessions pooled. Wei's 99.24% gives no partition unit. The missing prior in finding 1 (Merola 2023, best 33.9%, subjects pooled) does not beat it. The fold description is slightly wrong (finding 3).
- **Van Dyck 2026.** The figures are right. In Table 4 (multiclass, balanced accuracy, subject-specific nested CV), the Nieto 2022 nCV values are 25.0, 23.7, 24.1, 23.0, 24.4, 23.5 and 25.2 against 25.0% chance, so 23.0-25.2% is correct. The paper was posted on 2026-05-21, which makes it [later]. Its main analysis is pairwise, though, and the multiclass table is supplementary. Using it as a "state of the art" cell is a problem (finding 7).
- **Abdalla v3.** The figure is right: 90.23 ± 10.61% on the second (128-channel) dataset under the subject-dependent protocol with "5-fold cross-validation". Crossref dates v3 to 2026-10-05, which makes it [later]. The paper's "51.52% relative improvement over the best previously reported" works out to 90.23/1.5152 = 59.55 <!--calc-->. So Abdalla itself treats this target's 59.55% as the prior best on these recordings, which supports the review's standing line. The word "random" in "random folds" is not in the source (finding 8).

## Findings

1. **Major: a same-dataset prior is missing, so both audited populations are wrong.**
   - Text at fault: "Of the three earlier decoders on these recordings (Appendix)…", "0 of 3 priors", the Appendix lines "Prior designs at the target's date (of 3…)" and "every candidate included or excluded", and the M12 "Prior designs (of 3)".
   - Evidence: Merola, N. R., Venkataswamy, N. G., Imtiaz, M. H., "Can Machine Learning Algorithms Classify Inner Speech from EEG Brain Signals?", 2023 IEEE World AI IoT Congress (AIIoT), pp. 466-470, doi:10.1109/AIIoT58121.2023.10174580 (Crossref published 2023-06-07). That is a prior, about 10 months before 2024-04-16. Radwan et al. 2025 (already in the population, pmc-11802819-stochovf) says Merola "applied Random Forest, SVM, and K-Nearest Neighbor (KNN) to the same dataset (Nieto et al., 2022)", with test accuracy "27.5%, 33.9%, and 25.8%". Its Table 3 lists this under "Subj. indep." with features from "MATLAB member functions". The paper has no record in the collection, but writer_lessons says studies listed in published tables are not dropped because no source text exists.
   - Effect: the prior population becomes 4. Hand-crafted features with a shallow classifier become 3 of 4, phase consistency or per-word templates stays 0 of 4, and M12 gains a pooled-subject design (partition unit as Radwan describes it). The standing does not change: 33.9% is below 36.12% and on a different protocol.
   - Fix: add Merola 2023 as a prior with no source text, citing Radwan et al. for its numbers and labelling them as such. Update every "of 3" to "of 4", the M06/M12 table counts, slots.json and the Appendix design counts. Drop the claim that every candidate was included or excluded, or extend the screen to studies cited by included papers.

2. **Minor: a concurrent same-dataset decoder is missing.**
   - Text at fault: the Appendix line "[Concurrent]: [[8]], hybrid small-world network…"
   - Evidence: Abdulghani, M. M., Walters, W. L., Abed, K. H., "Enhancing the Classification Accuracy of EEG-Informed Inner Speech Decoder Using Multi-Wavelet Feature and Support Vector Machine", IEEE Access 12:147929-147941, doi:10.1109/ACCESS.2024.3474854. Crossref dates it 2024-10-07, which is inside the window that ends 2024-10-16. It reports 68.2% on "a publicly available Spanish dataset" (Thinking Out Loud), per Radwan et al. 2025 and the publisher abstract. It is a multi-wavelet + SVM design.
   - Fix: list it as [concurrent] with its number. Give the protocol only once it has been checked against the article, otherwise leave the protocol out.

3. **Minor: Gasparini's partition for the 36.12% is misdescribed.**
   - Text at fault: Verdict and standing.prior_best "(BiLSTM, four folds per subject, sessions pooled)"; M12 "states per-subject trial folds… with the three sessions pooled and 118 to 142 test trials per fold"; ref 3 "per-subject four folds with sessions pooled".
   - Evidence: Gasparini Sec. 4.1 gives the four folds with "118 to 142 trials in test set" for the ML models (SVM, XGBoost). For the networks, Sec. 4.2 says "The DL models were trained and tested for the multiclass classification task on each subject individually, using nested cross-validation", with no fold count. The sessions are pooled in both cases: the 118-142 test trials per fold imply about 475-570 trials per subject across three sessions <!--calc-->.
   - Fix: "BiLSTM, per-subject nested cross-validation, sessions pooled". Keep "four folds, 118 to 142 test trials" for Gasparini's SVM/XGBoost runs only.

4. **Minor: the 33.35-point comparison is misread.**
   - Text at fault: "Against the best number Gasparini et al. report, 36.1% (their Table 3), the gap is 23.45 points, not 33.35, and the protocols still differ."
   - Evidence: Sec. 5 defines the 33.35 explicitly as an SVM-to-SVM gap: "one of these works utilized the same dataset and SVM classifier… the feature extraction technique employed was PSD… our study achieved 33.35 more accuracy than the other", and 59.55 − 26.20 = 33.35 <!--calc-->. The number is arithmetically correct for the comparison the authors name. The fault is that they picked the weakest same-dataset row, not that they miscalculated.
   - Fix: "The 33.35 points compare against Gasparini's SVM on spectral power (26.2%); against their best figure, 36.1% (BiLSTM on raw data), the gap is 23.45 points<!--calc-->, and the protocols still differ." Keep the M12 sentence, which already states the 33.35 correctly.

5. **Minor: the 31.30% point is framed wrongly.**
   - Text at fault: the Verdict's "lists 31.30% as the best of Gasparini et al., who report 36.1% (their Table 3)" and the question "Why does Table 4 list 31.30% for Gasparini et al. rather than 36.1%?"
   - Evidence: 31.3% is a real Gasparini figure, the BiLSTM on XGBoost-selected PSD features (their Tables 1 and 3). The target's Table 4 labels it "Power spectral density", which is consistent. What the target leaves out is the raw-data rows (36.1%, 33.1%, 27.2%, 26.7%). Its Sec. 4 says Gasparini achieved "accuracies ranging from 26.2% to 31.3%".
   - Fix: "lists only Gasparini et al.'s spectral-power rows (best 31.30%), omitting their raw-signal BiLSTM at 36.1%". Rephrase the question: "Why does Table 4 omit Gasparini et al.'s raw-signal results (36.1%)?"

6. **Minor: an inference is stated as fact in the Verdict, and `short` overstates.**
   - Text at fault: "…with no statement that test trials are left out, so each test trial helps form its own class template." Also `short`: "so its lead over same-dataset work does not hold."
   - Evidence: the paper is silent, and the review elsewhere correctly says "as the order of Secs. 2.3.2 to 2.4 implies".
   - Fix: "…so, as described, each test trial would help form its own class template". In `short`: "is not established".

7. **Minor: the state-of-the-art cells for M06 and M12 are not the best result under a matched condition.**
   - Text at fault: the table cells "23.0-25.2% balanced accuracy, nested CV, chance 25% [5] [later]" and the matching slots.json `sota`.
   - Evidence: Van Dyck's seven generic decoders (no phase-template decoder among them) give a strict-protocol benchmark. That is not the best result on the target's condition, which is per-participant (here per-session) folds with no nesting. The best later figure under per-participant folds is 90.23% (Abdalla v3). Format rule 4 allows a state-of-the-art cell only for the same task and condition, otherwise "–".
   - Fix:
     - M06 cell: "90.23%, per participant, 5-fold CV [6] [later]".
     - M12 cell: Van Dyck's nested-CV figure, stated as the nested-protocol result, is acceptable because the slot is the protocol itself. Otherwise use "–".
     - M06 prose: add that the later best result also uses a phase feature (instantaneous phase-locking value + CSP, Abdalla v3) and reports 64.09% subject-independent. That bears directly on whether phase features carry over.

8. **Minor: "random folds" is not supported for Abdalla.**
   - Text at fault: "90.23% (2026, 5-fold random folds)" and "best per-participant figure under random folds is 90.23%".
   - Evidence: the v3 text says only "under the S_d evaluation protocol using 5-fold cross-validation".
   - Fix: "per participant, 5-fold cross-validation".

9. **Minor: slots.json carries no denominator for the audited slots.**
   - Text at fault: M06 `"matched": 2, "n": null`; M12 `"matched": 1, "n": null`.
   - Evidence: the table count reads "(2)" and "(1)", with the denominator only in prose. writer_lessons says every count gives its denominator.
   - Fix: set `n` to the prior population (4 after finding 1) for both slots, and re-render the table.

## Citations and format

- These DOIs and IDs match their titles and years: 10.1088/1741-2552/ad3f50 (online 2024-04-16), arXiv 2210.06472 (v1 2022-10-11), 10.21203/rs.3.rs-2287259/v1 (posted 2022-11-23), 10.21203/rs.3.rs-9694892/v1 (2026-05-21), 10.12688/openresafrica.16257.3 (2026-10-05), 10.1109/ICHMS53169.2021.9582457 (2021) and 10.54254/2755-2721/42/20230786 (2024-02, concurrent).
- The body is English and has no pipeline words before the Appendix. The JSON fields are clean. The M12 section is justified because it names the conclusion it undoes ("significantly superior results"). The paper has no significance test, so "No significance test supports 'significantly'" is correct.
- The numbers checked against the paper are correct: 59.55, 56.08, 5760, 15 points, 50 samples per class, R² 0.0163, k = 9, 1.5-3.5 s, about 16 test trials per fold. The session averages in Tables 1 and 2 (for example 61.63/58.53/58.52 → 59.56) are consistent with about 80 trials per session.

Count: 9 findings (1 major, 8 minor).
