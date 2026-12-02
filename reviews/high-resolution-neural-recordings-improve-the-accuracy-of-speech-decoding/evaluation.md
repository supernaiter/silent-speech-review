# Evaluator: a language model separate from the writer

Review: high-resolution-neural-recordings-improve-the-accuracy-of-speech-decoding (Duraivel et al., Nature Communications 14:6938, 2023). Date: 2026-12-02.
Checked against: the target text (wiki pmc-10628285-uecog, source/text.txt and article.xml), the released code (coganlab micro_ecog_phoneme_decoding v1.0, Zenodo 10.5281/zenodo.8384194), the source texts of Kellis 2010, Milsap 2019, Makin 2020, Muller 2016, Ramsey 2018, Spalding 2026 and Chen 2024 in the wiki, Crossref for all 12 DOIs, and the published topic tables in silent-speech-review/components.

Severity counts: High 2, Medium 6, Low 6 (14 findings).

## Checked and confirmed (no change needed)

- First public date: bioRxiv 10.1101/2022.05.19.492723, posted 2022-05-20 (Crossref), same title and authors. Target month 2022-05; [concurrent] 2021-11 to 2022-11; priors before 2021-11. The window is set correctly. Chiang 2021 (2021-06), Trumpis 2021 (2021-03), Muller 2016 (2016-08) and Proix 2022 (bioRxiv 2021-01) are correctly prior. Spalding (bioRxiv 2025-08) and Chen (2024-03) are correctly [later].
- All DOIs resolve to the stated works with the stated volume and pages: 10.1038/s41467-023-42555-1 (14, 6938), 10.1088/1741-2560/7/5/056007, 10.3389/fnins.2019.00060, 10.1038/s41593-020-0608-8, 10.1109/EMBC.2016.7591001 (1528-1531), 10.1038/s41467-026-75455-1 (17, 8716), 10.1088/1741-2552/ac02dc, 10.1088/1741-2552/abd460, 10.1101/2024.03.11.584533, 10.1016/j.neuroimage.2017.10.011, 10.1101/2025.08.21.671516.
- Code claims: `cvpartition(labels,'KFold',numFolds,'Stratify',true)` (phonemeAnalysis/pcaLinearDecoderWrap.m:31; the same in scoreSelect.m for the nested search), `numFold = 20` (phonemeDecoder.m:72). No `rng` or seed call anywhere in the release. Folds are stratified by phoneme label only, with no grouping by token or block. The seq2seq network is not in the release. All three claims hold.
- The seq2seq comparison is confirmed in Methods: "we held 20% of trials for testing" and "we trained an SVD-LDA model (5-fold cross-validation; analogous to 20% held-out)".
- The following match the source exactly: the 71% / 36.7% / 36.5% values with chance 25% (Fig. 4c legend), Intan at 20,000 samples/s and Natus at 2,048 samples/s (Methods), "but some repeated different speech tokens" (Methods), 35% (Abstract) against 36% (Results), mean age 28.5 (Results) against 30 (Methods), S1 0.91/1.4 bits (Results) against 0.99/1.68 bits (Fig. 6c legend), and the restriction to S1 and S2 (Results).
- M05 counts: 29 = HD only 14 + clinical only 8 + mixed 7; micro in any participant 3 (Kellis 2010, Leuthardt 2011, Milsap 2019); within-array subsampling in production 1 (Makin 2020). The population is 40 (P01–P41 without P14). All of these are labelled pattern match. They agree across text, table, slots.json, extra.json and the audit.
- Deciding priors: Kellis 2010 (16-electrode 4×4 micro grids, one patient, 1-mm spacing), Milsap 2019 (1-mm pitch, "vSMC: 36 (32 μ, 4 SD)", lower density "significantly worse", 1-mm coverage "ideal"), Makin 2020 ("every other channel … nominally 64 instead of 256", "about four times greater", "8-mm rather than 4-mm"), and Muller 2016 (128 electrodes at 2 mm, subsampled to 4 and 8 mm, improvement "across all three patients", heard CV syllables). All are confirmed in their sources.

## Findings

### 1. High: the M12 state-of-the-art protocol is mislabelled and its conditions are missing
- Location: M12 "**State of the art:**" line; 13-components table M12 SOTA cell; extra.json and the audit `state_of_the_art_…` metric ("leave-one-subject-out").
- Evidence: Chen et al. evaluate unseen participants by 5-fold cross-validation over participants, run separately for male (n=20) and female (n=23) participants: "We conducted 5-fold cross-validation separately for male (n=20) and female (n=23) participants … used data from four-fold participants to train … evaluate … on the remaining one-fold participants" (Results, "Multi-Subject Model: Evaluation on Participants Outside the Training Set"). Only the abstract calls this "leave-one-out". The metric is spectrogram PCC for speech synthesis from ECoG/sEEG. It is not phoneme classification, and the review gives no task, signal or vocabulary condition. The review also does not say that no number in this line can be set against the target's accuracy.
- Fix: "**State of the art:** unseen-participant evaluation by 5-fold cross-validation over participants, spectrogram PCC 0.765 for speech synthesis (Chen et al. 2024 [later]); a protocol yardstick, with no number comparable to phoneme accuracy." Use the same wording in the audit and extra.json. As a shorter alternative, cite Spalding's held-out target-patient alignment, which uses the same task and arrays.

### 2. High: the M05/M06 state of the art is lower than the target, and the review does not say so
- Location: M05 and M06 "**State of the art:**" lines; M06 sentence "decoders and cohorts differ, so these are not like-for-like (inference)"; table M05/M06 SOTA cells.
- Evidence: Spalding et al. use the same 128/256-channel arrays, the same 9-way phoneme set (chance 0.11), all three positions, a speech repetition task and 20-fold cross-validation. They report 0.24 patient-specific and 0.31 aligned cross-patient (Results, Fig. 4a). The target reports "All = 36.6%" with the same chance of 11.11% (Fig. 4b legend). This is the closest like-for-like comparison in the review, and the later same-group result is lower: 0.24 against 0.366, which is 12.6 points or about 34% relative lower (inference). That bears directly on the "best phoneme decoding scores" claim. Spalding's main text does not say whether S1–S4 are among its eight patients (four with 128 channels and four with 256, against the target's three and one; the cohort is listed in Table S1). The SOTA line in M05 also gives no gap or direction.
- Fix: in M06, replace "decoders and cohorts differ, so these are not like-for-like (inference)" with something like: "Under the same nine classes and arrays, the later patient-specific PCA-SVM decoder scores 0.24, below the target's 36.6% (inference: decoder and windows differ; patient overlap not stated) [6]." In M05, add "below the target's 36.6%" to the SOTA line. Optionally add the gap to the "best scores" bullet. To stay within the limit, cut finding 5's sentence.

### 3. Medium: the cohort confound leaves out the largest differences (age, disease, electrode count)
- Location: "Where the claims outrun the evidence", first bullet; Verdict sentence on the gain over standard recordings.
- Evidence: the µECoG cohort has "mean age = 53" and three movement-disorder DBS patients and one tumour patient (Results; Methods, Participants). The controls are epilepsy patients with mean age 28.5 or 30. The Fig. 2c legend gives "total number of electrodes in each grouping, standard IEEG: 60, S1: 111, S2: 111, S3: 63, S4: 149". That is 60 significant electrodes pooled over 11 control patients against 63–149 per µECoG subject. The 4-way decoder uses significant SMC electrodes per patient (Results), so the comparison also confounds electrode count and coverage with pitch (inference). The review gives a separate line to the 28.5-versus-30 discrepancy but does not mention the 53-versus-about-30 age gap.
- Fix: extend the first bullet with "… patients (mean age 53, DBS or tumour) against eleven epilepsy-unit patients (28.5), with 60 significant IEEG electrodes pooled across all eleven against 63–149 per µECoG subject (Fig. 2c) …". Shorten the Inconsistencies bullet to make room (see finding 7).

### 4. Medium: the authors' concession is paraphrased, not quoted, and their own disclosures are not credited
- Location: first "Where the claims" bullet ("concede no 4-mm HD-ECoG comparison (Discussion)"); Subsampling bullet; Verdict ("rests on subsampling in two of four subjects").
- Evidence: the exact text is "Our work is limited by not providing a direct comparison of decoding performance against high-density ECoG (4-mm inter-electrode spacing)", followed by "Due to this limitation, we performed a subsampling analysis" (Discussion). The S1/S2 restriction is also disclosed with a reason: "we focused on S1 and S2 as they both had the requisite SNR and amount of data for our decoding analyses" (Results). The fairness rule asks the review to quote authors' caveats in full and credit them before criticising.
- Fix: quote the limitation sentence verbatim and add "and answer it with subsampling". In the Subsampling bullet, write "restricted, as the authors state, to S1 and S2 for SNR and data (Results)" in place of "S3 and S4 are not reported".

### 5. Medium: the authors' own argument is presented as an overreach
- Location: "Best phoneme decoding scores…" bullet, sentence "Earlier work classified up to 39 phonemes from over about 10 minutes of speech, the target 9 from at most 2.5 minutes (Discussion)."
- Evidence: the Discussion uses exactly this contrast to argue that the target's result is stronger: "we developed a 9-way phoneme decoder and reported stronger accuracy metrics from intra-operative data with total spoken durations of ≤ 2.5 minutes". As written, the review states it as if it were the reviewer's finding.
- Fix: attribute it ("The authors contrast 9 classes from ≤2.5 min with up to 39 from >10 min (Discussion), which makes the score claim class-count dependent"), or delete the sentence. Deleting saves about 120 characters, which pays for findings 2 and 3.

### 6. Medium: the M05 verdict does not name its rule clause, and its precedent sentence overreaches
- Location: Verdict, sentence 2 ("… precede it with the same direction of effect"); M05 final sentences ("The addition is scale … Verdict: standard.").
- Evidence: Kellis 2010 makes no density comparison. It reports variation between electrodes 1 mm apart ("variation of nearly 30% in the classification accuracies (for the same word) of individual electrodes spaced 1 mm apart", Discussion). So "the same direction of effect" holds for Milsap, Makin and Muller but not for Kellis; verdict.json says "the last two", the body says all four. Milsap's density effect also comes from a comparison across subjects ("demonstrated by subjects with only standard-density … coverage", Discussion), the same design the review criticises in the target. On the rule itself: `ahead` fails because 3 of 40 priors already used micro-scale arrays in production decoding (Kellis, Leuthardt, Milsap). The scale of the target (128–256 micro contacts in every subject, against at most 32 in any prior) is unmatched in the 40 (inference from the audit). The resolution effect, however, has within-array evidence in only S1 and S2, so `standard` under "difference not supported well enough to call" is defensible. The review should say that, not leave it implied.
- Fix: Verdict sentence 2 → "… precede it; Milsap, Makin and Muller report the same direction of effect." M05 closing → "The addition is scale (128–256 micro contacts per subject; at most 32 in a prior). With the density effect shown within-array in two subjects, the difference is not supported well enough to call: standard."

### 7. Medium: process notes and pipeline wording in JSON and in the published references
- Location and evidence:
  - `<slug>.json` and extra.json `verification_status.target_read`: "supplementary figures and tables (e.g. Supplementary Fig. 14, Supplementary Tables 1-6) were not available and were not read".
  - `verification_status.open_items`: "month not confirmed from its source", "not stated in the available text".
  - notes.json `target.read.pdf`: "supplementary figures not available".
  - M05 audit, new key `prior_tally_high-resolution-…`.`target_cited_prior_decoders`: "Jiang 2016 EMBC not in the wiki". The same wording in the M06/M12 audits ("not in the wiki", `correction_triage`) is pre-existing published content and is outside this review's scope.
  - Reference 1 in the published review: "Read as the published version (PMC10628285, 2023-11-06)". This is process narration in the public text.
- Fix:
  - target_read → "full text, figure legends and tables (JATS XML); supplementary material: Supplementary Fig. 14 and Supplementary Tables 1-6 outside the record". Better still, state only what was used: "main text and figure legends".
  - open_items → "Wandelt 2022 [concurrent]: month to be fixed from its source"; "Sheth 2019, Angrick 2020: electrode scale unstated in their texts".
  - notes `read.pdf` → "Fig. 1-6 legends from JATS XML".
  - Audit key → "Jiang 2016 EMBC (target ref. 7) outside the ledger".
  - Reference 1 → "Target. Published version PMC10628285 (2023-11-06); first public as bioRxiv … (2022-05-20)."

### 8. Medium: a target-cited prior outside the ledger is not named in the review
- Location: M05 section and Appendix (M05 topic).
- Evidence: the target cites Jiang et al. 2016 EMBC, "Decoding speech using the timing of neural signal modulation" (ref. 7), a prior speech decoder that is not in the ledger. The rules require such priors to be named and described through the target's citation. They appear only in the audit. The target also cites Muller, Hamilton et al. 2016 J. Neural Eng. on "Spatial resolution dependence on spectral frequency in human speech cortex" (ref. 27). Because of that, "neither it nor Milsap et al. is cited" is literally true of the EMBC paper but reads as if the target ignored that group's resolution work.
- Fix: in the Appendix M05 line, add "Target-cited prior outside the ledger: Jiang 2016 EMBC (target ref. 7; HD-ECoG, scale per the target)". In M05, add "(the target cites the same group's 2016 spatial-resolution analysis, ref. 27)" after "neither … is cited", or drop the missed-citation clause.

### 9. Low: the 35% / 36% / 34-point inference mixes medians and means
- Location: Inconsistencies bullet ("while the Fig. 4c medians differ by about 34 percentage points (inference)").
- Evidence: Fig. 4c marks medians with red lines, but the legend does not say whether 71% / 36.7% / 36.5% are medians or means. The Results calls the 36% an average ("on average, µECoG outperformed … by 36%"). If the legend values are medians, a mean difference of 35–36 points is not inconsistent with a 34-point median difference.
- Fix: delete the "while the Fig. 4c medians …" clause (saves about 60 characters) and keep "Abstract 35%, Results 36%". The Question already asks how they were computed.

### 10. Low: the token-leakage location is wrong and the point does not apply to S4
- Location: "Token leakage (M12)" bullet ("Each non-word was repeated three times (Fig. 1d)").
- Evidence: the repetition is stated in Results ("three task blocks (52 unique tokens per block; three repetitions overall)"). S4 "completed one block", so S4 has no repeated tokens. The code confirms label-only stratification with no grouping.
- Fix: "In S1–S3 each non-word appears three times (Results) and folds are stratified by phoneme label only (code) …".

### 11. Low: the CTC-RNN result is not like-for-like with the target's seq2seq
- Location: M06, "a later patient-specific CTC-RNN did not beat chance (PER 87.1% versus 88.4%) [6]".
- Evidence: Spalding uses a CTC-RNN scored by phoneme error rate over seven patients, excluding S3 "due to a limited data amount". The target uses an LSTM encoder-decoder with teacher forcing, scored by per-position accuracy in S1 and S2. The quote also attributes the failure to "our limited amount of data paired with the complex CTC-RNN decoding model".
- Fix: "a later patient-specific CTC-RNN (PER, seven patients) did not beat chance, which its authors attribute to limited data [6]".

### 12. Low: the Ramsey comparison needs its conditions, and it contradicts verdict.json
- Location: "Best phoneme decoding scores" bullet; verdict.json `position` ("is not like-for-like with any earlier result").
- Evidence: Ramsey's 71.9% is the mean of five subjects (spatiotemporal matched filter) on four isolated phonemes, with empirical chance 29.4% (Table 2). Its own SVM row gives 72.9%. The target's 71% is the Fig. 4c central value over four subjects, for four vowels in position 1 of non-words, with theoretical chance 25%. Both are about 42–46 points above their chance (inference). So "level with" is fair, but the body treats it as comparable while verdict.json says no earlier result is like-for-like.
- Fix: in the body, write "71.9% (mean of five, isolated phonemes, empirical chance 29.4%)". In verdict.json, replace the last clause with "… and the best-score claim (Results) is matched by HD-ECoG on four phonemes [Ramsey 2018] and exceeded by none of the same-class later results".

### 13. Low: the Muller 2016 precedent in the Verdict lacks its perception label
- Location: Verdict sentence 2 ("a subsampled 128-electrode 2-mm thin-film array [5]").
- Evidence: Muller decodes heard CV syllables over STG (Sec. II.B), outside the production population (Appendix). Only the M05 body says "for heard syllables".
- Fix: "… a subsampled 2-mm array for heard syllables [5] …" (about the same length after dropping "128-electrode").

### 14. Low: the same-group prior sentence claims more than the notes show
- Location: M05, "The same group had recorded speech-task micro-ECoG with these LCP arrays before [7], [8]."
- Evidence: Chiang 2021 shows an "Example LCP-TF electrode human intraoperative recording to study speech and language" (caption). Trumpis 2021 records human µECoG "during acoustic stimulation with words and non-words" (Methods), which is listening, and the notes do not establish that LCP arrays were used.
- Fix: "The same group had recorded human micro-ECoG intraoperatively for speech [7] and during heard words [8], without a decoder."

## Length

The body is at 6,993 of 7,000 characters, so the fixes must cut as much as they add. Cutting the 39-phoneme sentence (finding 5), the 34-point clause (finding 9) and the 28.5/30 age line (folded into finding 3), and dropping "128-electrode" (finding 13), frees about 300 characters. That covers the additions in findings 2, 3, 4 and 6.
