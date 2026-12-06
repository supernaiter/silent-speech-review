# Evaluator: a language model separate from the writer

Review evaluated: "Speech Recognition via fNIRS Based Brain Signals" (Liu and Ayaz, Frontiers in Neuroscience 12:695, first public 2018-10-09, doi:10.3389/fnins.2018.00695). Date of evaluation: 2026-12-06.

Findings: 3 high, 6 medium, 3 low (12 in total). The body is at 6,992 of 7,000 characters, so every fix below must be net-neutral or shorter. Shorten the M05 state-of-the-art paragraph and the Verdict's last sentence to make room.

## Checked and correct

- Task characterisation. 19 listeners from the authors' earlier study heard two English stories once. Of 40 prefrontal and parietal locations, 37 were kept (optodes 1, 15 and 37 rejected), with HbO and HbR for each. There were 9 segments of 100 s. The classes are 50 s halves or 25 s quarters of the held-out segment. Classification is by 10-fold cross-validation over subject groups (Methods; Fig. 2). All correct.
- M03 numbers. Binary accuracy is 63.2 ± 11.8% without filtering and 74.7 ± 8.5% with GCCA. Four-class accuracy is 38.0 ± 9.8% without filtering and 43.6 ± 13.2% with GCCA. SRM gives 72.0% and 43.8%. Only binary GCCA against no filtering is significant: "No other significant differences between the three approaches has been found." (Results). The filters are estimated "for each subject" from all segments except the test segment, so the new listener's own data on the same stories are used (Methods; Fig. 2). The derived values 11.5 points, 18% relative, 1.7× chance and 8.5× chance are correct.
- The 34 × 2 = 74 and 37 × 2 = 74 inconsistency, the 0.01–0.1 Hz band-pass with no short-separation regression, the 38 binary samples, and the authors' caveats (single hearing, 900 s on one day within 2 h, 25–50 s windows unsuitable) all match the source. The caveats are credited to §Discussion.
- State of the art: Tripathy et al. 2025, Table 1. 26.7 ± 4.5% among 32 choices of 15 s (chance 3.13%), 51.0 ± 6.5% among 16 choices of 45 s, three participants, and templates and test trials from separate viewings within a session. Correct.
- Prior quotes checked in their sources: Suppes 1999 (27% auditory, 48 sentences, separate averaging), Suppes 1997 (100 trials per word), Brandmeyer 2013 (70 trials per class), Haghighi 2017 (leave-one-subject-out population classifier), Dai 2018 (87% total, leave-one-out).
- All nine DOIs resolve to the cited works, with matching volume, issue and pages. The chronology window (prior before 2018-04, [concurrent] to 2019-04) is right. Dai et al. (2018-06) is correctly [concurrent].
- No Chinese, Japanese or Korean text was found in the review, the slot and verdict files, the plan, the audits or the references.
- Obvious priors checked and outside the stated setting, with no action needed:
  - Herff et al. fNIRS speaking modes. This is production, and the target itself cites it.
  - Sereshkeh et al. fNIRS imagined speech (arXiv 1809.00395, 2018-09). This is imagery and [concurrent].
  - Huth et al. 2016. This is an encoding model.

## Findings

### 1. High: Hong and Santosa 2016 decides M05 and the "first evidence fails" finding, but only its abstract was consulted

- **Location:** Verdict, sentence 4. M05 evidence paragraph and verdict. "Where the claims outrun the evidence", first bullet. Appendix M05 "Read" list. The component_review list of papers read in full. The M05 audit's read entry, whose location is the abstract.
- **Evidence:**
  - The paper is closed access. The only material used is its open abstract.
  - The abstract confirms the design: 18 subjects, four categories, LDA and SVM. It reports no accuracy, and says the English vs non-English comparison was the weaker two-class pair: "in two-class classification, the annoying vs. nature sounds comparison provides a higher classification accuracy than the English vs. non-English speech comparison."
  - The same group's open 2021 follow-up is openly available: "Decoding Multiple Sound-Categories in the Auditory Cortex by Neural Networks: An fNIRS Study", Front. Hum. Neurosci. 2021, PMC8113416. Its Introduction states the 2016 result: "In our previous research (Hong and Santosa,), decoding four-class sounds categories using fNIRS showed the 46.17 ± 6.25% (left) and 40.28 ± 6.00% (right) accuracies using LDA, while showing 38.35 ± 5.39% (left) and 36.99 ± 4.23% (right) using SVM."
  - The classes are sound categories presented in 10 s blocks: speech vs non-speech, and English vs non-English. The target's claim is about identifying which speech was perceived.
  - So "fails" is stronger than the evidence. Hong and Santosa do predate fNIRS classification of heard sound categories that include speech. They did not identify perceived speech content, and the review gives no above-chance figure for the speech-vs-speech pair.
- **Judgment:** The M05 verdict of standard can rest on this prior only if its accuracy is confirmed. The 2021 statement can do that, cited and labelled [later]. "First evidence fails" should become a narrower statement.
- **Fix:**
  - Cite the 2021 paper's statement for the 2016 four-class accuracies, with the 25% chance level.
  - Rewrite Verdict sentence 4 along these lines: "First evidence" overreaches: fNIRS classified four heard sound categories, two of them speech, at 46% against 25% chance in 2016 [2]; identification of speech content from fNIRS is new.
  - Remove Hong and Santosa from the Appendix "Read" list and from the list of papers read in full. Cite the 2021 restatement as the source of its numbers, with no process note.

### 2. High: the target's own method lineage (SRM/hyperalignment time-segment matching) is missing, so three "0" counts are artefacts of the setting

- **Location:** M03 usual-approach sentence (no per-listener alignment among the 12). M08 usual approach (no slice position within one story). M12 usual approach (no classes by time position). The matching Appendix counts.
- **Evidence:**
  - The target cites Chen et al. 2015, "A Reduced-Dimension fMRI Shared Response Model" (NIPS 28; https://papers.nips.cc/paper/2015/hash/b3967a0e938dc2a6340e258630febd5a-Abstract.html). The target also cites Vodrahalli et al. for movie scenes.
  - Chen et al. 2015, Experiment 2: "The first experiment tests if an 18s time segment from a held-out subject's new data can be located in the corresponding new data of the training subjects." The held-out subject's basis is "estimated using the shared response as a template".
  - Its datasets include "forrest (audio movie)", in which subjects "listened to an auditory version of the film 'Forrest Gump'", and an "audiobook (narrated story)" dataset.
  - This is the target's design: a per-listener learned alignment that uses the new listener's own data, with classes that are time segments of one presentation of heard narrative. It was applied cross-subject before 2018-04. Its source is Haxby et al. 2011 (Neuron 72:404–416, doi:10.1016/j.neuron.2011.08.026), between-subject movie time-segment classification.
  - The skill rule requires priors that the target itself cites to be named and labelled, and novelty to be judged across signals. The review mentions only that "SRM reached 72% over 4% chance for movie scenes".
- **Fix:**
  - Name Chen et al. 2015 as a prior, labelled as cited by the target. Its locator is the NIPS URL above; it has no DOI.
  - State in M03, M08 and M12 that cross-subject alignment with time-segment classes is the standard test of the fMRI SRM/hyperalignment lineage. Applying it to heard narrative is prior (fMRI, 2015). The 0 counts hold only within the 12-study content-class population, and the Appendix should say so.
  - Check that "standard" for M03 and M08 is now justified by inheritance, not just by "closed set like the field".

### 3. High: M03 count is wrong. O'Sullivan et al. 2015 trains on other listeners, and the "not stated" labels are weak

- **Location:** M03 usual approach (10 own-listener or not stated, 2 train on others). Appendix M03 counts. The 13-components table, M03 row (pattern match 10). The open items in verification_status.
- **Evidence:**
  - O'Sullivan et al. 2015 (Cerebral Cortex, doi:10.1093/cercor/bht355) is cited as [9]. It is open in PMC (PMC4481604). Besides subject-specific decoders, it decodes each subject "using the averaged parameters of the decoders trained on every other subject". That grand-average approach reached 82%, against 89% for subject-specific decoders.
  - Eight of the 12 studies are labelled "not stated" without their Methods being checked.
  - At least one of these is per-participant by its own Methods: Brandmeyer et al. 2013 has "70 consecutive trials per class for each participant", which the review itself reads for M12. It belongs under own-listener training, not under not stated.
- **Fix:**
  - Recount as at least 3 of 12 studies training on other listeners (Suppes 1999, O'Sullivan 2015, Haghighi 2017), and at most 9 own-listener or not stated.
  - Split own-listener training from not stated, using the Methods of each included study.
  - Update the slot file, the table row and the Appendix. The usual approach stays own-listener training.

### 4. Medium: eligible priors are missing from the 12-study population

- **Location:** Appendix M05 population ("12 prior unique studies"). All four topic counts. The Verdict's "12 earlier non-invasive heard-speech decoders".
- **Evidence:** Two heard-speech decoders first public before 2018-04 are available but absent from the candidate list:
  - Yi et al. 2017, Brain and Behavior 7:e00665, doi:10.1002/brb3.665. Single-trial scalp-EEG decoding of heard vowels. "A novel supervised machine learning classifier was trained to discriminate vowel tokens on a subset of FFRs from each participant, and tested on the remaining subset."
  - Archila-Meléndez et al. 2018, eNeuro 5(2), doi:10.1523/ENEURO.0252-17.2018, published 2018-03-22. 7T fMRI cross-decoding of heard syllables.
  - Both fit the inclusion rule. Neither changes a usual approach. They do change the denominators: 14 studies, EEG 9, fMRI 3, content class 8, repeated content-defined trials 9, and own-listener training at least 1 more.
- **Fix:** Add both, recount every topic, and state the recall check in the Appendix.

### 5. Medium: the deciding priors for M12 and M03 break the inclusion rule's single-trial condition

- **Location:** The inclusion rule ("scored on single trials or segments"). M12 "behind" yardstick (Suppes et al. 1999). M03 cross-listener example. M08 and M12 examples (Suppes et al. 1997).
- **Evidence:**
  - Both Suppes papers say: "the analysis consisted of averaging over trials to create prototypes and test samples". Suppes 1997 averaged over 50 trials per word. Suppes 1999 also averaged test samples across a group of subjects.
  - The 27% auditory result is therefore a group-averaged decode, not a single-listener, single-trial one.
  - The M12 passage cited for "randomized sentence blocks" comes from the visual experiment II. Reading falls outside the setting. Experiment III, whose 48 sentences were heard, also used 10 randomized blocks.
- **Fix:**
  - Either widen the inclusion rule to admit trial-averaged decoders and say so, or exclude the two Suppes studies and recount.
  - In either case, name a single-trial study with repeated trials as the "best comparable work" for M12: Brandmeyer et al. 2013 [8], read, with per-participant classes of 70 trials.
  - Cite the experiment III passage for the heard condition.

### 6. Medium: the M12 "behind" reasoning needs re-basing, and the K = 74 point is unfair

- **Location:** M12 evidence paragraph and verdict. Verdict sentence 5. Questions for the authors, third question.
- **Evidence:**
  - Given finding 2, time-position classes from one presentation are the carried-over test of the method, not a departure from the field. The firmer grounds for "behind" are the missing physiological controls: no short-separation channels, no non-speech or reversed-speech condition, and a band-pass whose upper edge sits at the Mayer-wave frequency, which the authors themselves name (Methods).
  - On K: K = 74 is all components, the full rank. The Results first report it as the default: "We first estimated using all 74 spatial components for classification". Fig. 7 then shows lower K doing worse. "K = 74 is the best value on the test folds" implies tuning on the test folds, which the text does not support.
  - The single-hearing limitation is the authors' own caveat (Discussion, "played to the subjects only once"). It should be credited where M12 uses it, not only in the last bullet of "Where the claims outrun the evidence".
- **Fix:**
  - State "behind" on the missing control conditions and scalp-signal regression, with the corrected yardstick from finding 5.
  - Replace the K sentence with: K = 74 (all components) was the default and also the best in Fig. 7; no K was selected inside the training folds.
  - Credit the authors' caveat in M12.

### 7. Medium: the state of the art for M08 (output) leaves out stronger later heard-speech decoders, and its conditions are incomplete

- **Location:** M08 state-of-the-art line. The 13-components table, M08 row. Verdict, last sentence.
- **Evidence:**
  - Tripathy et al. 2025 identifies segments of audiovisual movie clips within participants. Table 1 comes from audiovisual presentations, and purely auditory runs appear only in Fig. 4. The ± values are standard errors of the mean.
  - For the output of heard-speech decoding, stronger later work exists in the same setting:
    - Défossez et al. 2023 (Nature Machine Intelligence, doi:10.1038/s42256-023-00714-5). MEG and EEG identification of 3 s heard-speech segments from a large candidate set. A published review of it exists.
    - Tang et al. 2023 (Nature Neuroscience, doi:10.1038/s41593-023-01304-9). fMRI reconstruction of word sequences from heard stories.
  - The M05 sensor topic can keep Tripathy as the optical state of the art. M08 should not, unless the review explicitly restricts M08 to optical recordings.
- **Fix:**
  - Take the M08 state of the art from the best matching later heard-speech decoder. Confirm it in its source, and state its metric, candidate-set size, participant dependence and chance level.
  - Alternatively, justify the optical-only boundary in one clause.
  - In the Verdict and the M05 line, add "audiovisual" and "± SEM" to the Tripathy figures.

### 8. Medium: process wording in the published Appendix and in the JSON fields

- **Location:**
  - Appendix M05 "Counts" sentence. It describes the route by which each study was classified and the route by which two studies were added.
  - Every topic's `tier_detail` in component_review and in the audits, which carry the same how-decided wording.
  - The M05 `usual_approach.note`, which ends its Hong and Santosa parenthesis with a remark about the abstract.
  - `verification_status.reading`, which names the abstract for one comparator and says another study arrives by way of the target's Introduction.
  - `verification_status.open_items`, which describes the source the cross-listener statuses were taken from.
  - The audits' `screen.note`, which marks the two added studies with their routes.
- **Evidence:** All of these are writer-authored and published. The brief bans process wording of this kind anywhere in the writer's own content, JSON fields included.
- **Fix:**
  - Appendix: "12 prior unique studies (two added beyond the pattern match: [2], [9]), 3 [concurrent]."
  - Tier detail: "pattern-match population, each study classified, unique studies (12 prior studies)".
  - Rephrase the verification_status entries as plain open items, for example: "Hong and Santosa 2016: accuracies from the 2021 restatement; cross-listener status of eight priors to be confirmed from their Methods."

### 9. Medium: published topic tables were not reused, and no reason is given

- **Location:** Appendix (all four topics marked new). `reused_published_table` is false throughout.
- **Evidence:**
  - Existing component tables cover overlapping topics:
    - M03 "cross-subject-pooled-training", across all signals, 379 studies, usual approach per-subject model.
    - M03 and M12 EEG envelope-decoder tables, which include the cEEGrid study and the 2018 attention-decoding study that this review also counts.
    - M08 "noninvasive-perceived-word-output" and M12 "noninvasive-perceived-word-evaluation", EEG/MEG perceived language.
  - Consistency is good where they overlap. Suppes 1997 and 1999 and the 2015 bilingual EEG study are included in the perceived-word tables too. The [concurrent] 2018 regularization study is included in the envelope tables.
  - The perceived-word tables exclude attention decoding and fMRI/fNIRS, so a new population is defensible for M05, M08 and M12. For M03, the published cross-subject table is the same design question, and it should have been reused and appended to, or the narrower boundary justified.
- **Fix:** Add one Appendix sentence giving the reason for a new heard-speech population across EEG, MEG, fMRI and fNIRS. Append this study and its M03 design to the published cross-subject pooled-training table.

### 10. Low: inconsistent records

- **Location:** M03 audit tally. Hong and Santosa reference record. component_review list of papers read in full.
- **Evidence:**
  - The M03 audit tally carries an unconfirmed state-of-the-art candidate (a 2024 value of about 100% read from a figure) while component_review gives none.
  - The Hong and Santosa reference is marked as taken from paper text.
  - Dai et al. and Hong and Santosa appear among papers read in full. Dai was read at its Results only, and Hong was consulted at its abstract alone.
- **Fix:** Clear the M03 tally's state of the art and set it to null. Mark the Hong bibliographic source correctly. Make the read list match what was actually read.

### 11. Low: the authors' own earlier study is not named

- **Location:** M05 usual approach ("reuses the authors' earlier listening data"). Appendix.
- **Evidence:**
  - The data come from Liu et al. 2017, "Measuring speaker–listener neural coupling with functional near infrared spectroscopy" (Scientific Reports). The target cites it in its Introduction and Methods, and it is not among the cited sources.
  - It is an inter-subject coupling study, not a decoder, so the count of same-group decoder priors is 0.
  - The brief asks for same-group priors to be searched and reported.
- **Fix:** State in the Appendix that there are 0 same-group decoder priors, and name the source study as the origin of the data.

### 12. Low: the M05 verdict reasoning is compressed

- **Location:** M05 verdict sentence; 13-components table, M05 row.
- **Evidence:** fNIRS departs from the usual sensor, which is scalp EEG in 8 of 12 studies. "Standard" is right under the rules only as "the difference is not supported well enough to call ahead", because fNIRS heard-sound classification predates it. The current sentence reads as if fNIRS were the usual choice.
- **Fix:** "Verdict: standard: a departure from the EEG norm, but fNIRS classification of heard speech categories predates it [2]."

## Top findings

1. "First evidence fails" and the M05 verdict rest on Hong and Santosa 2016, which was consulted at its abstract alone yet is listed as read. Its accuracies can be confirmed from the group's 2021 restatement (46% four-class against 25% chance), and the claim should be narrowed to category classification versus content identification.
2. The target's own SRM lineage is missing. Chen et al. 2015 (cited by the target) classified held-out subjects' 18 s time segments after per-subject alignment, including on an audio-only narrative. This makes the review's "no per-listener alignment", "no slice-position output" and "no time-position classes" counts boundary artefacts, and changes the basis for M12 "behind".
3. The M03 count is wrong: O'Sullivan et al. 2015 also trains on other subjects (grand-average decoder, 82%). Eight "not stated" labels rest on titles alone, and Brandmeyer 2013 is per-participant.
4. The Suppes deciding priors average over trials, which breaks the inclusion rule's single-trial condition, and the M12 yardstick should be Brandmeyer 2013. Two eligible priors are missing (Yi 2017; Archila-Meléndez 2018).
5. Process wording remains in the published Appendix count sentence and in several JSON fields.
