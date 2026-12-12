Evaluator: a language model separate from the writer

Evaluation of the review of Liu et al., "A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction", Science Advances 10(26), eado9576, 2024 (wiki pid doi-10.1126-sciadv.ado9576). Date: 2026-12-12.

Sources checked: the target's version-of-record text (PMC11204283, source/sc_text.txt; received 2024-03-01, published 2024-06-26, so first public 2024-06, no preprint found); the work-dir review, verdict.json, slots.json, the three audits, notes.json; the source texts of Chen 2023 (tnsre-3266299-hdsemg), Meltzner 2018, Luo 2020 (arxiv-2011.11315), Xie 2025 (arxiv-2502.17829), Satterlee 2025 (doi-10.3390-s25196168), Wang et al. 2014 (doi-10.3115-v1-w14-1906), Wang 2014g/2015g and Kim 2017 (EMA phrase studies), Moses et al. 2021 (pmc-8972947-nejmspeech) and Willett et al. 2021 (doi-10.1038-s41586-021-03506-2). DOIs checked against Crossref and arXiv ids against arXiv. check_review.py on the work dir: 0 FAIL, 0 WARN, body 6,778 characters.

Target numbers confirmed against the text: 92.0% (general parameters, n = 7), 96.4% (individual), 25.1% (no segmentation); 97.4% words with six samples per word; 93 words x 20 repetitions; 10 actual samples per sentence; 2,020 synthetic samples per sentence; Monte Carlo SD 20%; turntable errors 39.30° to below 0.35°; 85.7 ms latency; general parameters from Sub. 1, a non-native speaker; Fig. 4H "at least 70%". 1,860 = 93 x 20 is right. 92.0 - 25.1 = 66.9 is right.

## Findings

1. **Major. The M03 "ahead" and the "first of its kind" standing set the novelty boundary narrower than the rules allow, and do not justify it.**
   Text: "At publication this was the first wearable sentence recognizer whose decoder never saw a recorded sentence of its test users (Appendix)"; "all 33 earlier sentence-level studies train on recorded sentences (Appendix)"; Appendix: "none earlier builds training signals from concatenated word recordings".
   Evidence: The rules count precedents from any signal when deciding novelty, unless a narrower boundary is justified in the text. Two earlier papers in the collection, outside the silent body-worn population, come close.
   - Willett et al. 2021 (Nature, intracortical handwriting) builds synthetic training sentences from unit-level recordings, with time-warping of the units. Extended Data Fig. 2e: "the neural data corresponding to each labeled character in the real data is cut out of the data stream and put into a snippet library. These snippets are then pulled from the library at random, stretched/compressed in time by up to 30% ... and combined into new sentences." This is the same design idea as the target's concatenation with Monte Carlo length scaling. It differs in two ways: the units were cut from recorded sentences, and recorded sentences were also used for training.
   - Moses et al. 2021 (NEJM, ECoG) decoded 50 sentences with a decoder fitted only on isolated-word data: "We fitted this model to neural data collected during the isolated-word task." It reached a median 25.6% WER with a language model. So a sentence decoder that never saw a recorded sentence already existed, built with a different design (word detection, word classification and a language model, with no synthesized signals).
   The concatenation keyword search (concatenat* near word) cannot match "snippet ... combined into new sentences" or "splice", so the absence claim is bounded by one term family. The lessons require synonyms.
   No body-worn prior was found that trains a sentence decoder on concatenated word recordings. I also searched for splice, stitch, "artificial/synthetic sentences" and "connected word" and found no wearable precedent. So "ahead (design)" can stand, but only if worded narrowly.
   Fix: State the boundary explicitly, along these lines: "the first sentence decoder trained only on sentences spliced from isolated word recordings. Splicing unit recordings into synthetic sentences was used earlier to augment recorded data in intracortical handwriting decoding [Willett 2021], and a decoder trained only on isolated-word data decoded sentences from ECoG [Moses 2021]." Add both as read deciding priors, add synonyms to the Appendix search, and keep "first wearable" in the standing.

2. **Major. The setting definition is inconsistent. The population is silent-only, but the target is voiced, which makes the M04 "usual approach" circular and bounds the "33 earlier studies" count wrongly.**
   Text: the M03/M06 inclusion rule reads "sentence or phrase recognition from silently articulated speech"; the M04 section says "Earlier sentence-level studies score silent articulation"; the Verdict says "all 33 earlier sentence-level studies".
   Evidence: The target's scored trials are voiced. Methods: "The speech movements captured by our lip speech interface and the sound of the speakers were recorded at the same time"; Results: "the voice is just recorded for reference". So the target falls outside its own inclusion rule. The writer excluded Schultz & Wand 2010 "continuous EMG recognition of audible speech" for being audible, which the target also is. So "all earlier studies score silent articulation" is true by construction, and the standing compares a voiced result with silent-only priors. The rules require ONE setting definition across slots.
   Fix: Use one setting, such as sentence or phrase recognition from body-worn or contact non-video articulatory sensors, voiced or silent. Record the speaking condition as a design field, and give the M04 count as "k of N earlier studies score silent articulation". Then base M04 on evidence rather than on the definition. Janke et al. 2010 and Wand/Toth 2009 (both already in the population) show that EMG models do worse on silent speech than on audible speech, and that mismatch between the two modes hurts further. That is the reason a voiced-only result does not support "lip language" for laryngectomy users, which is the paper's motivation in the Introduction. If no silent accuracy exists, "behind" stays defensible because Deng 2014, Meltzner 2018 and Chen 2023 all score silent trials, but say how the ≥3 rule is met within the corrected population.

3. **Major. The M06 "usual approach" is asserted without a count, and the review's own population contradicts it. Whole-phrase classification is common among the earlier studies.**
   Text: "**Usual approach:** Earlier silent sentence recognizers decode word sequences"; slots M06 field "Word-sequence decoding (HMM, CTC, attention)", matched null; audit `usual_approach_<slug>` gives "no design count given".
   Evidence: The included earlier studies contain several closed-set whole-phrase classifiers:
   - Wang et al. 2014 (W14-1906): DTW over 60 mouthed phrases.
   - Wang 2014g: 12 phrases, speaker-independent classification.
   - Wang 2015g: 60 phrases.
   - Kim 2017: 132 phrases.
   - Lu 2022: triboelectric, words and phrases as classes.
   - Wu 2022 (fnbot): sEMG words and phrases.

   Chen 2023, the review's own "state of the art", is not a softmax over phrases. Its text says the output "was sent to the CTC decoder", so it is a syllable-sequence decoder with a language model, scored as phrase exact-match. So the review uses a sequence decoder as its closed-set exemplar while implying that closed-set classification is unusual. The "behind" rule is formally met: Deng 2014, Meltzner 2018 and Luo 2020 output word sequences, and Meltzner was read. But the prose turns "behind the best open-vocabulary work" into "behind the usual approach". The review also omits that the M03 design lets a new sentence class be added by synthesis and retraining, with no new user recording. The paper's own claim is to "generate any wanted continuous speech datasets from a very limited corpus of word samples". "Cannot output any other sentence" is true of one trained model, not of the system.
   Fix: Count the decoder output type across the 33 (or the corrected population), along the lines of "k of N earlier studies classify whole phrases". Label the verdict "behind the best comparable work (open-vocabulary decoders)" and say the design is standard among closed-set studies. Add one sentence noting that new sentences need retraining but no recordings.

4. **Major. The review misses a stronger prior on the paper's headline data-efficiency claim, and a closer closed-set comparator. The prior is in the review's own population.**
   Text: "against 97.17% for the closest earlier closed-set result, trained on 33 recorded silent phrases [2]"; "Where the claims outrun the evidence": the 1,860-utterance point and the Fig. 4H "at least 70%" point.
   Evidence: Wang et al. 2014 (doi-10.3115-v1-w14-1906, EMA, an included earlier study) ran an online classifier over sixty silently articulated phrases. It reached "96.67% to 100% of the mouthed phrases were correctly recognized" for 3 participants, with "each phrase has at least two samples for training" (Table 1: 2.0-3.1 training samples per phrase). Two to three recorded samples of 60 phrases is about 120-186 utterances<!--calc-->. That is an order of magnitude below the target's 1,860 word utterances per user, and it contradicts the target's statement that "all existing research has required a training dataset ratio of at least 70% (tens or even hundreds of training samples per word)". As a comparator, Wang 2014 is also closer in set size (60 vs 93) than Chen 2023 (33), although it is silent, has n = 3 and tested few trials online.
   Fix: Name Wang 2014 in the standing, as an alternative closed-set comparator with its conditions. Cite it in "Where the claims outrun the evidence" as the direct counterexample to Fig. 4H. Use it in the Verdict's training-load sentence: a closed-set phrase recognizer with 2-3 recorded samples per phrase existed in 2014.

5. **Minor. The review says only one earlier study augments sentence recordings, which is wrong.**
   Text: "the earlier study that tests augmentation of such data masks, adds noise to and rescales the recordings [6]".
   Evidence: Luo 2020, which the writer read and cites as [5], augments every training sample "with 10 different scaling factor α ... The range of α is 0.5~2" (Sec. 4.1, time warping). The M03 audit itself lists time masking or warping in 17 keyword-matched studies. The target's Monte Carlo length and magnitude scaling (SD 20%) is the same kind of augmentation.
   Fix: "earlier studies augment recorded sentences by time scaling [5] or by masking, noise and scaling [6]".

6. **Minor. The target is used as its own state of the art in the M03 table cell and State-of-the-art line.**
   Text: slots M03 sota "[@liu2024lipimu] (2024): 92.0%, general parameters, n = 7"; "**State of the art:** This paper (2024) remains the matched reference".
   Evidence: The brief lists "target itself as SOTA" as a known defect. A state-of-the-art cell must cite a result from other work on the same task, or "–".
   Fix: Set the cell to "–". In the text write "No other study reports a decoder trained only on assembled sentences; [later] Xie 2025 ...".

7. **Minor. Satterlee 2025 is framed as contradicting the target, but it tested something the target also shows fails.**
   Text: "[later] Satterlee et al. (2025) find that concatenated word signals cannot reconstruct sentence signals [8]".
   Evidence: Satterlee's statement is about "simply concatenating isolated word signals", in EMG/EEG. The target agrees: without segmentation, accuracy is 25.1%. The target's design is segmentation plus low-pass smoothing, which Satterlee did not test.
   Fix: "[later] Satterlee et al. (2025) show in EMG/EEG that unsegmented concatenation does not reproduce sentence signals, consistent with the target's 25.1% without segmentation; segmented concatenation has not been tested outside the target."

8. **Minor. Two locations and one attribution are wrong.**
   - Text: "shows silent speaking only in a movie of one participant (Methods)". The Movie S1/S2 statement is in Results ("Continuous and fluent lip language recognition"), not Methods.
   - Text: "Turntable tests support the fusion (error from about 39.30° to below 0.35°)". The turntable tests validate the misalignment calibration. The evidence for head-referenced fusion is the head-motion interference test: relative pitch below 0.23° and roll below 0.32° while the head swung -25.60° to 19.33° in pitch and -18.28° to 26.80° in roll (Results; fig. S5).
   Fix: Correct the location to Results, and cite the interference test for M05.

9. **Minor. The authors' own statement about word recordings is not credited.**
   Text (Verdict): "The claim of no training load ignores the 1,860 word utterances each user records<!--calc-->."
   Evidence: The authors state the word requirement themselves. Introduction: "Relying on a limited training word corpus from users"; Results: "depending only on a limited word corpus". Their "no training load" refers to sentence data. The review's own bullet ("holds only for sentences") is fair, but "ignores" in the Verdict is not.
   Fix: "The no-training-load claim covers sentences only; each user still records 1,860 word utterances<!--calc-->", and see finding 4 for the comparison that makes this matter.

10. **Minor. The comparator's conditions are not given.**
    Text: "against 97.17% for the closest earlier closed-set result, trained on 33 recorded silent phrases [2]".
    Evidence: The rules require the deciding conditions on any state-of-the-art line. Chen 2023 is 256-channel HD-sEMG with a CTC syllable decoder and a language model (the "CBiL-CTC-LM" method). It is scored as phrase classification accuracy, uses a subject-specific 60/20/20 split with five-fold cross-validation, has 15 subjects who "read the phrase silently" 20 times each, and covers 33 Chinese phrases (82 syllables). Its metric and protocol differ from the target's 93-class accuracy on voiced sentences.
    Fix: Add "(HD-sEMG, CTC syllable decoding with a language model, subject-specific split; different metric and speaking mode)" in the component text or the standing basis.

11. **Minor. The M06 prior descriptions are imprecise, and one inclusion is doubtful.**
    Text: "since three earlier studies output word sequences and one scores unseen sentences".
    Evidence:
    - Meltzner 2018 also tests "previously unseen words" with phoneme models (Abstract).
    - Luo 2020 uses a handheld smartphone ("People don't need to wear any sensors, but only need to move the devices near their mouths"). That falls outside the stated "body-worn or contact" inclusion rule.
    - Luo's sentences use 29 words in 54 sentences, and its paper never says the speech was silent.

    Fix: Keep Luo as an illustrative decoder but not as a population member (or widen the rule explicitly). Note its 29-word vocabulary. Credit Meltzner's unseen-word test.

## Checks that passed
- Bibliography: all 10 DOIs and arXiv ids match their titles. Venues, years, volumes and pages are right (Deng 2014 1164-1168; Cao 2022 3653-3657; Meltzner 2018 15(4) 046031; Hueber 2010 52(4) 288-300; Chen 2023 TNSRE 31; Satterlee 2025 Sensors 25(19) 6168; Choi 2026 Research Square v1; Xie 2025 arXiv 2502.17829 v1 2025-02; Luo 2020 arXiv 2011.11315 v1 2020-11). [later] labels are correct for Xie, Satterlee and Choi. Benster 2024-03 is correctly [concurrent] in the Appendix. The prior cutoff (before 2023-12) matches the ±6-month window.
- Format: English only; no pipeline or banned words before the Appendix or in the JSON values; body 6,778 characters; `short` has no slot codes; no M12 section; own arithmetic is marked.
- The leakage point (individual parameters fitted against actual sentence recordings that were also the test samples), the Sub. 1 source of the general parameters, and the random-fold word protocol are correct and well placed.

Count: 11 findings (4 major, 7 minor).
