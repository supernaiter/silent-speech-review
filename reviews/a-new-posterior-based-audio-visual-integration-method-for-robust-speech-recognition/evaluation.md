Evaluator: a language model separate from the writer

# Evaluation: A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition (isca-seymour05_postfusion)

Sources checked: the target PDF (pages 3-4 rendered, Figs. 3, 5 and 6 read at 200 dpi) and source text in the wiki; the source texts of Lucey 2001, Heckmann 2002 and 2003, Potamianos and Neti 2000, Seymour 2007 (both wiki copies), Stewart 2014 and Xu 2026 (arXiv 2605.01673 v1); the M06 audit (decisions, design counts, recall check, read entries); Crossref for every DOI; IDIAP Research Report 02-24 (Misra, Bourlard, Tyagi) and dblp/researchr records for Misra et al. 2003 and Ming et al. 2002. Gate: check_review.py gives 0 FAIL and 1 WARN (read budget), body 6,931 characters.

## What checks out

- Fig. 3 values. At 0 dB: MSP about 68%, feature concatenation and weighted product both about 39%, audio about 10%, video 83.4% (the 83.4% is also in the §4 text). MSP is about 70% at 5 dB and 78% at 10 dB. At 20 dB concatenation is about 96% and MSP about 93%. Fig. 5 at 4 kbps: MSP about 100%, concatenation about 43%, product about 34%. Audio-only is about 100% throughout Figs. 5 and 6. All of these match the review.
- 440 test tokens (10 speakers x 11 digits x 4 test repetitions) is correct and marked as the review's own arithmetic. The "references 3, 4, 7-9" list of reliability-driven schemes matches §1. The 0.7/0.3 exponents are taken from [5, 6] (§3.2), and the criterion quote is from §3.3.
- Lucey 2001: the max rule is Max Pr(w_i) = max[Pr_A(w_i|x), Pr_V(w_i|x)] over whole-word HMM classifier outputs on AVLetters, and "The max and min rules gave no results of interest" is verbatim (Sec. 4). Describing it as an utterance-level max rule that was tried and dismissed is accurate.
- Heckmann 2002: the geometric weighting parameter c spans video-only, joint and audio-only, as the review says. Heckmann 2003: a smoothed audio-entropy mapping fitted on 5 noise types at 12 SNR levels, both streams corrupted, and an "optimal" per-condition weight comparator. All correct.
- Seymour 2007: "At all but the 2 lowest SNR levels..." is verbatim; quantisation levels 4 to 10 all beat binary MSP (Sec. 4); both streams corrupted (audio at 15 dB plus blur or jitter). Stewart 2014: "both the MWSP and MSP models outperformed the Oracle model on average", verbatim. Xu 2026: Table VI, Occlusion, DPC-Net 9.1 at -5 dB, verbatim.
- All seven DOIs resolve to the stated titles and author lists, with matching pages: 2005-375, Eurospeech.2001-309 (1185-1188), ICSLP.2000-643, ICSLP.2002-434 (1925-1928), Eurospeech.2003-410, Interspeech.2007-282 (654-657), TCYB.2013.2250954 (44(2), 175-184). Heckmann 2003 (AVSP) has no DOI, and the ISCA URL is a correct substitute. The prior, concurrent and later labels are right.

## Findings

1. **major: the M06 `standard` verdict rests on the wrong ground, and the absence claim misses a frame-level stream-selection precedent.**
   Text: "Verdict: standard, because the paper never shows that this corner beats the reliability-driven members it sets out to replace (§3)" and "None of the 39 earlier decoders selects streams by the maximum state posterior (Appendix)".
   Evidence: under the review's own rule (SKILL step 4, rule a), 0 of 39 priors with the design plus read deciding priors would give `ahead` by design. A missing comparison is a separate weakness and is not a reason for `standard`. The verdict can still be `standard`, but on design grounds, because the design existed before 2005-03 in multi-stream ASR. Misra, Bourlard and Tyagi, "Entropy-based multi-stream combination" (IDIAP-RR 02-24, 2002), shown at ICASSP 2003 as "New entropy based combination rules in HMM/ANN multi-stream ASR" (pp. 741-744), use a full-combination system in which every single stream and every combination of streams is its own expert. Their Minimum Entropy rule reads: "for a frame, the stream that has the minimum entropy is chosen and rest of the streams are ignored ... at each frame level the stream that has the minimum entropy is chosen and is used for decoding." Choosing per frame among singles and their joint combination by a posterior-confidence criterion is the structure of MSP (A, V, AV). MSP takes a per-state maximum of the posterior rather than a per-frame minimum of entropy, and it works on audio and video streams rather than audio feature streams. The ICASSP paper's own wording, as indexed, calls minimum-entropy selection "the rule most commonly used". The target does not cite it.
   Fix: keep `standard` but give the design reason. Name Misra et al. 2002/2003 as the prior frame-level selection among single and combined streams (labelled as audio-only multi-stream ASR, outside the 39-decoder population). Bound the absence sentence to audio-visual decoders. Move "never run against reliability-driven weighting" into the claims section as a missing control, which it already is.

2. **major: the "today" comparator in the first Verdict sentence and in `standing.today` does not match the headline's condition or metric.**
   Text: "the best later result with both streams corrupted, LRS2 with lip occlusion and audio noise at -5 dB, is 9.1% WER (2026) [2]".
   Evidence: the headline is audio-only corruption (white noise, clean video), measured as speaker-dependent isolated-digit accuracy. The comparator is joint audio-visual corruption on LRS2 sentence WER, a different condition, task and metric, set beside "about 68% accuracy". Even within the declared "both streams corrupted" setting, 9.1 is not the best figure in the same table: DPC-Net Noise+Blur at -5 dB is 9.0 (Table VI). On the audio-noise, clean-video condition, DPC-Net gives 9.0 on LRS2 and 7.8 on LRS3 (Table V). DPC-Net is also an unrefereed 2026 preprint. The nearest matched later results are on digits with the same fusion: the authors' speaker-independent XM2VTS digit tests with MSP and MWSP [7] and the TCYB journal version [6]. The review already cites both.
   Fix: set `standing.today` to "No later result on this corpus; nearest later digit result: MSP and MWSP on XM2VTS digits [@seymour2007; @stewart2014robust]". Drop the LRS2 number from the first sentence or label it as a different task and metric. If an end-to-end line is kept in M06 State of the art, use the audio-noise, clean-video figure (9.0% WER LRS2, Table V), or name AV-RelScore (Hong et al., CVPR 2023), the reliability-scoring descendant of this component. The topic table already holds it.

3. **minor: a same-group prior is missing.**
   Text: "What stands is a rule with no noise-fitted mapping".
   Evidence: co-author Ji Ming's probabilistic union model (Ming, Jancovic, Smith, "Robust speech recognition using probabilistic union models", IEEE TSAP 10(6):403-414, 2002, doi:10.1109/TSA.2002.803439) already handled partial, unknown corruption of bands and feature streams without information about the noise. The 2007 MWSP paper [7] runs it (PUM) as a comparator. The writer lessons require the group's earlier designs to be counted as priors.
   Fix: add one sentence naming it as a same-group prior for noise-agnostic stream combination, and qualify "no noise-fitted mapping" as a property this group already had.

4. **minor: an inference is marked as the review's own arithmetic, and the authors' own explanations are not credited.**
   Text: "A likely cause is that noisy audio frames give confident wrong posteriors, which a max rule trusts<!--calc-->."
   Evidence: this sentence contains no arithmetic. §4 gives the authors' own two explanations: "may be indicative of an inherent difference between the audio and video features, or may mean that the performance is limited by the accuracy of the remaining clean stream." The second explanation does not fit the data, since MSP stays below video alone.
   Fix: remove the calc marker. Credit the authors' two explanations and note that the second is contradicted by Fig. 3. Keep the review's hypothesis as clearly its own inference.

5. **minor: the authors' limitation is paraphrased too strongly.**
   Text: "The authors flag the small speaker-dependent set (§6)".
   Evidence: §6 says only "We will be testing the new method on a larger dataset, which will enable us to do speaker-independent tests." It does not call the set small or flag it as a limitation.
   Fix: "The authors defer speaker-independent tests on a larger dataset to future work (§6)".

6. **minor: feature concatenation is called fixed-weight.**
   Text: "against about 39% for both fixed-weight baselines" (Verdict, `standing.paper` and the summary text).
   Evidence: concatenation is an unweighted single-stream HMM (Eq. 1-2). Only the product uses exponents 0.7/0.3 (Eq. 4).
   Fix: "against about 39% for feature concatenation and the fixed-weight product".

7. **minor: the usual-approach count leans on an in-collection sample that leaves out the target's own dynamic-weighting references.**
   Text: "30 of 39 earlier AVSR decoders (before 2005-03) keep the audio-visual balance fixed at test time, 11 with static weights and 19 with none described".
   Evidence: five of the eight decoders the target cites (Meier 1996, Heckmann 2002 EURASIP, Gravier 2002, Garg 2003, Heckmann 2001 ICASSP) adapt weights at test time. They are excluded only for lack of source text. The target itself says "many systems have tried to estimate suitable weights dynamically" (§1). The 19 "no weighting described" decoders include early-integration systems with no balance parameter, which inflates "keep the balance fixed". The Appendix discloses all of this, but the prose says "usual" without qualification.
   Fix: in the Usual approach line, add that among audio-visual decoders that weight streams at all, 9 of 20 adapt at test time, and that the target cites five more adaptive schemes (§1). Alternatively, report the counts with those five included as having no source text, as the lessons require.

Count: 7 findings (2 major, 5 minor).
