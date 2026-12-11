Evaluator: a language model separate from the writer

Evaluation of the review of Cherif, "Lip Reading with Deep Learning: A Comprehensive Analysis of Model Architectures" (Research Square, doi:10.21203/rs.3.rs-6502053/v1, posted 2025-04-23). Evaluation date: 2026-12-11.

What I checked: the target text against every number and quote in the review; the M06 and M12 audits (all 12 includes, 9 unique, and a sample of the 555 exclusions); the source passages of Lu and Li 2019, Kanamaru et al. 2023, Aripin and Setiawan 2024, and Pourmousa and Özen 2024; the DOI and arXiv ids of all 7 references; the review's own arithmetic; the format gates (check_review.py: 0 FAIL, 0 WARN, body 6,929 characters).

What holds: "no shared measure" is the right standing, since the corpus is used by no other work. The factual findings all hold against the text. Table I lists ten words (labels 0-9), but Sec. III.C says "(9 in this case)", and its own one-hot example rows have ten columns. Sec. III.D names five architectures and Tables III-IV report four, with TimeDistributed + LSTM missing. LipNet is credited to "Chung and Zisserman [2]", and [2] is "Lip reading sentences in the wild". Reference [1] is a non-existent ECCV 2016 "Lip reading with CNNs". The Wand, Koutník and Schmidhuber 2016 lipreading paper is ICASSP 2016, doi 10.1109/ICASSP.2016.7472852, arXiv 1601.08188, both of which resolve to "Lipreading with Long Short-Term Memory". The arithmetic is right: train_test_split with test_size 0.2 on 546 gives ceil(109.2) = 110; 108/110 = 98.18%, 105/110 = 95.45%; Wilson 95% intervals 93.6-99.5% and 89.8-98.0%; ln 10 = 2.303. All DOIs match their titles, venues and years. Lu and Li's numbers match their text: 88.2% vs 84.9%, six speakers, digits, random 80/20.

## Findings

1. **Major: the M12 `behind` verdict rests on a study outside the review's own inclusion rule, and with it removed the three-work minimum is not met.**
   Text at fault: "Evaluation (M12) is behind the best comparable work: 3 of 9 earlier self-recorded word lip-reading classifiers keep a test set apart from training and tuning data (Appendix), Kanamaru et al. with unseen test speakers [3]", and "Verdict: behind against the best comparable work, Kanamaru et al., …; 3 earlier studies meet the condition (Appendix)."
   Evidence: the inclusion rule covers "closed word, phrase or digit sets". Kanamaru et al. recognise 15 isolated single sounds, and the paper itself separates the categories: "The recognition targets in the lip-reading field are roughly classified into three categories: single sounds …, words …, and sentences", and it defers words to future work ("we will develop them into words and sentences in the future"). Kanamaru also fails the condition being counted. It describes only "15 subjects in 3 groups as training data and five subjects in the remaining 1 group as test data", with no validation or tuning set. It reports four event-camera frame rates on those test folds and names the best one ("the highest recognition accuracy of 0.528 was obtained at 60 fps", Table 2), so it also selects on its test data. Without Kanamaru, 2 of 8 earlier studies meet the condition (Aripin and Setiawan, 80:10:10; Pourmousa and Özen, a disjoint test set), which is below the ≥3 required for `behind`. The "best comparable work" named for the verdict is therefore not comparable.
   Fix: change M12 to `standard`. The target's random 80/20 split matches Lu and Li's design, and 6 of 8 earlier studies either keep no separate test set or do not say. Alternatively, find and read a third eligible study before keeping `behind`. Keep the M12 section, because it does undo a named conclusion (the "pivotal" claim rests on 3 of 110 clips on the scheduling split), but remove "behind" from the Verdict sentence, the section's last sentence, slots.json and verdict.json. Recount the Appendix M12 tally (kept apart 2 of 8; Kanamaru excluded as single sounds) and the M06 denominator to match. Replace the "State of the art: for protocol, speaker-disjoint cross-validation as in Kanamaru et al." line with a word-level example, Aripin and Setiawan's separate test set or Pourmousa and Özen's disjoint test data, and cite Kanamaru only as a non-word, speaker-disjoint example if at all.

2. **Major: the standing names a weaker and less similar earlier result as the "nearest", although the closer and stronger one is already cited.**
   Text at fault: "while the nearest earlier result on a self-recorded ten-word set, 88.2% for a per-frame CNN with an attention-based LSTM over six speakers [2], comes from other data". verdict.json `standing.basis` says the same.
   Evidence: Aripin and Setiawan (2024-04, a year before the target) is a self-recorded ten-word set (IndoLR: "Words 8 10 2400", meaning 8 speakers, 10 classes, 2,400 clips; output "Dense (10)"). It uses a time-distributed CNN with LSTM (LRCN), the same family as the target's 95.45% model, and reaches "95.42% accuracy for word test data" on an 80:10:10 split with a separate test set. That result is closer to the target in time, in vocabulary size and in architecture, and it is higher than Lu and Li's 88.2%. The standing is meant to give the best earlier comparable value. Naming 88.2% leaves the reader thinking that 98.18% sits about ten points above the best earlier ten-word result.
   Fix: in the first Verdict sentence and in `standing.basis`, name Aripin and Setiawan's 95.42% on ten Indonesian words (8 speakers, held-out test set) as the best earlier self-recorded ten-word result. Keep "no shared measure". Add that the target's own time-distributed CNN-LSTM reaches 95.45% on its validation split (Table IV). Keep Lu and Li as the nearest attention design in the M06 sentence, where it belongs.

3. **Minor: Kanamaru's protocol is misdescribed.**
   Text at fault: "Kanamaru et al. test on five subjects held out from fifteen in 4-fold cross-validation [3]".
   Evidence: 20 subjects in four groups; each fold trains on 15 and tests on 5 ("using 15 subjects in 3 groups as training data and five subjects in the remaining 1 group as test data").
   Fix: "test on five of twenty subjects per fold, training on the other fifteen". After Finding 1, this sentence probably moves or goes.

4. **Minor: the identity of the tuning split with the reported split is an inference stated as fact, and the strongest evidence for it is not used.**
   Text at fault: "whereas this paper tunes the learning rate on the split it reports" and "adjusts the learning rate on 'validation loss' (Sec. III.D) and reports 'validation accuracy' on that split (Table IV)".
   Evidence: Table II calls the 20% part the "Testing Dataset". Sec. III.D says only that ReduceLROnPlateau runs "based on validation loss". The paper never says that validation data and testing data are the same. That they are follows from Table II listing only two parts. The Abstract reports "a peak validation accuracy of 98.18%", which also suggests that the best epoch on that split was reported.
   Fix: word it as an inference: "Table II lists only a training and a testing part, so the 'validation loss' that schedules the learning rate (Sec. III.D) and the 'validation accuracy' reported in Table IV can only come from the 20% testing part". Add the Abstract's "peak validation accuracy" as a sign of best-epoch selection on that split.

5. **Minor: two absences in the paper are stated as facts about the experiment.**
   Text at fault: "Each model was trained once"; the table cell "one run per model"; "546 unreleased clips".
   Evidence: notes entries u4 and u5 record only that repeated runs and data availability are *not stated*. The paper says nothing about either.
   Fix: "No repeated runs are reported"; table cell "Random 20% split, also used for scheduling; no repeated runs reported"; "546 clips with no stated availability".

6. **Minor: the split size can be stated exactly.**
   Text at fault: "the margin over the next model is three clips out of about 110<!--calc-->" and "The split holds about 110 clips".
   Evidence: all four Table IV accuracies are exact multiples of 1/110: 15, 92, 105 and 108 of 110 give 13.64, 83.64, 95.45 and 98.18%. This matches scikit-learn's ceil(0.2 × 546) = 110.
   Fix: "The four accuracies are 15, 92, 105 and 108 correct out of 110 clips<!--calc-->". Delete the open item about "about 110" in verification_status.

7. **Minor: the basis for M06 `standard` is not stated where the verdict is given.**
   Text at fault: the table row "No attention module in the network (7) | – | standard" and "Verdict: standard." after a "Usual approach" line that says the paper departs from the 7-of-9 default.
   Evidence: the verdict is defensible. It is not `ahead` by design, because Lu and Li (2019) and the 2022 Sensors study already put attention in the network. It is not `ahead` by result, because there is no matched comparison. But as written, a reader sees a departure from the usual approach next to `standard`. There may also be a further prior that was excluded only under the catch-all reason: w4386214025 (2023), driver voice commands, 3D ResNet-18 at 77.68% vs 83.46% with attention on the same test set, on an in-car command corpus recorded by the same group.
   Fix: close the section with "Verdict: standard; the attention design existed before (2 of 9 earlier studies, Lu and Li [2]), and the paper does not isolate its gain". Decide whether w4386214025 is an eligible attention prior. Include it, or give it a specific exclusion reason (a public corpus) in the audit.

8. **Minor: the M12 table row is incoherent.**
   Text at fault: "Train/test split not stated (4) | – | behind".
   Evidence: the usual-approach cell names a design worse than the target's, next to a `behind` verdict. The checklist forbids a `behind` beside "typical of the field".
   Fix: after Finding 1, set `field` to the design the verdict is judged against (for example "No separate test set, or not stated (6 of 8)"), with matched and n to match, and set the verdict to `standard`.

9. **Minor: the Appendix cites a study without a reference and contains a process note.**
   Text at fault: "spatial attention in a 3D-CNN front-end, Sensors 2022" (no [n]); "Bibliographic checks for the target's related work: [6], [7]."
   Evidence: every work used in a count should be locatable. "Bibliographic checks" describes our own process.
   Fix: add a numbered reference for doi:10.3390/s22207738 ("Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications", Sensors 2022, 22(20), 7738) and cite it. Delete the "Bibliographic checks" sentence; [6] and [7] are already cited in the body.

10. **Minor: the population is hard to audit, and at least one candidate was probably missed.**
    Text at fault: "Keyword matches: 407 unique studies …, every one given an include or exclude decision; population: 9 prior studies".
    Evidence: almost all exclusions carry one catch-all reason ("public benchmark corpus, perception or neuroscience study, survey, or not a closed word/phrase class"). Under it sits w3197091557, "Constructed model for micro-content recognition in lip reading based deep learning" (2021): deep isolated-word recognition on the authors' own recordings of participants aged 11-63, with no source text in the collection. Pourmousa and Özen (2024) also cite their own earlier self-recorded Turkish-numbers CNN study ("Lip reading using CNN for Turkish numbers", J. Business in the Digital Age 5(2), 2022, doi:10.46238/jobda.1100903), which is a same-group prior that the collection lacks. Neither of these changes the direction of Finding 1, since both would be "not stated" or unknown, but they change the denominators.
    Fix: give each exclusion its specific reason. Count w3197091557 as "no source text" in the population, or give it a specific exclusion. Name the 2022 Pourmousa and Özen study as a same-group prior that has no source text.

11. **Minor: an inference about the 13.64% model is worded as a finding.**
    Text at fault: "that is a failed training run, not evidence against residual 3D blocks".
    Evidence: the numbers support the inference (Wilson interval for 15/110 is 8.4-21.3%, which includes the 10% chance level; loss 18.35 against ln 10 ≈ 2.30), but the paper gives no training curve for this model.
    Fix: "which points to a failed training run rather than evidence against residual 3D blocks<!--calc-->".

Count: 11 findings (2 major, 9 minor).
