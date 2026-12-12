Evaluator: a language model separate from the writer

# Evaluation: Liu, Ling, Dai, Interspeech 2016 (isca-liu16g_interspeech)

Checked against: the target text (wiki papers/isca-liu16g_interspeech/source/text.txt, the ISCA 2016 version, pp. 1502-1506); Taguchi & Kaburagi 2018 and Wu et al. 2022 (wiki text); Liu et al. 2024 DDSP articulatory vocoder (wiki arxiv-2409.02451); Guenther et al. 2009 (wiki ledger); Aryal & Gutierrez-Osuna 2016 (wiki text); Kello & Plaut 2004 JASA and Stone, Schmidt & Birkholz ICASSP 2020 (author PDFs); Crossref records for every DOI in the reference list. check_review.py: 0 FAIL, 1 WARN (read budget), body 6,842 characters.

What holds:
- Version: the wiki text is the target article. The DOI 10.21437/Interspeech.2016-715 is correct (Crossref: same title, pp. 1502-1506, first author Liu). The stamp printed in the PDF, "Interspeech.2016-7151502", is that DOI with the first page number run on, so the correction is right.
- Every number checked matches the paper: Table 1 (3.61/3.43/3.09 dB), Table 2 (p < 0.001 in every pair), Tables 3-5, Table 6 (34.12 vs 40.22, p = 0.0735, 30 listeners; 77.27 vs 13.79), and the 100/13/20 split of 1263 utterances. The marked arithmetic is correct: 9.9% for the MCD gain, 8.5% for power, 14.9% for voicing, 7.1% and 0.7% for F0, and 1208/100 ≈ 12.
- The Taguchi figures (10.49 Hz, 10.32%, 4.801 dB, a 1208/63/65 split) and the remark that the authors call the target's MCD "different from the standard procedure" both match the Taguchi text. "Its authors concede the gain may come from their larger training set" is a fair paraphrase of their two-reasons passage.
- The other 20 DOIs resolve to the titles given. Venues and years are right.
- No counterexample to "first recurrent neural mapping" was found. Before 2016-03, every neural articulatory-to-acoustic decoder I could find is feed-forward. Kello & Plaut 2004 uses one hidden layer of 100 units on 64 ms windows. Aryal 2016 and Bocquelet 2014/2015 are DNNs. The only recurrent EMG work in the window is Janke's dissertation (2016, concurrent), which has LSTM spectral and EMG-to-F0 mappings, and the review labels it correctly.

## Findings

1. **major. M06's usual-approach count misclassifies the sequence-model priors, and the "recurrent" claim is broader than the evidence.**
   - Text at fault: "of 32 earlier decoders ..., 31 use a frame-wise or fixed-window mapping and none a recurrent one" (M06 section, Verdict, table cell "Frame-wise or windowed, of 32 prior (31)").
   - Evidence:
     - The 31 include HMM-based conversions: Hueber et al. 2012 (phone-based trajectory HMM, doi-10.21437-interspeech.2012-225) and Hueber & Bailly 2016 (full-covariance HMM, doi-10.1016-j.csl.2015.09.008). The review itself cites [5] as "GMM or HMM mapping" and still counts it as frame-wise.
     - The 31 also include Guenther et al. 2009 (doi-10.1371-journal.pone.0008218). The wiki ledger for that paper records "spike sorting -> Kalman decode -> F1/F2". A Kalman filter is a recursive state-space decoder, so its state carries the history of the signal.
     - Toda 2008 uses MLE trajectory generation over the whole utterance.
     - None of these is frame-wise. Some of them are recurrent in time.
   - Fix:
     - Narrow the claim to "no recurrent neural network (RNN/LSTM)".
     - Recount the 32 into frame-wise or windowed regression, HMM or trajectory sequence models, and Kalman state-space, and give each count.
     - Keep "ahead by design" only for the learned recurrent network.
     - State the form of repetition that supports it for a one-speaker study: the same ordering across four output streams plus listener tests.

2. **major. M08 "ahead" uses a sensor-specific boundary and rests on a component the review itself shows is weak and confounded.**
   - Text at fault: "none predicts F0 from EMA or feeds predicted spectra into the excitation predictor (M08, Appendix)"; "Verdict: ahead by design (Appendix)"; short: "First ... mapping with excitation predicted from EMA".
   - Evidence:
     - The review compares components across all signals. Across signals, F0 and voicing prediction from an articulatory signal already existed in Nakamura et al. 2011 (EMG-to-F0, [14], prior), and voicing prediction in Hueber et al. 2011 [5].
     - "From EMA" is therefore a sensor boundary, which the method rules out as the comparison unit.
     - What is left is the cascade. The review itself shows the cascade gives under 1% for the LSTM's F0, that it is confounded with the LSTM context imported into the DNN, and that it was shown once on one speaker and one split.
     - Writer lesson: "A novel component shown once is 'standard'."
   - Fix: choose one.
     - (a) Downgrade M08 to standard, citing Nakamura 2011 as the prior for F0 from articulation and the confounded, non-repeated cascade gain.
     - (b) Restate "ahead" as a first demonstration: the first decoder to predict the full excitation set (power, voicing and F0) from articulation alone and score the result with listeners against recorded excitation. Before doing so, check that Nakamura 2011 did not resynthesize waveforms with its predicted F0.
     - Either way, drop "from EMA" as the basis and update the Verdict and short.

3. **minor. "F0 prediction then spread to EMG [15]" reverses the chronology.**
   - The review's own prior [14] (2011) already predicted F0 from EMG.
   - Fix: "F0 prediction from EMG, already shown in 2011 [14], moved to neural mappings [15]".

4. **minor. The today comparison omits conditions besides training size.**
   - Text at fault: Verdict sentence 1 and the M08 SOTA cell ("10.49 Hz, 10.32%, MNGU0, 1208 sentences").
   - Evidence: Taguchi differs from the target in four ways.
     - Test set: 65 utterances, against the target's 20.
     - Vocoder and F0 extractor: WORLD, against STRAIGHT.
     - Network: bidirectional, so non-causal, against the target's unidirectional LSTM.
     - Training data: 1208 sentences, against 100.
   - Fix: name all four differences in the cell and the Verdict, e.g. "BLSTM, 1208 training / 65 test sentences, WORLD".

5. **minor. Later EMA-to-F0 results on MNGU0 are missing from the M08 SOTA discussion.**
   - Evidence:
     - Stone, Schmidt & Birkholz, ICASSP 2020, pp. 7329-7333: F0 RMSE 10.3 Hz (kernel ridge regression, 50 ms look-ahead) and 10.4 Hz (no look-ahead) on MNGU0. They used their own 80/20 random split, not the standard one.
     - The same paper reports Zhao et al. (ISSP 2017) at 12.6 Hz with an LSTM on MNGU0, and Cao et al. (Interspeech 2018) at 10.162 Hz.
     - Taguchi 2018 remains the right anchor for the standard split, but the review should say why the numerically lower 10.3 Hz is not comparable (different split, different F0 extractor).
   - Fix: add one clause to the M08 state-of-the-art line, labelled [later].

6. **minor. The M06 state-of-the-art line is not the best now, and its scorer is not named.**
   - Text at fault: "18.5% listener word error for EMA-to-speech on MNGU0 (2022) [later] [9]".
   - Evidence:
     - Liu et al. 2024 (DDSP articulatory vocoder, arXiv 2409.02451, wiki) reports 6.67% WER with Whisper-Large on MNGU0, against 6.59% for ground truth, from EMA, F0 and loudness.
     - Re-scored with the same recogniser in that paper, Wu 2022's model (HiFi-CAR) gets 8.31%.
     - Wu 2022 also reports MCD 4.75-4.81 dB on the standard MNGU0 split.
     - The paper itself reports neither WER nor that split, so the cell compares across metrics.
   - Fix: name the scorer (listener vs automatic). Add the 2024 result as [later]. Either mark the cell "–" with the 2022/2024 results moved to the text, or state plainly that no shared metric exists.

7. **minor. The population misses known priors.**
   - Kello & Plaut 2004 (JASA 116:2354-2364): EMA+EPG+laryngograph to acoustics with a feed-forward network on MOCHA. Taguchi [2] cites it as ref. 3, and Ephrat 2017 cites it too. Its laryngograph input is another source of excitation that the M08 categories lack.
   - Janke, Wand, Nakamura & Schultz, ICASSP 2012 (doi:10.1109/ICASSP.2012.6287892): GMM EMG-to-speech with whispered targets.
   - Neither changes a verdict, but the Appendix says the population is complete for cited decoders and versions.
   - Fix: include both (frame-wise; excitation from a laryngeal sensor / noise) and update 32 to 34 throughout.

8. **minor. M08's "usual approach" is a plurality, not a usual design.**
   - Text at fault: "F0 copied from the recording, of 32 prior (10)".
   - Evidence: 10 of 32 studies, with 8 "not stated or spectrum only".
   - Fix: write "most common of 32 (10; 8 unstated)", or name the usual approach as "no F0 prediction (30 of 32)", which is the contrast that matters.

9. **minor. An author's own statement is presented as the review's finding.**
   - Text at fault: "The cascade is the weaker contribution: it helps the frame-wise network most ..." (Verdict, M08).
   - Evidence: Sec. 4.3 says "DNNs benefited more from the cascaded prediction than LSTM-RNNs for predicting either U/V flags or F0s."
   - Fix: credit the authors (Sec. 4.3). Keep as the review's own point only the confound: the cascaded spectra come from the LSTM.

10. **minor. References [10] and [11] lack page ranges.**
    - Crossref gives 2192-2196 for Zhu et al. 2015 and 867-870 for Uria et al. 2012.
    - Fix: add them.

Count: 10 findings (2 major, 8 minor).
