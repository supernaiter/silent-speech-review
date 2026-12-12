Evaluator: a language model separate from the writer

# Evaluation: Galatas, Potamianos, Makedon, EUSIPCO 2012 (doi:10.5281/zenodo.43183)

Checked against the target text and Fig. 3 (PDF page 4, viewed), and the source texts of Chetty 2008, Goecke 2005, Göcke 2008, Tamura 2017, Freitas 2014, MAVD 2023, Watch Your Mouth 2024 and the BAVCD corpus paper (AVSP 2011). DOIs checked against Crossref and Zenodo. I also searched outside the collection for active-sensor (Kinect, time-of-flight, structured-light, laser) speech recognisers dated before 2012-02.

## Points the caller asked about

- **(1) M05 "ahead by design".** The verdict holds. I found no speech recogniser before 2012 that took depth from an active sensor (time-of-flight, structured light or laser). The Kinect work by Freitas et al. dates from 2013-2014 and McKay et al. from 2013, so both are later. The same group's PETRA 2012 paper (2012-06-06) is [concurrent] and cannot take `ahead` away. The corpus paper the review cites as [8] supports the verdict directly ("No other such database that uses the structured light technique exists for AVASR"). The review could cite this sentence beside the in-collection count of 3, which is small. See finding 4 for how the "first" wording should handle PETRA.
- **(2) Chetty 2008 contradicts "first such effort".** The contradiction is correct. Chetty and Wagner fused MFCC with lip-motion features from intensity images and from depth images of the stereo AVOZES corpus for digit recognition (Sec. 2, Table 1). The supporting numbers need tightening (finding 5).
- **(3) Figures.** 20.72%, 43.60%, 44.39% and 41.29% match Table 1. 0.79 points and 1.8% relative are correct. "Less than half" is correct (0.475). The ~1,400 test digits come from about 4.5k English digits × 14/15 × 1/3, and the SE of 1.33 points is correct as arithmetic. All of these carry `<!--calc-->`. The statistical inference built on the SE is wrong (finding 2). The Fig. 3 readings (about 1 point at -5 and -10 dB; feature fusion about 78% against about 88% at 10 dB) match the plot.
- **(4) Standing.** "No other work reports on the authors' corpus" is false (finding 1). The Tamura 2017 line lacks conditions that decide the comparison (finding 3).

## Findings

1. **Major. Standing: the claim that no other work uses the corpus.**
   - Text: Verdict, "The results have no shared yardstick, as no other work reports on the authors' corpus". `verdict.json` standing.today: "No later result on this corpus".
   - Evidence: the same authors published two more Kinect-depth recognition papers. The first is the PETRA 2012 paper, "Audio-visual speech recognition using depth information from the Kinect in noisy video conditions" (doi:10.1145/2413097.2413100, 2012-06-06, [concurrent]). The review's own Appendix lists it as "Kinect depth with audio and video under video noise". The second is "Robust Multi-Modal Speech Recognition in Two Languages Utilizing Video and Distance Information from the Kinect" (HCI International 2013, LNCS 8007, doi:10.1007/978-3-642-39330-3_5, 2013-07-21, [later]). Its two languages and Kinect depth point to the bilingual BAVCD corpus. So the corpus does have results from other papers, all from the same group.
   - Fix: replace the phrase with "only the same group's papers report on this corpus [concurrent PETRA 2012; later HCII 2013]". Put the HCII 2013 English digit result, if it can be obtained, into standing.today. If it cannot, say that later results on the corpus come only from the authors. Add HCII 2013 to the references as [later].

2. **Major. The standard-error argument does not show the gain is inside the noise.**
   - Text: "With roughly 1,400 test digits, one standard error is about 1.3 points<!--calc-->, so the gain is inside the noise of one random split with seen speakers (§4)". Also "the 3.1-point lead ... exceeds two standard errors<!--calc-->".
   - Evidence: 1.33 points is the binomial SE of a single accuracy near 44% on about 1,400 tokens. Video and video+depth are scored on the same test digits, and decision fusion shares the video stream. The relevant uncertainty is therefore that of a paired difference (McNemar-type), which can be well below 1.3 points when errors are correlated. Word accuracy also counts insertions, so it is not a plain binomial proportion. The calculation cannot show that the 0.79-point gain is noise, and the same flaw affects the "two standard errors" sentence. This sentence carries the Verdict's last claim ("not established").
   - Fix: "No test is run; the 0.79-point gain, on one random split of seen speakers, is smaller than the binomial standard error of one accuracy (about 1.3 points<!--calc-->), and a paired test over the same test digits is needed to tell whether it is real." Apply the same wording to the two-stream lead. Make the token derivation visible (about 4.5k English digits, 14 of 15 speakers, one third tested).

3. **Minor. The Tamura 2017 comparison omits conditions that decide it.**
   - Text: Verdict, "the nearest later optical-plus-depth digit result, 40.73%, is speaker-independent with per-speaker tuned weights". standing.today has the same wording.
   - Evidence: Tamura et al. used a different corpus (Japanese digits, 10 speakers, leave-one-speaker-out, Kinect v2). Their "Stream weight factors were manually set for each speaker and condition so that the highest accuracy could be obtained" (Sec. 3.2), which is tuning on the test data. Without the language and corpus, a reader may take 40.73% against 44.39% as a ranking. The standing field also reads "first of its kind" while the Verdict says "no shared yardstick". These are two different standing categories.
   - Fix: add "Japanese digits, another corpus, weights tuned on the test speaker". Pick one standing category, `first of its kind`, and keep the Verdict wording consistent with it.

4. **Minor. "First" wording leaves out the concurrent PETRA paper.**
   - Text: `short`, "First audio-visual recogniser fed by an active depth sensor".
   - Evidence: PETRA 2012 (2012-06-06) is by the same authors and reports Kinect-depth audio-visual recognition about 2.5 months before EUSIPCO (2012-08-27). Under the rules this is [concurrent] and does not remove `ahead`. The reader of `short` should still know that the first public report is a sibling paper.
   - Fix: "First audio-visual recogniser fed by an active depth sensor, with the same group's concurrent PETRA 2012 paper; ...". Keep it within 200 characters.

5. **Minor. The Chetty 2008 numbers and task are stated loosely.**
   - Text: "with intensity and depth lip-motion features for digits, 75-95% per digit against 69-88% for audio alone [3]".
   - Evidence: 69-88% is the authors' prose. Their Table 1 gives audio-only 90% for digit 6, so the range is 69-90%. The three-stream fusion is below audio for digits 5, 8 and 9 (75 vs 80, 76 vs 81, 78 vs 80), and the authors call fusion for those digits "catastrophic" (Sec. 4.1). The task was manually segmented, isolated-digit identification with 10 training and 10 different test speakers. It was not connected digits. The contradiction of "first such effort" still holds.
   - Fix: "for isolated, manually segmented digits, 75-95% per digit against 69-90% for audio alone (Table 1)". Optionally add that the fusion fell below audio for three digits.

6. **Minor. The strongest in-paper evidence against the §5 claim is missing.**
   - Text: the "Depth information does improve accuracy..." bullet cites only -5 and -10 dB.
   - Evidence: in Fig. 3, at 5 dB, audio-visual-depth decision fusion (about 74%) lies below audio-visual decision fusion (about 75%). At 10 dB the two are level (about 88%). So depth gives no gain over audio-visual at the two cleanest SNRs and a slight loss at 5 dB. This contradicts "improved ASR performance over ... traditional audio-visual systems" (§5), which is stated without qualification.
   - Fix: add one clause: "and at 5 dB it sits about 1 point below audio-visual fusion (Fig. 3)".

7. **Minor. The M13 cell is inconsistent.**
   - Text: M13 "Not stated", verdict not_applicable.
   - Evidence: the device is a commodity consumer sensor, the Microsoft Kinect (§2), which is a point in the paper's favour. "Not stated" goes with `not_reported`, not with `not_applicable`.
   - Fix: "Commodity Kinect; cost and latency not stated" with `not_reported`, or keep `not_applicable` with "Offline laboratory study".

8. **Minor. Process note in JSON.**
   - Text: `<slug>.json` / `extra.json` verification_status, "Fig. 3 values in the review are read from the plotted curves and stated as approximate."
   - Evidence: the published JSON describes the reviewer's own reading process.
   - Fix: delete the entry. The body already says "about".

9. **Minor. The M05 absence claim cites only three in-collection priors.**
   - Text: "None of the 3 earlier depth-input recognisers used an active sensor (Appendix)".
   - Evidence: the claim is correct as far as I can find (point 1 above). With a population of three, it would be stronger with the corpus paper's own statement that no structured-light AVASR database existed [8]. WAPUSK20 recognisers (stereo) and the multi-camera AV@CAR, both excluded from the count, would add stereo or multi-view designs, not active ones.
   - Fix: append "and the authors' own corpus paper reports no earlier structured-light AVASR corpus [8]".

## Checked with no problem found

- The Göcke 2008 averages (3D stereo 30.00% against the best 2D tracker at 18.33% WER, Table 1).
- Freitas 2014 depth at 70.6% (SVM), the worst of four modalities in the authors' own words.
- MAVD 8.96% → 8.78% CER, 2% relative.
- Watch Your Mouth 8.06% WER within user.
- The corpus paper [8] recognises from colour video only.
- 14 of 15 speakers used; babble noise; stream exponents and LDA sizes without stated selection data.
- DOIs for refs 1, 3, 6, 7, 9, 10 and 11 match their titles and years. Prior, [concurrent] and [later] labels are right.
- No banned or pipeline vocabulary before the Appendix. `short` has no slot codes. The body is within the limit after link compression.

Findings: 9 (2 major, 7 minor).
