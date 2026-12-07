# Evaluator: a language model separate from the writer

Review: scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data.md (and the slots, verdict, extra and row JSON, refs, audits, notes, claims).
Target: Sato et al., arXiv 2407.07595v1 (10 Jul 2024). The source folder is the target itself: the PDF first page matches title and authors, and the PDF SHA-256 equals the manifest.
Checked against: the target text and PDF (Tables 1, 2, 4 and 5 re-extracted with layout), the source texts of Tang 2023, Défossez 2023, Accou 2023, Li 2023, Bhadra 2023/2025, Inoue 2026, Ballyk 2026, Sato 2024 and Dash et al. 2018/2019 (pmc-6876632-megtrials), the three audits, and the published reviews of the same group's later papers and of PNA.

Counts: 0 critical, 6 major, 13 minor.

---

## Major

### 1. M12: "no earlier ... decoder decodes from the muscle reference alone" is contradicted by the prior the review cites
- **Location:** Verdict, sentence 3; M12 section (Usual approach vs Verdict line "new in the setting, earlier in imagined speech"); slots.json M12 note; verdict.json position ("the reference-only test is new among 20 ...").
- **Evidence:** The same section says Li et al. [8] decode from sEMG alone, 10.52% CER (Table 3 of Li: "Only sEMG 10.52±5.24"). Bhadra et al. [2] compute "the classifier's features and CV accuracy considering exclusively data recorded from the two EMG electrodes". That is also a classifier trained on EMG, the same kind of design as Li's. Bhadra's only difference is its purpose (a bias check). The design that is actually new here is narrower: the EOG or EMG reference is fed into the encoder trained on EEG (App. D: "either EEG or EMG is fed into the EEG encoder"). As written, the text says nobody decoded from the muscle signal alone. Then it names one prior in the setting that did (Li) and one outside it that did the same (Bhadra), and contrasts the two as if their designs differed.
- **Fix:** Name the design precisely in the Verdict, in M12 and in the JSON: "no earlier articulated-speech EEG or MEG decoder feeds the muscle reference into the EEG-trained decoder (0 of 20, Appendix); Li et al. [8] and, in imagined speech, Bhadra et al. [2] trained separate EMG-only classifiers". Keep the verdict at standard. Write the same in the verdict.json position.

### 2. The NLMS artifact filter goes uncredited; "the reported model uses eye and lip signals" overstates Table 4
- **Location:** M12 section ("Without mixing, the reference channels alone reach 13.8% to 28.8% ...: the reported model uses eye and lip signals"); Where the claims outrun the evidence, item 1 ("while mitigating ..."); Verdict sentence 4; verdict.short.
- **Evidence:** Every model, including the unaugmented one, gets EEG after adaptive NLMS removal of the signal linearly predicted from EOG and upper and lower lip EMG (Sec. 3.1.3: "To reduce the EMG contamination in the EEG signal, we used an adaptive filter ..."; Fig. 2a; App. B.1; notes t6). The abstract's "while mitigating the effects of myopotential artifacts" can therefore refer to this filter. The review's reading, that the claim fails because the 48%/76% model is unaugmented, does not account for it. Table 4 row "–" shows only that the encoder maps EOG or EMG fed in as input to speech latents above chance. It does not show that the EEG-input accuracy draws on residual artifact in the filtered EEG. The authors make this inference themselves, and more cautiously ("the influence of EMG artifacts cannot be completely denied", Sec. 4.4). A further point that belongs to the review: EOG during on-screen reading carries gaze and reading position, so the 28.8% from EOG may reflect eye movements tied to the text, not muscle activity alone (inference).
- **Fix:** Credit the filter first ("all models use adaptive EOG/EMG regression, Sec. 3.1.3"). Then make the narrower point: the headline model is not the one the mixing test validates, and its encoder decodes 28.8% top-10 from EOG fed in alone (Table 4). Replace "the reported model uses eye and lip signals" with "the unaugmented encoder responds to eye and lip signals; whether its EEG-input accuracy relies on residual artifact is not tested". Add the reading-gaze confound in one clause (inference). The net length change can be zero if the sentence on Ballyk is cut (finding 10).

### 3. M03 "behind": the setting boundary is stretched, and the best comparable work is misnamed
- **Location:** M03 section (Usual approach and Verdict line); Verdict sentence 2; Appendix M03 training-data-scale; audit deciding_priors_note; verdict.json position.
- **Evidence:** The target scales hours within one participant across 48 days. Of the three priors read, only Tang et al. [3] test the same thing: amount of training data per subject, in 3 subjects ("increased with the amount of training data collected from each subject but plateaued after 7 scanning sessions (7.5 h)", Ext. Data Fig. 7). Tang works with fMRI and perceived speech. Défossez et al. [4] vary the number of training subjects, and only "on the two MEG datasets" (Sec. 3.4, Fig. 3C), not EEG; the review omits that it is MEG only. Accou et al. [5] vary the number of training subjects for a subject-independent envelope decoder tested on held-out subjects. Those two measure a different variable (pooling across subjects), so they repeat a different curve, not the target's. So the claim that 3 comparable works meet the condition rests on one like-for-like design plus two that are not. Meanwhile, the audit classifies Dash et al. (pmc-6876632-megtrials, "Determining the Optimal Number of MEG Trials ...") among the 7 analyses. Dash et al. varied the number of trials within each of 4 participants, using MEG recorded during phrase articulation. That is the closest design in the production setting, and it was neither read nor named. The sentence "Of the other 7, the three read here span participants" implies the other four do not, but Dash has 4 subjects. Arxiv-2112.02690 (training set "enlarged by tasks and subjects") and pmc-6687829-twotalker were not classified for this either. The rule requires that "the best one [be] read and named". In the production setting, the best one is Dash, not Tang.
- **Fix:** Classify the 7 analyses as within-participant or across-participant scaling and say how many repeat the curve in more than one participant. Read Dash et al. and name it as the best comparable work in production; Tang stays as the best within-participant design in perception. State the yardstick ("best comparable work") and the condition ("the training-amount effect repeated in more than one participant"). Keep "behind" only if at least 3 within-participant designs meet that condition, for example Tang, Dash and one more from the 7. Otherwise call M03 standard and keep the single-participant limitation under "Where the claims outrun the evidence". Mention MEG for Défossez's Fig. 3C, or drop Défossez and Accou from the deciding set.

### 4. Section 6 against Table 5 at 2.9 h: the metric in Section 6 is unnamed, so "different values" may not be an inconsistency
- **Location:** Verdict last sentence; Where the claims outrun the evidence, item 4; Questions ("which 2.9-h values are correct?"); row en.limitations.
- **Evidence:** Section 6 says "our accuracy dropped to 10.5% out of 190 segments and 1.40% out of 1842 segments" and does not name the metric. Table 5 gives top-10 values of 23.9% (190) and 3.64% (1842). Both Section 6 numbers sit below the Table 5 values with consistent ratios, so they could be top-1. Notes entry t71 flags exactly this ("the metric is not named in that sentence ... requires writer attention"). The review nevertheless presents them as conflicting values of the same quantity. The label part of the claim holds and could be made sharper. Table 5 assigns 17.7% and 1842 segments to [26] and 25.7% and 190 segments to [25]. Table 1 makes [26] the 6.7-h, 33-subject set, and Défossez's own Table 1/2 give that set (Brennan2019) 190 test segments and 25.7%. So Table 5 swaps the labels. Section 6 ("25.7% out of 190 segments for dataset [26]") agrees with Table 1. Table 5's 1.01 h and 2.20 h also disagree with Table 1's 6.7 h and 19.2 h, and with Section 6's premise that 2.9 h is "comparable to what Défossez et al. used".
- **Fix:** "At 2.9 h, Section 6 gives 10.5% and 1.40% without naming the metric, and Table 5 gives top-10 23.9% and 3.64%; Table 5 also swaps the dataset labels of Table 1 and Section 6 and lists 1.01 h and 2.20 h where Table 1 lists 6.7 h and 19.2 h." In the Verdict: "The 2.9-h comparison with listening decoders is internally inconsistent (Table 5; Section 6)." Question: "Which metric does Section 6 report at 2.9 h?"

### 5. The M03 state of the art misstates Inoue 2026: 282.4 h is not from 25 participants and includes the target's own recordings
- **Location:** M03 State of the art; 13-components table M03 cell ("282.4 h over 25 participants, 56.6% on 64 mouthed words"); slots.json M03 sota; extra.json topic state_of_the_art.
- **Evidence:** Inoue Abstract: "72 h of around-ear EEG from 24 healthy participants and one individual with incomplete locked-in syndrome ... integrated these around-ear EEG recordings with prior EMG + high-density EEG datasets, yielding 282.4 total h". The dataset table adds eego sports (8 and 2 subjects), g.Pangolin (3 subjects, 117.2 h) and g.SCARABEO (1 subject). Sec. 2.2.4 states that the open-vocabulary data include "those described in [15]", and [15] is the target. So the later state of the art is partly trained on this paper's data. 56.6% is the "Cross-Task" condition: 64-word closed-set classification of silent (mouthed) speech, pooled cross-participant training, offline. Chance is 1.56%, which is not given. None of this is comparable with 512-segment retrieval.
- **Fix:** Table cell: "282.4 h pooled over devices and participants (incl. this paper's data); 56.6% on 64 mouthed words, chance 1.56% [6]". In the text, replace "in 24 healthy participants and one ... (282.4 h in total ...)" with "pooling 282.4 h across participants and devices, including this paper's recordings". Correct the extra.json metric the same way.

### 6. The M03 augmentation counts mix folders with unique studies, and the usual design uses an all-years count
- **Location:** Appendix, M03 neural-signal-training-augmentation; M03 section ("The 2 earlier non-invasive decoders with augmentation ..."); extra.json topics.M03/neural-signal-training-augmentation.
- **Evidence:** The text says "pattern match 45 unique studies (53 folders ...): 2 prior ..., 2 prior excluded, [concurrent] 6, [later] 42, target 1". That breakdown sums to 53, the number of folders, not 45. The decisions list repeats versions: arxiv-2511.18294 appears three times as later. Arxiv-2501.04359 is [concurrent] while its version arxiv-2501-04359-augvae is [later]. "Versions merged by real title" therefore does not hold for this topic. "Usual design (published, pattern match): masking or channel dropout, 12 of 45" counts over all years, including the 42 later works. The rule says "never with all-years counts". The topic's state_of_the_art in the audit and in extra.json is the target itself (pid arxiv-2407.07595, timing "prior"/"target"), which is a known prep defect, while the text names Ballyk 2026.
- **Fix:** Recount by unique study, merging versions, with one chronology per study. Give the usual design at the target's time (prior, n = 2), or label the 12 of 45 as an all-years mention count with matched = null. Set the topic's state_of_the_art to Ballyk 2026 (later) or to null, never the target.

---

## Minor

### 7. The M12 boundary is narrower than the M03 setting without a full justification
- **Location:** Appendix Setting line; M12 inclusion rule (imagined or inner speech only, 29 excluded).
- **Evidence:** M03 counts any non-invasive task, including perception and reading. M12 counts only articulated speech, so Bhadra falls "outside the setting" and the 29 imagined-speech decoders are excluded. Muscle control is an issue in imagined speech too: Bhadra recorded EMG "to control for potential articulatory muscles' activation". The rules allow a narrower boundary only when it is justified explicitly. Published reviews count precedents from any signal for novelty. The review already reaches standard, so the verdict does not change.
- **Fix:** Add one clause to the Setting line: "M12 is restricted to articulation because the reference-only test presumes overt muscle activity; imagined-speech EMG checks are counted as precedents". Alternatively, count the imagined-speech EMG controls among the 29.

### 8. The M03 population and tier labels are inconsistent
- **Location:** M03 Usual approach ("Of 27 earlier non-invasive speech or language decoders that state their training amount"); table cells "(confirmed 20)" and "(confirmed 11)"; Appendix "classified design counts".
- **Evidence:** The 27 are the prior studies left after classifying the 131 pattern matches, not the field's decoders that state a training amount. "Confirmed" (table) and "classified design count" (Appendix) are two labels for one tier.
- **Fix:** "Of 27 pattern-matched earlier ... decoders (Appendix)". Use one tier word in the table, the Appendix and slots.json matched_tier.

### 9. The M12 state-of-the-art line is missing deciding conditions
- **Location:** M12 State of the art; table M12 cell.
- **Evidence:** In Inoue Fig. 5 (N = 11, silent 64-word task, models trained on all participants pooled), the orthogonalized cEEGrid input reaches 24.5%. That is below both EMG alone (26.9%) and cEEGrid alone (28.1%). Chance is 1.56%.
- **Fix:** Add "chance 1.56%, pooled training" to the line. Optionally note that EMG alone exceeds orthogonalized EEG.

### 10. Ballyk 2026 is cited as state of the art without a result and was not read for this review
- **Location:** M03 State of the art ("Ballyk et al. (2026) [7] [later] re-inject artifact projections into MEG").
- **Evidence:** No result or condition is given. Ballyk is not in extra.json read_fulltext. Its result is +4.7 points with PNA and 10-trial averaging on imagined-digit MEG (MegNIST), a different task.
- **Fix:** Either cut the sentence, which saves about 70 characters for findings 2 and 5, or give the result and conditions.

### 11. The "unprecedented" item misplaces the comparison and does not credit the authors' caveats
- **Location:** Where the claims outrun the evidence, item 3.
- **Evidence:** The Section 5 sentence makes no comparison with listening, and the authors follow it at once with "this does not imply that the system can be immediately used as a speech neuroprosthesis". The speaking-versus-listening comparison is in Section 6. There the authors themselves say "the task difficulty of speech decoding may be harder than that of listening" and that word overlap dropped to a similar level (App. F). The two sides also differ in candidate count (512 against 190 or 1,842).
- **Fix:** Cite Section 6 for the comparison and credit the authors' own caveat. The review's point is that the claim rests on 85% test-word overlap (Table 1) and a 512-candidate pool, which no prior speech-production EEG decoder shares.

### 12. The mixing cost is given only in absolute terms
- **Location:** M03 section ("Mixing costs 3.7 to 7.0 points of EEG top-10 (Table 4) (inference)").
- **Evidence:** The arithmetic is correct: 76.0−72.3 and 76.0−69.0, labelled as the writer's own calculation. The rules ask for the relative change as well.
- **Fix:** "3.7 to 7.0 points (5% to 9% relative) of EEG top-10 from 76.0% (inference)".

### 13. That the headline top-1 comes from the unaugmented model is an inference
- **Location:** Verdict sentence 4; Where the claims outrun the evidence, item 1.
- **Evidence:** Table 4 reports only top-10. Matching the model rests on Table 2's 76.0 equalling Table 4 row "–" EEG 76.0. That match is sound for top-10, but the top-1 of 48.5% is linked only through Table 2.
- **Fix:** Write "(Tables 2 and 4, inference)", or keep the claim to top-10.

### 14. Same-group search: process wording and incomplete list
- **Location:** Appendix Setting line ("Same group: no earlier paper in the searched collection; ... an Interspeech 2025 paper").
- **Evidence:** "Searched collection" is process wording. The later same-group 1000-hour EEG-EMG-audio dataset (arXiv 2606.01264, 2026; published review exists) is not listed. It records with g.Pangolin and the same lip/eye EMG and probably extends this corpus. The Interspeech 2025 paper (doi 10.21437/Interspeech.2025-1183) is mentioned but not cited.
- **Fix:** "Same group: none earlier; [concurrent] [9]; [later] [6], Inoue et al. 2025 and Sato et al. 2026 (dataset)". Cite them only if the character budget allows; otherwise list them as plain data in the Appendix.

### 15. Target reference-list statement is incomplete
- **Location:** Appendix Setting line ("[3] is not cited").
- **Evidence:** The target's reference list does not cite Accou et al. [5] either. It cites only Défossez [24] among the three.
- **Fix:** "[3] and [5] are not cited".

### 16. Reference [2] is missing a wiki version
- **Location:** References, item 2; refs.json.
- **Evidence:** The wiki has the published version as doi-10.1038-s42003-025-07464-7 (Communications Biology 8, same title), in addition to biorxiv-2023.09.11.557181. The skill requires all wiki ids of all versions in pid. The DOI given is correct.
- **Fix:** Add the pid to refs.json and rebuild.

### 17. Banned or process wording in published text and JSON
- **Location:** Appendix.
- **Evidence:**
  - "A search of all texts for augmentation near EMG, EOG or artifact terms" uses a banned phrase.
  - "pattern match" appears four times. This is the glossary tier term, but "pattern" is on the caller's banned list; that conflict needs resolving.
  - "(143 folders)", "(53 folders ...)" and "(520 folders)" are internal units.
  - "(new topic table)", "(published topic table, appended)", "Versions merged by real title" and "Read in full:" are process notes.
  - The audit's role "target" for arxiv-2607.05165 is inherited from the PNA table. It is not published text.
- **Fix:**
  - "Studies pairing augmentation with EMG, EOG or artifact terms: 21; none before the target mixes recorded artifact signals."
  - Drop the folder counts and the table-provenance parentheses.
  - Change "Read in full" to "Read:".
  - Decide the "pattern match" tier wording centrally rather than in this review.

### 18. The row lacks the arXiv DOI
- **Location:** row.json and <slug>.json ("doi": "").
- **Evidence:** The manifest gives 10.48550/arxiv.2407.07595.
- **Fix:** Fill doi and doi_url, or leave them empty on purpose if arXiv-only rows conventionally omit the DOI.

### 19. verdict.json position names priors without citation keys
- **Location:** verdict.json and the row's expert_take_long ("Tang et al., Défossez et al. and Accou et al. measured ...").
- **Evidence:** This JSON text is rendered on its own; the three priors have no [@key], while Bhadra does. It also carries the wording of finding 1.
- **Fix:** Add [@tang2023...], [@defossez2023] and [@accou2023...], and apply fixes 1 and 3.

---

## Checked and correct
- **Version:** the source is arXiv v1 (10 Jul 2024), and the first public date of 2024-07 is right. The window is right: prior before 2024-01, [concurrent] 2024-01 to 2025-01, [later] after.
- **Chronology:** Bhadra (bioRxiv 2023-09) and Li (Interspeech 2023) are prior. Sato 2024 (bioRxiv 2024-05-09) is [concurrent]. Inoue 2026 and Ballyk 2026 are [later].
- **Table 2 and Table 4 values:**
  - Table 2 gives 48.5% and 76.0%. Chance is 0.19% and 1.95% (Sec. 4.1).
  - Table 4 row "–" gives EOG 28.8 and uEMG/lEMG/mEMG 14.6/13.8/24.6. The range "13.8% to 28.8%" is right.
  - After mixing, the reference-input range is 2.69–7.04 and EEG input is 69.0–72.3.
  - "Top-1 after mixing is not reported" is right.
- **Word overlap:** 85% of test word types appear in training (Table 1, defined as unique test words that also appear in training).
- **MCD:** 4.68 dB, together with the quote "a direct comparison is not feasible" (Sec. 4.3).
- **Other target quotes:**
  - "common test set" (Sec. 4.2).
  - "best linear fit" (Fig. 3 caption).
  - SD over 16 batches (Sec. 3.3).
  - EMG only from the orbicularis oris (Sec. 3.1.2).
  - "the influence of EMG artifacts cannot be completely denied" (Sec. 4.4).
  - "a scaling law between performance and data size" (Sec. 6).
  - The quote "while mitigating ..." (Abstract) is exact.
- **Appendix E caveat:** this is the authors' own point and is credited to them ("The authors' Appendix E ties accuracy to test-word overlap"). Fig. 7's caption says overlap grows with duration.
- **Prior quotes and numbers:**
  - Tang: "by an equal amount each time the size of the training dataset was doubled" (Fig. 4b), and the plateau after 7 sessions (7.5 h).
  - Accou: 1–80 training subjects, 26 held out.
  - Li: 38.85% and 10.52% CER (Table 3).
  - Bhadra: the quote is exact.
  - Inoue: 24.5%, 26.9% (EMG alone), N = 11, and "did not capture all possible muscle activity near the ear region".
- **Topic counts:**
  - M03 scale topic: 27 = 20 + 7. The breakdown 27 + 54 + 11 + 38 + 1 = 131, and the 54 excluded split as 30 + 11 + 10 + 2 + 1.
  - M12: 20 = 11 + 5 + 3 + 1. The breakdown 20 + 147 + 52 + 187 + 1 = 407, and the 147 excluded split correctly.
- **DOIs:** all correct.
  - Tang: 10.1038/s41593-023-01304-9
  - Défossez: 10.1038/s42256-023-00714-5
  - Accou: 10.1038/s41598-022-27332-2
  - Bhadra: 10.1038/s42003-025-07464-7
  - Li: 10.21437/Interspeech.2023-805
  - Inoue: 10.1088/1741-2552/ae54d0
  - Sato: 10.1101/2024.05.09.591996
  - Ballyk: arXiv 2607.05165
- **Language and tool names:** no Japanese and no tool or model names in the published text or JSON values.
- **Consistency with published reviews:** the PNA review treats this paper's EOG/EMG mixing as the earlier instance of re-injecting recorded artifacts. That agrees with this review's "0 of 2 prior" and "shown once: standard".

## Length budget
The body is at 6,998 of 7,000 characters, so the fixes need cuts.
- **Cuts (about 300 characters):**
  - Finding 10: drop the Ballyk sentence (about 70).
  - Finding 4: shorten the Question to "Which metric does Section 6 report at 2.9 h?" (about 10).
  - Finding 3: merge the Défossez and Accou clauses into one, "Défossez et al. [4] (MEG) and Accou et al. [5] varied the number of training subjects" (about 60).
  - Finding 11: compress "Where the claims outrun the evidence", item 3 (about 50).
  - Shorten the M13 note in the table (about 30).
  - Drop "(inference)" duplicates where the sentence is already marked (about 20).
- **Additions (about 260 characters):**
  - Finding 2: credit the adaptive filter.
  - Finding 1: precise naming of the design.
  - Finding 5: correct the 282.4 h wording.
