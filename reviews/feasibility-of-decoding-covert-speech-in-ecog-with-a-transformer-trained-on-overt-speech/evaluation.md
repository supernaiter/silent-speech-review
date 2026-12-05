# Evaluator: a language model separate from the writer

Review: "Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech" (Komeiji et al., Scientific Reports 14:11491, 2024; doi:10.1038/s41598-024-62230-9). Date of evaluation: 2026-12-05.

Checks that hold: the first-public date (bioRxiv 10.1101/2024.02.05.578911, posted 2024-02-06 per Crossref; Research Square 10.21203/rs.3.rs-3927907/v1 posted 2024-02-26) and the windows (prior before 2023-08, [concurrent] 2023-08 to 2024-08). Wandelt et al. count as prior through medRxiv 10.1101/2022.11.02.22281775 (posted 2022-11-05, one participant). Kunz et al. are [later] (bioRxiv 10.1101/2024.10.04.616375, 2024-10). Soroush et al. are prior (bioRxiv 2022-08-06) and absent from the target's 54-item reference list. All ten DOIs and the arXiv id in the References resolve to the stated titles, venues, volumes and pages. The target-paper figures match the article text: 16 participants, 46.3% vs 46.6% TER, d = 0.07, "p-value was as large as 2.9", six (Methods) against ten (Fig. 2 caption) comparisons, BLSTM p = 3.9 × 10⁻⁴ / 6.8 × 10⁻² / 0.11, shuffle p = 3.0 × 10⁻² and 1.4 × 10⁻³. So do the Lee et al. figures (26.8% vs 30.5%, p = 0.0983, "comparable"), the Kunz et al. figures (24%, 14%, 33% at 50 words; 26–54% at 125,000 words; "above chance for all participants" from attempted-speech training), and Martin et al. 2016 (57.7%). The arithmetic marked as inference also holds: 3.6/19.8 = 18%, 3.6/49.9 = 7%, 50.7 − 46.6 = 4.1. Body length is 6,923 characters, and every correction below has to fit inside the 7,000-character limit.

Counts by severity: high 2, medium 10, low 11 (23 findings).

---

## 1. M04 population of "105 inner-speech decoders" includes non-decoders, off-setting studies and duplicates
- **Severity:** high
- **Location:** M04 "Usual approach"; Appendix M04 (population 105; closed-set 30; synthesis 21); 13-components row M04 ("of 105 (pattern match 30)"); JSON component_review M04 design_counts.
- **Evidence:** The 105 are described as "inner-speech decoders", with reviews, theses and datasets removed. The listed population still holds:
  - Reviews or position papers: Rabbani et al. 2019, "The Potential for a Speech Brain-Computer Interface Using Chronic Electrocorticography"; "Neurolinguistics Research Advancing Development of a Direct-Speech Brain-Computer Interface" (2018); "Past, Present, and Future of EEG-Based BCI Applications" (2022); "Development of speech prostheses: current status and recent advances" (2010).
  - An ethics paper: "Control and Ownership of Neuroprosthetic Speech".
  - A dissertation: "Characterization and Decoding of Speech Representations From the Electrocorticogram".
  - A surface-EMG paper: "EMG-to-Speech" (TASLP 2017).
  - Overt, attempted or perception decoders: Herff et al. 2015 Brain-to-text, Mugler et al. 2014, the hybrid ventral-motor-cortex study (2018), the high-density ECoG phoneme study (2018), the dorsal-motor-cortex study in paralysis (2019), and Moses et al. 2016 perception.
  - Versions counted twice: NeuroTalk (two arXiv records), Ikeda et al. 2014 covert vowels (two records), Proix et al. (bioRxiv and journal), and Dash et al. 2020 MEG phrases. Dash et al. appears under its own DOI and under a second record whose DOI (10.3389/fnhum.2020.00290) resolves to an unrelated fMRI paper.
  - Several of these entries fall in the closed-set 30 (two reviews' worth of items, Brain-to-text, Mugler, both ECoG phoneme studies, the dissertation, both Dash records). Others fall in the synthesis 21 (the Rabbani review, the direct-speech review, both NeuroTalk records, Moses 2016, the dissertation, both Dash records).
  - The M03 screen of this same review excludes several of the same records as reviews or as not imagined-speech decoders, so the two topics apply different populations inside one review.
  - The 54 studies that match neither design are not stated.
- **Fix:** Screen the 105 with the M03 exclusion decisions, merge versions, and remove the mislabelled Dash duplicate. Restate the result as "N decoders; closed-set a, synthesis b, neither c (pattern match)". If the screen cannot be repeated, call the population "pattern-matched records" rather than "decoders".

## 2. M12 population counts Leuthardt et al. 2011 twice and changes the published design categories
- **Severity:** high
- **Location:** M12 "Usual approach" ("Of 10 … 6 … 4 test online"); Appendix M12 ("8 included, 2 added … 10 unique"); 13-components row M12; JSON M12 design_counts.
- **Evidence:**
  - The online group lists both the J Neural Eng 2011 DOI record ("Using the electrocorticographic speech network to control a brain–computer interface in humans") and the PMC3701859 record. The PMC3701859 record is the author manuscript of the same article (same DOI 10.1088/1741-2560/8/3/036004 in its header; its "2014" year is the PMC deposit). So there are 9 unique decoders and 3 online, not 10 and 4. The "2 added from published topic tables" include Leuthardt 2011, which the 8 screened already contain. The same record also enters the M03 imagined-only count as a "2014" study.
  - Martin et al. 2014 is placed under "within-participant cross-validation". Its covert test applies an overt-trained model to covert trials of the same session, with no cross-validation over covert trials. The reused published M12 table keeps this as a separate design ("overt-trained model tested on covert trials, same session").
- **Fix:** Merge the two Leuthardt records. Keep the published category for Martin 2014. Restate the result as 9 unique: within-participant CV 4–5 (Soroush et al. depending on the within-mode test), overt-trained on same-session covert trials 1, online 3, held-out session 0, held-out participant 0. Also note that the target's Overt→Covert test is this same-session overt-trained design. The verdict stays standard.

## 3. M03 design count misclassifies Proix et al. and omits their prior position against transfer
- **Severity:** medium
- **Location:** M03 "Usual approach" ("5 apply an overt-trained model"); Appendix M03 designs; JSON M03 design_counts.
- **Evidence:**
  - The "overt-trained model applied to imagined trials" group includes the Proix et al. bioRxiv record. Proix et al. train separate decoders per condition, and their Discussion states: "These results suggest that it might prove difficult to successfully transfer the decoding process of brain-computer interfaces trained with overt or even silently articulated speech to imagined speech."
  - The review lists Proix et al. as read in full [10] but never uses them in M03.
  - The target cites Proix et al. (its ref. 25).
- **Fix:** Move Proix et al. to imagined-only, which gives 4 transfer designs and 17 imagined-only. Add one sentence in M03 contrasting Proix et al.'s prior position with the target's hypothesis.

## 4. M04 "nearest" priors miss Dash et al. 2020, a closed set of imagined phrases
- **Severity:** medium
- **Location:** M04 "Usual approach" ("the nearest being covert-reading reconstruction [2] and imagined-sentence activity detection [4]"; "the framing is new, the task is not").
- **Evidence:**
  - Dash, Ferrari and Wang, "Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals", Frontiers in Neuroscience 14:290 (2020), doi:10.3389/fnins.2020.00290. It classifies five imagined phrases (for example "I need help", "Good-bye") with a "five-dimensional fully-connected (FC) output classification layer".
  - It is in both the M03 and the M04 populations and is the closest prior to an eight-sentence closed set. Martin 2014 (reconstruction) and Soroush 2022 (speech-activity detection) are further from the target's task.
- **Fix:** Name Dash et al. 2020 as the nearest closed-set phrase prior (MEG, five phrases, prior) and cite it. Keep "the task is not new".

## 5. Setting and slot differ from the published overt-to-silent transfer table without justification
- **Severity:** medium
- **Location:** Appendix "Setting for all topics"; M03 section; Verdict ("overt-to-covert transfer was run before in ECoG and sEEG").
- **Evidence:**
  - The published topic table M04/overt-to-silent-transfer is used by the published reviews of Martin et al. 2014, Angrick et al. 2021 and Lee et al. 2022. It counts decoders trained on overt speech and applied to silent or covert speech from any signal (23 confirmed of 33), under M04.
  - The Lee et al. review also names Rekrut et al., "Improving Silent Speech BCI Training Procedures Through Transfer from Overt to Silent Speech", IEEE SMC 2022, doi:10.1109/SMC53654.2022.9945447 (2022-10, scalp EEG). That paper is prior to this target and absent from the M03 population.
  - This review restricts the design to neural imagined-speech decoders, files it under M03, and gives no reason for the narrower boundary or for the different slot.
- **Fix:** Either append to the published overt-to-silent table and report its prior count at 2023-08 next to the neural count, or state in the Appendix why the boundary is narrower and why the slot is M03 rather than M04. Add Rekrut et al. 2022 to the M03 population (described through the Lee et al. review, labelled prior).

## 6. Known-item recall for M03 is reported as 1.0, but this review's computation gives 0.4
- **Severity:** medium
- **Location:** Appendix M03 ("Known-item recall 1.0"); JSON component_review M03 known_item_recall.
- **Evidence:**
  - The M03 topic table's entry for this review records 25 seeds in the wiki, 10 found, recall 0.4.
  - The 15 misses are mostly overt-only or perception decoders (Makin, Herff, Moses, Akbari, Anumanchipalli, Sun Brain2Char). They also include a version record of Martin et al. 2016, an in-scope study.
  - The 1.0 figure comes from the earlier published tally, which used 4 seeds.
- **Fix:** Report 0.4 (10 of 25) and say that 14 of the 15 misses fall outside the inclusion rule. Alternatively, report the recall over in-scope seeds with their count. Either way, the Appendix and the JSON must give the same figure.

## 7. Martin et al. 2014 is portrayed differently from its published review, and the visual confound is shared with it
- **Severity:** medium
- **Location:** M03 ("Martin et al. beat a resting control … (p < 0.005)"); "Where the claims outrun the evidence" ("Unlike Martin et al. [2], there is no rest or viewing-only control").
- **Evidence:**
  - The published review of Martin et al. 2014 reports that rest reaches r = 0.30 against covert r = 0.34, and that covert identification beat chance in one of seven subjects. It also states: "The protocol lacks a matched null: rest has no text, eye movement or reading rhythm, and no covert output is warped to mismatched text."
  - Martin et al.'s subjects also read on-screen text aloud and silently ("subjects read the same stories both aloud (overt) and silently (covert)"). The reading route this review raises against the target is therefore present in the deciding prior as well.
  - Presenting the rest control as the better design contradicts the published judgement.
- **Fix:**
  - Give Martin et al.'s effect size with its caveat: "covert above rest, r 0.34 vs 0.30, one of seven subjects above chance".
  - Rewrite the control sentence along these lines: "neither this paper nor Martin et al. [2] has a viewing-only control; Martin's rest has no text".

## 8. M12 state of the art: the text and the table disagree, and the Wandelt numbers need a [concurrent] label
- **Severity:** medium
- **Location:** M12 "State of the art"; 13-components row M12 ("[5] (2025): online, unseen sentences"); reference 7 note.
- **Evidence:**
  - The text gives Wandelt et al. (79% and 23%) and Martin et al. 2016 (57.7%) as the state of the art. A 2016 result is not the state of the art, and the table cell names Kunz et al. 2025 instead.
  - The 79% and 23% figures for two participants come from the Nature Human Behaviour version (2024-05-13), which falls in the [concurrent] window. Only the one-participant medRxiv version (2022-11) is prior, yet reference 7 carries no [concurrent] tag for the cited numbers.
- **Fix:** Name Kunz et al. 2025 [later] in the text, with its deciding conditions: online closed-loop decoding, evaluation sentences absent from the training blocks of the same sessions, intracortical arrays, participants with paralysis, 50-word vocabulary with an n-gram LM, 14–33% WER. Keep Wandelt as the prior online 8-class design (12.5% chance) and label the two-participant figures as from the [concurrent] 2024 version. Move Martin 2016 to the evidence paragraph.

## 9. TER margins are compared with an accuracy margin
- **Severity:** medium
- **Location:** M12 final paragraph ("Margins of 3.6 points … and 4.1 … are below Martin et al.'s 7.7, both being binary decisions at 50% chance").
- **Evidence:** The target margin is token error rate over three-token outputs. That metric counts insertions and deletions, comes from an overt-trained or covert-trained seq2seq model, and uses fivefold CV over 80 trials. Martin et al. 2016 report pairwise classification accuracy on six words with leave-one-out CV over 5 subjects. Calling both "binary decisions" does not make the metrics or protocols comparable, and the rules exclude cross-metric comparisons presented as like-for-like.
- **Fix:** Drop the comparison, or recast it as "the margin over the shuffle control (3.6–4.1 TER points, 7–8% relative) is small; for scale only, Martin et al. classify imagined word pairs 7.7 points over chance in a different metric and protocol".

## 10. Wrong location for the BLSTM quote, and the authors' own reporting is not credited
- **Severity:** medium
- **Location:** "Where the claims outrun the evidence" ("'The Transformer model outperformed the BLSTM in all cases' (Discussion)").
- **Evidence:**
  - The sentence "With respect to the first finding, the Transformer model outperformed the BLSTM in all cases." is in Results (Decoding performance), not in the Discussion.
  - The same Results paragraph states that "the Transformer did not exhibit a significant advantage over the BLSTM" for the two covert-test conditions. The text reports the non-significance; the overreach is the "in all cases" wording and the Discussion's "superior performance for all three types of speech".
- **Fix:** Change the location to Results. Say that the Results report the non-significant covert comparisons, and that the Discussion wording ("superior performance for all three types of speech") goes beyond them.

## 11. The state-of-the-art lines omit deciding conditions
- **Severity:** medium
- **Location:** M04 "State of the art" ("Online inner-speech decoding reached 14% to 33% WER on 50 words and 26% to 54% on 125,000 in 2025"); M03 "State of the art".
- **Evidence:** The rules require the conditions that decide a result to be stated. The M04 line gives no signal (intracortical arrays), no population (participants with paralysis), no LM (n-gram), no training data (attempted speech plus "up to 1 hour of cued inner speech data") and no participant count (3 at 50 words, 2 at 125,000 words). The M03 line omits that the attempted-speech-only result is offline and on the 50-word set.
- **Fix:** Add these conditions to each line. This costs about 80 characters, which can come from shortening the Appendix-like detail in M03.

## 12. Published topic tables would be overwritten rather than appended
- **Severity:** medium
- **Location:** Topic tables for M03, M04 and M12 prepared for this review.
- **Evidence:**
  - Compared with the current published tables, the prepared M04 table sets the published full-text WER pattern to null.
  - In all three tables, the ledger tally and sota_candidates entries are replaced (10 in M04, 4 in M12), and candidate records are swapped (7 in M03, 16 in M04).
  - The swapped candidate snippets reintroduce wording removed by the latest published cleanup, including run-count phrasing from ledger snippets and Chinese characters in ledger titles.
  - The published WER pattern found 5 prior word-error-rate records at its earlier cutoff, against the 0 reported here. The difference is not explained.
- **Fix:** Rebuild from the current published tables. Add only the review-keyed entries (inclusion rule, at-target-time tally, usual approach, state of the art, recall, read entries with used_by). Keep the published fulltext_pattern, candidates and sota_candidates. Explain the 0 WER count next to the published pattern's 5.

## 13. Soroush et al.: the task is not stated and the journal version is not cited
- **Severity:** low
- **Location:** M03 ("Soroush et al., whose overt-trained sEEG models did not exceed chance on imagined trials"); reference 4.
- **Evidence:** The models detect speech activity (speech against rest), not speech content ("the models trained on overt do not perform significantly above the chance-level on the mouthed or imagined data"). The paper also appeared as NeuroImage 269:119913 (2023), doi:10.1016/j.neuroimage.2023.119913; Crossref links it to the bioRxiv record.
- **Fix:** Write "overt-trained sEEG speech-activity detectors". Add the journal version to reference 4 and keep the bioRxiv date as first public.

## 14. Angrick et al.: "unintelligible" is attributed to the imagined condition only
- **Severity:** low
- **Location:** M03 ("Angrick et al.'s imagined synthesis was unintelligible").
- **Evidence:** The source sentence "Currently, reconstructed speech is not intelligible." sits in the evaluation of audible-speech reconstruction, next to the Pearson-correlation scoring.
- **Fix:** Write "even audible-speech reconstructions were not intelligible (Results), and imagined output was scored by correlation only".

## 15. Lee et al. comparison lacks conditions
- **Severity:** low
- **Location:** M03 ("26.8% against 30.5%, p = 0.0983").
- **Evidence:** These are scalp-EEG accuracies on five words (20% chance) in 7 subjects. The body gives no metric, signal or chance level, so the reader may read them as TER.
- **Fix:** Add "scalp EEG, five-word accuracy, chance 20%".

## 16. The authors' own caveats are not credited
- **Severity:** low
- **Location:** M04 last paragraph; "Where the claims outrun the evidence" (js14 point).
- **Evidence:**
  - Discussion: "it is difficult to collect the covert speech because the participants must read the “Karaoke-like text highlighting” to obtain labels."
  - Discussion calls js1 and js14 "two exceptional participants" and links the occipital contribution to "both listening and reading comprehension-related activity".
  - Abstract and Conclusion give "p > 0.05" for the main comparison.
  - The review uses js14 as support for the visual-route confound without saying that the authors themselves tie it to reading, or that js14 is one of two exceptions among 16.
- **Fix:** Add a clause crediting the authors' karaoke-label caveat (Discussion) and their reading interpretation of js14. Use js14 as one of two exceptions, not as general support.

## 17. The recorded electrooculogram is not used as evidence
- **Severity:** low
- **Location:** "Where the claims outrun the evidence"; "Questions for the authors".
- **Evidence:** Methods (Data acquisition): "electrooculograms were recorded simultaneously with the ECoG signals by employing four disposable electrodes to confirm eye movements." The article reports no EOG analysis, and this is the direct test of the reading and eye-movement route the review raises.
- **Fix:** Add one question: were EOG traces compared between overt and covert trials, or regressed out, and does transfer survive?

## 18. Internal inconsistencies in the evaluation design are not mentioned, and the Holm arithmetic is not used
- **Severity:** low
- **Location:** "Where the claims outrun the evidence".
- **Evidence:**
  - Methods (Evaluation items) describe "three patterns where the two speeches were the same", but then state "We conducted all two in-sample evaluations as follows" and "We selected one out-of-sample evaluation out of all two as follows". The Covert→Overt condition is never reported.
  - The printed p = 2.9 equals six times the uncorrected 0.49 (2.94, inference). This points to an uncapped Holm factor of six, not ten, and supports the six-comparison family.
- **Fix:** Add one clause on the three-against-two description and the unreported Covert→Overt condition. Use the 6 × 0.49 arithmetic, marked as inference, to settle which family was applied.

## 19. Date-unresolved records and unclassified remainders are unclear
- **Severity:** low
- **Location:** Appendix M03 ("27 unique, 6 date unresolved"); Appendix M04 ("105 unique prior studies; 47 records date unresolved").
- **Evidence:** It is unclear whether the date-unresolved records are inside the "before 2023-08" denominators. The body states "before 2023-08" for all 27 and all 105. M04 does not state the 54 studies that match neither design.
- **Fix:** Write "27 dated prior; 6 further records date unresolved and not counted" (or the reverse), and the same for M04. Give the neither-design remainder.

## 20. Same-group work is not listed
- **Severity:** low
- **Location:** Appendix.
- **Evidence:**
  - The rules ask that the authors' own earlier designs be counted. The earlier same-group papers are Komeiji et al. 2022 (ICASSP, overt sentence decoding, cited only in the table as [9]) and Shigemi et al. 2023 (ICASSP, overt speech synthesis, target ref. 41). Neither is covert.
  - The same group posted Komeiji, Shigemi et al., "Speech Synthesis from Electrocorticogram During Imagined Speech Using a Transformer-Based Decoder and Pretrained Vocoder", bioRxiv 10.1101/2024.08.21.608927 (2024-08, 13 participants). This is [concurrent].
- **Fix:** Add one line: "Same-group priors: 2, both overt (Komeiji 2022, Shigemi 2023); same-group [concurrent]: imagined-speech synthesis, bioRxiv 2024-08."

## 21. Papers read and passages read are described inconsistently
- **Severity:** low
- **Location:** Appendix ("Read in full: …"); JSON verification_status.reading.
- **Evidence:** The Appendix says comparators were read in full. The JSON says they were "read in the passages holding the cited designs and values". The JSON lists 8 comparator papers, while the gate counts 17 papers read in full besides the target, the extra ones coming from reused tables.
- **Fix:** Use one description in both places. Either "read in full" only for papers actually read whole, or "read (cited passages)" with the list. State that the count of 17 includes reads from reused tables.

## 22. The guessing floor in the one-line summary is not marked as inference
- **Severity:** low
- **Location:** verdict short line, row summary and expert_take_short ("sits near the 50% guessing floor").
- **Evidence:** The Verdict marks the 50% guessing level as inference. The short line, which is published alone, does not. The JSON open_items note that the floor assumes a decoder that always emits three tokens.
- **Fix:** Write "near the ~50% TER of guessing (inference)", or rephrase as "3.6 points under its shuffled control".

## 23. One quote drops the source's quotation marks
- **Severity:** low
- **Location:** "Where the claims outrun the evidence" ("'Overt models can decode text from covert speech' (Discussion)").
- **Evidence:** The source reads: “Overt models” can decode text from covert speech, suggesting that there may be common signal patterns …
- **Fix:** Quote it exactly as “Overt models” can decode text from covert speech.

---

## Top findings
1. The M04 denominator of 105 "decoders" contains reviews, an ethics paper, a dissertation, an EMG study, overt, attempted and perception decoders, and duplicates (finding 1).
2. M12 counts Leuthardt 2011 twice (9 unique, 3 online) and folds Martin 2014's same-session overt-trained test into cross-validation, against the published table (finding 2).
3. M03 counts Proix et al. as transfer although they argue transfer "might prove difficult" (finding 3). Known-item recall for M03 is 0.4, not 1.0 (finding 6).
4. Martin 2014's rest control and effect are presented more favourably than in its published review, and its reading confound is shared with the target (finding 7).
5. M12's state of the art differs between text and table, Wandelt's two-participant numbers are [concurrent], and TER margins are compared with accuracy margins (findings 8–9).
