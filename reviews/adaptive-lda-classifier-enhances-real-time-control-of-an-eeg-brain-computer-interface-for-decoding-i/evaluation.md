Evaluator: a language model separate from the writer

Evaluation of the review of Wu, Bhadra, Giraud, Marchesotti, "Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables" (Brain Sciences 14(3):196, 2024; bioRxiv 10.1101/2023.12.12.571206, posted 2023-12-13). Wiki pid doi-10.3390-brainsci14030196.

Sources checked: the target JATS text (source/text.txt and paper.xml, sha256 3031d6af...), the bioRxiv v1 text (same headline numbers: 55.7/52.3, 60.1/55.1, 62.2/57.5/54.1), the Sereshkeh thesis (oa-W3088488915, Chapter 4), Nguyen et al. 2019 (PLoS ONE), Chaudhary et al. 2017, Wandelt et al. (pmc-11199147), Moon and Chau 2022, Bhadra et al. 2023 (bioRxiv), the later online EEG systems excluded as later (arXiv 2511.07936, 2511.07920), Kaongoen et al. 2022 (PubMed abstract, PMID 35863124), and Crossref/arXiv records for all 12 DOIs/ids. check_review.py: 0 FAIL, 0 WARN, body 6,820 characters.

## Findings

### 1. (major) The standing "below the best" compares two different measures

Text at fault: verdict.json `standing.at_publication` = "below the best". The first Verdict sentence says "... 55.7% ... scored as the share of 500-ms windows matching the cue (Fig. 4a), below the 2017 online EEG yes-versus-no result of 69.3% scored per 10-s trial". The M03 "State of the art" paragraph and the M03 table cell ("Best earlier online binary result 69.3% per trial") repeat the comparison. `short` says "below an earlier 69.3% yes/no system".

Evidence: the target defines online "BCI control performance as the percentage of time where the classifier's output matched the cued syllables, for each trial independently ... calculated based on sliding windows of 500 ms" and contrasts it with the per-trial hit/miss PA (Sec. 2.6.1). Sereshkeh et al. 2017 (thesis Ch. 4) gives one classifier decision per trial on 10 s of data ("participants were presented with the classifier decision subsequent to each trial"). The classifier was retrained after the first online block, and the task was mental "yes"/"no" answers to perceptual questions. The target's trials last up to 5 s (the battery fills or 5 s elapse). These differences cover the metric (time fraction vs trial hit rate), the decision length (≤5 s vs 10 s) and the stimulus (cued syllables vs answers). The rules say not to compare numbers across different metrics or protocols as if they were like-for-like. The writer's own `basis` admits that the metrics differ. The fallback it offers, the per-trial replay of 57.5% (Fig. 6d), is an offline simulation on recorded online data, not an online result, and still uses ≤5-s trials. The 55.7 vs 69.3 gap is therefore not evidence that the system is weaker. A per-window match rate is also usually lower than a per-trial vote over the same windows. The target's own Study 1 PA (per trial, 55.1% static) and Bhadra's per-window values are not on the Sereshkeh scale either.

Fix: set `at_publication` to "no shared measure". Rewrite `basis`: "The only earlier online binary imagined-speech EEG result (69.3%, one decision per 10-s trial, block-wise retraining) is scored per trial on 10-s answers; this paper scores the share of 500-ms windows matching the cue on trials of up to 5 s, so the two are not on one scale; the paper's offline per-trial replay of its online data gives 57.5% (group coefficients)." Rewrite the first Verdict sentence along these lines: "At publication no earlier online binary imagined-speech EEG study shares this paper's measure: 55.7% adaptive against 52.3% static is a share of 500-ms windows matching the cue (Fig. 4a) [1], while the 2017 yes-versus-no system reached 69.3% scored once per 10-s trial [2], [3]; today no later online binary result in the comparison set changes this." Change `short` to drop "below", e.g. "Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample." Set the M03 SOTA cell to "–". Alternatively, keep 69.3% in the cell only with "(per 10-s trial; different measure)". In the M03 "State of the art" paragraph, state the measure difference explicitly instead of implying an ordering.

### 2. (minor) Wrong section locators

Text at fault: "(Methods, Sec. 2.9)" appears twice (Verdict; M12 section). "(50.4% and 49.7%; Results, Sec. 3.3)". "first time" claim "(Discussion)" and "shortens the training time ... (Discussion)".

Evidence: the article has no Sec. 2.9. The per-participant selection ("considering, for each participant, data from both sessions") is in Sec. 2.6.3, "Post Hoc Simulation Analysis and Individual UC Pair Optimization". The CV values 50.4%/49.7% are in Sec. 3.2.2, "Cross-Validation Accuracy"; Sec. 3.3 is the individual-UC result. "The present study shows for the first time ..." and "an adaptive classifier shortens the training time and favors the development of multi-class BCIs" are in Sec. 5, Conclusions, not the Discussion. "Shortens" also appears in the Abstract.

Fix: change Sec. 2.9 to Sec. 2.6.3 (both places) and Sec. 3.3 to Sec. 3.2.2. Change "(Discussion)" to "(Conclusions)" for the "first time" and "shortens the training time" claims.

### 3. (minor) The two CV numbers are attributed to one decoder

Text at fault: "The gain is measured against a static decoder whose calibration data cross-validated at chance (50.4% and 49.7%; ...)".

Evidence: 50.4% is the offline CV of the static session and 49.7% that of the adaptive session (Sec. 3.2.2, Fig. 5a). Both decoders started from chance-level calibration.

Fix: "Both sessions' calibration data cross-validated at chance (static 50.4%, adaptive 49.7%; Results, Sec. 3.2.2), so the gain is measured against a decoder that never left chance on its calibration data, not against retraining between blocks [3]."

### 4. (minor) "Updated their decoder from labelled online trials" overstates one of the five

Text at fault: Verdict: "five of eight classified earlier closed-loop imagined-speech BCIs already updated their decoder from labelled online trials". The JSON open item reads "each session's data trained the classifier".

Evidence: in Chaudhary et al. 2017, "Feedback was driven by the fNIRS classifier, calculated using the data acquired during the training sessions". The training sessions were questions with known answers and no feedback. A new model was generated from three training sessions, so the decoder was recalibrated between sessions from new open-loop data, not from closed-loop trials. Sereshkeh 2017/2018, Nguyen 2019 and Wandelt do use online-phase data, so the M03 verdict "standard" is unaffected (four of eight use online data, and Chaudhary still retrains between sessions). Kaongoen et al. 2022 (the target's ref. 62, left unclassified) supports the same reading: its abstract describes "a calibration session, where the pre-trained models are fine-tuned".

Fix: in the Verdict, write "retrained or updated their decoder between blocks, runs or sessions (four of them with labelled data from the online phase)". This matches the M03 usual-approach sentence, which is already worded correctly. Optionally mention Kaongoen's calibration fine-tuning as described in its abstract.

### 5. (minor) The M12 "ahead" should say that the design is borrowed from motor-imagery BCIs, and the SOTA cell cites the target itself

Text at fault: the M12 table cell "55.7% vs 52.3% per window, this paper; no earlier online decoder comparison for imagined speech". The M12 section "Ahead by design."

Evidence: the verdict itself holds. None of the eight classified priors runs an adaptive-versus-fixed online arm. Nguyen 2019 updates every run with no fixed arm ("we update the geodesic mean reference point and RVM model every run"), and Sereshkeh retrains between blocks with no comparison. The study repeats over 20 participants with counterbalanced order, and the coefficients came from a different cohort ("The two groups included different individuals"). However, the target cites online adaptive-versus-static evaluations in motor imagery (Vidaurre et al. 2011, refs. 36 and 37; Faller et al. 2012, ref. 38; Sannelli et al. 2016, ref. 63). The novelty is therefore the transfer of an existing design to imagined speech, which the review should say. The SOTA cell names the target as its own state of the art.

Fix: add one clause to the M12 section, such as "the counterbalanced comparison is routine in motor-imagery BCIs the paper cites (Vidaurre et al., Faller et al.); it is new for imagined speech". Set the SOTA cell to "– (no earlier online comparison for imagined speech; Appendix)", or keep the numbers but label them "this paper, first such test".

### 6. (minor) The session comparison is mislabelled as an order effect

Text at fault: "and no session-order effect (53.3% against 54.7%, p = 0.3; Results, Sec. 3.2)".

Evidence: 53.3% vs 54.7% compares the first and second sessions regardless of classifier, which is a test for learning between sessions (Fig. 4b). The order test is a separate result: the gain held in both the "Adaptive First" (54.3 vs 52.3) and "Static First" (57.2 vs 52.3) groups.

Fix: "no change from first to second session (53.3% against 54.7%, p = 0.3), and the gain held in both order groups (Results, Sec. 3.2.1)".

### 7. (minor) The training-versus-adaptation comparison crosses cohorts and uses a value read from a figure

Text at fault: "Five days of user training with a static decoder added about 6 points per window [11], against 3.4 points from adaptation here<!--calc-->."

Evidence: the Bhadra et al. text gives only the linear-trend statistic (F1,59 = 5.92). The values of about 53% and about 59% are read from Fig. 2b, as the JSON open item admits. The two gains come from different participants and different designs (a day-1-to-day-5 trend vs a paired decoder contrast).

Fix: word the sentence as an inference and name the figure as the source of the value: "Read from Fig. 2b of [11], five days of user training with a static decoder added roughly 6 points per window in another cohort, a gain of the same order as the 3.4 points from adaptation here<!--calc-->."

### 8. (minor) "Does not cite Nguyen et al." is ambiguous

Text at fault: "the paper does not cite Nguyen et al. or Moon and Chau [10]".

Evidence: the target cites Nguyen, Karavas and Artemiadis 2018 (J. Neural Eng. 15:016002, its ref. 27, an offline Riemannian study) but not their 2019 adaptive online study.

Fix: "the paper cites Nguyen et al.'s 2018 offline study but not their 2019 adaptive online one [4], nor Moon and Chau [10]".

### 9. (minor) The authors' "first time" claim is paraphrased, not quoted

Text at fault: 'The "first time" claim (Discussion) therefore holds for the controlled test (M12), not for adaptation'.

Evidence: the full sentence is "The present study shows for the first time the effectiveness of using an adaptive classification approach to improve BCI control based on imagined speech from surface EEG" (Conclusions). The rules ask for claims to be quoted in full. The full wording ("effectiveness ... to improve") supports the reviewer's reading that the novelty lies in the demonstrated effect, not in adaptation itself.

Fix: quote the sentence in full with "(Conclusions)" and keep the reviewer's conclusion.

## Points checked and confirmed

- Per-person coefficient criticism: correct. Sec. 2.6.3 selects, "for each participant, data from both sessions", the UC pair with the highest Modulated PA, and Fig. 6d scores PA on the same data. The group pair (0.4×2^-6, 0.4×2^-3) lies in the same 15 × 15 grid and the static PA is shared, so the individual pair cannot score below the group pair. The 62.2% is an in-sample maximum. The authors' own caveat ("remains to be established in real-time control settings", Discussion) is credited to them. The claim "individualizing the UC parameters improved PA in all participants" (Discussion) is quoted exactly. The Study 1 60.1% vs 55.1% is correctly called in-sample (pair chosen on the same 75 datasets, Sec. 2.5).
- M03 "standard": supported. Adaptation between blocks or runs was already present in 2017–2022 (Sereshkeh EEG and fNIRS, Nguyen 2019, Wandelt medRxiv 2022-11). Per-trial recursive updating is a finer granularity of the same idea, taken from the motor-imagery method the paper cites (Eqs. 4–5, ref. 47). It is not a new design that would justify "ahead". The denominator (8 classified, 3 outside the collection unclassified) is stated.
- M12 "ahead": no counterexample found among the read priors (Nguyen 2019, Sereshkeh thesis Ch. 4, Wandelt, Moon and Chau). Later online EEG systems in the candidate list (arXiv 2511.07936, 62.0% four-class; arXiv 2511.07920, 65% four-class in one patient) are four-class and later, so the "today" clause holds for binary online EEG.
- Labels: Bhadra et al. bioRxiv 2023-09-13 is concurrent with first public 2023-12-13 (±6 months); Wandelt medRxiv 2022-11-05 is prior; Moon and Chau bioRxiv 2022-11-14 is prior. All are correct.
- Numbers checked against the text: 55.7/52.3, T19 = 2.99, d = 0.67, 15 of 20, 53.3/54.7 p = 0.3, 50.4/49.7, p = 0.18, 60.1/55.1, 62.2/57.5/54.1, 3 × 30 trials, 512 Hz, 61 channels, 1–70 Hz, at least 3 weeks, shielded room, data not public ("not publicly available due to privacy reasons"), 69.3% ± 14.1 (Sereshkeh). All match. 3.4 points is marked as the reviewer's arithmetic.
- Citations: all 12 DOIs and arXiv:1809.00395 match their titles, venues, volumes and years (Wandelt NHB 8:1136–1149, 2024; Bhadra later Communications Biology 8:271, 2025; handle 1807/97898 resolves to the University of Toronto repository).
- Format: English only; no banned or pipeline vocabulary before the Appendix or in the JSON fields checked; body 6,820 characters; `short` is 188 characters with no slot codes; the M12 section names the conclusion it undoes.

Count: 9 findings (1 major, 8 minor).
