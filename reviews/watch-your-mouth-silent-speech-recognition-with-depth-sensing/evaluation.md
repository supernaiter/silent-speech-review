Evaluator: a language model separate from the writer

# Evaluation: Watch Your Mouth (doi-10.1145-3613904.3642092)

Sources checked: the target text (sc_text.txt, author manuscript, SHA-256 matches the manifest), the released `train_sentences.py` (fetched from raw.githubusercontent.com, SHA-256 45f0a2d3…74fbc, the same file as in notes.json), the Galatas 2012, Freitas 2014 and Pouthier 2023 texts and the Ferreira 2022 radar text in the collection, both topic audits, Crossref records for all DOIs, and publisher or index pages for the outside works named below.

Things that check out: every number in the body matches the paper (8.06/29.14 WER, 4.13/18.28 CER, 13.02/7.95, 36.62, 90.49, 24.43, 2.2 words/s, 2 of 5 folds, the Sec. 7.4 quote, Sec. 2.2 naming Lip-Interact as closest). The code citation at lines 172 and 212 is correct. All 9 DOIs match their titles, venues and years. The concurrent and prior labels are correct: Lee 2024-03 is within six months of 2024-05, and MAVD 2023-06 is prior. The body is 6,272 characters. No banned words appear before the Appendix, and `short` has no slot codes.

## Findings

1. **Major: the standing basis misstates the metric, so "first of its kind" with prior_best null is not justified.**
   Text: verdict.json `standing.basis`: "20.72% word accuracy on connected digits … a different task and metric, so no earlier value is comparable"; `at_publication: "first of its kind"`.
   Evidence: Galatas 2012 reports HTK word recognition accuracy with a free grammar on connected-digit sequences: 11-word vocabulary, 14 speakers, a multi-speaker split (Sec. 3 to 4, Table 1). HTK word accuracy is 100 minus WER, so the metric is the same. The depth-only stream gives about 79.28% WER<!--calc-->. Continuous word-sequence recognition from depth alone therefore existed at publication, and only the grammar differs: 11 digits against 40 words in eight fixed slots, which is a GRID-style slot grammar much like a digit string.
   Fix: set `at_publication` to "new best". The task is continuous word-sequence recognition from depth alone, with `prior_best` = Galatas 2012, 20.72% word accuracy (about 79.28% WER). Name the differences: vocabulary 11 against 40, voiced multi-speaker digits against the target's unstated speaking mode, a 2/3-1/3 split against 5-fold within-user. If "first of its kind" is kept, limit the task explicitly to multi-word sentences and delete "a different … metric".

2. **Major: M05 "ahead as a first demonstration" conflicts with the review's own priority finding.**
   Text: "Sub-10% sentence WER for ten participants is therefore a first demonstration, so ahead." The Verdict also says "The sensor setup (M05) is ahead as a first demonstration".
   Evidence: Rule (c) needs a capability that no prior system showed at any accuracy. Depth-only continuous recognition was shown by Galatas 2012 at 20.72% word accuracy, and depth-only silent isolated words by Freitas 2014 at 70.6% error. The review itself calls the authors' priority claim wrong because of these works. What is new is the accuracy level at this vocabulary, which is rule (b)/(c): "first made to work for this task at this scale". The review also never states the form of repetition behind `ahead`. That repetition is 10 participants with 5 folds and per-participant error bars (Fig. 5, Fig. 6).
   Fix: change the wording to "ahead: the first depth-only continuous recogniser at usable accuracy (8.06% against about 79% WER for the best earlier depth-only sequence result)". State the repetition, and keep the priority criticism. These two positions agree only if both are spelled out.

3. **Major: the M05 limit sentence is contradicted by the paper's held-out placement test.**
   Text: "so the lead at all three locations shows robustness to placements seen in training, not transfer to a new one". "What the field needs next" also asks for "a held-out placement".
   Evidence: Sec. 7.2 trains on the three placements and tests a new Handheld placement: 7.25% WER and 4.17% CER within-user cross-location, and 28.00% WER cross-user cross-location. notes.json entry t45 records this, but the review does not use it.
   Fix: credit Sec. 7.2, then state its real limits: one participant (P1), 50 sentences, no RGB arm on the held-out placement. Rephrase the need as "held-out placements for all participants, with the RGB baseline".

4. **Major: the M06 counterexample search is incomplete, and "and none later" is false.**
   Text: "None of the 9 earlier systems, and none later, models point-cloud sequences (Appendix)", followed by "Ahead by design".
   Evidence:
   - **Prior work.** Pouthier et al., Interspeech 2023-08, models sequences of 3D facial point clouds (478 landmarks with estimated depth) using a spatio-temporal graph network on LRW and reaches 62.7%. It cites Sheng et al. with "Point cloud" input at 60.7% (Table 2). The candidate list contains it (interspeech-2023-969-pov), but it was excluded only because the points come from RGB landmarks. Point-cloud-sequence lip reading therefore predates the target. The novel part is applying such a network to dense point clouds measured by a depth sensor.
   - **Later work.** Shimizu et al., "Identification of Lip Shape during Japanese Pronunciation Using Deep Learning in Point Cloud Video", ISPRS Archives XLVIII-2/W8-2024, 419-424 (Dec 2024), runs P4Transformer on depth point-cloud video and reports vowels 96.0% and consonants 33.2%. This is a [later] depth point-cloud sequence network.
   - **Credit.** The point 4D convolution and the transformer are taken from Fan et al. [12, 13] (Sec. 4.3.3), and the review should say so.
   - **Radar.** No radar counterexample: Ferreira 2022 (FMCW radar) builds velocity-dispersion images from radar point clouds and uses classical classifiers.
   Fix: limit the design claim to "dense point clouds measured by a depth sensor". Name Pouthier 2023 as the closest prior with that boundary. Add Shimizu 2024 as [later], and delete "and none later" from the body, the Appendix and the audit `state_of_the_art`. `ahead` can stay under rule (a) only with that narrower definition stated.

5. **Minor: the 9-system depth population is incomplete.**
   Text: "9 unique prior systems included"; "8 of the 9 earlier depth-input recognisers …"; "none of the 9 earlier depth-input systems is cited".
   Evidence: at least three earlier depth-input recognisers are missing:
   - Rekik, Ben-Hamadou, Mahdi, "A New Visual Speech Recognition Approach for RGB-D Cameras", ICIAR 2014, doi:10.1007/978-3-319-11755-3_3. This is the MIRACL-VC1 RGB-D words-and-phrases corpus and system.
   - Rekik, Ben-Hamadou, Mahdi, "An adaptive approach for lip-reading using image and depth data", Multimedia Tools and Applications 75(14):8609-8636, 2016, doi:10.1007/s11042-015-2774-3. It reports up to 96% on MIRACL-VC1.
   - Wang, Zhang, Honda, Wei, Dang, "Audio-visual speech recognition integrating 3D lip information obtained from the Kinect", Multimedia Systems 22:315-323, 2016, doi:10.1007/s00530-015-0499-9. It uses Kinect 3D lip features with a two-stream HMM.

   All three are fused, closed-set or HMM designs, so no verdict changes. The counts do change, to at least 11 fused out of at least 12, and so does the "none … cited" count.
   Fix: add them to the population, citing them through the works that reference them, and update the denominators. Alternatively, state that the population covers only the searched collection.

6. **Minor: an uncorrected WER is available in the paper.**
   Text: "all rates follow spelling correction (Sec. 6.1)"; Question 4, "What is the WER before spelling correction?"
   Evidence: Sec. 6.2.3 gives word-level SCTK error types on the raw within-user outputs: substitution 10.7%, deletion 0.7%, insertion 0.2%. These shares match the stated 92.2/6.0/1.7%, so the raw within-user WER is about 11.6%<!--calc-->, against 8.06% after correction.
   Fix: state that the raw within-user WER is about 11.6%. Narrow Question 4 to the cross-user rates and the VideoVSR rates before correction.

7. **Minor: the code shows more than the review reports.**
   Text: "Reported epoch … keeps the lowest WER (lines 172 and 212 …)".
   Evidence: in `train_sentences.py` the raw CER, raw WER, corrected CER and corrected WER minima are each tracked independently over epochs on the test file (lines 168-189). The reported CER and WER can therefore come from different epochs. Line 27 also adds "upcoming", a word from the target corpus (Table 1), to the TextBlob spelling dictionary with weight 100000, so the correction step is tuned to the corpus. The default is 300 epochs (line 240), against the "250 max epochs" in Sec. 6.2.1.
   Fix: add the separate minima and the corpus-tuned spelling dictionary to the "Reported epoch" bullet and to Question 3. Tie the point to a named conclusion: the 8.06% headline and the 4.96-point lead, where VideoVSR's selection is unknown.

8. **Minor: the MAVD comparison omits audio.**
   Text: "depth added to RGB moved Mandarin character error only from 8.96% to 8.78% [6]".
   Evidence: these are audio-visual rows in Table 4 of MAVD (RGB+audio against RGB+depth+audio), so audio is present.
   Fix: change it to "in audio-visual recognition, adding depth to RGB moved CER from 8.96% to 8.78%".

9. **Minor: the ablation's reference row is not matched.**
   Text: "The ablation (Table 3; …) uses 2 of 5 folds (Sec. 7.1)".
   Evidence: Table 3's first row repeats the 5-fold full-model 8.06%/4.13%, but the ablated rows come from 2 folds. The full model was not re-run on the same 2 folds.
   Fix: add that the full-model reference in Table 3 comes from a different fold set.

10. **Minor: the state-of-the-art cells reuse the target's own value.**
    Text: the M06 row cell "8.06% WER, depth-only sentences [[1]]", and the same value in M05.
    Evidence: the M06 cell is the system-level headline, not a result specific to the processing step. Citing the target itself as state of the art is a known error pattern. Given finding 4, it is not the only point-cloud-sequence result.
    Fix: set M06 `sota` to "–", or to a result on the M06 step itself. Keep M05 only if finding 1 is resolved as "new best" with the prior named in the basis.

Count: 10 findings (4 major, 6 minor).

Sources: [Wang et al. 2016, Multimedia Systems](https://unpaywall.org/10.1007%2Fs00530-015-0499-9); [Rekik et al. 2016, MTAP](https://link.springer.com/10.1007/s11042-015-2774-3); [Rekik et al. ICIAR 2014](https://unpaywall.org/10.1007%2F978-3-319-11755-3_3); [Shimizu et al. 2024, ISPRS Archives](https://isprs-archives.copernicus.org/articles/XLVIII-2-W8-2024/419/2024/).
