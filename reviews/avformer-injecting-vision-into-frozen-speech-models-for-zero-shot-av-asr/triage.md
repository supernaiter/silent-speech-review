# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted in part | Peng et al. Table 2 gives 7.60 (Whisper Medium.en, CLIP-derived prompt, no training) and Sec. 3 gives 508 VisSpeech examples; AVFormer Sec. 4.2 gives 503 clips; BPO-AVASR is fine-tuned on How2 (Table 1 caption, Sec. 4). The condition is now stated once (no labelled data from any test corpus). Today on VisSpeech is 7.60 (concurrent, training-free, clip count differs); Ego4D is still 56.5 (BPO-AVASR, How2 fine-tuned), with the condition named. AVATAR's 11.28 is kept as the How2-label comparison. Whisper is trained on large labelled web audio, so "without training" refers to no training on any AV data. | Verdict sentence 1; M03 State of the art; table M03 cell; short; standing; Appendix state of the art; audit state_of_the_art_<slug>; extra.json |
| 2 | accepted | Table 1: 65.45 ± 0.14 to 64.63 ± 0.79, so the gain is 0.82, larger than 0.79. | Verdict; claims section; en.limitations |
| 3 | accepted | 16.60 < 16.69; the lead is 0.09 against a spread of 0.17. | Verdict; claims section |
| 4 | accepted | Miao and Metze Sec. 3.2.2 (adaptation network on a well-trained DNN, then the DNN is re-updated); AVFormer Sec. 2 cites MAGMA, Frozen-BiLM, ClipCap and Flamingo. The verdict is limited to keeping the recogniser frozen in the final model. | Verdict sentence 2; M03 section |
| 5 | accepted in part | arXiv 2204.13206 (27 Apr 2022, CVPR Workshops, DOI 10.1109/CVPRW56347.2022.00504); its abstract builds on a pretrained ASR system. It is not in the collection and falls outside the keyword set, so the in-population counts (111 / 2 / 1 / 0 of 114) are unchanged. It is added as a scene-video prior outside the population (trained further), together with the synonym boundary. | M03 section; Appendix; audit dated_design_labels_<slug> and inclusion_rule_<slug>; refs |
| 6 | accepted | The Table 3 AVFormer values equal the Table 2 5% means (± 0.17 / 0.17 / 1.05). | slots M12 choice |
| 7 | accepted | The AVATAR rows in Table 3 also lack How2 fine-tuning; with it, AVATAR's paper gives 11.28 (VisSpeech), and AVFormer Table 4 gives 9.11 against 10.22 (How2). | Verdict last sentence; AVATAR-baseline paragraph shortened |
| 8 | accepted | Crossref gives pp. 3414-3418 for 10.21437/Interspeech.2016-412. | refs.json, bib |

To stay within the length limit, the "Inconsistency" paragraph was dropped from the claims section. The Table 1 against Table 3 discrepancy is still raised under Questions for the authors.
