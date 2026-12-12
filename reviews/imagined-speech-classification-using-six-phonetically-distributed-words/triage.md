# Triage: Imagined Speech Classification Using Six Phonetically Distributed Words

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | The target's own wavelet SVM pipeline scores 18.14% on the six UNL-CONICET words (§ Comparison With Another Dataset). That is the same task and per-subject 5-fold scheme as Lee et al. 2021 (45.00%, Abstract) and Lee et al. 2020 (31.40%, Abstract). Alzahrani et al. 2024 (Sec. 3) list 60.42% and 72.36% as subject-independent results. | standing set to "below the best"; basis, prior_best and today rewritten; Verdict sentences 1-2; refs lee2020classification and alzahrani2024systematic added; notes s2, r1, r1b |
| 2 | accept | The review's own M12 argument rules out ranking 28.61% against 45.00% across recordings. | `short` and Verdict now lead with the shared measure; 28.61% is stated as having no comparator |
| 3 | accept | Van Dyck and Van Hulle 2026: "strongest best-model accuracy reaching 62.7% on the BCI 2020 dataset" (Abstract). The Discussion attributes the 62.7% and 60.3% results to "multiple consecutive imagined-speech repetitions within a trial". BCI 2020 targets are command phrases. | M07 State of the art line, M07 table cell, audit state_of_the_art and read entries; notes l1f-l1h |
| 4 | accept | Cooney et al. 2020 Sec. 3.5: 18.26% is the original paper's SVM result; their reproduction gives 18.71% (intra) and 18.36% (inter). | M12 sentence; ref 5 note; notes p1b, p1c |
| 5 | accept in part | Distinct-set counts added: 4 sets behind the 9 contrast-built decoders and 11 sets behind the 12 task-defined ones. Rejected part: doi-10.1371-journal.pone.0212620 does have source text in the collection (sc_text.txt, about 75 kB), which describes a short and a long imagined word (class 2 and class 4) combined with motor imagery, so it stays classified. | Verdict sentence 3; Appendix; audit distinct_word_sets key; M07 slot note |
| 6 | accept | Lee et al. 2021 use 32 training and 8 test trials per class (Sec. IV-A). The standing now rests on the paper's own 18.14% under the same cross-validation scheme. | Verdict sentence 1 wording; standing |
| 7 | accept | The confound is participants plus stimulus language. | M12 confound sentence |

Accepted 6, accepted in part 1, rejected 0.
