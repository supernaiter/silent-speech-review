Evaluator: a language model separate from the writer

# Evaluation: decoding-imagined-speech-role-of-electrode-localization-and-subject-specific-classification

Target: scirep-66298-elecloc / srep-66298-electrode-is (Sci. Rep. 16:35960, 2026; first public 2026-08-10). Source used: the publisher PDF text in the overlay (aux-elecloc/art_plain.txt, matching the wiki copy). Gate re-run: check_review.py 0 FAIL, 0 WARN, body 6,804 characters.

## Verified as correct (no action)

- Standing "no shared measure": correct. The recordings are new and no other result exists on them. 92.02% (Table 7, abstract), 88.77% (Table 6), Abdulghani et al. 92.50% with 320/80 whole 60 s recordings (Bioengineering 2023, Sec. 2-3) and Park and Lee 73.09% (Frontiers 2023, abstract) all match their sources. The vocabulary and protocol differences make these context figures, not a shared measure.
- Table 4 duplicated columns: confirmed for all 19 rows. S3 equals S4 and S7 equals S8 in every row. Table 5 gives S3 0.906 vs S4 0.926 (top 8 channels). Range 0.050162 (P4) to 0.056378 (FP1), uniform 1/19 = 0.0526, rank 8 vs 9 = 0.053059 vs 0.052759 (0.0003), gain 0.9208 - 0.8631 = 5.77 points: all correct. The Table 4 means reproduce from the columns (T5 is off by 0.00002).
- M05 count 4 of 5 holds. LaRocco uses all 16 OpenBCI channels, Ko all 64, Abdulghani the 8 standard Unicorn positions placed as close to Broca's and Wernicke's areas as possible, and Alharbi 15 frontal electrodes. Only Shah selects channels from data. See finding 10 for one wording point.
- Quotes checked against the target: "treats each feature vector as an independent instance", "the 1500th instance", "effective low cost AAC device", T6 among the right-hemisphere electrodes, FZ/CZ/PZ as references ranked 13-15, window sizes 20/10/50 with 71.04% and 65.66%, the subject-9 scope of the statistics and PCA, and the federated-learning recommendation in the Conclusions.
- DOIs and arXiv id match their titles: target, Abdulghani, Park and Lee, Zenodo 21619002, Shah, LaRocco, Ko 2412.12215, Alharbi, and Nguyen. The [concurrent] label on the Zenodo record (published 2026-07-27) is correct.

## Findings

1. **Major. M12 reasoning about the public data is partly wrong, and the authors' own record contradicts part of it.**
   - Text at fault: "the authors' Subject 9 file ... has one row of 19 channel values and a word label per sample, each word in one contiguous run [[4]]" and "Any split over such rows, or over 20-sample windows overlapping by 19 samples, leaves each test point's neighbours in training <!--calc-->".
   - Evidence, part 1: the writer's own byte-offset sample of Subject9.csv (aux-elecloc/code/zenodo_subject9_head.txt) shows "no" at offsets 178.9-250.5 MB and again at 679.8 MB. So at least one word sits in two runs. The labels also appear in alphabetical order (doctor, move, no, pain, silent, toilet, water, yes), which suggests sorted concatenation rather than recording order.
   - Evidence, part 2: at about 100 bytes per row, the 715.6 MB file holds millions of samples, far more than one 60 s recording per word. Many recordings per word are therefore concatenated without boundaries.
   - Evidence, part 3: the Zenodo description says the CSVs are files "with each file corresponding to an individual imagined speech trial". The published files are per subject (Subject1-10.csv, top_subjectN.csv). The review does not mention this. The authors may hold trial-level files internally, so "no trial index" describes only the public files.
   - Evidence, part 4: "Any split ... leaves each test point's neighbours in training" is too strong. A contiguous (unshuffled) per-class split would not do this. Leakage follows only for a shuffled split. That reading is the most plausible (sample-level ETC, a LIME "instance" index), but it is still an inference.
   - Fix, part 1: drop "each word in one contiguous run". Write that the public per-subject files concatenate many recordings per word with no recording or trial index, although the record's description calls each file a trial.
   - Fix, part 2: word the leakage as an inference, for example "if the 70/15/15 split and the folds are shuffled over samples or stride-1 windows, as the per-instance ETC and LIME description implies, test points have neighbours from the same recording in training".
   - Fix, part 3: replace "undoes the conclusions" with "leaves the 92.02% and 88.77% unsupported until whole recordings are held out". Add a question about the trial-level files the Zenodo description mentions.

2. **Major. The M12 state-of-the-art cell and paragraph use a different task and pass over the stronger matched protocol the review itself cites.**
   - Text at fault: "**State of the art:** Park and Lee (2023) ... reach 73.09% on six imagined classes (chance 16.67%)" and the table cell "[[3]] (2023): 73.09%, six classes, held-out trials".
   - Evidence: Park and Lee classify five imagined vowels plus a mute/rest class, with 10 x 10-fold cross-validation over trials. That is a different task from eight imagined words. Rule 4 allows state-of-the-art cells only for the same task and condition. Abdulghani et al., cited in the same section, held out whole 60 s single-command recordings and reached 92.50%. That protocol is closer and the result is higher, so Park and Lee is not the best held-out result in the review's own set. No later (2024-2026) work was considered for "today".
   - Fix: set the M12 state-of-the-art cell to "–". In the text, name Abdulghani et al. (92.50%, four commands, whole recordings held out) as the closest protocol and keep Park and Lee only as a held-out-trial example. Alternatively, find and name a later matched result.

3. **Major. The M05 state-of-the-art line leaves out Shah et al.'s own cross-validated result, which removes the channel-selection gain.**
   - Text at fault: "Shah et al. (2024): 19 of 64 channels chosen by backward wrapping give 75.2% against 71.2% with all 64 on five imagined words [[5]]; neither study states that selection excluded the test folds."
   - Evidence: 75.2% vs 71.2% comes from Shah Table 2, the channel-selection phase. Shah Table 5 (Sec. 3.4) reports 10-fold cross-validation of "71.80%" with 19 channels against "71.50%" with all 64, and the authors write "Notably, with only 19 selected channels, we can achieve exactly the same performance." The best prior therefore shows that the selection gain shrinks to 0.3 points under cross-validation. That directly supports the review's point about the 5.77-point gain being scored on the data that chose the channels, and the review leaves it out.
   - Fix: replace the line with "Shah et al. (2024): 19 of 64 channels give 75.2% vs 71.2% in the selection phase but 71.8% vs 71.5% under 10-fold cross-validation, which the authors call the same performance". Use this as evidence in the M05 paragraph. In the table cell, give the 71.8 vs 71.5 figures or "–", since the task differs (BCI Competition 2020 Track 3).

4. **Major. The usual-approach counts rest on the target's citations only, with no justification for that boundary, and the recall check is circular.**
   - Text at fault: Appendix "Inclusion rule: scalp-EEG decoders of imagined, covert or inner speech items that the target cites ...", with "Known-item recall 1.0 (5 of 5 cited decoders in the collection)". The body calls 3 of 5 and 4 of 5 the field's "Usual approach".
   - Evidence: the collection index (index-730b0b4.jsonl) holds 377 records matching imagined/inner/covert speech plus EEG, among them many scalp-EEG word decoders not cited by the target (e.g., Persian multiword, six phonetically distributed words, Thinking out loud, Speech Imagery length-wise training, hyperparameter optimization for imagined words). The recall seeds are the population itself and recall_sample is empty. Rules.txt requires one setting definition, or an explicit justification of a narrower boundary.
   - Fix, preferred: rebuild both topics on all prior scalp-EEG imagined-speech decoders in the collection, with a recall sample.
   - Fix, minimum: label every count in the body "among the decoders the paper cites" (not "usual approach" of the field), and give the reason for the narrower boundary in the Appendix.
   - The behind rule (at least 3 comparable earlier works) is formally met, but the counts as stated overclaim field-wide usage.

5. **Minor. The M12 verdict sentence names the wrong "best one read".**
   - Text at fault: "three cited earlier decoders hold whole units out, and the best one read, Park and Lee, holds trials out."
   - Evidence: Park and Lee is not one of the three; the Appendix places it "outside the population". Of the three, the best and closest is Abdulghani et al. (92.50%, held-out recordings), and it was read.
   - Fix: "...and the best of them, Abdulghani et al., holds whole 60 s recordings out."

6. **Minor. "Six imagined classes" misdescribes Park and Lee.**
   - Text at fault: the Verdict ("six imagined classes on held-out trials reached 73.09%"), the M12 state of the art, the table, verdict.json prior_best, and the note on ref. 3.
   - Evidence: the six classes are five vowels /a/, /e/, /i/, /o/, /u/ plus mute (rest) (Park and Lee, abstract).
   - Fix: "five imagined vowels and rest".

7. **Minor. The Nguyen quote is attributed to the wrong study.**
   - Text at fault: "Nguyen et al. showed the effect: accuracy 'dropped to the chance level' when words were recorded in random order".
   - Evidence: in Nguyen et al. Sec. 1, this sentence reports Porbadnigk et al. ("Porbadnigk et al [9] later revealed ... if the words are recorded in a random order, the accuracy dropped to the chance level"). Nguyen's own contribution is the 99.3% blocked-vowel reconstruction (Sec. 5).
   - Fix: "Porbadnigk et al., as reported by Nguyen et al., found that accuracy 'dropped to the chance level' when words were recorded in random order; Nguyen et al. reproduced the blocked effect at 99.3%, 'erroneously optimistic' [9]."

8. **Minor. `<!--calc-->` is used on sentences that contain no arithmetic.**
   - Text at fault: Verdict sentence 1 (ending "...reached 73.09% [[3]] <!--calc-->"), Verdict sentence 2 ("...same block <!--calc-->"), and the M12 sentence "Any split ... in training <!--calc-->".
   - Evidence: these are inferences, not the review's own arithmetic. Rule 3 requires inferences worded as inferences.
   - Fix: remove the markers and word the claims conditionally (see finding 1).

9. **Minor. The table states a split unit that the text says is unknown, and its counts have no denominators.**
   - Text at fault, part 1: the M12 cell "70/15/15 and 5-fold over samples and stride-1 windows of 60 s one-word recordings". The text says the split "name[s] no unit".
   - Text at fault, part 2: the counts "(4)" and "(3)".
   - Fix: write "70/15/15 and 5-fold, unit not stated; data are samples and stride-1 windows". Write "(4 of 5)" and "(3 of 5)".

10. **Minor. "A block" overstates LaRocco's unit.**
    - Text at fault: "keep whole units out: a block [[6]]".
    - Evidence: LaRocco et al. state "data were randomly divided into four blocks", with "the fourth block ... withheld". These are random partitions of trials, not recording blocks; phonemes were presented in random order. LaRocco also runs a post-hoc analysis of "features and electrodes corresponding to the most reliable separation", although decoding uses all 16 channels.
    - Fix: "a random quarter of the trials [6]".

11. **Minor. Shah's task is mislabelled.**
    - Text at fault: "five imagined words" for [5].
    - Evidence: Shah uses the 2020 International BCI Competition data with "five essential communication words/phrases".
    - Fix: "five imagined words and phrases (2020 BCI Competition)".

12. **Minor. The M13 verdict and the "today" standing are left unresolved.**
    - Text at fault: M13 is marked "not reported" while the cell names the device. verdict.json has "today": null.
    - Evidence: the device (21-channel RMS) and the offline setting are reported. Rule 6 asks for standing today.
    - Fix: mark M13 "standard" and move the low-cost-device overreach into the claims section, where it already appears. Set "today" to "no shared measure; no later result on these recordings".

Count: 12 findings (4 major, 8 minor).
