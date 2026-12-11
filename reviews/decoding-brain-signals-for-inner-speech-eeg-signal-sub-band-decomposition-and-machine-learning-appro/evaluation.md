Evaluator: a language model separate from the writer

# Evaluation: Decoding Brain Signals for Inner Speech (Karakaş 2026), doi-10.31796-ogummf.1871961

Sources checked: the target (wiki `source/sc_text.txt`, ESOGU 34(1) 2156-2166, published online 2026-04-20 according to Crossref; submitted 2026-01-26, accepted 2026-03-03; no earlier version found). I checked these against their source passages: Tasin et al. (arXiv 2412.17824 v1, 2024-12-09), Lopez-Bernal et al. (JNE 2024), Wei et al. (Research Square 2022-11-23), Van Dyck & Van Hulle (Research Square 2026-05-21, Supplementary Table 4), Gasparini et al. (arXiv 2210.06472), Radwan et al. (Front. Hum. Neurosci. 2025), and Luporini (Zenodo). I also read the published phase-locking review (origin/main `reviews/eeg-based-inner-speech-decoding-using-phase-locking-...`: review.md and evaluation.md). DOIs were checked against Crossref and the arXiv ids against arXiv.

The following checked out and need no change. Body length is 6,846 characters from the first heading to the Appendix. The text is English only. No banned or pipeline words appear before the Appendix. The JSON has no process notes. These numbers match their sources: 54.13 / 35.69 / +0.1844; 51.7% relative; 19,968 = 26 × 128 × 6 and 3,328 = 26 × 128 (one sixth); 27.0 points; 0.5-45 Hz versus 0.5-100 Hz (Sec. 2.2 / 2.1); λ = 0.005; Table 1 effect sizes; the 33.90% Merola/Gasparini mismatch (Table 4 against Sec. 4); "stable neural markers"; "some literature studies showed better results"; the Sec. 4.1 concessions; 81.13% and "a total of 24448 features"; 59.55 / 56.08 from 5-fold; 99.24 (Wei Table 6); 23.0-25.2 (Van Dyck Supplementary Table 4, Nieto row, nested CV columns of seven models, chance 25.0); 90.23 (dual-branch model v3); the Luporini quote; 36.12 (Gasparini); 46.6 / 32 (Radwan). All 13 DOIs resolve to the stated titles; the Zenodo DOI resolves through doi.org. The window labels are correct: STCCA 2025-10-23 and Van Dyck 2026-05-21 are concurrent, and dual-branch v3 (2026-10-05) is concurrent.

## Findings

1. **major. The standing "below the best" contradicts the review's own M06 conclusion that no earlier figure is matched.**
   Text at fault (Verdict sentence 1, `standing.at_publication`, `short`): "was below the best earlier per-participant results on the same recordings, 81.13% ... and 59.55% ..."; `short`: "Below the best: 54.13% ... against 81.13% earlier".
   Evidence: the M06 section ends: "Not behind: the three earlier figures above 54.13% come with no stated partition [6], selection before the folds [3] or phase templates computed per word and session [4], none under a matched protocol." The sources confirm that all three are optimistic:
   - Tasin et al. run MRMR on each subject's full data before 10-fold CV ("evaluated using 10-fold Cross-Validation (CV) after feature extraction and selection", Sec. 2.7). They also choose K = 590 because it gives the highest CV accuracy (Sec. 3.1, Fig. 10).
   - Lopez-Bernal et al. build class-conditional mean-phase templates from all trials of each word and session (Sec. 2.3.2) and score every trial against them (Sec. 2.3.3) before the 5-fold CV of Sec. 2.4. Test trials and their labels therefore enter the features.
   - Wei et al. state no partition and choose the IMF set and the kernel among "a large number of combinations" by their results (Sec. "Best results").
   Earlier per-participant results with no known fitting outside the folds are all below the target: Radwan et al. 46.6% and Gasparini et al. 36.12% (4-fold per subject). A standing that has to be qualified away two sections later is not like-for-like (rule 1).
   Fix: restate the standing as "no matched earlier result". For example: "At first public in April 2026, 54.13% four-word accuracy per participant [1][2] was above every earlier per-participant figure fitted inside its folds (46.6% [15], 36.12% [9]) and below three that fitted features or settings on their test trials or stated no partition (59.55% [4], 81.13% [3], 99.24% [6]); today ...". Set `standing.at_publication` to "no matched prior" (or equivalent wording) and rewrite `short` to match, e.g. "No matched earlier result: 54.13% on four inner-speech words beats earlier leakage-free figures (46.6%) but trails leaky ones (81.13%); its EMD-plus-SVM recipe came earlier and its sub-band gain is confounded."

2. **major. "The paper's protocol is the stricter one" leaves out the target's own selection on test folds.**
   Text at fault (Verdict): "The paper's protocol is the stricter one: LASSO is fitted inside each training fold (Sec. 2.3), whereas Tasin et al. select features before their folds".
   Evidence: 54.13% is the best of 5 × 4 × 3 = 60 sub-band × feature × classifier configurations<!--calc-->. All of them were scored on the same repeated 10-fold runs, and the best was picked from those results (Sec. 3: "the EMD–Hybrid–SVM configuration emerged as the overall best-performing model"). λ was "empirically set to 0.005" (Sec. 2.3) with no held-out data named. The review raises λ only as a question and a next step. It never says that the headline is a maximum over configurations chosen on the test folds. This matters for the comparison the review builds on: Van Dyck et al. also use random stratified per-subject folds (outer 5-fold, inner 5-fold), so session mixing is present there too. Still, their hand-crafted pipeline (PSD-RF) gets 23.0% and the best of seven gets 25.2%. Session mixing alone therefore cannot explain 54.13%, and the remaining candidates are the selection steps and the 45-100 Hz band (finding 7).
   Fix: change the sentence to "LASSO is fitted inside each training fold (Sec. 2.3), unlike Tasin et al.'s selection before the folds, but the configuration and λ were chosen on the same test folds (Sec. 2.3, Sec. 3)". In "Where the claims outrun the evidence", add one line stating that Van Dyck's nested random folds put a hand-crafted feature pipeline at 23.0% [5].

3. **minor. The usual approach is misidentified: shallow classifiers are 5 of 11, not the majority.**
   Text at fault (M06): "5 of 11 earlier decoders ... use hand-crafted features with a shallow classifier and 6 use learned networks ... The paper follows the majority"; table cell "Of 11 prior on Thinking Out Loud: shallow classifier on hand-crafted features (5)".
   Evidence: by the review's own count, 6 of 11 use learned networks.
   Fix: "The paper follows the larger hand-crafted-feature line (5 of 11; 6 of 11 use learned networks)". Alternatively, make the usual-approach cell the sub-band or time-frequency feature basis, which is the design that actually decides M06.

4. **minor. The decomposition count misses Radwan et al.'s DWT.**
   Text at fault: "3 build their features on a sub-band or time-frequency decomposition, EMD [6], Morlet wavelets [4] or discrete wavelets [3]"; Appendix "sub-band or time-frequency decomposition as feature basis 3".
   Evidence: Radwan et al. list "discrete wavelet transform (DWT)" among their feature extractors, and one approach combines "common average referencing (CAR) combined with discrete wavelet transformation" (Sec. 2.2). Their best 46.6% is on raw data, but DWT is one of their tested designs. Gasparini et al. use relative PSD band powers (Sec. 3), which are band features but not a decomposition.
   Fix: count Radwan et al. (4 of 11, or "3 of 11 as the reported best design, 4 including tested alternatives") and update the audit's design tally under the slug-suffixed key only.

5. **minor. The 67.5% value is pinned to one cell without support.**
   Text at fault: "67.5% is the subject 1, session 1 cell of their Table 2 [4]".
   Evidence: 67.5% appears in three cells of Lopez-Bernal et al.: Table 2 (SVM) subject 1 session 1 and subject 7 session 2, and Table 1 (kNN) subject 1 session 3. 58.76% matches no cell exactly; 58.75% appears twice in Table 1. Which cell the target copied is an inference.
   Fix: "67.50% and 58.76% match single per-session cells of their Tables 2 and 1 (e.g. subject 1, session 1, SVM), not any average".

6. **minor. The 90.23% "today" figure is given without the caveat the published review of that paper established.**
   Text at fault (M06 State of the art; `standing.today`): "without nested selection the highest per-participant figures are 90.23% (5-fold, 2026) [7] [concurrent]".
   Evidence: the published review of the dual-branch model (linked as [review] in ref 7) concludes that its phase feature is averaged across trials, with no named trial set, and that CSP, PCA and the electrode choice are not stated to be fitted inside the folds. "The 90.23% and 95.96% rest on steps that may see test trials or labels." This review caveats Tasin et al. but not this figure, so the two are treated inconsistently.
   About the earlier note on "64.09% on unseen participants": that figure is the dual-branch model's pooled "subject-independent" result. This review does not cite it, rightly, since the target is per-participant only, and the only cross-participant figure it uses (Radwan et al. 32%) does hold participants out. The note is relevant only in that the same published review undermines the 90.23% this review does cite.
   Fix: "90.23% (5-fold, 2026) [7] [concurrent], from trial-averaged phase features whose fitting to training folds is not stated".

7. **minor. The sub-band confound misses the most specific risk of the extra band.**
   Text at fault: "The undecomposed baseline is filtered to 0.5-45 Hz (Sec. 2.2) where the pipeline keeps 0.5-100 Hz (Sec. 2.1)".
   Evidence: the band difference is correctly identified. However, 45-100 Hz in scalp EEG during cued word tasks is the range where facial and mouth EMG dominates. Thinking Out Loud tags mouth movement only through EMG channels (Nieto et al.). The paper's own Fig. 3 favours Hjorth activity and difference features, which are sensitive to high-frequency power. The point strengthens the review's claim that the +0.1844 is not attributable to decomposition.
   Fix: optionally add "a band where muscle activity, not only cortical signal, can carry word identity".

8. **minor. The State-of-the-art cells for M06 and M12 report a benchmark under another protocol and metric.**
   Text at fault (table): M06 and M12 "23.0-25.2% balanced accuracy, nested CV, chance 25% [5] [concurrent]".
   Evidence: rule 4 allows a State-of-the-art cell only for the same task and condition. Van Dyck's nested outer 5-fold with balanced accuracy is not the target's repeated random 10-fold with accuracy. It is also the floor of current evidence, not the best result. The M06 prose handles this correctly by giving both. This follows the published phase-locking review's convention, so it is not an error that blocks publication.
   Fix: either keep the cell and label it "nested-CV benchmark", or set it to "–" and keep the benchmark in the prose. Make M06 and M12 consistent either way.

9. **minor. Tasin et al.'s K tuning is not credited as a second selection step.**
   Text at fault: "81.13% (10-fold per subject after feature selection on each subject's data)"; ref 3 annotation.
   Evidence: Tasin et al. vary the MRMR feature count K from 20 to 610 and choose K = 590 because it gives the highest CV accuracy (Sec. 3.1, "subject 06 shows an accuracy ... of 87.04% ... at K = 590, which is the highest"). This is a second selection made on the evaluation folds.
   Fix: "after per-subject feature selection and a feature count tuned on the same folds".

No problems found on these checks:
- English only.
- Required headings and order.
- `short` has no slot codes.
- No M12 section; M12 is raised only in the table and the question list.
- `<!--calc-->` markers are present on own arithmetic.
- DOIs and arXiv ids match their titles; venues and years are right.
- Labels are correct: prior, [concurrent], and the absence of [later].
- Population: none of the excluded candidates I spot-checked is a Thinking Out Loud word decoder. These were the reservoir-computing paper (18.94%), Abdulghani et al. 2023 (own 8-channel data), "Rethinking ..." (other data) and the EEGNet pilot (Luleå data under a mislabelled accession).
- M06 `standard` is justified: Wei et al. (EMD with SVM) and Tasin et al. (pooled multi-domain features with selection) were read, and the parts of the target's design are present in their text.

Count: 9 findings (2 major, 7 minor).
