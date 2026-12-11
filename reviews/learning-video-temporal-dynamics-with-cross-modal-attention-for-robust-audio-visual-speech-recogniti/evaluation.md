Evaluator: a language model separate from the writer

# Evaluation: learning-video-temporal-dynamics-with-cross-modal-attention-for-robust-audio-visual-speech-recogniti (arxiv-2407.03563)

Sources checked: target v3 text and PDF (wiki papers/arxiv-2407.03563/source, sha256 2fa3d58c…), including Table 1 cell colours read from the PDF; UniVPM (arxiv-2306.10563) Table 1 and App. B.4/B.5; robust AV-HuBERT (arxiv-2201.01763) Sec. 3.1, Tables 2, 3 and 5; MoHAVE (arxiv-2502.10447) Tables 2, 3 and 10; CAV2vec (arxiv-2504.18539) Table 1; AV-data2vec (arxiv-2302.06419); a synonym search of the whole collection for temporal-order, arrow-of-time, shuffle, playback-speed/rate, odd-one-out, time-reversal and out-of-sync terms; one web search; DOIs and arXiv ids checked against Crossref and arXiv.

## What holds

- **Standing ("new best", 4.6% against 5.2%).** Confirmed. Both are N-WER on LRS3 with MUSAN babble/music/natural and LRS3 speech noise at -10 to 10 dB, the noise-augmented AV-HuBERT Large encoder and 433 h of labels. No earlier result under this protocol is lower: MIR-GAN 5.6%, AV-HuBERT 5.8%, UniVPM 5.2%. MSRL reports only part of the grid (noise-dominant 6.8%, against the target's 6.4%). AV-data2vec reports no noisy-LRS3 results, and the source text has no noise or SNR terms. BRAVEn's noisy N-WER appears only in later same-group reruns, and it is much worse: 11.0% (MoHAVE Table 3) and 12.2% with visual corruption (CAV2vec Table 1). The "today 4.2%" (CMA + MoHAVE, MoHAVE Table 3) and "MoHAVE alone 4.5%" are correct. CAV2vec's 5.1% uses corrupted video and is correctly left out.
- **Training-noise schedule.** Confirmed. The target says "For training, we sample 0 dB SNR noise and always add it to the clean speech signal" (Sec. 4.1, App. A.1). UniVPM mixes noise "at signal-to-noise ratio (SNR) of 0dB with a probability of 0.25" (App. B.4/B.5). Robust AV-HuBERT says "We randomly mix the sampled noise at 0dB SNR with a probability of 0.25" (Sec. 3.1).
- **M02 "ahead by design" against prior speech decoders.** No counterexample found. The synonym search of the whole collection found no AVSR or VSR decoder before 2024-07 that trains a direction, speed or frame-order target on the visual stream. The keyword matches are synchronisation models, datasets, perception studies, and a 2026 VSR pipeline-repair paper that mentions a reversed frame order. The web search found none either; LiRA's pretext target is PASE+ feature regression. The closest designs, synchronisation and contrastive alignment, are already named.
- **Numbers.** These all match Tables 1, 3 and 4 and Sec. 4.3: 9.3→8.1, 4.1→2.9, 3.6→3.7, 14.6/12.9/12.5/12.2, 13.0/12.5, 0.2–0.8, 32.5/33.7, 1.5 against 1.2, and 500M against 477M. The 12% relative cut ((5.2−4.6)/5.2 = 11.5%) rounds correctly.
- **Format and citations.** The body before the Appendix is about 6,870 characters. There are no banned words before the Appendix and no slot codes in `short`. All DOIs and arXiv ids match their titles, and the venues, years and pages agree with Crossref. One exception: 10.1109/ICASSP.2019.8682524 did not resolve during this check, so it was not confirmed and no finding is raised. Labels are correct: MoHAVE (2025-02) is [later], and the window runs from 2024-01 to 2025-01.

## Findings

1. **minor — The babble source of the AV-HuBERT row is left as a conditional, but the evidence settles it.**
   - Text at fault: "If they are MUSAN values, the matched gain over AV-HuBERT is 5.8% to 4.6%." The question "Which babble source underlies the AV-HuBERT row of Table 1?" has the same problem.
   - Evidence: In the PDF, the AV-HuBERT rows' babble cells and N-WER are coloured green, which the caption defines as LRS3 babble. However, the noisy-PT values 28.4/13.4/5.0/2.6/1.9 (average 10.3) are robust AV-HuBERT's appendix Table 5, and that paper's test noise comes from MUSAN. Its LRS3-synthesised babble row is a different set of numbers: 34.9/16.6/5.8/2.6/2.0, average 12.4 (Table 2). Its N-WER of 5.8% (Table 3) averages the Table 5 values. UniVPM reprints the same row under "All the noisy data contains MUSAN (2015) noise."
   - Consequence: the target mislabels AV-HuBERT's MUSAN numbers as LRS3 babble. Its own sentence "Our model consistently surpasses AV-HuBERT … as indicated by N-WER of 5.7% and 4.9%" (Sec. 4.2) therefore compares its LRS3-babble results with AV-HuBERT's MUSAN results.
   - Fix: State it plainly: "The AV-HuBERT row is MUSAN babble (it matches Shi et al. Table 5, not their LRS3-babble Table 2) but is coloured as LRS3 babble; the matched gain is 5.8% to 4.6%." Then replace the question with one about why the row is coloured as LRS3 babble.

2. **minor — The schedule confound can be sized with the paper's own baseline, and the review does not do so.**
   - Text at fault: "Only Table 3 holds the schedule fixed."
   - Evidence: The target's plain-ASR row (Table 3) reaches 14.6% babble WER at the noise-dominant SNRs on MUSAN babble. The published AV-HuBERT, under the 0.25 schedule, reaches (28.4+13.4+5.0)/3 = 15.6%, and UniVPM reaches (26.8+12.1+4.0)/3 = 14.3%. So, before any proposed component, the target's recipe (always-on noise, 60K steps, decoder-first freeze) is already 1.0 point below published AV-HuBERT and within 0.3 point of UniVPM. That is about 30% of the 15.6→12.2 gap on this condition. This is an inference: the target's baseline also changes the step count and the freeze.
   - Fix: Add one sentence to "Where the claims outrun the evidence", with the arithmetic marked `<!--calc-->` and worded as an inference.

3. **minor — The authors' own stated source for the three targets is not credited.**
   - Text at fault: "direction and speed prediction have none among speech decoders in the whole collection … Ahead by design."
   - Evidence: The authors say the targets come from action-recognition work ("As similar approaches have previously demonstrated success in the action recognition tasks [18, 21, 22]", Sec. 1; Sec. 2.2). In particular, Jenni et al., AAAI 2023 (arXiv:2302.07702) already trains playback-speed and direction recognition in both modalities, together with intra- and inter-modal temporal ordering. The target's set of three objectives is therefore a transfer of that set. What is new is its use in a speech decoder.
   - Fix: Name Jenni et al. 2023 as the cited origin, credited to the authors (Sec. 1 and 2.2). Word the M02 `ahead` as the first use of these targets in an AVSR decoder, not a new target design.

4. **minor — The repetition basis for `ahead` is not stated.**
   - Text at fault: the M02 section and the verdict line "ahead, because none of 160 earlier AVSR decoders trains such a target".
   - Evidence: The rules require repetition. The M02-specific evidence is a single ablation on LRS3 with MUSAN babble (Tables 3 and 4), with no repeated runs. The full system's gain does repeat on LRS2 (Table 2: 5.9% against UniVPM's 6.5%) and under both pre-training types (Table 1: 5.4% against 6.2% clean-PT).
   - Fix: Add one clause saying that `ahead` rests on design plus a gain repeated across LRS2, LRS3 and both pre-training types, while the share attributable to M02 alone rests on one babble-only ablation.

5. **minor — Count presentation in the table and Appendix.**
   - Text at fault: "No temporal target on the visual stream (160 of 160 prior) (160)"; "Concatenation named, among 160 prior (88)"; "160 of 160 (pattern match)".
   - Evidence: The M02 cell prints the count twice. The 88 in the M06 cell is a mention count (studies that name concatenation), while the brief requires a design count in the table. The 160/160 for M02 is a design count: 11 keyword matches classified, 0 uses. Labelling it "pattern match" understates it, and the label does not match the body's design claim.
   - Fix: Drop the duplicate in the M02 field text. Give the 160/160 the classified tier in slots.json and the Appendix. For M06, either classify concatenation uses or set `matched` to null and keep the mention count in the Appendix only.

6. **minor — The M06 usual approach leaves out cross-attention fusion precedents that the target cites.**
   - Text at fault: "8 use cross-modal attention between the streams, two-way in GILA [5], and visual-to-audio attention … V-CAFE [8]".
   - Evidence: The target cites cross-modal attention fusion for AVSR in [13] (Wei et al., "Attentive fusion enhanced audio-visual encoding for transformer based robust speech recognition", APSIPA ASC 2020) and [14] (MLCA-AVSR, ICASSP 2024; this falls in the concurrent window).
   - Fix: Name both and label them prior and [concurrent]. Check that [13] is among the 8 prior uses; if it is not, add it.

7. **minor — The quoted claim is altered and is not the sentence that the schedule contradicts.**
   - Text at fault: "\"Same noise-augmenting protocol\" (App. A.2)".
   - Evidence: The source reads "…for fair comparison with previous works [10, 11, 26, 36] that utilize the same noise-augmenting protocol and pretrained AVSR encoder" (lower-case, part of a longer sentence). The sentence that directly conflicts with always-on noise is App. A.1: "Most of our experimental configurations follow [11] and [26], including the noise augmentation and evaluation protocol."
   - Fix: Quote the A.1 sentence in full, or quote the A.2 clause exactly as written.

8. **minor — The papers the standing rests on are missing from the read lists.**
   - Text at fault: the Appendix "Read in full" lists for M02 and M06, and `read_fulltext` in extra.json.
   - Evidence: The standing anchor (UniVPM [2]) and the schedule and babble-source argument (robust AV-HuBERT [4]) both rest on these papers' tables and appendices, but neither appears in any read list.
   - Fix: Add [2] and [4] to the read lists, as prior.

Findings: 8 (0 major, 8 minor).
