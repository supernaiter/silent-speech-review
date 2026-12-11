Evaluator: a language model separate from the writer

# Evaluation: spatiotemporal-encoding-signatures-of-covert-speech-revealed-by-source-localized-eeg-and-fmri

Sources checked: target text (wiki commsbio-11102-covtsig, Article in Press PDF, sha256 63f8908f...); the target's Supplementary Information (MOESM2, 40 pp.) and peer-review file (MOESM1), both public at static-content.springer.com/esm/art%3A10.1038%2Fs42003-026-11102-1/MediaObjects/42003_2026_11102_MOESM{1,2}_ESM.pdf; the authors' public code README and opensource_step30_channel_level_svm.m; FAST arXiv 2504.03762v1 (wiki text, Table II, Table III, Sec. V-A); Yoshimura 2016 (wiki text); Liwicki bioRxiv (bioRxiv API, ledger quote); Crossref, OpenAlex and the arXiv API for dates and DOIs.

Checked and correct: 27.26% ± 6.97%, chance 20.01% (CI 18.86-21.14), 20.56% ± 3.62% (p = 0.246), 13-51% range, rho 0.094 (p = 0.039) and 0.081 (p = 0.064), 49 of 57 with fMRI, 148 ROIs, 0-600 ms window, the "bound, but do not eliminate" quote and the Limitations credit. FAST v1 (arXiv first public 2025-04-02, so prior by 18 months; JBHI version online 2026-01-12): same 57 participants, same five phrases, leave-one-block-out fine-tuning; Table III gives 28.4 ± 6.3 (one utterance, fine-tuned), 34.7 ± 10.7 (five), 23.9 ± 3.9 (one utterance, leave-one-subject-out pretrained) and 26.9 (five, pretrained). All match. Yoshimura 2016: 58.5% (cortical currents, best fMRI prior) against 39.5% (sensor), three classes, ten participants: match. Liwicki: 71.72% fused against 62.81% EEG alone, binary, four participants: match (ledger quote). Target first public 2026-10-06 (Crossref, publisher page); no preprint found. Gates: check_review.py 0 FAIL, 0 WARN, body 6,712 characters. No source-space covert-speech EEG decoder before 2026-04 beyond Yoshimura 2016 turned up in my checks (cortical-current and VBMEG term scan of the collection; web search), so the 1-of-83 count stands.

## Findings

1. **Major. The sensor-space control exists; the review's central M06 criticism is wrong.**
   Text at fault: Verdict "No sensor-space classifier with the same features and window is reported, so what localization adds to decoding is unmeasured, whereas the 2016 precedent ran that control"; M06 section "Without that control no part of the 27.26% can be credited to localization"; Question 1 "What is the sensor-space SVM accuracy with the same 0 to 600 ms window and cross-validation?"; next step "M06: the same SVM and window in sensor and in source space"; `short` "no sensor-space control shows what source localization adds"; slots M06 note "no sensor-space control"; claims.md rows 3, 10, 24 ("unstated").
   Evidence: Supplementary Note S2 (Supplementary Information p. 3): "Source-localized SVM classification (27.26% ± 6.97%) showed numerically higher but not significantly different accuracy compared to channel-level SVM classification (26.23% ± 6.41%; paired t(56) = 1.79, p = .079, Cohen's d = 0.24, 95% CI [−0.03, 0.50]). Individual accuracies were highly correlated between the two approaches (r = 0.79)". The public code has the matching script (opensource_step30_channel_level_svm.m, "Same classification pipeline as Step 11 ... Use channel data instead of source-localized data"). notes.json records "Supplementary Notes not available", but they are open on the publisher's site.
   Fix: Rewrite around the authors' own control: localization adds 1.03 points<!--calc--> over the channel-level SVM, not significant (p = .079), with per-participant accuracies correlated at r = 0.79 (Supplementary Note S2). That supports the review's position more strongly than an absent control: the paper's own data show no decoding gain from source space, so the source-space choice is justified by interpretability, not accuracy. Contrast this with Yoshimura's 19-point gain (58.5% against 39.5%). Replace Question 1 with: is the channel-level SVM fed the same 150 time points, or window means? (The script uses twelve 50-ms window means per channel.) Drop or rewrite the M06 next step. Fix `short`, the slots note and the claims rows. Verdict M06 stays standard.

2. **Major. A same-group prior on these recordings is missing, and the standing statement is unbounded.**
   Text at fault: Verdict "and no later result has changed that"; verdict.json basis "nothing on these data exceeds the earlier sensor-space result"; the Appendix lists only FAST as same-group work.
   Evidence: Guo, Jiang, Liu, Wu, Lu, Gulyás, Guan, "Enhancing EEG-based Covert Speech Decoding through Knowledge Transfer", ICASSP 2025, doi:10.1109/ICASSP49660.2025.10889189, published 2025-03-12 (OpenAlex). The target cites it as ref. 50 next to FAST (ref. 49) for its "two-tier strategy". Its abstract reports a 54-subject covert/overt dataset from the same lab with concurrent audio and claims it "outperforms SOTA methods" in covert-speech accuracy. The writer's own audit names it under `same_group` as a "54-subject version of the same recordings ... unclassified", but neither the body nor the Appendix mentions it.
   Fix: Get its accuracy (IEEE Xplore) and compare it in the standing sentence if the condition matches (one utterance or five; 54 or 57 participants). Otherwise name it in the Appendix as a same-group prior on a 54-participant version of the recordings and scope the standing claim to FAST ("the best result reported for the 57-participant set"). Do not keep "nothing on these data exceeds".

3. **Major. A same-group EEG-fMRI source-imaging prior is missing, so the cohort-size strength is overstated.**
   Text at fault: Verdict "although 57 and 49 participants far exceed their 10 and 4"; M05 "Cohort size is the strength: 49 participants with both modalities against 10 and 4 before"; slots M05 note "largest such cohort".
   Evidence: Zhang, Jiang, Teo, Bhuvanakantham, ... Guo, Foo et al., "Revealing the spatiotemporal brain dynamics of covert speech compared with overt speech: A simultaneous EEG-fMRI study", NeuroImage 293:120629, 2024 (published 2024-04-30). It ran covert word production with simultaneous EEG and fMRI in 32 participants and fMRI-constrained EEG source localization. The target cites it (ref. 26, Discussion). It has no decoder, so it falls outside the decoder counts. Even so, it is the same group's earlier design that combines source-localized EEG, fMRI from the same participants and covert speech, and the rules require same-group priors and the target's own references to be named.
   Fix: Name it as a same-group prior (a mapping study, 32 participants, simultaneous recording, fMRI used as a source constraint). Limit the cohort-size claim to decoders ("largest EEG and fMRI cohort behind a covert-speech decoder"). Note that the target drops the fMRI-constrained inverse its own group used in 2024 in favour of unconstrained sLORETA plus post-hoc RSA, which bears on the M05 and M06 discussion.

4. **Minor. The source-leakage point is the authors' own caveat, presented as the review's finding and mis-marked as arithmetic.**
   Text at fault: "Dropping visual regions (Supplementary Note S11) can leave visual signal that the inverse solution spreads into neighbouring regions<!--calc-->."
   Evidence: Supplementary Note S11.4: "Because the inverse solution is a fixed linear operator, deleting parcels does not remove all activity that originates in them; we therefore read this analysis as a sensitivity analysis rather than as complete removal of occipital contributions". S11.3 gives 27.26% → 25.74% (paired p = .001).
   Fix: Credit the caveat to the authors (Supplementary Note S11.4) and give the 1.52-point drop<!--calc-->. Remove `<!--calc-->`, since this is an inference, not arithmetic.

5. **Minor. The cross-participant rebuttal is worded more strongly than the evidence.**
   Text at fault: "The null belongs to a linear SVM on a 600-ms window, not to the encoding."
   Evidence: FAST's 23.9% one-utterance pretrained input spans 2 s (Sec. VI-C, "2 to 10 seconds"). That covers the whole 1.5-s text display, with 1-40 Hz filtering and only frontopolar ocular ICA removal (Sec. IV). The target's Supplementary Note S12.5 shows that ocular components alone decode the phrases at 25.91%, and that reinstating lateral-eye-movement components raises accuracy to 30.70%. A cross-participant result above chance may therefore ride on shared visual or ocular responses rather than shared production encoding. FAST's own drop from 28.4% to 23.9% also points the authors' way.
   Fix: "The null is shown only for a linear SVM on a 600-ms source window; FAST's 23.9% across participants on the same recordings shows that some phrase information transfers, though its 2-s input also contains the reading period, so what transfers is unresolved."

6. **Minor. The reading-confound item omits the strongest evidence in the paper.**
   Text at fault: the "Reading confound" item in "Where the claims outrun the evidence".
   Evidence: Supplementary Note S12: lateral-eye-movement components carry phrase information (25.91% from about 2.1 components per participant; adding them back raises accuracy by 3.44 points, with 40 of 57 participants improving). The authors removed them, but this shows that the phrases differ in eye-movement patterns during reading, which fits the printed-length confound the authors concede (notes t28).
   Fix: Add one sentence citing S12. The authors' removal of these components should be credited, so the claim is that residual ocular and visual leakage is bounded but not excluded.

7. **Minor. The M05 count mixes the use of modalities with dataset membership.**
   Text at fault: "5, from two groups, add fMRI from the same participants on the same task".
   Evidence: one of the five (doi-10.3389-fnhum.2025.1668935) decodes EEG only from the bimodal dataset ("using non-invasive EEG derived from a bimodal EEG-fMRI dataset"). Four of the five are papers on one four-participant dataset.
   Fix: Give the count as "5 of 83 studies on two datasets (Yoshimura's ten participants; one four-participant bimodal set reused in four papers)", or count only decoders that use fMRI. State the rule in the Appendix.

8. **Minor. The "today" standing mixes conditions.**
   Text at fault: verdict.json `today`: "unchanged: 34.7%".
   Evidence: 34.7% uses five utterances (10-s input); the target's condition is one utterance, where FAST's figure is 28.4% (Table III).
   Fix: "unchanged: 28.4% for one utterance (34.7% with five) [@jiang2025fast]".

9. **Minor. The Liwicki citation's DOI now resolves to a retitled version.**
   Text at fault: Reference 4, "Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI", doi:10.1101/2022.05.24.492109.
   Evidence: Crossref and bioRxiv list v3 (2022-11-30) as "Bimodal electroencephalography-functional magnetic resonance imaging dataset for inner-speech recognition"; the cited title belongs to v1 and v2 (2022-05-25, 2022-06-27).
   Fix: Cite v1 explicitly (…492109v1, posted 2022-05-25) and note the later title.

10. **Minor. Question 3 is partly answered in the supplement.**
    Text at fault: "Were SVM regularization and feature scaling fixed in advance or tuned, and inside which folds?"
    Evidence: Supplementary Note S11.2 states per-ROI baseline subtraction, column-wise z-scoring and a one-versus-all linear SVM.
    Fix: Ask only what remains open: whether the z-scoring statistics come from training folds only, and the value of the SVM box constraint.

Count: 10 findings (3 major, 7 minor).
