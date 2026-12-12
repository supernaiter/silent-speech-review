Evaluator: a language model separate from the writer

# Evaluation: u-HuBERT review (arxiv-2207.07036)

Sources checked: target v1 text (arXiv 2207.07036v1, the version the wiki holds; Tables 2-5, App. B.4 Table 15); AV-HuBERT (2201.02184), Robust AV-HuBERT (2201.01763), Afouras 2020 (1911.12747), WLAS (1611.05358), Makino 2019 (1911.04890), RAVEn (2212.06246), VATLM (2211.11275), USR 2.0 (2602.19316); arXiv API first-public dates; Crossref for all DOIs.

## Findings

1. **major. Same-group AV-HuBERT papers are prior, not concurrent.**
   Text at fault: Appendix "prior before 2022-01, [concurrent] 2022-01 to 2023-01 ... The same group's AV-HuBERT papers [[3]], [[2]] (2022-01) fall in the [concurrent] window"; References 2 and 3 carry both "Same-group prior" and "[concurrent]"; Appendix "Read in full: ... [[3]], [[2]] ([concurrent], same group)"; M03 Usual approach treats [3] as the field's SSL default while the Appendix files it as concurrent.
   Evidence: the arXiv API gives first-public 2022-07-14 for the target, and 2022-01-05 for both 2201.02184 and 2201.01763. That is 6 months and 9 days earlier, so both fall outside ±6 months. The window boundaries are 2022-01-14 and 2023-01-14, not month-level 2022-01 and 2023-01.
   Fix: label [2] and [3] as prior and drop "[concurrent]" from References 2 and 3 and from the Appendix read list. Restate the window as 2022-01-14 to 2023-01-14. Move both papers into the prior population (261 prior, 26 [concurrent], if no other item moves) and recount M03: both are design (b) = 0 and (c) = 0, because their pre-training used audio-visual data only, so the `ahead` holds. Update the Verdict ("none of 259"), the slots.json M03 n/matched, the M03 note, and linkedin.txt ("None of 259").

2. **major. The review says there is no run spread, but the target reports five-run spread.**
   Text at fault: Claims section: "each cell the best of a hyperparameter sweep with no run spread"; M12 table row and slots.json M12 note: "No run spread"; <slug>.json limitations: "No run spread; ..."; notes.json t-entry "No seeds, repeated runs or run spread are reported for any WER or EER"; What the field needs next: "M12: repeated fine-tuning runs for the zero-shot rows".
   Evidence: App. B.4 Table 15 (present in v1) reports "the WER mean and standard deviation over five runs" for the two audio-visual fine-tuned models. Without TED-LIUM3: 1.34±0.08 / 4.36±0.18 / 1.47±0.04 / 20.25±0.14 / 29.57±0.29 (AV clean / AV noisy / A clean / A noisy / V). With TED-LIUM3: 1.24±0.06 / 3.33±0.10 / 1.37±0.07 / 15.43±0.09 / 27.30±0.12. The TED-LIUM3 gain on video is about 2.3 points on five-run means (29.57 vs 27.30)<!--calc-->, far beyond the spread. The authors also state it themselves ("significantly better on all input modalities"). Note also that Table 4's 29.1 lies below the five-run mean 29.57, while 27.2 is close to 27.30.
   Fix: delete "with no run spread" and replace the M12 cell/note with "Five fine-tuning runs (mean ± SD) for the two audio-visual fine-tuned models (App. B.4); one value per cell elsewhere". Credit the stability check to the authors. Base the TED-LIUM3 gain on the Table 15 means. Keep the M12 next-step bullet only for the audio-fine-tuned zero-shot rows (31.6 vs 28.7, Table 2), which Table 15 does not cover, and say so. Correct the json limitations and the notes entry to match.

3. **major. "Level with the best" overstates the video standing.**
   Text at fault: Verdict sentence 1 "...: level with the best"; verdict.json standing.at_publication "level with the best"; short "level with the best".
   Evidence: at 433 h labels with no language model, the best prior video result is AV-HuBERT with self-training at 26.9% (2201.02184, Table 1). u-HuBERT's 27.2% (27.30±0.12 over five runs) is 0.3 points worse<!--calc-->. It beats the non-self-trained 28.6% only with an extra 452 h of in-domain audio; the matched-data model gets 29.1% (29.57±0.29), which is worse than 28.6%. Audio-visual (1.2 vs 1.4) and audio (1.4 vs 1.3) are level. Concurrent work was also stronger on video at the same labels and with no LM: RAVEn (arXiv 2212.06246, Dec 2022) had 27.8% without and 24.4% with self-training, and VATLM [9] had 28.4% / 26.2%. The review mentions neither.
   Fix: "level with the best on audio-visual (1.2 vs 1.4) and audio (1.4 vs 1.3) input, 0.3 points behind the best prior video result (26.9% with self-training) and 1.4 ahead of the same recipe without self-training (28.6%) only with 452 h of extra audio". In the State of the art line or the standing basis, add RAVEn [concurrent] 24.4% (self-training, no LM, 433 h). Apply the same change to the short summary and linkedin.txt.

4. **minor. The authors' "first single model" claim is quoted only in part, and its location is wrong.**
   Text at fault: "Sec. 1 claims the first single model for many speech modalities, and Sec. 2 cites two earlier attempts".
   Evidence: the full claim is "this is the first single model for many speech modalities that yields performance on par with the state-of-the-art modality-specific models and is capable of zero-shot modality generalization" (Sec. 1). The citation of the earlier attempts (Makino et al. 2019, Sari et al. 2021) is in Sec. 1, not Sec. 2. WLAS does undercut the bare "single model" part, as the review says: Sec. 3.3 of WLAS selects audio-only, lips-only or both per example and uses the auxiliary audio-only BBC set. However, the qualified claim (state-of-the-art parity across modalities plus zero-shot transfer) stands.
   Fix: quote the claim in full, change the location to "Sec. 1 cites two earlier attempts", and say that WLAS undercuts only the unqualified "single model" wording. Soften the linkedin.txt sentence the same way.

5. **minor. The review credits only supervised work for whole-modality dropout, although AV-HuBERT already used it in pre-training.**
   Text at fault: "Whole-modality dropout was common in supervised training [6], [10] ... Dropout in pre-training gives all inputs one target space: without it, the audio-fine-tuned model reads video at 96.8% instead of 31.6% (Table 2), the ablation that carries the paper."
   Evidence: AV-HuBERT Sec. 3 already applied sequence-level modality dropout during masked-cluster pre-training (pm, pa = 0.5), and the target itself says the architecture and objective are the same (Sec. 2). The Table 2 ablation therefore shows the value of a component taken from prior work. What is new is unimodal data with shared targets and the zero-shot evaluation, not dropout in pre-training.
   Fix: add "pre-training modality dropout comes from AV-HuBERT [3]"; keep `ahead` on (b) as a design first and (c) as a first demonstration.

6. **minor. The TED-LIUM3 overlap remark is valid, but its number should come from the run means.**
   Text at fault: "...so the 1.9-point gain may be in-domain exposure"; Verdict "its gain over 29.1% comes from TED-LIUM3 audio".
   Evidence: the overlap point is correct and worded as an inference. Sec. 4.1 says only "from the same domain as LRS3". App. A lists both corpora as TED. Table 3 tests memorisation of fine-tuning data, not test-talk exposure. Table 15 puts the gain at about 2.3 points (five-run means) and shows a 4.8-point gain on noisy audio (20.25 to 15.43)<!--calc-->, which fits domain exposure.
   Fix: use the five-run gain and mark the arithmetic with <!--calc-->. Keep the question to the authors.

7. **minor. The body is over length.**
   Evidence: the body from Verdict to the Appendix, with comments stripped, is 7,049 characters, above the 7,000 cap.
   Fix: trim while applying findings 1-3, for example by shortening the Makino sentence or the M03 State of the art line.

Checked without finding a problem: 1.2/1.4/27.2, 29.1, 31.6/28.7, 96.8, 39.4 (Tables 2-4); 61.7% for Afouras 2020 with no ground-truth transcripts (Table 4 of 1911.12747; the 59.8% in the target's Table 4 is the GT-fine-tuned row, so using 61.7 is correct); 26.9/28.6 and audio 1.3 (2201.02184); 1.4 AV (2201.01763); Makino 50.3/48.5/46.0; 17.90 vs 5.01 EER (credited to the authors); USR 2.0 21.5/1.3/1.0 and 17.6/0.9/0.8 at 656 h; the WLAS audio-only set and modality selection. All 12 DOIs and 4 checked arXiv ids match their titles, venues and years; LipSound2 (arXiv Dec 2021) is correctly prior, and Pan et al., VATLM and OpenSR are correctly labelled. linkedin.txt links https://nao-ki-mura.com/r/linkedin/reviews/a-single-self-supervised-model-for-many-speech-modalities-enables-zero-shot-modality-transfer, which matches the slug, but its text carries findings 1, 3 and 4.

7 findings: 3 major, 4 minor.
