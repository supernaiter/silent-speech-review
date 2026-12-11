Evaluator: a language model separate from the writer

# Evaluation: Imagined Speech detection with EEG and Deep Learning Models (sut-warren26_thesis)

Checked against: the thesis (wiki source, Figshare v1, issued 2026-05-01); Lee 2021, Gasparini 2022, Dash 2020, Ko 2025, Van Dyck 2026 source texts in the wiki; the M03 audit; notes.json; Crossref/DataCite/arXiv for every DOI and arXiv id. Body before the Appendix is 6,980 characters (within the 2,500-7,000 range). No banned or pipeline words before the Appendix or in the JSON files. All DOIs and arXiv ids match their titles, venues and years.

Verified correct: 25.63% is EEGNet in Table 4-3, and the Abstract gives it to LSTM. The clinical uncleaned values are 16.92/14.89/16.79%. Cleaned leave-one-out is about 22% (Sec. 4.2.6). Retention is 63/1,050 = 6.0% against 64.7% (Sec. 5.3). The Sec. 5.2 quote is exact. The pooled ranking is 19.28% (Sec. 4.2.1). H2 is 20-450 ms (Sec. 3.2.1). Table 4-2 windows run to 800-1000 ms. The pipeline check is about 35% over five classes (Sec. 3.6.4). The "within 1-2%" contradiction holds (Table 4-4: Deep LSTM 19 vs 25, EEGNet 26 vs 21). Lee 2021 reports 45.00% on six Coretto words with per-subject 5-fold CV. Gasparini 2022 reports 25.1% on Coretto with per-subject nested CV (Sec. 4.2, Table 4). Dash 2020 trains per subject and reports 75% for five imagined phrases in ALS.

Calc check: 14/63 = 22.2%. One-sided binomial P(X>=14 | n=63, p=1/6) = 0.155. P(X>=16) = 0.051 and P(X>=17) = 0.026, so 17 correct are needed: confirmed. For n=37 the threshold is 11 (29.7%), and for n=91 it is 22 (24.2%): "24-30%" is confirmed.

## Findings

1. **Major: the standing compares across datasets without saying that no matched prior exists, and it misses a higher result that the target's own table cites.**
   Text: "stood at publication below the best earlier six-word EEG result, 45.00% on the public Coretto words under 5-fold cross-validation [2], and level with 25.1% on those words under nested cross-validation [3]".
   Evidence: the thesis records its own English commands (Up, Down, Left, Right, Select, Cancel; Sec. 3.4.3) with 64 channels and 10 participants. Coretto is Spanish words, 6 electrodes and 15 subjects. Neither anchor shares the task data or the split: Lee uses 5-fold, Gasparini uses nested CV, and the thesis uses one 90/10 hold-out with 10-fold tuning inside. "Level with" therefore asserts parity across different data and protocols. The thesis's Table 2-3 also lists Mahapatra 2022 at 96.49% on six Coretto classes (Mahapatra & Bhuyan, Adv. Hum.-Comput. Interact. 2022, doi:10.1155/2022/1374880, 15 subjects) and Simistira 2022 at 29.21%. The writer recorded the Mahapatra figure in notes.json (t26), but the review neither names it nor excludes it. The "today" clause rests on Van Dyck 2026. That benchmark reports pairwise within-category balanced accuracy, not six-class accuracy (its abstract: "Pairwise target discrimination with balanced accuracy").
   Fix:
   - Open the Verdict by saying that no prior result exists on these data or this protocol.
   - Present Lee 2021 and Gasparini 2022 explicitly as unmatched anchors: different language, electrode count and split.
   - Replace "level with" with "close to 25.1% on different data under nested cross-validation".
   - Name Mahapatra 2022 (96.49%, cited by the target) and either exclude it with a stated protocol reason, after reading it, or rank against it.
   - Word the Van Dyck clause as pairwise balanced accuracy.
   - Mirror these changes in verdict.json `standing` and `position`.

2. **Major: M03 is rated "ahead", but a novel component shown once is "standard", and the transfer result is null.**
   Text: "Testing neurotypical-trained decoders on a participant with Friedreich ataxia (M03) is ahead by design", "The design is repeated over three feature pipelines, not over patients", "Verdict: ahead (design); transfer not shown."
   Evidence:
   - The design runs on one patient. The "repetition" is three feature pipelines on the same 63 cleaned trials, which are not independent repetitions (rules: a single-participant study needs another form of repetition, stated and real).
   - The design-count denominator is 1 prior (0 of 1 healthy-trained). This shows novelty but cannot support a usual-versus-ahead contrast.
   - The outcome is chance: 14.89-16.92% uncleaned. The cleaned result is about 22%, with p ≈ 0.155 (verified above).
   - The thesis itself concludes that "neurotypical-trained models failed to decode imagined speech in a participant with Friedreich's ataxia" (Sec. 5.4). A first demonstration that fails is not a demonstration (rule 7c).
   - writer_lessons: "A novel component shown once is 'standard'."
   Fix:
   - Set M03 to `standard` in the table, slots.json and verdict.json. Keep the novelty point in prose: "the first healthy-to-patient test in non-invasive imagined speech, one patient, null result".
   - Alternatively, if "ahead" is kept, state which repetition qualifies, and why a null result earns credit by design.
   - Update `short` and `position` to match.

3. **Major: the M12 "behind" reasoning conflates the split with the selection, and its "best comparable" is inconsistent.**
   Text: "Usual approach: accuracy averaged over folds within participants ... The thesis holds out 10% once per participant", "Three earlier studies average over folds [2], [11], [3]; the best comparable reaches 25.1% on six words under nested cross-validation [3]. Verdict: behind (best comparable work)."
   Evidence:
   - Sec. 3.6.3 states that the 90% part is used for 10-fold CV for hyperparameter optimisation, with the 10% "held out completely and used exclusively for final model evaluation". That is a train/validation/test protocol, not a bare one-split design. The section never mentions the inner 10-fold CV.
   - The "usual approach" has no design count. slots.json has matched=null, and the Appendix gives only a 167-study topic population with no design share. Single fixed hold-outs are common in this setting (e.g. the 2020 BCI Competition track used in M05 ships fixed splits), so "fold-averaged is usual" is unsupported.
   - Among the three named priors, Lee 2021 (45.00%) is stronger than Gasparini (25.1%), so "the best comparable reaches 25.1%" contradicts the section's own list.
   - The real defect is the window and electrode ranking on pooled results (Sec. 4.2.1). The thesis does not say whether those accuracies came from the held-out 10%, which the review rightly asks in Questions. The verdict therefore rests on an unestablished leak.
   Fix:
   - Rest "behind" only on tuned choices (window and electrode set) selected on pooled results that are then reported as hypothesis support.
   - Say how each of the three priors handles tuned choices: nested CV in [11] and [3].
   - Drop the "one split" contrast, or credit the inner 10-fold CV.
   - Name Lee 2021 or Gasparini consistently as the best comparable read work.
   - State explicitly how the ≥3-comparable-works rule is met.

4. **Major: the state-of-the-art cells do not meet the same-task-and-condition rule.**
   Text, table: M03 "[6] (2025, concurrent): over 60% online, aphasia"; M05 "[10] (2024): 75.2% with 19 vs 71.2% with 64 channels"; M06 "[2] (2021): 45.00%, six Coretto words, 5-fold"; M12 "[4] (2026, concurrent): nested 5×5, at or near chance".
   Evidence:
   - Ko 2025 uses the opposite design (patient-trained), a four-class Korean task (chance 25%) and online feedback.
   - Shah 2024 uses the 2020 BCI Competition five-class data.
   - Lee 2021 uses different data.
   - Van Dyck 2026 reports pairwise balanced accuracy.
   - None matches the thesis's task and condition.
   Fix: use "–" in these cells, or keep a cell only where the condition is stated in it as unmatched, if the format allows. At minimum, add "four classes, patient-trained" for Ko, and "pairwise, balanced accuracy" for Van Dyck.

5. **Minor: the M05 gap arithmetic does not match the stated state of the art.**
   Text: "reaches about 35% over five classes (Sec. 3.6.4), 36 points below Shah et al. under unmatched protocols <!--calc-->".
   Evidence: the state-of-the-art line gives Shah at 75.2%, and 75.2 - 35 = 40.2. The 36 corresponds to the 71.2% all-channel figure.
   Fix: write "about 36 points below Shah's all-channel 71.2% (40 below the 75.2% subset)", or use 40.

6. **Minor: inferences are marked as arithmetic and stated as fact.**
   Text: "so repetitions seconds apart fall on both sides <!--calc-->"; "no control separates the visual word cue <!--calc-->".
   Evidence: neither sentence is arithmetic. The thesis does not say how the five repetitions per presentation were split. The random per-participant partition comes from the Sec. 3.6.3 seed sentence. Sec. 4.2.3 ("randomly held-out test utterances", about 150 per word) describes the group-level models, not the per-participant split.
   Fix:
   - Remove the calc markers.
   - Word the first sentence as an inference ("a random utterance-level split would place repetitions of one presentation on both sides; the thesis does not say otherwise").
   - Cite Sec. 3.6.3 for the per-participant split.

7. **Minor: the M03 usual-approach count describes the 71 keyword-matched candidates as studies that name patients.**
   Text: "of 71 non-invasive imagined-speech studies naming participants with a neurological or speech-motor condition, one earlier study decodes patients' data".
   Evidence: in the M03 audit, most of the 71 are reviews, datasets or healthy-only decoders that mention patients as motivation. Only 1 prior and 1 concurrent study report patient decoding.
   Fix: "Among 71 candidate studies screened, one earlier non-invasive decoder reports results from patients, and it trains on each patient".

8. **Minor: an author caveat and an internal contradiction are not credited.**
   Text: "Sec. 4.2.6 still reads this as support for H1."
   Evidence: Sec. 5.4 states that the neurotypical-trained models "failed to decode imagined speech in a participant with Friedreich's ataxia". The thesis contradicts its own Sec. 4.2.6, and the authors partly concede the point.
   Fix: add "while Sec. 5.4 states that the transfer failed" and cite both locations. This is a clean internal inconsistency for "Where the claims outrun the evidence".

9. **Minor: the Ko state-of-the-art line omits deciding conditions.**
   Text: "one participant with aphasia, EEG decoder trained on that participant, over 60% online [6]".
   Evidence: Ko 2025 is a four-class Korean task, chance 25%.
   Fix: add "four classes, chance 25%".

9 findings (4 major, 5 minor).
