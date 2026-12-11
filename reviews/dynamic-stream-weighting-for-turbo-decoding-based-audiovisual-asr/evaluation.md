Evaluator: a language model separate from the writer

# Evaluation: Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR (isca-gergen16_interspeech)

Version check: the wiki source text is the Interspeech 2016 article itself (pp. 2135-2139, doi:10.21437/Interspeech.2016-166). All target numbers I checked match it: Table 2 averages 60.02 / 91.47 / 92.33 / 94.23; Table 3 averages 91.68 / 93.22 / 96.06; 1000 λ values with 10^-3 ≤ λ ≤ 1/λp; N = 15; α = 0.5, κ = 0.75; 4 TD iterations; FSW grid 2^0..2^7; 34 speakers; 90/5/5 split; results on the development set. The arithmetic also checks out: 96.06-94.23 = 1.83; 2.84/6.78 = 41.9%; 1.90/7.67 = 24.8%. The [3] numbers match its Table 1 (0.9045*, 0.9052, 0.9345; 33 speakers; Fisher's exact test, p = 0.01). The [4] numbers match its Table 4 (OW 17.10, BLSTM-DFN 16.09, AO 27.83). The [8] grid search for each iteration matches the text (lines 221-227). The [9] sum-to-one constraint matches the text. All DOIs resolve to the stated titles, pages and years. The gate (check_review, strict) gives body 6,937 characters, with one FAIL from the read budget caused by the reused topic table.

## Findings

1. **Major: the standing rests on an unread prior that is the decisive one.**
   - Text: "while the best deployable prior result on the same corpus and noise protocol was 90.45% with MLP-estimated weights [[3]]". verdict.json `prior_best` says the same. The Appendix lists [2] among the works "Cited by the target and not in the collection".
   - Evidence: [2] (Abdelaziz, Zeiler, Kolossa, IEEE/ACM TASLP 23(5), 2015) is the same group's journal paper on blind dynamic-stream-weight estimation for coupled HMMs on GRID. Its abstract says it presents "a complete framework that allows blind estimation of dynamic stream weights" with MLPs and logistic functions, using 31-dimensional reliability features, "evaluated using the Grid audio-visual corpus and compared to state-of-the-art stream weight estimation strategies". It postdates the Interspeech 2014 paper [3] and extends it. The target bases its features, its FSW grid search and its planned test-set estimator on [17] = [2] (§2.3, §4), and states that its CHMM results "are in agreement with the results reported in [17]" (§5). So [2], not [3], is the best deployable prior on this protocol. The 90.45% figure, and the claim that "the deployable estimator fell short even of oracle fixed weights", may both be outdated by [2]. The review also credits the 94.23% bound to [[1]], [[2]], but 94.23% is the target's own re-run (Table 2), and [2] was not consulted.
   - Fix: obtain [2] legally (IEEE early access 2015-03). Take its best blind-DSW average on GRID babble plus white noise as the deployable prior, and its oracle-DSW average as the prior oracle. Rewrite the first Verdict sentence, the M06 paragraph "What decides its worth is the prior…", verdict.json `prior_best`, and the first "What the field needs next" item from that number. Credit 94.23% to [1] alone ("re-run in the paper"). If [2] cannot be obtained, bound the claim: "the 2014 conference result [3]" instead of "the best deployable prior result".

2. **Minor: the comparison with [3] is called "same protocol" although the front end and the evaluation set differ.**
   - Text: "on the same corpus and noise protocol the MLP estimator reached 0.9045 …".
   - Evidence: target §4 uses 16 kHz audio and keeps all 39 MFCC dimensions, "instead of 8 kHz" and unlike the reduced dimension of [17]. [3] uses ETSI-AFE features reduced to 31 dimensions by LDA, 33 speakers, and reports test-set numbers. The target reports development-set numbers only. The oracle values already differ: 93.45 in [3] against 94.23 re-run.
   - Fix: write "same corpus and noise types and levels (different audio front end; test set against development set)".

3. **Minor: the state of the art is understated and dated late.**
   - Text: "the best later evidence is from 2022: … a learned fusion network reaches 16.09% average WER against 17.10% for oracle dynamic weights". The standing `today` field says the same.
   - Evidence: the same Sensors paper, Table 7, gives a better BLSTM-DFN variant on the same LRS2 additive-noise test: 13.75% average WER with all reliability indicators except the image-distortion estimates (13.82% with audio reliabilities only; *** p ≤ 0.001 against the variant without reliabilities). The 16.09/17.10/27.83 comparison was first public in arXiv 2109.04894 (2021-09), which is also in the wiki.
   - Fix: cite 13.75% against 17.10% (oracle weights), date it 2021 (arXiv), and keep the Sensors DOI as the published version.

4. **Minor: "none names turbo or iterative decoding" reads as a statement about the field, but the target itself cites four earlier turbo-AVSR works.**
   - Text: "and none names turbo or iterative decoding (Appendix)".
   - Evidence: the target cites Receveur, Scheler, Fingscheidt 2014 (IWSDS, ref. [4]), whose turbo-decoding weighted forward-backward algorithm defines the λ exponents and the Tva/Tav matrices the paper uses (§2.2). It also cites Shivappa 2008 [15], Receveur 2016 [12], and Zeiler et al., ICASSP 2016 [16], a same-group turbo AVSR prior. The plan's inclusion rule names Receveur 2014, but the reference list omits it. Zeiler 2016 is not mentioned anywhere.
   - Fix: write "none in the population; the target cites four earlier turbo-decoding AVSR works ([6], [7], Receveur 2014, Zeiler 2016)". Add Receveur 2014 and Zeiler 2016 to the references. Cite Receveur 2014 in "replaces its fixed exponents", since that is where the weighted turbo FBA comes from.

5. **Minor: a missed concurrent same-group study on dynamic stream weights.**
   - Evidence: Meutzner, Ma, Nickel, Schymura, Kolossa, "Improving audio-visual speech recognition using deep neural networks with dynamic stream reliability estimates", ICASSP 2017, doi:10.1109/ICASSP.2017.7953172, published 2017-03-01. That is within six months of 2016-09-08 and in the same group. Its abstract reports state-based dynamic stream weights from a reliability estimate in DNN-based AVSR, outperforming fixed weights with oracle SNR knowledge. This is the deployable direction the target announces (§6), and it bears on the claim "no later study … reports a blind … estimator".
   - Fix: add it as [concurrent] in the M06 state-of-the-art paragraph and the Appendix, with a note that it is not a turbo decoder.

6. **Minor: the turbo-versus-CHMM confound is mis-described as a "far larger … weight search".**
   - Text: "Its lead over dynamically weighted coupled HMMs is confounded by a far larger per-frame weight search on the turbo side", and "two exponents per frame and iteration from 1000 values each (§4) against one exponent per frame".
   - Evidence: the CHMM oracle weights of [9]/[17] come from an EM procedure. In [3], §4, the objective is "convex in the feasible region" and is "optimized by gradient ascent", which is a continuous optimum, not a coarser grid. The real differences are degrees of freedom (2 exponents × 4 iterations against 1 exponent) and the criterion (a discriminative cost over 15 confusion paths against EM likelihood).
   - Fix: "more free weights per frame (two per iteration over four iterations against one) and a discriminative rather than likelihood criterion".

7. **Minor: the table verdicts do not match the cells.**
   - Text: M12 "Development-set oracle bounds … | Held-out test set at stated SNRs | – | standard". M13 "Not reported; 4 turbo iterations | – | – | standard".
   - Evidence: M12 departs from the usual approach stated in its own row, and the authors say so (§4). M13 reports no cost or device.
   - Fix: set M13 to "not reported". For M12, either justify "standard" in one clause (both oracle comparators are on the same development set) or relabel it. A `behind` would not be raised, under rule 10, unless it undoes the turbo-over-CHMM conclusion.

8. **Minor: the JSON row fields contradict the paper.**
   - Text: `"speaker": "Not stated"`, `"mode": "Not stated"`, and empty `task`, `vocabulary` and `key_result` in <slug>.json and row.json.
   - Evidence: §4 states that the models are speaker-dependent, the speech is voiced read GRID sentences, and the vocabulary is 51 words.
   - Fix: speaker "speaker-dependent", mode "voiced, offline", vocabulary "GRID grammar, 51 words", task "audiovisual word recognition in noise", and key_result "96.06% average word accuracy with oracle dynamic weights (development set)".

9. **Minor: the Appendix labels its counts "upper bounds" while its own recall shows undercounting.**
   - Text: "mention counts (upper bounds)" next to "Known-item recall … 4 of 6 (0.67)".
   - Evidence: the audit notes that the two misses name "stream confidence". The dynamic-weighting count of 21 can therefore be too low, so "upper bound" does not hold for it.
   - Fix: write "mention counts; the dynamic-weighting count misses studies that say 'stream confidence' (recall 0.67)".

10. **Minor: the `short` uses an unexplained abbreviation.**
    - Text: "1.83 points over the same group's oracle-weighted CHMM".
    - Evidence: rule 9 asks for plain English that a reader who has never seen the slot scheme can follow.
    - Fix: "oracle-weighted coupled-HMM decoder".

Findings: 10 (1 major, 9 minor).
