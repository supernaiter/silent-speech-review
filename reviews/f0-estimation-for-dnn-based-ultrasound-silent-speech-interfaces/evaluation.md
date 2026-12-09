# Evaluator: a language model separate from the writer

Review: f0-estimation-for-dnn-based-ultrasound-silent-speech-interfaces (Grósz et al., ICASSP 2018). Date: 2026-12-09.
Sources checked: target author manuscript (author_manuscript_text.txt), Janke 2016 thesis text (wiki folder doi-10.1109-taslp-2017-2738568), Gilbert 2017, Gonzalez 2017, Liu 2016, Hueber 2011, Li 2025, Csapó 2019 (isca-csapo19_interspeech), Taguchi 2018, Otani 2023, Le Cornu & Milner 2015 and 2017; the M08 topic audit against silent-speech-review origin/main (8d75bb2); DOIs looked up in the DOI registries.

Totals: 2 high, 6 medium, 8 low.

## High

### H1. The "common belief" overreach rests on a misreading of Sec. 1 and contradicts the review's own counts
- Location: Verdict, sentence 3; "Where the claims outrun the evidence", bullet 1; Questions, item 5; `short` ("predicting F0 was not new").
- Evidence: Sec. 1 lists [3, 4, 5, 8, 9] as direct-synthesis systems and says "Most of these approaches focus on predicting just the spectral features". It does not call [9] spectral-only, and the statement holds: of the five, only [9] predicted F0. The paper also says "Only a few studies attempted to predict the voicing feature and the F0 curve" and cites Nakamura [10], Hueber [3], Liu [15] and Zhao [16], so it does not "ignore" earlier F0 prediction. The review's own Appendix supports the paper's "most authors" sentence: 35 of 40 earlier decoders did not predict F0, and 23 of 40 used exactly the paper's three options (original 12, constant or artificial 6, noise 5)<!--calc-->. The narrow claim in Sec. 1, "deep learning experiments for estimating the F0 curve from tongue ultrasound images alone are still lacking", is what the review's own absence finding confirms.
- Fix: keep the position but make it accurate. The abstract's "Contrary to the common belief that F0 is unpredictable" presents as new what five earlier systems had shown. The F0 paragraph of Sec. 1 leaves out that its own ref. [9] had already predicted log F0 and voicing with recurrent networks, and it does not cite Gilbert 2017 [6] or Janke 2016 [2]. Then credit the authors with the narrow ultrasound claim, which is accurate. Delete "listed in Sec. 1 with spectral-only systems" and "ignore 5 of 40". Reword Question 5 to ask why [9] is missing from the F0 related-work paragraph.

### H2. The "today" and state-of-the-art lines name a result that is below the target on one of its two headline metrics, and they miss the group's own multi-speaker follow-up
- Location: Verdict, sentence 1 ("today ... 0.77"); M08 **State of the art**; the 13-components table M08 SOTA cell; verdict.json/extra.json `standing.today`; slots.json M08 `sota`.
- Evidence: Li 2025 (Sec. IV-B, Table IV) gives F0 CORR 0.77 and F0 V/U 0.82. Both are computed after DTW between reconstructed and original waveforms of a tonal-language speaker with 1,240 sentences. The 0.82 voicing figure is below the target's 87.2%, so it is not the best voicing result today, and the DTW waveform protocol does not match the target's frame-level parameter scoring. The review does say "higher on voicing", but it still labels Li 2025 the state of the art. The most like-for-like later evidence is absent: Csapó et al. 2019 (Interspeech 2019, doi:10.21437/Interspeech.2019-2046, [later], same group, same ultrasound setup, four speakers) reports V/UV accuracy of 74.84–81.84%, average 78.84% (Table 1). The authors add that "in [11] we achieved accuracies of 86–88%, but that study used only one speaker (with roughly twice as large training data as here)". This directly supports the review's single-speaker caveat, and it is the authors' own statement.
- Fix: say that the "today" line covers tongue ultrasound only and is not like-for-like (DTW, waveform output, Mandarin). Name Li 2025 for correlation only. Add Csapó 2019 [later] in the M08 section and in the standing `basis`: with four speakers the same group's voicing accuracy fell to 79% on average. That evidence beats the woman-to-men gap in Gilbert 2017 as support for "level with the best" (see L4). If the declared setting stays cross-signal, check whether a later result in that setting beats 87.2% voicing. Otani 2023 rtMRI reports 3.6% V/UV error over speech segments, but rtMRI images the larynx, so decide and state whether it falls inside the "do not measure the larynx" boundary.

## Medium

### M1. The best earlier EMG mean correlation is 0.691, not 0.68
- Location: Verdict, sentence 1; M08, paragraph 3; verdict.json/extra.json `standing.prior_best`.
- Evidence: Janke 2016 thesis, Table 8.4 (comparative summary) gives EMG-to-Speech LSTM U/V 80.8, r 0.691, and DNN U/V 81.0, r 0.680. Fig. 8.12 (multitask LSTM) gives mean 0.691, best session 0.726. The quoted 0.68 and 80.96% (Fig. 8.8, DNN with ICA) are correct for the DNN but are not the best earlier mean.
- Fix: write "0.69 mean correlation (LSTM; 0.727 best session, DNN) and 81% voicing accuracy [2]". "Level with the best" still holds.

### M2. The "do not measure the larynx" boundary hides higher earlier results reported in the review's own comparator
- Location: Verdict, sentence 1; standing `task`/`basis`; Appendix inclusion rule.
- Evidence: Janke 2016, Sec. 3.3.1 and Sec. 6.3, cites neck-muscle EMG-to-F0 work (Ahmadi et al. 2014: "a correlation coefficient of 0.87 and a voiced/unvoiced accuracy of 87 %"), whisper-to-F0 (Tran et al. 2008: 93.2% V/U, r 0.499) and NAM with body-transmitted whisper (Nakagiri et al. 2006: r 0.62). Excluding laryngeal EMG and acoustic input is a defensible boundary, but a reader of "level with the best" will not know these results exist.
- Fix: add one clause to the standing `basis` and to the Appendix inclusion rule. Neck-muscle EMG, which records laryngeal muscles, reached r 0.87 and 87% voicing (Ahmadi 2014, as reported in [2] Sec. 3.3.1) and is excluded because it measures the larynx. Whisper and NAM inputs are excluded as acoustic.

### M3. Hueber 2011 used ultrasound plus lip video, and it is the most like-for-like voicing prior
- Location: M08, paragraph 3 ("On ultrasound, Hueber et al. ..."); standing `prior_best`.
- Evidence: Hueber 2011, Sec. 2 and Sec. 5: "ultrasound transducer placed beneath the chin and a video camera in front of the lips". The voicing classifier is a feed-forward ANN with 10 hidden neurons, accuracy 0.82, with "A constant pitch". The audit itself records the study as "ultrasound + lip video". For voicing it is the only same-modality prior (0.82 against 0.872). The standing names Gonzalez and Janke but not Hueber. Nakamura 2011 (84% V/U, r 0.5, as reported in the target's Sec. 1) is also missing from `prior_best`.
- Fix: write "On ultrasound with lip video, Hueber et al. ...". Add Hueber 2011 (0.82 voicing) and Nakamura 2011 (0.5 / 84%, as reported by the target) to `prior_best`. Optional: the target calls Hueber's 10-neuron ANN a "feed-forward deep neural network" (Sec. 1), a small misattribution worth one clause.

### M4. The listening-test critique leaves out that the same test separated constant F0, and the EMG comparison used a weaker F0 model
- Location: Verdict, sentence 4; "Where the claims outrun the evidence", bullet 3; `short` ("predicted spectra mask ...").
- Evidence: Sec. 3.2.1 says "the F0-const model ranked significantly lower than F0-DNN and F0-orig" (Fig. 3: 20.75 against 34.23 and 36.01). The predicted spectra therefore did not mask F0 differences altogether. They compress the range, which leaves a DNN-against-original gap of 1.78 points<!--calc--> with no power to resolve it. In Janke 2016 (Sec. 6.3), the 28 against 41 test used the GMM Gaussian-mapping F0 (mean r 0.61, best session 0.65), not the 0.68 DNN. "Resynth" there is the vocoded reference with original MFCCs and original F0.
- Fix: say that the test separated constant F0 but leaves a 1.8-point DNN-to-original gap on a scale compressed to 20–36, so "could not differentiate" means the test lacked power, not that the two are equivalent. Add "(GMM-mapped F0, mean r 0.61)" to the Janke 28-against-41 clause. Soften "mask" in `short`, for example to "predicted spectra compress the listening test".

### M5. Appendix population units are mixed, and one merge joins two different papers
- Location: Appendix ("206 candidates decided, 40 prior studies (10 ultrasound), 10 [concurrent], 91 [later], 47 excluded"); audit `decisions_<slug>`.
- Evidence: "40 prior" is a count of unique studies, but "10 [concurrent]" counts records. The concurrent records include three versions of Tóth 2018 and two of Kennedy 2018, so there are 7 unique concurrent studies. "91 [later]" also includes duplicates (Csapó 2019 ×3, al-Radhi 2025 ×2, LipSody ×2). Separately, `isca-cornu15_avsp` ("Voicing classification of visual speech using convolutional neural networks", AVSP 2015) is merged into `doi-10.21437-interspeech.2015-139` ("Reconstructing intelligible audio speech from visual speech features"). These are different papers with different designs: the AVSP paper classifies voicing from lip video, while the Interspeech paper says "No attempt is made to estimate voicing". That breaks the inclusion rule's "versions merged by title".
- Fix: report unique counts for every group (prior 40, concurrent 7, later N unique, excluded N unique) with the record total separate. Decide `isca-cornu15_avsp` on its own. It can be excluded as a voicing classifier with no synthesized output, or included as "voicing predicted, no F0", which makes 41 prior and 2 voicing-only. Then update the counts in the M08 text if they change.

### M6. The ultrasound absence claim counts one study whose F0 handling is unknown
- Location: Verdict, sentence 2 ("none of the 10 earlier ultrasound synthesizers predicted an F0 contour"); M08 last sentence; Appendix.
- Evidence: the 10 include `cited:target-ref-2` (Denby & Stone 2004), recorded as "F0 handling not stated" with no source text. The keyword scan's recall is recorded only as a prose string under `tally_at_target_time_<slug>.recall_sample`. Top-level `recall_sample` is empty and `fulltext_pattern` is null, and these are published keys, correctly left alone. No sampled list of records for this review exists.
- Fix: write "none of the 9 earlier ultrasound synthesizers with a known excitation (10 in all; Denby & Stone 2004 known only from the target's reference list)". Record a list of sampled records with their outcome under a slug-suffixed key.

## Low

### L1. Missing calc mark
- Location: Verdict, sentence 3, "eight months earlier".
- Evidence: this is the reviewer's date arithmetic (Interspeech 2017-08 to 2018-04), and the sentence has no `<!--calc-->`.
- Fix: add `<!--calc-->` before the full stop.

### L2. Quote attributed to the wrong section
- Location: "Where the claims outrun the evidence", bullet 3: "Could not distinguish" (Sec. 3.2.1).
- Evidence: "could not distinguish" appears in the Abstract and Sec. 1. Sec. 3.2.1 says "the listeners could not differentiate".
- Fix: change the location to "(Abstract)" or quote the Sec. 3.2.1 wording.

### L3. The best Gonzalez 2017 voicing result is BiRNN 13.12%
- Location: Verdict, sentence 1; M08, paragraph 3; standing.
- Evidence: Gonzalez 2017 Table 2 gives BiRNN U/V error 13.12% and RNN 13.23%. The target's windowed DNN is offline, so the offline BiRNN is the fairer comparator. The RNN is still best for F0 RMSE (23.77 Hz).
- Fix: either quote 13.12% (BiRNN), or keep 13.23% and say it is the fixed-lag (causal) RNN.

### L4. Weak spread argument for "level"
- Location: M08, paragraph 3 ("its margin over the best EMG session is smaller than the woman-to-men gap inside one magnet study, about 0.26"); standing `basis`.
- Evidence: a between-sex gap in another study is not a spread for this comparison. Stronger support is available. Janke's session-to-session range is 0.550–0.727 (Fig. 8.8). The target's own development-to-test drop is 0.760 to 0.742 (Table 1). The same group's four-speaker voicing is 79% (H2).
- Fix: replace the gap argument with one of these, preferably the Csapó 2019 result.

### L5. Janke reference wording
- Location: References [2]; bib note.
- Evidence: the DOI 10.5445/IR/1000054490 resolves to the 2016 KIT thesis (DataCite: Book, 2016), and every number cited comes from the thesis (Fig. 8.8, Sec. 6.3, Table 8.4). The TASLP 2017 article (25(12), 2375-2385, doi:10.1109/TASLP.2017.2738568) is a shorter journal paper drawn from that work, not a "version" of the thesis.
- Fix: replace "dissertation version of the work published by" with "thesis; a journal paper from this work appeared as Janke and Diener, TASLP 25(12):2375-2385, 2017".

### L6. Concurrent F0 predictors not named
- Location: M08 section.
- Evidence: the audit labels Zhao 2017 (EMA, 2017-10), Gonzalez TASLP 2017 (PMA, 2017-12) and Taguchi 2018 (EMA, Interspeech 2018-09; 10.32% V/UV error, 10.49 Hz RMSE, MNGU0 one male speaker) as [concurrent]. The Taguchi label is correct: 2018-09 falls inside the 2017-10 to 2018-10 window. The top-level `state_of_the_art` key, which belongs to another review, calls Taguchi "prior". That is from that review's date, and it was correctly left unchanged.
- Fix: optionally add one sentence naming these as [concurrent] F0 predictors, so a reader does not take the ultrasound claim for a claim across all signals.

### L7. The usual approach is a plurality
- Location: M08 **Usual approach**.
- Evidence: F0 copied from the recording covers 12 of 40, which is 30%<!--calc-->. Constant or artificial pitch (6) and noise excitation (5) make up most of the rest.
- Fix: write "the most common design, 12 of 40 (constant or artificial pitch 6, noise 5)".

### L8. Length
- Location: whole body.
- Evidence: check_review reports 6,577 body characters, which is within 2,500–7,000 but close to the cap. Rule 11 says the cap is not a target.
- Fix: when applying H1–M4, trim rather than add. The M08 paragraph that lists numbers (paragraph 3) can shrink once the standing carries them.

## Checks that passed
- Version: the wiki source is the author-hosted ICASSP 2018 manuscript (pp. 291-295, 5 pages, sha256 recorded). It is the target article, and there is no arXiv version.
- Quotes: all 47 notes entries were checked. verify_quotes gives 18 found and 0 missing. It leaves the target and Li 2025 quotes unchecked because their text files have non-standard names, so I checked those by hand against author_manuscript_text.txt and tnsre_ultrasound_text.txt, and all are present, allowing for two-column interleaving and hyphenation. Claim-table numbers match their sources: 0.742/87.2% (Table 1); 20–36 and about 60 (Sec. 3.2.1, Figs. 2–3); 10 sentences and 24 listeners; 34.12/40.22/p 0.0735, 20.29% and 22.76 Hz (Liu Tables 4–6); 13.23% and 23.77 Hz (Gonzalez Table 2); 0.82 and constant pitch (Hueber Sec. 5); 0.77/0.82 after DTW (Li Sec. IV-B); 28/41 (Janke Sec. 6.3). The Gilbert values of about 0.66 and about 0.4 are figure readings: the text confirms only "significantly better for the woman than for the men" (Sec. 4), the log-F0 scale and voiced frames, and LSTM models.
- Counts: 12 of 40, 5 of 40 (EMG 2, EMA 1, magnet articulography 2) and 10 ultrasound priors match `tally_at_target_time_<slug>` design lists. Spot checks of Diener 2015, Jaumard-Hakoun 2016 (EGG), Kaburagi 1998 and Le Cornu 2015/2017 agree with their design labels. Hueber 2011 is correctly "voicing predicted, constant pitch".
- Standing and verdict: the standing comes first, with numbers. "Level with the best" is defensible under the declared boundary (0.742 against 0.691 mean / 0.727 best session; 87.2% against 86.8–86.9%), so all-standard plus "level" is consistent. Under rules.txt, M08 `standard` with "first on ultrasound" is also consistent, because published practice counts F0 precedents from any signal (EMG, EMA and magnet articulography existed), so rule (c) does not apply.
- DOIs: all 8 DOIs and the TASLP DOI resolve with matching titles, authors and pages. Liu 2016 is correctly 10.21437/Interspeech.2016-715, even though the wiki manifest's 2016-1198 belongs to a different paper.
- Topic table: every published key of components/M08/articulatory-f0-prediction.json on origin/main is present. `candidates` (158), `read_fulltext` (8) and `used_by` (3) are unchanged prefixes, with this review's entries appended. All 206 candidates have non-null pids.
- Wording: before the Appendix there is no pipeline vocabulary, Japanese, model name or process note. `short` has no slot codes and leads with the standing. plan.json keys are clean. Both `<!--calc-->` arithmetic marks check out (0.77−0.742≈0.03; 0.66−0.4=0.26).
