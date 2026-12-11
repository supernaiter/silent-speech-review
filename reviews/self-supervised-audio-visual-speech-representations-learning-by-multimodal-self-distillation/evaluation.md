Evaluator: a language model separate from the writer

# Evaluation: AV2vec (arxiv-2212.02782)

Sources checked: the target text (papers/arxiv-2212.02782/source/text.txt: Abstract, Sec. 3.4, 4.1-4.4, Tables 1-3, Conclusion); the authors' ICMI 2022 paper (arxiv-2205.14295, Table 1 and Sec. 4); AV-HuBERT (arxiv-2201.02184, LRS3 VSR table); u-HuBERT (arxiv-2207.07036, App. B.4, Table 15); USR (arxiv-2411.02256, Table 4); USR 2.0 (arxiv-2602.19316v1, Table 2); the M03 audit file. All 12 DOIs were resolved: each matches its title, pages and year.

What holds:
- Standing at publication. At Base size, LRS3 433 h unlabelled, 30 h labelled, lip-region VSR, no earlier or concurrent result beats 45.1%. Prior: 47.7% (authors' own AV-HuBERT reproduction, ICMI 2022) and 51.8% (AV-HuBERT as published). Concurrent: VATLM 48.0% (arXiv 2022-11), RAVEn 47.0% (2022-12-12) and AV-data2vec 45.2% (2023-02). The prior/concurrent labels are correct. "New best" holds for the Base condition that the review names.
- Today figure. USR's 36.0% (Base, 512 wide, LRS3 only, 30 h) is confirmed in USR Table 4. The later USR 2.0 (ICLR 2026) reports 36.2% in the same setting (its Table 2), so 36.0% is still the best Base/LRS3/30 h VSR result.
- These Table 1/2 numbers match the paper: 47.1→45.1, 42.5→39.4, 40.3→39.9, 34.8→34.3, clean ASR 6.1 vs 5.7 and 2.9 vs 2.8, and the teacher-dropout values 5.6/8.9/9.9. The relative reductions (4.2%, 7.3%, 1.0%, 1.4%) and the face-baseline arithmetic (0.5 gain, 0.5 deficit) are correct.

## Findings

1. **Major. M03 "ahead on result" rests on a run spread taken from another model and setting.**
   Text at fault: "The 30 h lip gain is about seven times the 0.29-point standard deviation that u-HuBERT [9] [concurrent] reports over five lip-reading fine-tunes (Large, 433 h labelled); the 433 h gains are of that size" and "Verdict: ahead on result. ... beats the best earlier matched lip-reading result (47.7% ...) by more than the known fine-tuning spread". The Verdict sentence "it is ahead on result, 2.0 points below its noise-matched AV-HuBERT at 30 h" and the M03 table cell repeat the claim.
   Evidence:
   - u-HuBERT Table 15 is the fine-tuning variance of one pre-trained u-HuBERT Large model. That model was pre-trained on LRS3+VoxCeleb2-En (about 1,759 h), not 433 h, and fine-tuned on 433 h. The 0.29 is the noisy V-WER column, and the second row gives 0.12.
   - The spread covers neither pre-training seeds (AV2vec and AV-HuBERT differ in pre-training) nor 30 h fine-tuning, which is usually noisier than 433 h. It also does not cover a Base model.
   - AV2vec reports one run per cell on one dataset. At 433 h, the only other label size, the gain is 0.4/0.5 points, which the review itself places within the borrowed spread. The result is therefore not repeated across label sizes, seeds or datasets, as the "ahead" rule requires.
   - The 47.7% prior is a different pipeline (5th AV-HuBERT iteration, no noise augmentation). It is a fair standing anchor but not a matched control with known variance.
   Fix: drop "ahead on result" and the borrowed spread argument. Either (a) keep `ahead` on design/first-demonstration grounds against prior work only: a multimodal momentum teacher in one audio-visual encoder, 0 of 10 prior designs, with the Table 2 teacher-dropout ablation as support. State that the lip-reading margin is unreplicated and that RAVEn followed six days later as [concurrent]. Or (b) set M03 to `standard`. If u-HuBERT's spread is kept as context, give its full condition (Large, 1,759 h unlabelled, 433 h labelled, fine-tuning only) and word the comparison as an inference. Update the Verdict, the M03 table cell, the verdict.json `position` and the claims table to match.

2. **Minor. The standing omits a stronger result with the same data at a larger size, and one concurrent Base result.**
   Text at fault: "AV2vec's 45.1% WER [1] was the best result when it appeared".
   Evidence: AV-HuBERT Large reached 44.8% with the same 433 h unlabelled and 30 h labelled data (arxiv-2201.02184 LRS3 table). The claim is right only at Base size. VATLM Base (48.0%, [concurrent], November 2022) is missing from the concurrent list.
   Fix: add one clause, "at Base size; AV-HuBERT Large reached 44.8% with the same data [3]". Optionally name VATLM 48.0% as [concurrent].

3. **Minor. The "today" figure is correct, but its support could be firmer.**
   Text at fault: "today USR reaches 36.0% ...".
   Evidence: USR 2.0 (arXiv 2602.19316, ICLR 2026, Table 2) gives 36.2% in the same Base/LRS3/30 h setting. Nothing later in the collection goes below 36.0%.
   Fix: optional. Add "(USR 2.0, 2026: 36.2%) [later]" to show that 36.0% is still the best.

4. **Minor. The audio-visual noise statement is wrong.**
   Text at fault: "audio-visual recognition gains only below 0 dB (Table 1)".
   Evidence: with face input, AV2vec also gains at 0 dB (10.5 vs 10.9 at 30 h; 6.7 vs 7.0 at 433 h). With lip input at 30 h it gains nowhere: it ties at −10 dB (30.2) and is worse at every other SNR (for example 18.6 vs 18.3).
   Fix: "audio-visual recognition gains only at 0 dB and below with face input, and not at all with lip input at 30 h (Table 1)".

5. **Minor. The AV2vec-MLM overreach bullet quotes only the smallest leads.**
   Text at fault: "over AV-HuBERT its clean ASR and audio-visual leads are 0.0 to 0.2 points (Table 1)".
   Evidence: in noisy audio-visual recognition, AV2vec-MLM leads AV-HuBERT by 1.2 points (26.8 vs 28.0, −10 dB, 30 h) and 1.6 points (23.4 vs 25.0, 433 h). In face VSR it leads by 3.1 points at 30 h. Against AV2vec it is better in ASR (5.6 vs 6.1; 2.7 vs 2.9). So "best performance" is mostly supported; the real overreach is the VSR tie (39.4 vs 39.4) or deficit (34.4 vs 34.3) with no repeated runs.
   Fix: report the clean and noisy leads together. Narrow the overreach to the VSR tie and to the 0.0-0.2-point clean margins, which have no spread. Reconsider calling this "the strongest overreach" in the Verdict.

6. **Minor. The cost claim contradicts the paper's own estimate, and the review misses this.**
   Text at fault: "'Less than one-fifth' (Abstract) rests on one iteration ... times five plus clustering (Sec. 4.2)."
   Evidence: Sec. 4.2 says AV-HuBERT "will spend around 5-6 times as long". At five times that is exactly one-fifth, so "less than one-fifth" holds only at the upper end of the authors' own range. The AV-HuBERT baseline was also never trained from MFCC; it starts from the released 4th-iteration checkpoint (Sec. 4.1).
   Fix: add "the authors' own estimate of 5-6 times gives one-fifth to one-sixth, and the baseline reuses the released checkpoint rather than a measured five-iteration run".

7. **Minor. The body exceeds the length cap.**
   Evidence: Verdict through Questions is 7,063 characters with the `<!--calc-->` markers removed (7,118 with them); the cap is 7,000.
   Fix: trim about 100 characters. For example, shorten the M03 "State of the art" paragraph, which repeats the Verdict's USR clause.

8. **Minor. The population label is inexact.**
   Text at fault: "Of 10 earlier audio-visual pre-training studies with a speech decoder" (the Verdict and Appendix use the same label).
   Evidence: the 10 include a cued-speech hand-shape contrastive study [14] and visual-input studies with audio-derived targets (LiRA [15], LipSound2 [16]). The Appendix inclusion rule says "non-audio-only input", which is broader than "audio-visual".
   Fix: write "audio-visual or visual-speech pre-training studies", matching the inclusion rule.

9. **Minor. The Appendix cites an irrelevant paper and contains a process-like sentence.**
   Text at fault: "Earlier reads in this topic table: [15], [11], [12], [17] [later]", where [17] is Du-IN, intracranial speech decoding.
   Evidence: Du-IN plays no part in any comparison in this review. The sentence reports the table's reading history rather than data about this topic.
   Fix: drop [17] from the sentence and from the references and .bib. Fold [15], [11] and [12] into the "Read at the matching passage" list.

Count: 9 findings (1 major, 8 minor).
