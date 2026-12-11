Evaluator: a language model separate from the writer

# Evaluation: Milyani and Attar 2025 (doi-10.3389-fnhum.2025.1668935)

Sources checked: the target's JATS text and tables (wiki source/paper.xml, PMC12589180, version of record 2025-10-21) and the eight figure images from the Europe PMC supplementary bundle for PMC12589180. Figures 6 and 7 were viewed as images, not only through their alt text. Also checked: the bioRxiv v1 of Simistira Liwicki et al. (Appendix Table A2), the Scientific Data descriptor (Table 2 event IDs, participant ages, trial timing), Wilson et al. arXiv 2306.10854v1 (Table 1, Sec. 4.2), Qin et al. 2024 (Tables 2, 3, 6), Lee and Lee arXiv 2112.09239, Abdalla et al. Open Research Africa v1 (7 Nov 2025) and v3 (5 Oct 2026), and the Data in Brief descriptor of ds006033. I checked the DOIs against Crossref and the arXiv ids against the arXiv API.

Version check: the wiki source is the target article itself (the version of record, marked "corrected with minor changes"). Verdict: pass.

## Findings

### 1. (major) The case that fixation and rest carry the accuracy is contradicted by the paper's own per-class figures
Text at fault (Verdict): "our reading of the epoch counts is that fixation and rest epochs, two thirds of the data, carry much of the accuracy"; (M12) "The counts identify the label set."; (Verdict) "so the headline is not an eight-word score"; verdict.json `short`: "by its epoch counts including fixation and rest, not eight words"; (Claims) "the ten are not named".
Evidence: Fig. 6 (confusion matrix) and Fig. 7 (per-class precision and recall) show exactly eight classes: child, daughter, father, wife, four, three, six and ten. Neither figure shows fixation or rest. The Fig. 7 recalls (about 98, 89, 99, 92, 70, 75, 66 and 64%) average about 82%, close to the 82.4% headline<!--calc-->. On the authors' own reporting, then, the headline is about an eight-word recall, not a score that fixation and rest inflate. The figures also contradict each other and the text. Fig. 6 gives 1.00 for six of the eight words and 0.73 and 0.79 for six and ten, a diagonal mean of about 94%<!--calc-->. Fig. 7's precision and recall imply a macro-F1 near 0.81, but Table 2 gives 0.70<!--calc-->. Meanwhile Sec. 2 says "Class labels (10 total)", the metrics are "averaged ... across 10 classes", and Fig. 2 outputs "10 classes". The Fig. 6 alt text misreports the matrix ("0.73 for six misclassified as ten"); the image shows six correct at 0.73 and six as ten at 0.27. The epoch counts (680 to 940 against 320 trials per participant) and the ten event codes in the descriptor are real evidence. Still, the review presents one reading as settled and leaves out the figures that cut against it.
Fix: Restate the standing as "no shared measure, because the label set is undetermined". The Methods and Fig. 2 give ten classes, Figs. 6 and 7 show eight words, and the epoch counts (about three per trial) fit epoching of the fixation, word and rest events. Keep the fixation and rest explanation as one possible reading, labelled as such. Remove "The counts identify the label set" and "the ten are not named". Add to "Where the claims outrun the evidence": Fig. 6 and Fig. 7 disagree with each other and with macro-F1 0.70. Apply the same change to `short`, `standing.basis`, `position`, expert_take_* and the LinkedIn text.

### 2. (major) The M12 `behind` verdict rests on that unsupported inference
Text at fault: M12 row "Of 3 prior on these recordings: word classes only (3) | ... | behind"; Appendix "words plus non-word events 0. Behind rule: all three earlier studies score words only".
Evidence: The number of comparable earlier studies meets the rule: three on these recordings, and Simistira Liwicki et al. was read. But the contrast drawn (the target scores non-word events, no prior did) is the inference that Finding 1 shows the target's Figs. 6 and 7 contradict. Other parts do not support `behind`. Chance is stated in only 2 of 3 priors: Qin et al. 2024 states no chance level, and its numeric EEG-RF baseline of 19.5% is below the 25% chance for four classes. On held-out participants the target is ahead of 2 of 3 priors.
Fix: Either (a) change M12 to `not_reported`, because the scored label set is internally inconsistent and no chance level is given, or (b) keep `behind` and rest it only on documented facts: ten classes declared for an eight-word task, the per-class figures not matching that declaration, and no chance level against 2 of 3 priors. State the counts exactly as 2 of 3 for chance. In both cases, drop "words plus non-word events" as the deciding design.

### 3. (major) The [concurrent] state-of-the-art figure comes from a [later] version, and a stronger concurrent result is missing
Text at fault (M06): "the best [concurrent] subject-independent figure is 52.19% for the four social words with all participants pooled (2025) [6]".
Evidence: 52.19 ± 2.64% appears only in Abdalla et al. v3 (5 Oct 2026, 10.12688/openresafrica.16257.3), which says the subject-independent evaluation was "now reported" in the revision. v1 (7 Nov 2025, inside the ±6-month window) reports 52% for social words and 53% for numerical words in the subject-independent setting. The writer lessons say: "Standing at first public must use the numbers of the first public version." Abdalla's v1 also reports 96.88% (social) and 96.17% (numerical) for four classes within each participant on the same recordings. That concurrent result is far above Qin's 30.2% and 19.5%, which the M12 state-of-the-art line quotes for four words per category.
Fix: Write "52% (social) and 53% (numerical), four classes, subject-independent, Abdalla et al. v1 (Nov 2025) [concurrent]", or label the 52.19% as v3 [later] (2026). In M12, add the four-class within-participant figure of about 96% (v1, [concurrent]) next to Qin's prior 30.2% and 19.5%, and mark Qin's numeric figure as below 25% chance.

### 4. (minor) The 22.19% is cited to an article that does not contain it
Text at fault: "22.19% for eight words within each participant [[2]]", with reference 2 = Scientific Data 2023 (10.1038/s41597-023-02286-w).
Evidence: The figure is in bioRxiv v1 (Appendix Table A2: EEG 21.88, 23.44, 20.00 and 23.44%, overall 22.19% ± 2.14%, chance 12.5%, within participants), and Wilson et al. Table 1 repeats it as the "EEG b.line". The Scientific Data text contains no "22.19". The reference note explains this, but the bib key and DOI point to the 2023 article. The comparison itself is correct: it is the best prior eight-word EEG figure on these recordings. Wilson's EEG RF reached 14.78%, and Wilson's EEGNet "did not classify above baseline for any of the subjects". Qin reports no eight-word result, and no later eight-word figure was found.
Fix: Give the bioRxiv v1 (10.1101/2022.05.24.492109, May 2022) its own reference for the 22.19% and keep [2] for the event table and participant data, or write "[2], bioRxiv 2022 version" at each use.

### 5. (minor) The M06 design count misclassifies Qin et al.
Text at fault: "shallow classifier on EEG features (3)"; Appendix "shallow classifier 3, EEGNet 1, attention layer 1 (fusion)".
Evidence: Qin et al.'s own decoder turns EEG into Markov Transition Field images processed by convolutional branches, followed by attention fusion. Its shallow classifiers (EEG-SVM, EEG-RF) are only baselines. Under the topic's own family definition ("convolutional network (EEGNet, CNN)"), the convolutional count is 2 of 3, not "EEGNet 1".
Fix: Report "convolutional network 2 (EEGNet 1, CNN on MTF images 1), shallow classifier 3 (as baseline in 1)", or say that the shallow count includes baselines. The `standard` verdict for M06 is unaffected, since the 2021 EEG-Transformer [3] decides it.

### 6. (minor) M03 is called standard while its row says the usual approach differs, and shows a count without an audit
Text at fault: M03 row "Of 3 prior on these recordings: within-participant folds | – | standard"; slots.json M03 `field` carries "Of 3 prior..." with `matched` null.
Evidence: Leave-one-subject-out on EEG alone departs from 2 of 3 priors. Qin's leave-one-participant-out was for the EEG+fMRI fusion model (Table 6). So M03 is a changed component, and the row both shows a count and has no audit behind it.
Fix: Either give M03 a one-line justification ("held-out participants used earlier by Qin et al. 2024 for the fusion model; a precedent, so standard") with the count removed from the cell, or audit it.

### 7. (minor) The window statement is worded as fact although it is an inference
Text at fault: "The −0.2 to 0.5 s window (Sec. 2) covers reading the word, not the 2 s inner-speech period".
Evidence: The descriptor says the word "was presented for 2 s, and the participants were asked to repeat the stimulus in their minds" during that same 2 s task period. The window covers the first 0.5 s of the inner-speech period, where the visual response to the word dominates. It is not outside that period.
Fix: "The −0.2 to 0.5 s window (Sec. 2) covers only the first 0.5 s of the 2 s task period, dominated by the visual response to the word".

### 8. (minor) Evidence for the dataset identity and the channel count is left out
Text at fault: Dataset-identity bullet, and "73 input channels exceed the 64 scalp electrodes, so the eye electrodes are likely inputs".
Evidence: Fig. 5 labels the participants sub-01, sub-02, sub-03 and sub-05, the ds004196 IDs. Sec. 2 says sub-02, sub-03, sub-05 and sub-06. Fig. 5's bars also sum to 3,280 EEGNet epochs and 3,080 Transformer epochs, against 3,227 and 3,104 in the text<!--calc-->. A BioSemi file read with 64 scalp, 8 EXG and 1 Status channel gives 73. If the Status (trigger) channel was not dropped, the event code was in the input, a more direct leak than the eye channels. This is an inference.
Fix: Add the Fig. 5 subject IDs and the mismatched epoch totals to the dataset bullet. Add "Was the Status channel among the 73 inputs?" to the questions for the authors.

### 9. (minor) The LinkedIn text overstates the priors and repeats Finding 1
Text at fault: "the evaluation falls behind earlier work on these recordings, which scored word classes only with chance stated"; "its epoch counts ... point to fixation and rest epochs being among them, so the headline is not an eight-word score"; "far above the 22.19% earlier reported on the same recordings".
Evidence: Chance was stated in 2 of 3 priors (Finding 2). The paper's per-class figures show eight words (Finding 1). The authors make no comparison with 22.19%, so the sentence should not read as if they did, and the protocols differ (within participants against leave-one-subject-out).
Fix: "...its Methods declare ten classes while its per-class figures show eight words, so the label set behind 82.4% is unclear and the result cannot be compared with the 22.19% earlier reported within participants." Delete "with chance stated" or write "two of three stating chance".

### 10. (minor) Body length and a process note in the JSON
Text at fault: the body from "## Verdict" to "## Appendix" is 7,100 characters of Markdown without comments (6,880 with citation links rendered as [n])<!--calc-->. The JSON verification_status.open_items says "Figure values (Figs. 1, 4, 5, 6) come from the published figure descriptions."
Evidence: The cap is 7,000 characters, and the alt text is wrong for Fig. 6 (Finding 1). The open_items sentence describes how the work was done.
Fix: Trim about 150 characters (for example, the M06 sentence on EEGNet within subjects can be shortened). Rewrite open_items so it does not describe the method, after reading Figs. 6 and 7 as images.

## Checks passed
- Numbers in the paper are correct: 82.4%, macro-F1 0.70, 69.0% (−13.4 pp) and 61.0% (−21.4 pp) (Table 2); 36, 38, 42 and 82% (Fig. 1); 3,227 and 3,104 epochs; 359 and 513 samples; 73 to 37 channels and 645 tokens; 10 Morlet bands in Table 2 against five in Sec. 2 and Table 1; mean age 27.8 against 33 to 51 in the descriptor; ds003626, ds003657 and ds006033 all named; the "first demonstration" quote (Conclusion). The EEG-Transformer gives 35.07% over 13 classes, and the target cites it (Introduction). The sign-test floor of 0.125 with four folds is correct (two-sided).
- Timing labels: target first public 2025-10. Wilson (2023-06), Qin (2024-08/09) and the bioRxiv (2022-05) are prior. Abdalla v1 (2025-11) and Data in Brief (2025-12) are concurrent.
- Citations: all DOIs and arXiv ids match their titles, venues and years (Crossref, arXiv API). The bioRxiv v1 title given in the reference note matches the v1 PDF.
- Format: English only. No banned words before the Appendix except as noted. `short` has no slot codes. There is one `ahead`-free verdict set. State-of-the-art cells say "–" outside M06 and M12. The M12 section qualifies, because it addresses the named conclusion that attention models "outperform standard CNNs" and the 82.4% headline.

Count: 10 findings (3 major, 7 minor).
