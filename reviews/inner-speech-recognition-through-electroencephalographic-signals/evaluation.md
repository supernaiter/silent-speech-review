# Evaluator: a language model separate from the writer

Target: Gasparini, Cazzaniga, Saibene, "Inner speech recognition through electroencephalographic signals", arXiv 2210.06472v1 (11 Oct 2022). Source checked: wiki `papers/arxiv-2210.06472/source/text.txt` (it is the arXiv v1 text, so the version is correct). Prior sources checked: Cooney 2020 (`doi-10.3390-s20164629/source/sc_text.txt`), Nguyen 2017, Yoshimura 2016, Saha 2019, Tripathi 2022, Simistira Liwicki 2022 (`doi-10.1101-2022.03.22.485286`), Nieto 2022 (Table 4), Van Dyck & Van Hulle 2026. DOIs checked against Crossref.

Counts: 1 critical, 6 major, 8 minor, plus 1 pipeline-level note.

---

## 1. Critical: the M12 "behind" verdict rests on a prior that does not test accuracy against chance

- **Location:** Verdict sentence 3; M12 section ("Behind, against the best comparable work: ... Cooney et al. test CNN accuracy against chance (24.97%, p < 1 × 10^-7, chance 16.67%) [4], as do Nguyen et al. [9] and Yoshimura et al. [10]"); reference 4 annotation ("accuracy tested against chance"); slots.json M12 note; verdict.json position.
- **Evidence:** Cooney 2020, Abstract: "Accuracies obtained by the CNNs were significantly greater than the benchmark methods when trained on both datasets (words: 24.97%, p < 1 × 10 –7 , chance: 16.67%; ...)". The p-value compares the CNNs with SVM, random forest and rLDA (ANOVA and Tukey post-hoc tests, Sec. 3). It is not a test against chance. A search of Cooney's text for "above chance", "than chance" and "against chance" finds no chance test, so notes entry k1 misreads the abstract. Nguyen 2017 says "in all cases significantly above chance level" (Abstract), but its methods describe no test. The body reports kappa and says "well above chance level" (Sec. 5). Of the three named priors, only Yoshimura 2016 clearly tests against chance ("using permutation tests", Results). The "best comparable work", Cooney on the same six words, therefore does not meet the condition, and the rule needs at least 3 read priors that meet it. That rule is not met.
- **Fix:** Pick one.
  - (a) Read three priors that do test against chance and name them. Candidates: Yoshimura 2016, plus Voice of your brain 2021 and EEG-Transformer 2021 (both on the permutation list), or Sereshkeh 2018 or Min 2016 (on the chance-test list). Name the best one as the yardstick.
  - (b) Change M12 to standard, and keep "chance named, not tested" as a weakness, not a verdict.
  - In either case, remove "test CNN accuracy against chance" from the Cooney sentence and from reference 4. Cooney still serves as the same-dataset nested-CV comparator: 4-fold nested CV, Sec. 2.3. Change the Verdict sentence "unlike the best comparable prior [4]" to match. The text gets shorter, because the Cooney clause goes.

## 2. Major: the short verdict presents a pattern-match upper bound as a read fact

- **Location:** verdict.json `short`; row `expert_take_short` and `en.summary`: "LSTMs were already in 15 of 45 prior imagined-speech EEG decoders."
- **Evidence:** 15 is a pattern-match count of recurrent terms at three or more mentions, and it is an upper bound (Appendix). Cooney 2020 is in the "rnn" list of the M06 audit, but its decoders are CNNs, SVM, random forest and rLDA. Only Saha 2019, Tripathi 2022 and Simistira Liwicki 2022 were read and confirmed to use an LSTM in their own experiments.
- **Fix:** "M06 standard: LSTM decoders predate it (3 read; recurrent terms in up to 15 of 45 priors, pattern match)." Add "(inference)" to the trial-count clause of the same field.

## 3. Major: the Appendix miscounts the target's cited priors and misplaces van den Berg 2021

- **Location:** Appendix, "The target cites 6 priors inside the setting (6 of 6 found) and 10 outside it, among them van den Berg et al. 2021 ..."
- **Evidence:** The target's reference list (27 entries) holds about 17 scalp-EEG imagined, inner or subvocalized speech decoders: [3] van den Berg 2021, [5] Brigham 2010, [6] Cooney 2020, [7] Coretto 2017, [8] and [9] DaSalla 2009, [10] Deng 2010, [11] D'Zmura 2009, [12] González-Castañeda 2017, [14] Idrees 2016, [18] Mohanchandra 2016, [19] Nguyen 2017, [22] Riaz 2014, [23] Saha 2019, [24] Salama 2014, [26] Suppes 1997, [27] Wang 2013. Only 6 are in the 45. A title and author search finds none of the other 11 in the wiki. Van den Berg 2021 (ICHMS, EEGNet on the four Thinking Out Loud words) falls inside the stated setting. It is the comparator behind the target's "superior" claim (Table 3), and the review calls it "outside". The 10 references that are actually outside are [1], [2], [4], [13], [15] (perception), [16], [17] (ECoG), [20], [21] and [25].
- **Fix:** "The target cites 17 priors inside the setting; 6 are among the 45 and 11 are absent from the population: van den Berg 2021 (EEGNet, the four Thinking Out Loud words, Table 3), Coretto 2017 (random forest, the six words, Table 4), DaSalla 2009 (two reports), Brigham 2010, D'Zmura 2009, González-Castañeda 2017, Idrees 2016, Riaz 2014, Salama 2014, Wang 2013 (described through the target's citations)." Change "none of the 45 priors decodes those four words" to say that the only earlier decoder on those words is van den Berg, which is outside the population.

## 4. Major: the binomial threshold uses a trial count that the review itself says was not used

- **Location:** M12 section: "For 180 to 240 inner-speech trials, the one-sided 5% binomial threshold is 30.0% to 31.1% (inference); subjects 5 (31.67%) and 4 (33.67%, Table 2) sit within three points of it."
- **Evidence:** The arithmetic is right for n = 180 to 240: the exact thresholds are 31.1% and 30.0%. The next sentence of the review argues that each subject's set holds 475 to 570 trials. At those n the threshold is 28.4% to 28.3%, and every subject clears it by at least 3.3 points. The paragraph argues both ways. Subject 4 is also 3.7 points above the 30.0% end, not "within three points". The authors themselves flag subjects 4 and 5 as the weakest performers (Sec. 5.2) and suggest electrode placement or noise as the cause. The review does not credit this.
- **Fix:** Delete the binomial sentence (saves about 190 characters). Alternatively, give both n ("28.3% to 31.1% depending on whether 475 to 570 or 180 to 240 trials were scored, inference") and credit Sec. 5.2.

## 5. Major: the claims section treats "generally not used" as refuted when the review's own counts support it

- **Location:** Verdict sentence 1 ("calls these models 'generally not used' (Abstract), yet 15 of 45 ..."); the claims bullet "'generally not used in the literature of inner speech recognition' (Abstract): the paper's own reference list holds a CNN+LSTM imagined-speech decoder [2]."
- **Evidence:** The quote is exact (Abstract), but the claim is hedged ("generally"). The review's own figures are consistent with it: 3 confirmed LSTM users, at most 15 of 45 by pattern match, and 32 of 45 with shallow classifiers. No bidirectional recurrent decoder appears among the 45; the one "bidirectional" hit is an MEG study in Simistira Liwicki's related work (Appendix; notes c28). A single counter-example does not refute "generally". What the evidence supports is that recurrent decoding is not new. That point belongs under M06, not under overreach.
- **Fix:** Drop the claims bullet (saves about 170 characters). In the Verdict, replace "yet" with "and they were a minority but not new:". Keep the M06 standard verdict.

## 6. Major: the trial-count confound is stated for the ML folds and applied to the BiLSTM

- **Location:** Verdict sentence 4 ("the four-class folds hold 475 to 570 trials per subject (Sec. 4.1) ... so the set is not inner speech alone (inference)"); M12 section, fold-sum sentence; row `en.limitations`.
- **Evidence:** The fold sizes are given under Sec. 4.1 "Machine Learning approaches" for SVM and XGBoost (118 to 142 test, 357 to 428 training). The deep-learning section, Sec. 4.2, says only "nested cross-validation" and gives no trial counts. The sum 475 to 570 is the reviewer's calculation, not a stated figure. The inference itself is sound. Nieto Table 4 gives 180 to 240 inner-speech trials and 500 to 600 total trials per participant, and inner plus visualized is at most 480, so 570 needs pronounced trials too. The binary task's 950 to 1,140 trials equal 2 × 475 to 570, which rules out multiple windows per trial. The sentence, though, attributes the sum to Sec. 4.1 and ties it to the headline BiLSTM result.
- **Fix:** "the SVM and XGBoost folds sum to 475 to 570 trials per subject (Sec. 4.1; deep-learning counts not stated, Sec. 4.2), against 180 to 240 inner-speech trials per participant [5], so the four-class set likely pools conditions (inference)." The fix adds about 40 characters; findings 4 and 5 more than cover it.

## 7. Major: the population statement "every candidate of both tables carries an include or exclude decision" is false for M06

- **Location:** Appendix, first paragraph.
- **Evidence:** In `M06-cnn-recurrent-hybrid-imagined-speech-eeg.audit.json` (and the identical published `components/M06/cnn-recurrent-hybrid-imagined-speech-eeg.json`), 274 of 289 candidates have `decision: null`. Only 4 are include and 11 are exclude. The M12 table is fully decided (43 include, 215 exclude). The 45 are built from the 2021-10 study list plus the M12 population, so the count may still hold, but the sentence is not true.
- **Fix:** "every candidate of the split table carries an include or exclude decision; the M06 table's 2021-10 list (33) is reused as published."

## 8. Minor: Simistira Liwicki is dated as a prior from the preprint, but only the journal version was read

- **Location:** Reference 3 ("Prior (bioRxiv 2022-03-23)"); M06 uses 29.21%, Table A8, and the LSTM "theoretical chance accuracies" sentence.
- **Evidence:** The wiki folder `doi-10.1101-2022.03.22.485286` holds the MDPI NeuroSci PDF ("Published: 19 April 2022"; manifest: "bioRxiv PDF rate-limited"). Crossref confirms the bioRxiv preprint was posted on 2022-03-23 and is a preprint of the NeuroSci paper. The journal date, 2022-04-19, falls inside the [concurrent] window (2022-04 to 2023-04). That the preprint already contained the LSTM run and the 29.21% result is not confirmed.
- **Fix:** Add "(results checked in the journal version, 19 Apr 2022)" to reference 3, or label it [concurrent].

## 9. Minor: the Verdict compares numbers without stating the conditions that decide them

- **Location:** Verdict sentences 2 and 5.
- **Evidence:** 29.21 ± 3.12% comes from a within-subject 80/10/10 split repeated over five runs (Simistira Sec. 3.1.1). The target's 25.1% has no stated protocol, as the review's own question notes. Van Dyck's 23.0% to 25.2% is multiclass balanced accuracy under nested 5×5 CV on inner-speech trials only (Fig. 2 caption, Table 4). The target's 36.1% is plain accuracy.
- **Fix:** Add "(80/10/10 split)" after 29.21% and "balanced accuracy, inner-speech trials" after 25.2%. That is about 50 characters.

## 10. Minor: M03 is "not reported" although its "This paper" cell is filled

- **Location:** 13-components table row M03; slots.json M03.
- **Evidence:** The cell reads "Per-subject training; XGBoost and PCA feature selection", and the verdict is not_reported (SKILL.md checklist: "no `not_reported` with a filled cell"). What is missing is whether selection was confined to the folds.
- **Fix:** Make the verdict standard and add a note that fold confinement is not stated. Alternatively, put the missing item in the cell ("Fold confinement of XGBoost/PCA selection: not stated").

## 11. Minor: the authors' explicit above-chance claim is not quoted where it is challenged

- **Location:** Verdict ("chance is named (Fig. 4, 5), not tested"); "Where the claims outrun the evidence".
- **Evidence:** Sec. 5.2: "all subjects achieve an accuracy above randomness (represented by the red line - 25%)". Same for the six-word dataset: "all subjects achieve an accuracy above chance". This is the claim that lacks a test, and it should be quoted in full under claims.
- **Fix:** Put this claim with its location in place of the dropped "generally not used" bullet (finding 5).

## 12. Minor: verification_status contains a tool name

- **Location:** extra.json and published row: `verification_status.quotes = "verify_quotes: all quotes found"`.
- **Evidence:** This is a process note naming a script, in a published JSON value.
- **Fix:** "All quotations match the source text."

## 13. Minor: reference 8's author names are garbled

- **Location:** Reference 8, the .bib file and refs.json: "Khan A., N., A., S., Kesavan, M., Krishna B., M., Venkat P., L."
- **Evidence:** Crossref lists the authors as Nayeemulla Khan A.; Shahina A; Mythreya Kesavan; Mitul Krishna B.; Likhith Venkat P.
- **Fix:** "Nayeemulla Khan, A., Shahina, A., Kesavan, M., Mitul Krishna, B., Likhith Venkat, P."

## 14. Minor: "with no seeds" reads as a fact about the experiment

- **Location:** M06 section: "with no seeds and no LSTM on the second dataset".
- **Evidence:** The paper reports no seeds or repeats (Sec. 4.2, 5.2). It does not say that none were used.
- **Fix:** "with no seeds reported".

## 15. Minor: Tripathi's data is described more narrowly than it is

- **Location:** M06 usual approach ("a 1D CNN-LSTM [7]") and reference 7 ("1D CNN-LSTM on envisioned-speech EEG").
- **Evidence:** Tripathi (Sec. II, Abstract) uses three 10-class tasks: digits, characters, and images/objects. The audit itself notes "outside the imagined/covert/inner pattern". It counts as a recurrent prior only for the digit and character tasks.
- **Fix:** Change reference 7 to "1D CNN-LSTM on envisioned digits, characters and images (Emotiv EEG)".

## Pipeline-level note (not counted; the writer should not fix this)

- **Location:** References (42 link labels "[wiki: ...]") and row `review_basis: "full_text"`.
- **Evidence:** The brief bans these words in published text and JSON values, but these strings come from `build_refs.py` and the row schema. "[wiki: " appears in 576 published review files, and review_basis "full_text" appears in 292 published rows.
- **Fix:** If the ban is meant to cover them, change the generator or schema label and republish everything at once. Do not edit this review by hand.

---

## Checks that passed

- **Quotes, exact in the target:** "generally not used in the literature of inner speech recognition", "in line with or superior to those present in the state-of-the-art", "confirming the validity of our proposal", "is still very low", "the visual signals presented on the screen", "in common to all subjects". Simistira: "theoretical chance accuracies".
- **Numbers:**
  - Target: BiLSTM 36.1% and LSTM 27.2% (Table 1); 31.3% and 30.4% (Table 1); EEGNet 29.67% with left-hemisphere channels (Table 3); 25.1% against 24.97% (Table 4).
  - Derived: the 8.9-point and 33% relative gain; the 0.13- and 4.11-point margins.
  - Simistira 29.21 ± 3.12%, within-subject 80/10/10.
  - Van Dyck: seven decoders at 23.0% to 25.2% under nCV, chance 25.0%, none marked above chance (Table 4); outer and inner 5-fold; sign-flip permutation with Holm (Table 3 caption); posted 2026-05-21.
  - Khan: 98.69% and 98.81%.
  - Nieto Table 4: 180 to 240 inner-speech trials and 500 to 600 total trials per participant.
  - The 475 to 570 sum and the 95% ratio.
- **Read priors and the prior window:** Saha 2019 (KARA ONE; LSTM and CNN+LSTM rows, Table 2; target reference [23]), Tripathi (arXiv 2203.15250, March 2022) and Simistira Liwicki (LSTM run, Sec. 4.1) all use an LSTM on imagined-speech EEG and are prior to 2022-04, subject to finding 8.
- **Cue confound:** attributed correctly. The authors give the occipital explanation (Sec. 5.1), and the review labels the class-correlation step as inference. The triangle cue does point in the word's direction (Sec. 3.1).
- **Authors' own limits credited:** "still very low" (Sec. 6); real-time (Sec. 6, M13).
- **DOIs:** all eight resolve on Crossref to the stated title, venue, volume and pages.
- **Wording:** no Japanese, model names, disclaimers, or "ledger", "full text", "named by citation", "checksum" or "prep" in the body or JSON values, apart from the items in finding 12 and the pipeline-level note.
- **Character budget:** cuts from findings 1, 4 and 5 (about 450 characters) cover the additions from findings 3, 6 and 9 (about 400 characters).
