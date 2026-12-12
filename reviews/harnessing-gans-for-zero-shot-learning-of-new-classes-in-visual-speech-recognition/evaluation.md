Evaluator: a language model separate from the writer

# Evaluation: harnessing-gans-for-zero-shot-learning-of-new-classes-in-visual-speech-recognition (arxiv-1901.10139)

Sources checked: wiki text of arXiv v4 (papers/arxiv-1901.10139/source/text.txt, same content as AAAI 2020); arXiv v1 (29 Jan 2019), v2 (30 Jan 2019) and v3 (11 Nov 2019) PDFs fetched from arxiv.org for comparison; arxiv.org abs page for the submission history; wiki text of Stafylakis & Tzimiropoulos ICASSP 2018 (arxiv-1710.11201); the M03 topic audit in the work dir; Crossref for every DOI; two web searches for generated or synthetic lip video used to train recognisers before 2019.

Numbers checked and correct against v4: 40.0 / 13.3 / 17.5 top-1 in the cold start (Table 2); overall gains 2.5, 4.2, 3.6, 6.4 points (Table 2); unseen top-1 16 to 33.3 for the GAN model and 0 to 0.7 for viseme concatenation, seen 94.8 to 98.1 and 88.5 to 90.7 (Table 5); top-3 seen-class cost 0 to 0.5 (Table 4); top-1 seen fall 98.8 to 94.8 = 4.0 points (Table 5); Hindi 96.3 unseen top-1 (Table 6); 35/5/12 speaker split; audio from the corpus where the phrase exists, otherwise TTS (Sec. 5.1); 10% chance for 10 phrases. Stafylakis 2018: 43.8% top-1 error with one example per word on 150 unseen LRW words (Table 4, ID-W350), correct. The v1 comparison holds: v1 Table 2 puts 65.3, 72.8, 81.4, 89.7, 40 under "Model-1 ... trained only on real data" and 58.9, 69.2, 77.2, 87.2, 13.3 under the GAN model; v1 Table 4 gives 62.5 where v4 gives 33.3 for one unseen phrase; v1 states "we run all these experiments thrice and report the average". All 15 DOIs resolve to the titles, venues, years and pages given. No earlier (pre-2018-07) lip-reading or AVSR recogniser trained on generated visual input was found by the web searches; the topic audit's 0 of 145 stands against what could be found. linkedin.txt matches the review's figures and claims (it repeats the wording faulted in finding 1).

## Findings

1. **major. Standing basis contradicts the review's own Usual-approach paragraph and misses an unseen-word recogniser at the window edge.**
   Text: "the closest earlier capability, recognising unseen LRW words, needed at least one real example per word (43.8% top-1 error with one)" (Verdict, verdict.json `standing.basis`, linkedin.txt "still needed at least one real example per word").
   Evidence: the same review says utterances absent from training video were also handled "by open-vocabulary character output (50.2% WER lips-only on LRS)" [4]; character-level lip readers (WLAS 2017, LipNet 2016, both in the 145 prior decoders) recognise words with no real training example at all. Stafylakis & Tzimiropoulos, "Zero-shot keyword spotting for visual speech recognition in-the-wild" (arXiv 1807.08469, submitted 23 Jul 2018) spots words unseen in training from text alone. That is 6 months and 6 days before 29 Jan 2019. The review files it as [concurrent] only because its window works at month level. Neither of these is a closed-set classifier trained on generated video, so the first-of-its-kind label survives, but the stated basis is wrong.
   Fix: narrow the claim to "the first lip reader given new closed-set classes through generated training video". Replace the basis with: "earlier routes to words without real training video were character-level open-vocabulary output [4] and low-shot enrolment with real examples (43.8% top-1 error over 150 unseen LRW words with one example) [2]; text-query keyword spotting of unseen words [9] appeared six months earlier". Make the same change in verdict.json and linkedin.txt. State in the Appendix whether the window is set by month or by day, and label [9] to match.

2. **major. Standing "when it appeared (January 2019)" uses numbers and comparisons that the January 2019 version does not carry.**
   Text: "When it appeared (arXiv, January 2019) it was a first of its kind: ... reached 40.0% top-1 ... against 13.3% without that video"; "The label-matched evidence is the comparison with viseme concatenation on the same classes, 40.0% against 17.5%".
   Evidence: v1 and v2 (29 and 30 Jan 2019, titled "Harnessing GANs for Addition of New Classes in VSR", with a different author list) report 40 under the real-only label and 13.3 under the GAN label. They contain no viseme-concatenation model: Model-3 there is a second audio-to-video generator, and its column is all "XXX". They contain no Hindi experiment. The 40.0 vs 17.5 comparison and the Hindi results first appear in v3 (11 Nov 2019). The rule is that standing at first public uses the first public version.
   Fix: in the first Verdict sentence, say that the January 2019 preprint reported 40 and 13.3 with the model labels reversed and with no viseme baseline or Hindi test, and that the evidence as labelled (40.0 vs 13.3 vs 17.5) dates from v3, November 2019 (AAAI 2020). Keep "first of its kind", anchored to the design rather than to the January numbers. Mirror this in `standing.basis`.

3. **minor. v1 is described as testing new classes when it only planned to.**
   Text: "the first public version tests such classes on generated videos only" (Verdict; the same idea appears in the claims section).
   Evidence: in v1, Set 6 ("we introduce XXX new phrases ... we have to test the model's predictions using the generated videos only") has no results: every Set 6 cell is "XXX", and v1 never mentions Hindi. The inference that the Hindi test videos are generated rests better on v4 itself. Sec. 1 lists the Hindi phrases among videos "generated using our model", and the OuluVS2 test speakers never recorded Hindi.
   Fix: "the first public version planned to test phrases absent from OuluVS2 on generated videos only (Set 6, no results given)". Lead the inference with the v4 Sec. 1 sentence. Optionally add that if the test videos are TC-GAN output, the viseme model's 7.4% also reflects a generator mismatch, not only missing inter-visemic frames.

4. **minor. The v1 generator description is incomplete.**
   Text: "trains the generator on Oulu-digits".
   Evidence: v1 Sec. 4 trains two generators: A2V1 on Oulu-digits and A2V2 on Oulu-digits plus Oulu-sentences. The values that reappear in v4 are in the A2V1 column.
   Fix: "trains its generators on Oulu-digits (and digits plus sentences for a second model, whose results are blank)".

5. **minor. A concurrent design with generated visual input on the same corpus is missing.**
   Evidence: Koumparoulis & Potamianos, "Deep View2View Mapping for View-Invariant Lipreading" (IEEE SLT 2018, December 2018) feeds pix2pix-generated frontal mouth images to the recogniser on OuluVS2. It is [concurrent], so it does not affect the `ahead` verdict, but the review lists Su 2018 as the only concurrent generated-input decoder. It does not appear in the wiki population. Check whether its recogniser is trained on the mapped frontal views.
   Fix: add it under [concurrent] in the M03 State-of-the-art line or the Appendix, with a correct DOI from the publisher.

6. **minor. The 43.8% figure is placed next to a 10-way task without its own conditions.**
   Text: "(43.8% top-1 error with one)".
   Evidence: that figure is closed-set over 150 unseen LRW words (chance 0.7%), with one real enrolment example per word. The target's 40.0% top-1 is over 10 phrases (chance 10%). The text does not invite a direct comparison, but a reader will make one.
   Fix: add "over 150 words" after the figure.

7. **minor. The absence claim about later work is not bounded.**
   Text: "No later study reports unseen OuluVS2 phrases" (M03 State of the art; `standing.basis` "No earlier or later study reports this condition").
   Evidence: no counterexample was found, but the claim covers all later work.
   Fix: "No later study in the 145-decoder population or its later topic studies reports ...". Alternatively keep the sentence and state the boundary in the Appendix.

8. **minor. The cold-start baseline is an untrained model, not a weak one.**
   Text: "against 13.3% without that video and 10% chance".
   Evidence: Model 1 in row 5 of Table 2 has zero seen classes, so it has no training data at all ("no training data at all for training the VSR model", Sec. 1). Its 13.3% top-1 and 30.8% top-3 are chance-level outputs (10% and 30%). The claims section says this; the Verdict does not.
   Fix: "against 13.3% for a model with no training data (chance 10%)", so the "27%" reads as a gain over chance.

Format: English only. No banned or pipeline vocabulary before the Appendix or in the JSON values checked. The body runs 6,975 characters from Verdict to Appendix, inside the limit but at the cap. `short` has no slot codes. There is no M12 section. State-of-the-art cells are "–" throughout, which is correct since no matched later result exists. Own arithmetic carries <!--calc-->.

Count: 8 findings (2 major, 6 minor).
