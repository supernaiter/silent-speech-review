Evaluator: a language model separate from the writer

Target: cseij-15110-hybatten (CSEIJ 15(1), Feb 2025 issue; Crossref issued 2025-03-28). Source text checked: wiki `papers/cseij-15110-hybatten/source/text.txt` is the CSEIJ article itself (header "Vol 15, No 1, February 2025", DOI line), so the version is right.

Summary of the four requested checks:
- (1) The standing call "no shared measure" is right: no split is stated, and the paper's own 88.7% sequence accuracy rules out a WER of 0.0033 as a fraction. But the prior-best numbers are wrong. Stronger matched results on the LipNet splits exist from before the target, and one of them is in the target's own reference [2] (Findings 1-2). SIFLip 0.79/6.23 is quoted correctly: the column is labelled CER, and arXiv v1 is 2025-06, so [concurrent] is right. LipFormer 1.45/9.64, Luo 9.59 (no adaptation) and Ai & Fang 1.1 (as tabulated in SIFLip) are quoted correctly and are prior.
- (2) M06 standard: confirmed. Sec. 3.2, 3.4 and 4.2 contain no attention computation. The abstract and keywords name only 3D CNN and (Bi)LSTM. The only place attention appears is the related-work entries [6] and [12].
- (3) M12 behind: defensible. The population has 26 of 29 earlier GRID decoders stating their split, and LipNet was read. Two locator and quote errors in that section need fixing (Findings 4-5).
- (4) The misattribution of reference [2] is real: the title belongs to Jeon, Elsharkawy and Kim, Sensors 22(1):72, and Crossref confirms it. But the Jeon numbers given in the review are the baseline row, not the proposed model (Finding 2).

## Findings

1. **major. The best prior GRID results named in the standing are not the best prior results.**
   - Text at fault: "the best earlier visual-only GRID word error rates were 1.45% on seen speakers [[2]] (1.1 is tabulated for a 2023 model [[3]]) and 9.59% on unseen speakers [[4]]". The same figures appear in verdict.json `standing.prior_best`, the M06 State of the art line and the M06 table cell.
   - Evidence: Jeon et al., Sensors 2022 (online 2021-12-23; wiki pmc-8747278-multicnn, Table 2, "Model-E Proposed architecture"). They report 1.011% WER on overlapped (seen) speakers and 5.059% WER on unseen speakers, with CER 1.004 and 2.853. The split is LipNet's: speakers 1, 2, 20 and 22 held out, 3,971 test videos, and 255 random sentences per speaker for overlapped. Margam et al. 2019 (arXiv 1906.12170, w-CTC, LipNet splits) report 1.3% seen and 8.6% unseen. Margam is already in this review's M12 population, but neither paper was used. Jeon's Table 2 also lists "3D-ResNet50-TCN-CTC [47]" (2021) at 1.1 seen and 6.2 unseen.
   - The text is also inconsistent with itself. It names 1.45 as the best seen-speaker figure while citing 1.1 for Ai & Fang.
   - Fix: prior best on seen speakers is 1.011% (Jeon et al. 2022, the target's own reference [2]; Ai & Fang's 1.1 is tabulated). Prior best on unseen speakers is 5.059% (Jeon et al.). Margam 1.3/8.6 may be added as supporting results. State that Jeon's result comes from one report with no repeated runs. "Best today" on unseen speakers then stays at the prior 5.059, because SIFLip's 6.23 is higher. Keep SIFLip as the best seen-speaker figure since (0.79, CER-labelled, [concurrent]). Update verdict.json `standing`, the position paragraph, M06 State of the art, the M06 table cell and the `sota` field in slots.json.

2. **major. Jeon et al. are reported by their re-implemented LipNet baseline, not their result.**
   - Text at fault: "the paper with that title is by Jeon et al. and reports 16.341% WER on unseen and 14.779% on overlapped speakers [[10]]". The same figures appear in notes.json ("Jeon et al. multi-CNN GRID: unseen 16.341% WER", "overlapped 14.779% WER").
   - Evidence: the source says "As mentioned earlier, LipNet is the baseline model in our study; therefore, we evaluated its performance … For the unseen-speaker category, 8.534% CER and 16.341% WER were achieved". The proposed Model-E gets 5.059% (unseen) and 1.011% (overlapped).
   - The misattribution point still stands. Neither 76.6% nor 23.4% appears in Jeon. But the review now understates the cited paper by an order of magnitude.
   - Fix: "…is by Jeon et al., whose proposed network reports 5.059% WER on unseen and 1.011% on overlapped speakers [[10]]; neither 76.6% nor 23.4% appears in it." Correct the notes.json entries the same way.

3. **minor. The calculated ratio no longer holds.**
   - Text at fault: "Read as a fraction, 0.0033 would be three to four times lower than the best earlier seen-speaker figures<!--calc-->".
   - Evidence: 1.45/0.33 = 4.4. Against the correct prior best, 1.011/0.33 ≈ 3.1.
   - Fix: "about three times lower than the best earlier seen-speaker figure (1.011%)<!--calc-->".

4. **minor. A Table 1 row is quoted that is not in Table 1.**
   - Text at fault: "Table 1 sets 87.65% top-1 against rows such as "3D-Conv + ResNet18 + KD" at 88.5% and 36.4 million parameters".
   - Evidence: Table 1 has nine rows: ours 87.65, MS-TCN 87.2, +RA 83.53, +ArcFace 86.7, ViT 86.8, ViViT 79.2, WideResNet18+Transformer 80.6, ViViT+RA 79.9, Vosk+MediaPipe 75.6. The KD row at 88.5%/36.4 M, the EfficientNetV2 row at 89.5% and the BiLSTM row at 83.0% appear only in the Sec. 4.2 prose. That prose also calls the table "Table 2", which does not exist.
   - Fix: "Sec. 4.2 sets 87.65% against '3D-Conv + ResNet18 + KD' at 88.5% and 36.4 million parameters, and Table 1 against MS-TCN rows (87.2%)…". The LRW attribution to [9] can stay.

5. **minor. A quotation is not exact.**
   - Text at fault: "GRID is described as clean data "with minimal background noise" (Sec. 4.1)".
   - Evidence: the source reads "with clean audio-visual data that includes minimal background noise".
   - Fix: quote "includes minimal background noise", or the full clause.

6. **minor. The novelty of M13 is understated in the review's favour.**
   - Text at fault: "a Flask application around the same model on GRID appeared three months earlier ([concurrent]) [[8]]".
   - Evidence: Cherif's PDF is a ResearchGate copy ("Conference Paper · November 2024", uploaded 23 November 2024). The OSF record is dated 2025-04-11, after the target. Cherif cites Shilaskar & Iramani, "CTC-CNN-Bidirectional LSTM based Lip Reading System", ESCI 2024 (March 2024), which is a prior 3D-CNN/BiLSTM/CTC GRID system.
   - Fix: give the date basis ("dated November 2024 on its first page; OSF posting April 2025"). Optionally name Shilaskar & Iramani 2024, through Cherif's citation, as an earlier instance of the same CTC-CNN-BiLSTM design. M13 stays standard.

7. **minor. The "best today" seen-speaker line mixes a CER-labelled figure with WER priors without saying so in the table.**
   - Text at fault: the M06 table cell "0.79 and 6.23 (column labelled CER) in 2025".
   - Evidence: SIFLip's GRID columns are headed CER, but its LipNet row (4.8) is LipNet's WER, and its text says "Word Error Rate (WER) (%) is used as the evaluation metric". The review's hedging is appropriate. Once Finding 1 is fixed, however, the unseen 6.23 must not be presented as better than the prior 5.059.
   - Fix: after Finding 1, write "seen 0.79 (column labelled CER, 2025 [concurrent]); unseen best remains 5.059 (2022)".

Checks that passed:
- Body length is about 6,980 characters from Verdict to Appendix, with citations counted as [n].
- No banned or pipeline words before the Appendix.
- `short` is free of slot codes.
- The M12 section undoes a named conclusion (the 0.0033 headline).
- State-of-the-art cells are "–" where no matched condition exists.
- All DOIs match their titles, venues, volumes and pages in Crossref: TCSVT.2023.3282224, TASLP.2023.3282109, ICASSP39728.2021.9415063, s22010072 and cseij.2025.15110. arXiv ids 2302.02141, 2310.05058, 2506.07572, 1611.01599, 1810.06178 and 2007.06504 match the wiki records.
- The quotes "videos with noisy backgrounds", "the evaluation was conducted across multiple epochs" and "competitive performance" are exact (the second differs only in capitalisation).
- 88.7 / 87.65 / 87, WER 0.0033, CER 0.0008, "34 speakers" and the "about 20 M parameters" figure all match the paper.
- The M06 count (33 of 35, with 3D-FPA and LipFormer as the front-end attention cases) agrees with the audit. MA-LipNet (front-end attention, GRID 1.09) is arXiv 2601.20881 and so later, and LinProVSR (GRID 0.99) is AAAI 2026, also later. Neither changes the prior count.

Count: 7 findings (2 major, 5 minor).
