Evaluator: a language model separate from the writer

# Evaluation: EEG imagined speech neuro-signal preprocessing and deep learning classification (doi-10.1038-s41598-026-39395-6)

Sources checked: the target (PMC13039726 XML and text in the wiki folder, all 11 tables extracted from the XML), Tripathi 2022 (wiki), Altharmani and Althobaiti 2025 (wiki), Trier et al. arXiv 2609.29820v1 (wiki, dated 24 Sep 2026), Park and Lee 2023, Carvalho et al. 2024, Jeong et al. 2022 (wiki passages), Crossref records for six DOIs, and a web search for stronger Kumar-dataset results and a preprint of the target (none found). The NetTraST paper itself (Gallo and Corchs, IJCNN 2024) has no text in the wiki, and its code README does not state the split.

## What holds (checked specifically as requested)

- **M12 "behind", window leakage under all three protocols: confirmed from the Methods.** Random split: Scheme A, 32-sample windows with stride 8 (75% overlap), split 90/10 at random with stratification ("Strategy 1"). GroupKFold: "ten-fold cross-validation is performed using sample-level grouping ... cross-validation is conducted in a window-wise manner" with Scheme B windows (8 samples, 62.5 ms). Windows are the grouping unit, so other windows of every test recording stay in training. LOSO: "a calibration phase is performed using 20% of the subject's data, while the remaining 80% is reserved exclusively for testing. The calibration subset is stratified to ensure equal class representation and is used to fine-tune the pretrained model". The dataset has one 10 s recording per class per participant. Tripathi reports 230 recordings per 10-class category from 23 participants, and Trier gives "690 (23 × 30) EEG recordings". So calibration windows and test windows of each class come from the same recording. The conclusion that is undone is named and quoted correctly: "Under leakage-free cross-subject evaluation, the proposed approach maintained robust performance with minimal calibration" (Conclusion). The M12 section is justified under rule 10.
- **M06 "ahead by result" vs M12: consistent as worded.** The review limits the M06 lead to "the window-split benchmark, a benchmark that does not isolate imagined speech". The comparison is matched-condition: Full-band, TD-F and FD-F all run under the same Scheme A split with five seeds (Tables 2-5). The 30-class re-run gives 99.38 ± 0.08 against NetTraST at 94.14 ± 3.53 (Table 6), and 5.24 is larger than the 3.53 margin. Rule (b) is met on the benchmark, and M12 does not contradict it, because M12 undoes the cross-subject conclusion, not the benchmark ranking. Finding 6 suggests a strengthening.
- **Standing vs NetTraST 97.3%: correct number, correct label, no stronger prior found.** The target gives 97.3/97.2/96.6 (§ 2, Table 11). The audit population (85 candidates), a wiki grep for Kumar/ThoughtViz/envisioned-speech decoders and a web search show no prior or later 10- or 30-class result above it. Trier v1 (24 Sep 2026) falls within six months of the target's first public date (30 Mar 2026), so [concurrent] is right. No earlier public version of the target was found: the wiki alias `pmc-13039726-imdl` carries the year 2025 but contains the same 2026 article.
- Spot-checked numbers are correct: 99.40/99.17/99.29 (Table 4), 94.14 ± 3.53 in Table 7's balanced-accuracy and F1 cells, 99.90 vs 99.10 (Table 5), +11.9/+11.62/+12.97 in the CNN-1-LSTM row of Table 4, 95.25 (Table 7), 78.86 (Table 8), 2.06 s (Table 5/6) and 73.09% over six classes (Park and Lee Table 1). The quotes "an upper-bound performance reference" and "subject leakage persists" are exact. `short` is 193 characters with no slot codes. Body length passes check_review (6,963 by its count).

## Findings

1. **major. M12 "behind" counts a competition review as one of the three earlier works.**
   Text at fault: "Earlier studies keep test trials out of training: Park and Lee ... [7], Carvalho et al. ... [8], and the 2020 BCI Competition scores a separate test set [9]. Verdict: behind the best comparable work, which those 3 earlier studies meet". The Appendix also lists "Jeong et al. 2022 [9]" as a deciding prior.
   Evidence: Jeong et al. 2022 is "2020 International brain–computer interface competition: A review". It describes the organisers' data split and is not a decoder study. The rules say "Populations: decoders/systems only — exclude reviews". Without it, two qualifying works remain (Park and Lee: "divided into a training set and a test set so that the training set and the test set were not mixed in the subsequent process"; Carvalho: "time-connected trials are used as a test set"), so the ≥3 condition is not met as written.
   Fix: replace [9] with a third imagined-speech EEG decoder in the collection that holds out whole trials or subjects, read at the passage that states it. One option is a BCI-2020 track-3 entry with its own paper. The target's own reference 17 (Kamble et al. 2023, IEEE TIM, LOSO 50.42% on 15 classes) is not in the wiki and would have to be cited through the target. If no third decoder is read, state the condition differently or soften the verdict.

2. **minor. The NetTraST protocol is attributed to the wrong place and over-matched.**
   Text at fault: "NetTraST (2024) at 97.3%, 97.2% and 96.6% per 10-class category under the same window protocol, as the paper reports it (§ 2, Table 11)". In `standing.basis`: "Same recordings, classes and window protocol as NetTraST".
   Evidence: § 2 and Table 11 give only the numbers. Table 11's lead-in says the comparison is "under simple random split strategy". The link to NetTraST's windowing is in § 3.2 Phase 5 ("to maintain consistency with prior work[24]") and Strategy 1 ("to match recent work[24]"). The target's 90/10 ratio and whether subjects are pooled are not stated for NetTraST, and its paper was not read. Also, the 10-class lead (99.40 vs 97.3, 2.1 points) is smaller than the 3.53 margin of the authors' NetTraST re-run. The beyond-spread argument therefore rests only on the 30-class re-run, which the M06 section correctly uses.
   Fix: cite "§ 3.2 Phase 5, Strategy 1, Table 11". Write "the same 32-sample, stride-8 windows and a random split, as the target describes NetTraST's protocol". In `basis`, replace "Same ... window protocol" with "same windowing and random-split type as described by the target".

3. **minor. Accuracy and balanced accuracy are mixed in the preprocessing gain.**
   Text at fault: "from 74.99% to 97.91% on 30 classes (Table 3, Table 5)" (Verdict and M06), and "an error rate cut from 25.0% to 2.1%".
   Evidence: 74.99 is accuracy (Table 3). 97.91 is balanced accuracy, and Table 5 gives accuracy 97.90.
   Fix: use 97.90% accuracy. The ratio 25.01/2.10 is still about twelvefold<!--calc-->.

4. **minor. The section label "§ 3.4.2" does not exist in the paper.**
   Text at fault: "(§ 3.4.2)", used four times in the Verdict and M12, plus the notes locations "Sec. 3.4.2 Strategy ...".
   Evidence: the section headings in the XML are unnumbered. The paper's own cross-reference ("Python libraries specified in Sect. 3.4 (a)") implies that the Experimental-setup subsections are lettered. Its results cite the strategies inconsistently as "Sect. 3.2" and "Sect. 3.3".
   Fix: write "§ 3, Cross-validation strategies (Strategy 1/2/3)".

5. **minor. Pipeline wording appears before the Appendix.**
   Text at fault: "both with source text filter fixed bands" (M06 Usual approach) and "both earlier decoders on these recordings with source text split windowed data" (M12 Usual approach).
   Evidence: "source text" is process vocabulary of the same kind as the banned "full text" and "without text".
   Fix: write "both whose methods could be checked", or name them directly: "Tripathi and Altharmani and Althobaiti both filter ...". Keep "source text" only in the Appendix and JSON, or replace it there too with "available text".

6. **minor. The M06 lead can be tied more closely to M12; the inference is already in the Methods.**
   Text at fault: Question "Was ICA fitted per recording, per subject or pooled, before or after the split?", and M06 "the jump comes from ICA, the FFT filter or the normalization".
   Evidence: in Algorithm 1, ICA (Phase 1) and zero-phase filtering (Phases 2-4) come before segmentation (Phase 5). Only Phase 6 is restricted to "training data". The split acts on windows, so the fitted ICA step necessarily saw the test windows of each recording. That is an inference from phase order. Separately, Scheme B windows are 8 samples (62.5 ms), and the paper reports 95.25% on 30 classes from them (Table 7). Such a high score from 62.5 ms snippets fits recording identification better than imagined-word decoding. This sharpens the M12 argument and qualifies what the M06 gain measures.
   Fix: add one sentence to M06, marked as inference: "The phase order puts ICA and filtering before segmentation and the split, so the fitted ICA step saw the test windows, and the gain is measured where that matters." Add a short clause to M12 on the 62.5 ms windows. Change the question to ask only per recording, per subject or pooled.

7. **minor. The LOSO score is overstated.**
   Text at fault: "The 78.86% under LOSO (Table 8) is thus a within-recording score".
   Evidence: the base model is trained on the other 19 subjects, and only the fine-tuning uses the test recordings. The score is cross-subject pre-training plus within-recording calibration.
   Fix: "The 78.86% under LOSO (Table 8) is scored on recordings whose other windows were used for calibration".

8. **minor. The CNN-LSTM design count may double-count one result.**
   Text at fault: Appendix "CNN-LSTM 3 of 6", which counts Kumar and Scheme 2021 "as cited by the target".
   Evidence: the target's Table 11 lists "Kumar et al.39 | CNN/LSTM | 87.30 | 85.90 | 87.50 | 2022". § 2 gives these same three numbers to Tripathi (ref 18), and Tripathi's own abstract gives 85.93/87.27/87.51. So the Table 11 row is likely a mislabelled Tripathi result, and the target never describes ref 39's design separately.
   Fix: either justify the Kumar and Scheme classification from the target's text, or count it as unclassified, giving 2 of 6 (still the most common design). Update the table count and `prior_tally`.

9. **minor. Bibliographic error in reference 2.**
   Text at fault: "*Personal and Ubiquitous Computing*, 2018, 22(2), 185–199".
   Evidence: Crossref gives volume 22, issue 1, pages 185–199. The other five DOIs checked (Gallo and Corchs, Altharmani and Althobaiti, Park and Lee, Carvalho et al., Jeong et al.) match their titles, venues and years. The arXiv ids 2203.15250 and 2609.29820 match their titles.
   Fix: 22(1) in refs.json and the .bib.

10. **minor. linkedin.txt mis-states the authors' attribution.**
    Text at fault: "and attribute the gain to ICA plus frequency-domain filtering".
    Evidence: the target says "the primary contribution stems from the proposed six-phase preprocessing pipeline combined with architectural design in bidirectional temporal processing" (Additional state-of-the-art comparison). The rest of linkedin.txt matches the review: standing numbers, one recording per class, all three protocols, LOSO with calibration.
    Fix: "and attribute the gain mainly to a six-phase ICA and frequency-domain preprocessing pipeline".

Count: 10 findings (1 major, 9 minor).
