Evaluator: a language model separate from the writer

# Evaluation: Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech

Sources checked: target version of record (wiki doi-10.3389-fnrgo.2026.1696865, sc_text.txt; §§ 2.3, 2.4.1, 2.6-2.9, 3, 4.2-4.5, 5, 6, Tables 2-3); Jahangiri and Sepulveda 2019 (pmc-6299054-highgammastage, Abstract, Methods, Discussion); Cooney et al. 2022 (Sec. II-III); Rezazadeh Sereshkeh thesis Ch. 6; Nguyen et al. 2018 (Sec. 1, Table 2); Sarmiento et al. 2021; Zhu et al. 2025; the M05 and M12 audits; Crossref for all DOIs.

What holds: the standing comparison with Jahangiri and Sepulveda is a fair like-for-like anchor on the protocol axis (four covert syllables, 4 runs of 30 trials each holding one class, 10-fold CV within subject, 96.4%, online 2018-12, prior). No stronger matched prior was found among the cited decoders. The Cooney 34.29% figure is correct (mean hybrid imagined accuracy, chance 25%, +1.59 over EEG, trials randomized across blocks and runs). The § 4.2 arithmetic (6.84 and 43.00 points), the 32.21% vs 34.29% inconsistency, 67.69% vs 77.69%, 80.16% (+2.87, p = 0.10), 5.40% / 84.36% and the unused EMG (§ 2.4.1) all check against the paper. The "fNIRS adds nothing" reading is supported (77.29% vs 79.74%, t21 = 1.64, p = 0.12; authors' § 4.3 "fNIRS data did not contribute meaningfully" and § 5). The M12 count of 5 of 8 comes from per-study design labels in the audit (prior_tally with names), not keyword hits. Labels: Zhu et al. 2025 (SMC, Oct 2025) is correctly [concurrent] against a 2026-02 first public. All DOIs match their titles, venues and years.

## Findings

1. **Major. The review omits the counter-evidence that its own standing anchor reports, and overstates M12.**
   Text at fault: "The evaluation (M12) is behind and undoes the headline" (Verdict); "Nguyen et al. report the decisive control: block-recorded words decoded well, randomly ordered ones at chance [[7]]" (M12); "**State of the art:** with interleaved classes and nested cross-validation, 34.29% on four imagined classes (2022) [[3]]" (M12).
   Evidence: Jahangiri and Sepulveda [2], Discussion, state that with "an identical experimental protocol and analysis pipeline" the same authors recorded "mixed randomised trials in a single run" (20 dry channels, 20 trials per class) and reached "a grand average classification accuracy of 85%" on the same four classes (Jahangiri, Chau, Achanccaray and Sepulveda, EMBC 2018, doi:10.1109/EMBC.2018.8512724), and that raw EEG distribution properties were "virtually identical in all four blocks", concluding that "recording in blocks has little, if any effect on classification accuracy for this data". So (a) the best prior four-class interleaved result on the review's own reading list is 85% (EEG, 2018), not 34.29%; (b) the "decisive control" is Porbadnigk et al. 2009 (words, reported second-hand by Nguyen), which a read prior contradicts for syllables. The block confound remains a valid missing control, but "undoes the headline" asserts an outcome the paper's data do not show.
   Fix: Verdict: "...is behind and leaves the headline unverified: ..."; M12 state of the art: "with classes interleaved, 85% on the same four covert syllables (EEG, 2018), as Jahangiri and Sepulveda report for their earlier mixed-order study [[2]]; 34.29% for the only four-class hybrid design [[3]]"; replace "decisive control" with "Porbadnigk et al. (2009), as reported by Nguyen et al. [[7]], found block-recorded words decoded well and randomly ordered ones at chance; Jahangiri and Sepulveda found a smaller drop for syllables (96.4% blocked against 85% mixed, different headsets) [[2]]". Change the M12 table cell to the 85% figure or "–".

2. **Minor. The M12 count double-counts one recording protocol.**
   Text: "5 of the 8 cited decoders with available methods interleave classes" (Verdict, M12, Appendix).
   Evidence: the audit labels Panachakel and Ganesan 2021 as using "recordings of Nguyen et al. 2018"; the class order is a property of the recording, so distinct interleaved recording designs are 4 of 7. Rule ≥ 3 still met; the denominator also leaves 7 of 15 cited decoders unclassified.
   Fix: "4 of the 7 distinct recording designs among the cited decoders with available methods (8 decoders; one reuses another's recordings) interleave classes; 7 further cited decoders are unclassified."

3. **Minor. Rezazadeh Sereshkeh value, year and source mismatch.**
   Text: "Rezazadeh Sereshkeh et al. (2019), 68.9% on yes, no and rest [[4]]" (M05 state of the art).
   Evidence: [4] is the 2018 thesis, which gives 68.9 ± 19.3%; the 2019 article [12] reports 70.45% as the target cites it (§ 4.2), and the review's own § 4.2 arithmetic uses 70.45%.
   Fix: "Rezazadeh Sereshkeh et al. (2019), 70.45% on yes, no and rest [[12]] (68.9% in the thesis chapter [[4]])".

4. **Minor. `<!--calc-->` on an inference; arithmetic slightly off.**
   Text: "Block drift, muscle and visual differences predict this pattern without phoneme imagery<!--calc-->." and "leaves about 16 trials of each test trial's own block in training<!--calc-->".
   Evidence: the first sentence contains no arithmetic; it is an inference. For the second, 19 other trials × 0.8 = 15.2.
   Fix: "Block drift, muscle activity and visual cue differences could produce this pattern without phoneme imagery." and "about 15 trials".

5. **Minor. "Loses 2.45 points" treats a non-significant difference as a loss and ignores a confound.**
   Text: "Both earlier studies gained from fusion; this one loses 2.45 points for imagined and 0.74 for perceived phonemes".
   Evidence: p = 0.12 and p = 0.45 (§ 3). The hybrid and EEG models also used different L2 settings (α = 10^-4 vs 0.4 for imagined, § 2.8), and the beta-coefficient hybrid reached 80.16%, above EEG alone. "Adds nothing" holds; "loses" does not.
   Fix: "this one gains nothing (2.45 and 0.74 points below EEG alone, p = 0.12 and 0.45, with different regularization for the two models)".

6. **Minor. Sarmiento location and condition.**
   Text: "Sarmiento et al.'s result is set aside as binary (§ 4.2)".
   Evidence: § 4.2 itself describes the voting; the explicit "relies on binary classification" is in § 4.5 (cross-subject 67.76%). The 85.66% is for the BD2 database only (BD1: 65.62%), with a random 70/30 split within one-vowel runs.
   Fix: "(§ 4.2, § 4.5)" and "85.66% over five vowels (one of their two databases)".

7. **Minor. fNIRS comparison across class counts.**
   Text: "Its fNIRS alone reaches 27.75%, against 63.6% for fNIRS alone with 15 s trials in the ternary study [[4]]".
   Evidence: four classes (chance 25%) vs three classes (chance 33%); the thesis also gives 59.0% at 8 s.
   Fix: add "(chance 25% and 33%)".

8. **Minor. Table cells mix slots and conditions.**
   Text: M05 usual approach "Interleaved classes; EEG and fNIRS fused (2)"; M12 state of the art "[[3]] (2022): 34.29%, four classes, interleaved".
   Evidence: class order is the M12 design, not a sensor design; the M12 cell cites a hybrid four-word result (a mean over six four-class word sets) for a protocol slot whose matched interleaved four-class value is 85% (finding 1).
   Fix: M05 cell "EEG and fNIRS, classifiers or subnetworks fused (2)"; M12 cell per finding 1 or "–".

9. **Minor. Length.** Prose before the Appendix is 4,314 characters, but with the rendered 13-components table it is 7,285, above the 7,000 limit if the table counts. Fix: trim the M12 state-of-the-art line and the Appendix-like counts in the M05 usual-approach line.

10. **Minor. Process notes in JSON.** `verification_status.open_items` in <slug>.json contains "has no source text in the collection" (twice) and figure-reading notes. Fix: rewrite as paper-level facts, e.g. "The 2019b article's 70.45% is as the target cites it; design labels follow the thesis chapter that reproduces it", and drop the figure note.

11. **Minor. linkedin.txt goes beyond the review.**
    Text: "the band most exposed to muscle and drift" and "while most cited studies interleave classes".
    Evidence: the review ties gamma to muscle only; drift is a low-frequency effect. The review says 5 of 8 with available methods, not most cited studies (5 of 15). The post also inherits finding 1.
    Fix: "the band most exposed to muscle activity"; "while 5 of the 8 cited studies with described methods interleave classes"; add "the same group that set the 96.4% reported 85% with mixed trial order".

Count: 11 findings (1 major, 10 minor).
