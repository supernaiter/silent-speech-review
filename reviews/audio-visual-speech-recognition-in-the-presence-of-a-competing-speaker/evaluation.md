Evaluator: a language model separate from the writer

# Evaluation: Audio-Visual Speech Recognition in the Presence of a Competing Speaker (Shao & Barker, Interspeech 2006)

Version check: the source text in the wiki folder isca-shao06_interspeech is the target article itself (Interspeech 2006 - ICSLP, pp. 1292-1295; the page footer prints 10.21437/Interspeech.2006-380). The manifest's DOI (10.21437/Interspeech.2006-392) is wrong: Crossref resolves -392 to "Amharic speech synthesis using cepstral method with stress generation rule" and -380 to the target. The review uses -380, which is correct.

Numbers checked against the text: 76.44 / 49.63 / 73.09 at 0 dB (Table 3, ANN-AV / MFCC / VIDT36D) are correct. AV estimator minus audio estimator: +0.03, +0.13, +0.13, +0.09, +0.48, +0.27, -0.04 (clean to -10 dB). Table 4 gives 76.67 against 76.65 at 0 dB. At -10 dB the fused system is 73.58 - 73.09 = 0.49 above video-only. Sec. 3.1 (10 male targets, 10 female maskers, 2000/1000/100 split, 10 hand-segmented frames) and the "development data" wording (Abstract, Sec. 2) are quoted correctly. Barker & Shao 2007: the "approximately 22% at -9 dB" reduction and "hand-tuning at each SNR using the test set" are in the text. Chao 2016: 26.3% to 4.4% WER is in the text. All DOIs in the reference list (ICSLP.2000-643, ICSLP.1994-139, Eurospeech.2001-293, Eurospeech.2001-294, Interspeech.2016-599, arXiv 1906.05962) match their titles and authors in Crossref and arXiv.

## Findings

1. **Major: the "first of its kind" standing is false. An earlier audio-visual recognizer was tested on simultaneous speaker pairs.**
   Text at fault (Verdict sentence 1; verdict.json `standing.at_publication`: "first of its kind"; `short`: "First audio-visual recognizer tested against one competing talker"; M03 section: "What earlier work lacked was the test condition, not the estimator ... and none a single competing talker (Appendix)").
   Evidence: E. Patterson and J. N. Gowdy, "An audio-visual approach to simultaneous-speaker speech recognition", Proc. ICASSP 2003, vol. V, pp. 780-783, doi:10.1109/ICASSP.2003.1200087 (Crossref confirms title, authors, venue and pages). The abstract (OpenAlex) says: "The paper presents a study using audio-visual speech recognition for simultaneous-speaker speech recognition ... Speaker pairs from the CUAVE multimodal speech corpus ... are used. Audio-visual techniques are compared against speaker-independent and speaker-dependent audio-only methods for speech recognition of individuals from these pairs." That is an audio-visual recognizer, with lip features from the CUAVE group, tested against one competing talker three years before the target. It is not in the 53-study population. The miss could have been caught from the target's own reference [7]: the population lists Patterson et al. 2002 (CUAVE) as "cited for visual features only ... unclassified", yet the CUAVE paper's abstract says the corpus was built "to allow testing of adverse conditions such as moving talkers and speaker pairs". Boundary case, also not named: Nakadai et al., AVSP 2003 (avsp-nakadai03-humanoidavsr in the collection) recognizes three simultaneous talkers with audio-visual integration. Its visual input is face identity and location, not the mouth, so the inclusion rule excludes it, but the Appendix should say so.
   Fix: add Patterson & Gowdy 2003 to the population as a prior with a single competing talker (CUAVE speaker pairs). Change the counts to "1 of 46 classified". Change `standing.at_publication` from "first of its kind" to a comparison: the first such test on GRID with mixtures at controlled global SNR and estimated stream weights, preceded by AV recognition of CUAVE speaker pairs [Patterson & Gowdy 2003], with no matched number. Rewrite `short` and Verdict sentence 1 to match. Delete "What earlier work lacked was the test condition". Name Nakadai 2003 as an excluded boundary case in the Appendix.

2. **Major: the M03 verdict is right on the merits, but the reason must not involve a gate.**
   Judged on the evidence alone, `standard` is correct and `ahead` is not:
   - (a) Design. Weights set from an SNR estimate were already common: the audio-based SNR measure in Heckmann et al. 2001 [6], and the sigmoid reliability-to-weight maps used there. Likelihood or posterior patterns as reliability predictors were also common: entropy in Duchnowski 1994 [5], n-best confidences of both streams in Potamianos & Neti 2000 [4], and target refs [3] and [4]. The one new element is cross-stream agreement between audio and visual states as an SNR-sign cue. The paper's own data show it does not work: +0.03 to +0.48 points, a reversal at -10 dB (Table 3), and no gain left once the sign is given (Table 4). A novel sub-idea that changes nothing measurable is `standard`.
   - (b) Result. No prior result exists on a matched condition, so this route is unavailable.
   - (c) First demonstration. The first-of-kind element, if it existed, would belong to the test condition (M04/M12), not to the estimator. After finding 1 it does not exist.
   - Movellan & Mineiro 1998 is irrelevant either way: it is labelled automatic weights with non-speech noise and does not decide M03.
   Text at fault: none in the published text. The risk is in the writer's stated reasoning: a verdict lowered "partly because ahead could not pass the gate".
   Fix: keep `standard`. Base it in the M03 section on (a) and (c) above, and note in the triage that the gate played no part.

3. **Minor: the "within 1.17 points" claim holds only for the audio-visual estimator.**
   Text at fault (Verdict): "estimated weights stay within 1.17 points of the oracle global-SNR weight at every SNR and within 0.38 points at 0 and -10 dB".
   Evidence: ANN-AV against the a priori global SNR (Table 2 against Table 3) differs by 0.86, 1.09, 1.17, 0.75, 0.06, 0.28 and 0.38 points. ANN-MFC differs by 1.22 at 20 dB, 1.30 at 15 dB and 0.55 at 0 dB.
   Fix: "the audio-visual estimator's weights stay within 1.17 points ... (the audio-only estimator within 1.30)".

4. **Minor: the 45 is called "with a known masker", but 33 of the 45 are "other noise, clean only or not stated".**
   Text at fault: "12 of the 45 with a known masker" (Verdict, M03 section).
   Fix: "12 of the 45 classified recognizers". Also state the 53-to-45 gap (8 unclassified) where "None of the 53" is asserted. The absence claim covers 45, not 53.

5. **Minor: the gender confound sentence is an unsupported inference, and its `<!--calc-->` marker is misused.**
   Text at fault: "a gender cue that leaves vision little to resolve<!--calc-->".
   Evidence: no arithmetic is involved. The paper's own result points the other way. Sec. 3.5 says "The largest problem has been encountered in the estimation of the sign of the SNR", and Table 4 shows gains from an a priori sign (93.07 to 93.95 at 20 dB). Sign confusion therefore remained even with different-gender maskers.
   Fix: remove the marker and word it as a limit on scope: "male targets meet only female maskers (Sec. 3.1), so the result does not cover same-gender or same-talker masking, where the sign ambiguity the method targets is strongest [2]."

6. **Minor: the video-only "upper bound" is an inference stated as fact.**
   Text at fault: "so 73.09% video-only is an upper bound for automatic tracking".
   Fix: "is likely optimistic for fully automatic lip tracking".

7. **Minor: the M07 and M11 cells are filled but carry `not reported`.**
   Text at fault (table and slots.json): M07 "41-word vocabulary; grammar not stated | not reported"; M11 "GRID sentence transcripts; scored words not stated | not reported".
   Evidence: the vocabulary (41 words, Sec. 3.1), the sentence structure (Table 1) and the reference (corpus transcripts) are all reported. Only the decoding grammar and the scored word positions are missing. The checklist bars `not_reported` next to a filled cell.
   Fix: set both to `standard` and keep "grammar not stated" and "scored words not stated" in the cell or note. These gaps are already in Questions for the authors.

8. **Minor: the state-of-the-art line is limited to GRID and to 2016.**
   Text at fault (M03 State of the art; verdict.json `today`: null).
   Evidence: the newest single-interferer AVSR results in the collection are on LRS3 with one overlapping LRS3 talker as noise: Shi, Hsu & Mohamed 2022, "Robust Self-Supervised Audio-Visual Speech Recognition", arXiv 2201.01763 (Sec. 3, noise category "speech"). Chao 2016 is not today's best competing-talker AVSR.
   Fix: name Shi et al. 2022 [later] as today's reference point for one interfering talker, on a different corpus with no matched number, or say explicitly that the GRID two-talker protocol was later abandoned in favour of LRS3 mixtures.

9. **Minor: the body is at the length limit.**
   Evidence: Verdict through the end of "Questions for the authors", including the table, is 7,091 characters with comments removed (7,146 raw).
   Fix: if check_review counts this span, trim it under 7,000. The new prior from finding 1 has to fit as well.

Gate-only citations: none found. References [5] to [9] each support a stated usual-approach or masker fact, and the deciding passages exist in their texts: Duchnowski "entropy weights"; Heckmann 2001 voicing index failing on babble "due to the harmonic components"; Heckmann 2003 automatic fusion-parameter adaptation; André-Obrecht "cocktail party" at 10 dB; Potamianos 2001 speech babble. The later labels for [2] (2007) and [3] (2016) are correct.

Count: 9 findings (2 major, 7 minor).
