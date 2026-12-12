Evaluator: a language model separate from the writer

# Evaluation: Fusing Information Streams in End-to-End Audio-Visual Speech Recognition (arxiv-2104.09482)

Scope checked: the review .md, verdict.json, slots.json, the row .json, the bib/refs, the M06 audit (slug-suffixed keys), and the target text (papers/arxiv-2104.09482/source/text.txt, Secs. 2-6, Tables 1-2). Comparators were checked in their own text: Ma et al. 2021 conformers (arxiv-2102.06657, Table 3), Yu J. et al. 2020 (arxiv-2001.01656, Table 1), Afouras et al. 2018 (arxiv-1809.02108, Table 2), Yu W. et al. 2022 Sensors (pmc-9370936-reliability-avsr, Sec. 6.2 and Tables 8-10), Wand and Schmidhuber 2020 (isca-wand20-fusionarch), and USR 2024 (arxiv-2411.02256, Table 6, as a check on the present-day LRS2 figure). Xu et al. 2020 (arXiv 2005.05592) was checked on arXiv. All 13 DOIs were looked up and match their titles, venues and pages.

## What holds

- **Standing.** The claim "new best at the time" holds. Before 2020-10 the best audio-visual results on the clean LRS2 test set were: LF-MMI TDNN at 5.93% (Yu J. 2020, Table 1); hybrid CTC/attention at 7.0% (Petridis 2018); TM-CTC AV at 8.2% and TM-seq2seq AV at 8.5% with an external LM (Afouras 2018). The Ma 2021 conformer table lists the same prior rows (8.5 / 7.0 / 5.9). Xu et al. 2020 (CVPR) reports results on LRS3 and LRW only. Ma et al. 2021 reaches 3.7% (LRW + LRS2). It was first public on 2021-02-12, so labelling it [concurrent] is correct, and 2.4% beats it anyway. The test set matches: the full 1,243-utterance LRS2 test set, clean audio. The training-data difference (about 634 h of pretraining plus a LibriSpeech LM, against 224 h for the hybrid) is stated in `standing.basis`.
- **Today.** Auto-AVSR's 1.5% (3,448 h) is still the best LRS2 audio-visual figure in the 2024 USR comparison table (USR reaches 1.9%). I found nothing lower on LRS2 audio-visual.
- **Table 2 identical columns.** Verified. The -3 dB and 0 dB columns are equal in VO(vc) (69.6/69.6), VO(gb) (68.5/68.5), VO(sp) (70.1/70.1), AV(m.vc) (7.9/7.9) and DFN(m.vc) (4.8/4.8). AO(m) differs (8.4/6.3). VO(vc) ranges from 58.7 to 69.6. The identical columns appear again unchanged in Table 8 of the later Sensors paper.
- **Numbers checked.** All 40 DFN < AV comparisons in Table 2 are correct. The clean result is 40% relative (4.0 to 2.4). The abstract's figures check out: 43% = mean of the AO averages 9.86 to 5.60, and 31% = 8.15 to 5.60. The later ablation is correctly reported: None vs All is 7.5 vs 6.1 for ambient noise with clean video and 3.7 vs 2.4 clean (Table 10). The calculations "under half" (1.4 of 3.0) and "1.3 of 1.6" are correct. Average significance is *** in Table 9. Sec. 6.2 of the later paper gives the 3.7% audio-only figure. The authors' own caveat in Sec. 6 is credited to them.
- **M06 `ahead` by design.** I hunted for counterexamples and found none that breaks the verdict:
  - Zhou 2019 computes modality attention from context vectors and uses no signal-based reliability input.
  - Sterpu 2018/2020 (AV Align, cited by the target as [21]) uses cross-modal attention without reliability measures.
  - Afouras 2018 concatenates the streams.
  - Wand 2018 and Wand and Schmidhuber 2020 use word-level GRID with logit fusion and no reliability input. The 2020 paper is labelled [concurrent], which is correct: Interspeech ran 25-29 Oct 2020.
  - The 14 reliability-driven designs are HMM or hybrid systems, including the group's own EUSIPCO 2020 paper, which estimates weights rather than fusing posteriors.

  The verdict rests on a boundary that is spelled out in the Appendix: inside an end-to-end recognizer, with re-timing by attention. It also falls under rule (c). Both are acceptable.

## Findings

1. **minor — the reliability set is misdescribed.** Text at fault: "The reliability set holds five MFCCs, pitch and probability of voicing (the last three also in the audio input, Sec. 4.2) and lip and jaw action units AU25 and AU26". Evidence: Sec. 2.1.3 lists more measures:
   - audio: the first 5 MFCCs, a per-frame DeepXi SNR estimate, f0, Δf0 and probability of voicing;
   - video: face-detector confidence and AU12, AU15, AU17, AU23, AU25 and AU26.

   "Holds" reads as a complete list. "The last three" points back to only two named items; Δf0 is the missing third. Fix: "The reliability set includes the first five MFCCs, f0, Δf0 and probability of voicing (the last three also in the audio input, Sec. 4.2) alongside an SNR estimate, and six mouth-region action units (AU12-AU26) alongside face-detector confidence". This also strengthens the point, because all six AUs describe the mouth.

2. **minor — a figure from the later paper is not cited to it.** Text at fault: "In clean speech adding them (3.7% to 2.4%) helps more than the network itself (4.0% to 3.7%)<!--calc-->". Evidence: the 3.7% "None" figure comes from Table 10 of [7], not from the target. Fix: append "(Table 10 of [[7]](#ref-7))".

3. **minor — an overstatement and a loose comparison.** Text at fault: "the [later] paper trained the 3.7% model on LRS2 alone (Sec. 6.2 of [[7]](#ref-7)). The 43% reduction against audio-only uses the weaker one." Evidence: Sec. 6.2 says only "an additional audio-only model was trained on the LRS2 corpus". The Table 2 model is also fine-tuned on LRS2, so "alone" goes beyond the source. Also, the 43% is an average over noise conditions, and the 3.7% model has no noisy results, so the two cannot be swapped. Fix: "the [later] paper describes the 3.7% model as an additional audio-only model trained on LRS2 (Sec. 6.2 of [7]); only the 4.2% model has noisy results, so the 43% average cannot be recomputed against the stronger one."

4. **minor — the M06 state-of-the-art cell names the target's own result.** Text at fault (slots.json M06 `sota`, and the M06 State of the art line): "Same protocol: 6.1% average WER, ambient noise [[7]](#ref-7)". Evidence: Table 8 and Table 10 "All" of [7] repeat the target's Table 2 numbers. No other system has been run on this protocol, so the cell credits the paper with its own result, republished. Fix: write "Only the authors' republished numbers on this protocol (6.1% ambient average) [7]; clean LRS2 best 1.5% [4]". Alternatively, lead with the clean figure as the State of the art line already does.

5. **minor — the table count contradicts the text's usual approach for this task.** Text at fault: table row M06 "Stream-weighted decision fusion with fixed or tuned weights (33)". Evidence: the 33 are mainly HMM-era multi-stream systems. The text itself says that for end-to-end recognizers, the task at the target's time, the default is neural fusion of stream encodings (21). The rule is to judge the usual approach at the target's time. Fix: set `field` to "Neural fusion of stream encodings in end-to-end recognizers (21 of 97); fixed or tuned decision weights overall (33)" with `matched` 21. Or keep 33 but name both.

6. **minor — a concurrent work is cited as precedent without a label.** Text at fault: "Networks over single-modality outputs worked only at word level [[11]](#ref-11), [[12]](#ref-12)". Evidence: [12] (Wand and Schmidhuber, Interspeech, Oct 2020) is [concurrent], but the sentence uses it as precedent without an inline label. Fix: "...worked only at word level, in a prior perceptron [11] and a [concurrent] logit-fusion network [12]".

7. **minor — the baseline's fusion is misdescribed.** Text at fault: "such as the encoder concatenation of [[5]](#ref-5) that the paper's baseline reimplements (Sec. 5)". Evidence: Sec. 5 says the transformer in [7] "fuses audio and video streams by combining context vectors", and only the CTC branch concatenates encoder outputs. Fix: "the context-vector (seq2seq) and encoder-output (CTC) concatenation of [5]".

8. **minor — an inference stated as fact in `short`.** Text at fault (verdict.json `short`): "but the reliability inputs also carry speech features." Evidence: the body correctly words this as an inference ("which suggests they act as extra speech features"). Fix: "but its reliability inputs may simply add speech features."

9. **minor — over-reach on Table 2.** Text at fault: "Either columns hold different utterances or were copied, so per-SNR trends in Table 2 are unreliable; within-column comparisons stand." Evidence: if the 0 dB column was copied from -3 dB, the 0 dB comparisons within that column are not genuine measurements either. The persistence of the same values in Table 8 of [7] is not mentioned, and it is the stronger evidence. Fix: "...so per-SNR trends are unreliable, and the 0 dB music-noise cells may not be measurements at all; the identical values recur in Table 8 of [7]."

10. **minor — the test-noise source is stated more firmly than the paper does.** Text at fault (M11 choice): "MUSAN ambient and music noise, -12 to 12 dB". Evidence: Sec. 4.1 names MUSAN only for the ambient training noise. For the test set it says "Ambient and music sounds are used" and gives no source. Fix: "MUSAN ambient (training); ambient and music sounds of unstated source (test), -12 to 12 dB".

No major findings. The standing, today's figure, M06 `ahead`, the Table 2 claim, the arithmetic, the chronology labels, the DOIs and the format (English only, the 5,252-character body without the table, a 199-character `short` with no slot codes, and no pipeline wording before the Appendix) all check out.

Count: 10 findings (0 major, 10 minor).
