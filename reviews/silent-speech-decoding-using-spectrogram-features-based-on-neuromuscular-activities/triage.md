# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Wu et al. 2022 Sec. 2.1: "each subject is required to utter the Chinese phrases in a low voice" (voiced, 101 phrase classes). | Verdict first sentence (today = Kurotaki 2026, 97.2%); M03 and M06 State of the art lines; slots M06 sota; verdict.json standing.today; M06/M12 audit slug keys. |
| 2 | applied | Demir et al. 2019 (Neural Comput. Appl. 31:8455-8462, doi:10.1007/s00521-019-04553-7, online 2019-10-18, prior): STFT time-frequency images of sEMG to ImageNet-pretrained AlexNet/VGG16 features and an SVM, physical actions (abstract; DOI record confirmed). | Verdict and M03 reworded to "ahead by design as the first use for speech sEMG"; Demir cited as closest design; Dash 2019 reference removed; Appendix boundary "speech sEMG only"; M03 audit inclusion rule, note and verdict. |
| 3 | applied in part | DOI records confirm Zhang et al. 2020 (J. Neural Eng. 17:066019, online 2020-03, [concurrent]) and Wang et al. 2021 (Neurocomputing 451:25-34, [later]). The 0.87 figure of the 2021 paper was not confirmed from an available text, so it is not stated. | M03 evidence paragraph, M06 next-step item, Appendix population note. |
| 4 | applied | Elmahdy and Morsy 2017, Sec. III: results only for speech, speech + sEMG channel 1, speech + both channels (Tables 1-3). | Verdict M06 sentence ("spectrograms of microphone plus sEMG"); slots M06 note. |
| 5 | applied | Target Sec. 5 gives 0.92 / 0.88 / 0.87 before crediting the bidirectional structure; 0.90 / 0.87 / 0.85 are the Sec. 4.2 test values. | M06 evidence paragraph. |
| 6 | applied | Target Sec. 4.2: "bLSTM shows the best validation accuracy of 0.92 in Figure 12c". | Claims-outrun bullet on inconsistent accuracies. |
| 7 | applied | Maier-Hein 2005: words "spoken non-audibly" (articulated); target Sec. 2.1 "imagine speaking", "no articulator motion". | Verdict first sentence carries the condition "if the words were mouthed, as the abstract says"; standing.task and standing.basis. at_publication kept "below the best" under that condition. |
| 8 | applied | Sec. 4.1 states only a random 7:2:1 split of the data set. | Pooled-split bullet reworded as an inference without the calc marker; Xception sentence marked "(an inference)" without the calc marker. |
| 9 | applied in part | Writer lessons on process wording. Keyword counts are kept because the gate requires a count per audited topic, but they are labelled as not used for any count; the 0.0 recall figures, "(tier confirmed)" and the open_items process note are removed. | Appendix; extra.json verification_status. |

Counts: 9 findings; 7 applied, 2 applied in part, 0 rejected.
