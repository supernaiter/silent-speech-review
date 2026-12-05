# Triage of the evaluation

Evaluator: a language model separate from the writer. 20 findings: 19 accepted (one in part), 1 rejected.

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | The 3 are ledger priors; the target cites 4 more covert-speech decoders (Table 4, Related Work). | Verdict and Usual approach lines say "ledger priors"; M04 adds 7 of 7 with the 4 cited priors; Appendix and topic-table entries count the 4 cited priors for M04 and leave them unclassified for M06 and M12. |
| 2 | applied | Suppes 1997 reports subject-independent predictions (16, 16 and 18 correct, p < 0.01); Deng 2010 Sec. 2.7 partitions trials at random. | M12 counts corrected to within-subject trial split 3, held-out subject 1, held-out session 0 in the Appendix, the review JSON and the appended topic-table entry; M12 Usual approach credits the cross-subject test. |
| 3 | applied | The quotes status carried a process note. | Status replaced by "all quotes found in their source texts". |
| 4 | applied | Results, Fig. 7 claim performance better than chance from the ROC curve. | Verdict now says the paper gives a qualitative ROC claim (Fig. 7), no chance value or test. |
| 5 | applied | Related Work and Abstract sentences quoted in part; the direct contradiction is the "only the phonemes and syllables" sentence. | Verdict states that contradiction with Table 4; M04 quotes the Related Work claim in full and ties the action to "talks silently in his mind" (Data Acquisition Paradigm); duplicate claims-outrun item removed. |
| 6 | applied | 45.50% is known only through Table 4, under another protocol; the authors themselves compare 60 to 92% with Table 4 (Results and Discussion). | "level with" replaced by the authors' own comparison. |
| 7 | applied | Recall computed for this target is 0.64, 0.09 and 0.09 with the target's cited works as seeds. | Appendix reports these values with the seed description, beside the published-table values. |
| 8 | applied | Zhang et al. classify source-localized time courses, 22200 features per trial. | M06 State of the art names the features; the split-only sentence removed. |
| 9 | applied | Features are per-trial variances; Fig. 6 chooses four features on classification accuracy without nested folds. | M06 body, What the field needs next (M06), and the PRF question revised. |
| 10 | applied | Introduction names electromyography as a main technique and gives a motor definition; Conclusion concedes the need for a focus mechanism. | M04 body and claims-outrun item credit both statements. |
| 11 | applied | Zhang et al. record no EMG and note the microphone's noise floor. | M04 State of the art and table cell say microphone check, no EMG; 57 participants dropped from that clause. |
| 12 | applied | Process notes in the plan. | Block removed; one neutral reason per unused topic kept. |
| 13 | rejected (in part) | With word 5 precision read as 2/9 (printed 0.20), all five rows fit one balanced confusion matrix: predicted counts sum to the test size and word 5 accuracy is 0.60. The table is consistent up to rounding. | No inconsistency bullet added; the question on whether Table 3 is one fold is added. |
| 14 | applied | 0.80 equals words 1 and 3; only word 4 exceeds it; the Conclusion range drops 0.76 and 0.60. | M12 body and claims-outrun item. |
| 15 | applied | The rule condition was not named; Suppes 1997 is the closer design (whole words, silent saying, EMG, chance test, per-subject and cross-subject results). | M12 states the condition; best comparable work is now Suppes 1997 in text, slots and references. |
| 16 | applied | Xiong et al. synthesize Chinese words, training and test separated within each participant. | M08 State of the art adds both conditions. |
| 17 | applied | Table 6 and the Abstract swap accuracy and F-score labels. | M06 State of the art cites Table 6. |
| 18 | applied | The appended Yoshimura entry (role prior, no consumer) is [concurrent] here and unused; the Wei entry lacked a consumer; the target's candidate row had gained a decision. | Yoshimura entry removed, used_by added to the Wei entry, the target's candidate row restored; entries rebuilt as an append on top of the current published tables. |
| 19 | applied | Suppes source has curly quotation marks; D'Zmura lacked the apostrophe. | Quotes copied with source characters; name corrected in notes and JSON. |
| 20 | applied | The sentence is in the Feature Selection text, not Table 1. | Item removed to keep the body within length; the claim is covered by the FPZ item. |
