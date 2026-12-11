Evaluator: a language model separate from the writer

# Evaluation: Inner Speech Recognition Using EEG Signals with Reservoir Computing (kyutech-neuro157-innerspeech)

Version check: the source in the paper's folder is the IJABC article itself (institutional repository copy, 19 pages, abstract with "400, 500, and 600 units"). J-STAGE gives "Published: June 05, 2025" for doi 10.60401/ijabc.117, which matches the review. The challenge papers were presented at ABC 2025 (IEEE proceedings dated 2025-04-21), so every challenge entry is correctly labelled [concurrent].

Checked against the paper: Table 1, Table 2, Table 3, Sec. 5.1, Sec. 6.1, Sec. 6.2, Sec. 6.4, Sec. 7 and the reference list. I also checked the challenge overview PDF (J-STAGE 2025_104, Tables 2 and 3 and Sec. 3.2), the thesis chapter 5.3, the Moinnereau 2018 PDF (arXiv 1804.10322v1), Bianchi on arXiv and Crossref, and every DOI through doi.org or Crossref.

## Findings

1. **major — The standing "No shared measure" is wrong, because an organizer-scored result on a shared held-out test exists for this very method.**
   - Text at fault: Verdict sentence 1, "No shared measure: ... no earlier result exists on the same challenge recordings, and today the only figures on them come from [concurrent] challenge entries under other splits". The same claim appears in verdict.json (`standing.at_publication`, `basis`, `short`) and in the M12 Appendix line "The challenge overview ... excluded".
   - Evidence: the challenge overview [11] scores all seven final submissions on the organizers' unseen test set (Sec. 3.2: train on three sessions of eight subjects, then test on a fourth session and on two unseen subjects). Its Table 2 lists S-ID 177, "Inner Speech Recognition Using EEG Signals with Reservoir Computing, bidirectional RC", at 23.3% (F1 24.0) in the cross-subject column. The other entries in that column are: LSTM (130) 19.57%, EEGCNN-GRU (183) 20.98%, light BERT (131) 16.5%, and the random-forest entries (143, 147) at 78.5% and 68.29%. The organizers treat the random-forest figures as not credible, since Table 3 puts those entries at 0.50 and 0. Table 3, a second unseen-test table, gives the RC entry 16.53 / 16.51 against 16.95 / 16.68 for the LSTM, with the remaining entries at 0. The overview's text says "Team 'Silent Whisperers' (Team 130) was champion and Team 'Army' (Team 177) was runner up". The target cites this overview as its ref. [22], yet reports none of these figures.
   - The claim that no earlier result exists is correct: there are no prior decoders on these recordings. But a matched [concurrent] comparison does exist, with the same split, the same scorer and the target's own method. The M12 audit excluded the overview as having "no decoder of its own", so its results tables were missed.
   - Fix: restate the standing as follows. There is no prior result on these recordings. On the organizers' shared unseen test, the bidirectional reservoir scored 23.3% cross-subject, above the [concurrent] LSTM (19.57%), CNN-GRU (20.98%) and BERT (16.5%) entries, and it placed runner-up. In the second table it scored 16.53%, at chance, as did every entry. Add to "Where the claims outrun the evidence" that the article reports only its own random-split 18.94% and omits the organizer-scored figures. Update the `standing` fields, `short` and the M12 Appendix population, keeping the overview as a source of results rather than a decoder.

2. **major — The noise argument treats a five-repeat mean as one test of about 340 trials, so it overstates how weak the result is.**
   - Text at fault:
     - "The margin over chance, the 1.72-point bidirectional gain at 600 units and the 1.33-point lead over GRU each sit within about one binomial standard error of a test set of roughly 340 trials" (Verdict).
     - "Without a chance test, 18.94% is about one binomial standard error above chance on roughly 340 trials" (M12).
     - "the paper does not show the transfer works above chance" (Verdict).
     - The same claims appear in `short` and `position`.
   - Evidence:
     - Sec. 5.1 says "each experiment was repeated five times", and Tables 1 and 3 report mean ± SD over those repeats.
     - At chance on about 340 trials, one repeat has a standard error of about 2.0 points. The mean of five random splits therefore has about 0.9 points (2.0/√5)<!--calc-->, which puts 18.94% about 2.5 standard errors above 16.67%<!--calc-->. Using the reported repeat SD of 1.02, the margin is about 5 standard errors<!--calc-->.
     - For bidirectional against unidirectional at 600 units, the binomial standard error of the difference of two five-repeat means is about 1.3 points (2.9/√5)<!--calc-->, so the 1.72-point gain is about 1.3 standard errors. Using the reported SDs (1.02 and 0.46) gives about 3.4 standard errors<!--calc-->.
     - Only the lead over GRU stays inside the noise: 1.33 points against about 1.3 standard errors with the reported SDs (1.02 and 2.78)<!--calc-->.
     - The real problem is the selection on test data (finding 3): the best of many swept configurations is reported on the same splits. That inflates the margin by an unknown amount, but it is not the same as "one standard error".
   - The ~340 inference is itself plausible. The overview gives 25 trials per class per session and labelled training data from three sessions of eight subjects, which is about 3,600 trials, so a 10% split is about 360<!--calc-->. The fact can be added as corroboration.
   - The reported repeat SDs (about 1.0) are half the binomial SD expected for one repeat of about 340 trials (about 2.0). That mismatch is worth a question to the authors.
   - Fix: rewrite these sentences. Say that the five-repeat mean is about 2.5 binomial standard errors above chance before any correction for choosing the best configuration on the same test data, and that this correction is what is missing. Keep the GRU lead as within noise. Do not call the 600-unit gain within noise; the paper's own Table 1 already defeats "all sizes" (finding 3).

3. **major — The M12 section credits the selection-on-test flaw with undoing conclusions that other evidence already undoes, so it does not show what tuning on test data actually undoes.**
   - Text at fault: "This undoes two named conclusions: that bidirectional reservoirs 'consistently' outperform unidirectional ones (Abstract), and that the method 'was better at recognizing inner speech than other methods like LSTM and GRU' (Sec. 7)."
   - Evidence:
     - The abstract's "consistently ... across all reservoir sizes" is contradicted by the paper's own Table 1, where unidirectional leads at 400 units (17.44 vs 16.61), and by Sec. 6.2 ("not consistent across all reservoir sizes"). That is an internal inconsistency, already listed in "Where the claims outrun the evidence". It is not an M12 consequence.
     - The GRU conclusion fails on spread: 18.94±1.02 against 17.61±2.78 is about 1.0 standard error<!--calc-->, and that holds whether or not tuning used test data.
     - What selection on test data does undo is less clear-cut. It undoes the paper's specific "optimal" settings (Sec. 6.1, e.g. "leak rate of 0.15 achieved the highest accuracy (17.72%)"). It also undoes the size of the margin over the baselines, because Sec. 6.3 says nothing about the DRNNs being tuned with the same care.
   - Fix: tie M12 to the conclusions it actually undoes, namely the Sec. 6.1 "optimal" parameter claims and the reported advantage over baselines that were not tuned equally. Point the "consistently" claim to the internal-inconsistency bullet. Alternatively, keep M12 only for the GRU and LSTM claim and state the mechanism: a test-tuned reservoir set against baselines whose tuning is not described.

4. **minor — The usual approach for M06 is drawn only from [concurrent] entries, so it has no prior population and misses close relatives the target cites itself.**
   - Text at fault: "Usual approach: All five other decoders on the same recordings, all [concurrent] ..." and the table cell "Of 5 concurrent decoders on these recordings".
   - Evidence: the rules judge the usual approach at the target's time. The target's own reference list contains prior inner-speech and imagined-speech EEG decoders:
     - [5] Brigham 2010
     - [6] Min 2016, an extreme learning machine: a fixed random hidden layer with a least-squares readout, on imagined vowels
     - [7] Nguyen 2017, Riemannian features
     - [9] van den Berg 2021, CNN
     - [10] Cooney 2019, CNN
     - [11] Abdulghani 2023, LSTM
   - Min 2016 is the nearest prior design: a fixed random network with a ridge-type readout on imagined-speech EEG, but not recurrent. It belongs in the counterexample hunt for M06, which the review does not mention.
   - Fix: give the usual design for six-class inner-speech EEG decoders before June 2025 from the prior population (with denominator), and name Min 2016 as the closest prior fixed-random-weight decoder. Keep the same-recordings entries as the matched comparison.

5. **minor — Moinnereau 2018 is used as a precedent that makes the reservoir "standard", but it is a perception study, and the review contradicts itself on this point.**
   - Text at fault: "is standard: a reservoir decoded speech-related EEG in 2018 [3] ... no screened study applies one to inner speech earlier".
   - Evidence: the arXiv PDF confirms the details (three heard vowels, 8 subjects, 64 channels, 83.2% vs 48.6% for the DNN, 5-fold cross-validation, chance 33.3%). The rules exclude perception studies when the setting is production, and inner speech is production.
   - Without that study, the "standard" verdict rests on the reservoir being shown once and not clearly beating chance. Finding 2 weakens the second leg, and finding 1 adds the organizer cross-subject 23.3%.
   - Bianchi 2021 is correctly cited: Crossref confirms TNNLS 32(5):2169-2179, 2021, and the arXiv v1 is dated 2018-03-21. Bianchi already contains the bidirectional reservoir, the reservoir model space and the dimensionality reduction. That makes the stronger case that the target's bidirectional design is a transfer, not a new design, and the review should say so explicitly.
   - Fix: keep Moinnereau as an out-of-setting precedent labelled as heard speech. Base "standard" on Bianchi (the bidirectional reservoir and model-space pipeline exist already, applied here unchanged). Decide explicitly whether a first application to inner-speech EEG, runner-up on the organizers' test, earns `ahead` by first demonstration; given Table 3 at chance, `standard` remains defensible, but the reason must be stated.

6. **minor — The body is over the length cap.**
   - Text at fault: everything before "## Appendix" is 7,433 characters without the calc markers (7,510 with them)<!--calc-->.
   - Fix: cut about 450 characters. Candidates are the repeated state-of-the-art line in M12 ("As for M06 ...") and the Spanish-cohort bullet's thesis detail.

7. **minor — The state-of-the-art figure differs from the organizer's table.**
   - Text at fault: "the highest 49.97% on a held-out session [2]".
   - Evidence: Suri's paper reports test accuracy 49.97% (recall 48.97%). The organizer's Table 2 lists S-ID 183 at 48.97 (accuracy) / 48.90 (F1) subject-wise, and Table 3 lists it at 0.
   - Fix: say "49.97% self-reported (48.97% in the organizers' table)". Note that the entry scores 0 in the organizers' second unseen-test table, which weakens it as the state of the art.

8. **minor — The tie at 200 units is left out.**
   - Text at fault: the review treats 600 units as the single best configuration.
   - Evidence: Table 1 gives bidirectional 200 units the same 18.94% (±1.03) as 600 units, which further undercuts the abstract's statement that 600 "surpasses all other configurations".
   - Fix: add this in a short clause to the internal-inconsistency bullet.

Checked and correct:
- the quotes from Sec. 6.2, Sec. 6.4 and Sec. 7, and the abstract unit sizes
- the five-announced, three-listed parameters (Sec. 6.1)
- the times in Table 3, and 2.85/0.41 ≈ 7×
- Tasin 2412.17824 describing a Spanish four-word cohort
- every DOI: ijabc.104, .115, .116, .117 and .118 resolve to the stated titles; the two ABC64332 DOIs match on Crossref; the thesis DOI resolves through JaLC
- no banned wording before the Appendix ("wiki" appears only in reference link labels)
- `short` has no slot codes
- state-of-the-art cells are all "–"

Count: 8 findings (3 major, 5 minor).
