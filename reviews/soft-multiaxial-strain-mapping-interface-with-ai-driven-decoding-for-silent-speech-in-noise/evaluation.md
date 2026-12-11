Evaluator: a language model separate from the writer

Date: 2026-12-11. Target: doi-10.34133-cbsystems.0536 (Hong, Yoo, Park, Cyborg and Bionic Systems 7, 0536; online 2026-03-23, Crossref). Checked against the target text in the wiki (source/sc_text.txt, fulltext.xml for Table 1), the read priors (Tang 2024 npj Flex Electron, Kim 2022 Nat Commun, Kunimi 2022, Tang 2024 arXiv:2411.18266), and further wiki papers found in the counterexample hunt (pmc-11204283-lip-mocap, pmc-11598394-eyewear-ssi, doi-10.1587-elex.6.77, isca-heckmann03_avsp, pmc-9839672-silentsensor). All six reference DOIs match their titles, venues and years in Crossref. Body length 6,963 characters (limit 7,000); no banned or pipeline words before the Appendix; `short` has no slot codes.

## Findings

1. **major. Standing: a stronger face-worn prior is missing.**
   Text at fault: Verdict sentence 1 and `verdict.json` `standing.prior_best`: "...and below 87.53% on 100 words from face-mounted gauges [3]".
   Evidence: Liu, Fawden, Zhu, Malliaras et al., "A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction", Science Advances 10, eado9576 (published 2024-06-28; doi:10.1126/sciadv.ado9576; wiki pmc-11204283-lip-mocap). It uses skin-worn IMUs on the lip and below the chin. It reports "An average accuracy of 97.4% is observed across individuals (n = 8) for 93 commonly used English words, with a training dataset ratio of only 30% per word". It is prior (21 months before the target) and fits the standing's own task ("closed-set word classification from a face- or neck-worn mechanical sensor"). It beats Kim 2022 on a similar vocabulary size. Its models are per participant (tenfold over each user's 20 repetitions), which is a condition to state. The M05/M03 population (keyword set limited to strain, tribo, piezo and choker terms) did not catch it.
   Fix: add Liu 2024 to `standing.prior_best` and to Verdict sentence 1 as the best earlier face-worn wearable result, with its conditions (93 words, 8 participants, per-participant models, 30% of samples for training). Keep Tang 2024 as the neck-worn comparator. "Below the best" still holds, but the gap is larger (97.4% on 93 words vs 85.8% on 26)<!--calc-->.

2. **major. M05 "ahead (design)": the population boundary makes the optical claim close to circular, and the counterexample hunt was not done.**
   Text at fault: "The sensor (M05) is ahead by design: none of 9 earlier mechanical-sensor speech decoders tracks printed markers with a camera (Appendix)". Also the Appendix inclusion rule ("skin- or platform-mounted mechanical sensor").
   Evidence: (a) The population was defined to exclude optical sensing, so a camera-based sensor cannot have a precedent inside it. The rules say novelty counts precedents from any signal unless a narrower boundary is justified, and the Appendix gives no such justification. (b) Camera-tracked markers already fed speech recognisers: the NAM recognition study in IEICE Electronics Express 6:77 (2009; wiki doi-10.1587-elex.6.77) used "3-D motion capture of 112 colored beads glued on face @50Hz" as recogniser input, and Heckmann 2003 (isca-heckmann03_avsp) used marker-based mouth tracking for AVSR. Both use external cameras, not a worn film. (c) A wearable optical skin-motion silent-speech interface existed: Igarashi, Futami, Murao, Sensors 24:7368 (2024; wiki pmc-11598394-eyewear-ssi). The target itself cites it. It "measures facial skin movements associated with speech from the infrared distance sensor mounted on an eyewear device". (d) Multi-axis wearable sensing for silent speech existed beyond Kim 2022's gauge pairs: Liu 2024 (finding 1) uses "the relative three-axis angular velocities" plus pitch and roll per site. (e) The sensor itself is the group's 2023 sensor [5]. What is new is the application to speech. (f) In the M05 audit, `fulltext_pattern` is null and `recall_sample` is empty. The whole-collection full-text step that absence claims require was not run. A synonym search (marker, motion capture, infrared, IMU) finds the items above.
   Fix: name the new element narrowly: a worn close-range camera reading a marker-printed elastomer on the neck, giving one displacement vector per marker. Justify the boundary in the Appendix, or widen it to optical and inertial wearables (adding Igarashi 2024 and Liu 2024 as read deciding priors). Relabel the verdict as ahead under (c) first demonstration of the group's 2023 sensor for speech decoding. In "'Multiaxial' is less new than claimed", add Liu 2024's three-axis inertial sensing beside [3].

3. **major. M03 "ahead (design)": the closest prior design is not named.**
   Text at fault: "none of the 9 feeds a measured wear state to the decoder (Appendix)" and "Verdict: ahead (design); the gain is unmeasured."
   Evidence: Liu 2024 measures the wear state at donning and removes it from the signals: "The misalignment elimination is conducted online when the user wear the lip language recognition system by virtually aligning the local sensor coordinate systems to the body segment coordinate system". It also states: "Three independent tests with different misalignments are conducted to simulate the repeated uses of the user." The target's design is different: a learned conditioning input (the initial residual stress map joined in the fully connected layer) rather than a geometric correction. That can still support `ahead`, but only if the review says so against this prior. Igarashi 2024 adds another re-attachment test (Evaluation 5) that the "re-attachment test only, 1" count misses.
   Fix: add Liu 2024 (and Igarashi 2024) to the M03 population and recount the denominators. Name Liu's online misalignment calibration as the closest prior and say why a learned wear-state input differs from it. Keep the "gain unmeasured" point.

4. **major. The LoRA comparison is not like-for-like.**
   Text at fault: "LoRA gives 80% against 76% for fully connected fine-tuning at 20 samples per class, level with the 80% that [2] reached with 15 to 20 samples per class."
   Evidence: Tang 2024's new-user test used five words: "For the new users, we collected the same five words previously gathered from the original three participants". The writer's own notes entry c3 records "3 new users, 5 words". The target's new-user test has 26 classes (chance 3.8% vs 20%)<!--calc-->. Equal accuracy on 26 classes and on 5 classes is not "level".
   Fix: give both class counts and drop "level with". For example: "80% on 26 words, against 80% on 5 words for new users of [2] with 15 to 20 samples per class; the tasks differ in class count."

5. **major. The M12 conclusion is an inference worded as fact, and it overreaches.**
   Text at fault: Verdict: "The split (M12) is incoherent: a per-class random shuffle into five subsets does not keep each of 6 participants on one side." M12 section: "with 6 participants, that guarantee does not follow. The paper's own numbers agree: ... This undoes the claim of generalisation across users." `short`: "its subject-independent split is incoherent".
   Evidence: The quoted Methods passage leaves out the preceding sentence: "we applied the partitioning procedure separately to each class while simultaneously enforcing subject-level separation." What the text does establish is narrower: (i) it says the folds are 80/20, but whole-participant folds over 6 participants cannot all be 20%; (ii) if participants are held out separately within each class, the same participant's other words stay in training. That leak matters here because the wear-state map carries per-participant fit. Neither point proves that test participants were seen in training for the same class. The "own numbers" argument is weak. The 76% and 80% come from a separate new-user group (Table S3) after fine-tuning. One new group scoring below a 6-person cross-validation mean does not show leakage. The target's public code (github.com/HongSungUk/CVOS-sensor-block2, listed in notes.json as not opened) is where the split can be settled. The rules require reading code for splits that the text leaves unclear.
   Fix: quote both sentences. State the inconsistency (80/20 folds vs 6 participants; per-class hold-out leaves the same participants in training) as an inference with `<!--calc-->`. Replace "This undoes the claim of generalisation across users" with "the cross-user claim rests on a split whose participant assignment is not reproducible from the text". Settle the split from the code if possible. Soften `short` the same way.

6. **minor. The state-of-the-art cells are not on the same task and condition.**
   Text at fault: M03 cell "[[6]]: 92.2% token accuracy after 25 repetitions"; M05 cell "[[2]]: 95.25%, 20 words, neck choker".
   Evidence: [6] reports token accuracy for dysarthric stroke patients after pretraining on healthy speakers, which is a different task, population and metric from new-user adaptation on 26 NATO words. [2] uses 20 words with pooled participants. The format rule allows a cell only for the same task and condition.
   Fix: M03 cell "–". M05 cell either "–" or with its conditions stated ("20 words, 3 participants pooled, 80/20 per word; not the target's vocabulary or split").

7. **minor. The split conditions are missing from the standing comparison.**
   Text at fault: Verdict sentence 1.
   Evidence: Tang 2024 uses 3 participants pooled with an 80/20 split per word (notes c1, c2). Kim 2022 uses 2 subjects with a random five-fold split (notes c6). The target claims a subject-independent split. The vocabularies are given, but the splits are not, and the comparison is fair only if those splits are shown.
   Fix: add the split on each side in one clause, and say the comparison holds even if the target's split is pooled (because Kim 2022 is higher on 100 words).

8. **minor. The 50 Hz limit is attributed to the wrong cause.**
   Text at fault: "The camera caps sampling at 50 Hz".
   Evidence: The Discussion says "the sequential execution of high-performance AI models and the image processing latency of the CVOS sensor constrain the overall system processing speed (sampling rate = 50 Hz)".
   Fix: "Processing latency caps the system at 50 Hz (Discussion)".

9. **minor. A quote is truncated, and the counter-evidence is incomplete.**
   Text at fault: "though 'only under static postures' overlooks walking tests at 79.1% [4]".
   Evidence: The full clause is "prior work has largely evaluated performance only under static postures". The authors hedge with "largely". Igarashi 2024, which the target cites, also tested walking and re-attachment.
   Fix: quote the full clause. Keep [4], and add Igarashi 2024 if it enters the population.

10. **minor. The sentence-level counterexample has no conditions.**
    Text at fault: "while [6] reported 4.2% word error rate with a strain choker in 2024."
    Evidence: notes c8: "fine-tuned on data from five dysarthric stroke patients", after pretraining on 10 healthy individuals, with LLM correction agents.
    Fix: add "in five dysarthric patients after fine-tuning, with language-model correction".

11. **minor. The voiced-speech inference is generalised beyond its experiment.**
    Text at fault: Verdict: "Vocal effort graded in decibels (Fig. 5) implies the words were voiced, not silent."
    Evidence: The dB grading belongs to the tightness × effort experiment on the single word "Mike". For the 85.8% dataset the paper says only that participants "produced target words while seated" and "pronouncing the NATO phonetic alphabet". The inference is strong for the "Mike" experiment and probable, but unstated, for the main dataset.
    Fix: "Vocal effort graded in decibels (Fig. 5) shows voiced production in the robustness tests; the production mode of the 85.8% dataset is not stated (Methods)."

12. **minor. A date marked "unresolved" can be resolved.**
    Text at fault: Appendix "2 date unresolved"; `verification_status` entry on doi-10.1007-s40820-025-01982-z.
    Evidence: Crossref gives Nano-Micro Letters 18:143, published online 2026-01-12. That is within ±6 months of 2026-03, so the paper is [concurrent].
    Fix: label it concurrent, update the Appendix counts (prior counts unchanged) and remove it from `verification_status`.

Checked and correct: 85.8%, 81.8%, 5,186 samples, 6 participants, 26 words; 80% vs 76% at 20 samples per class; gauge factor 3,625; SNR 33.75 dB; 34 dB claim; 39.72%; 100% and 29.41%; Soft <59, Moderate 59–67, Loud >67 dB; 12.4→3.6 MB; 85.8→82%; 2-week re-attachment; "over 100 reattachments spanning several months"; Kim 2022 listed in the sEMG column of Table 1 (ref 18 = Kim 2022, verified in the XML); 95.25% (Tang 2024 Dataset 1, 20 words); 87.53% (Kim 2022); 84.4% and 79.1% (Kunimi 2022); 92.2% and 4.2% ([6]); 9.45-point gap and 3.8% chance (arithmetic correct). Prior/concurrent labels of [2]–[6] are right. The throat-worn hydrogel study (95% on 26 "instructions") is not a comparator, because those instructions are tongue-driven Morse code; the review is right to leave it out.

Count: 12 findings (5 major, 7 minor).
