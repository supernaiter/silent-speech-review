Evaluator: a language model separate from the writer

# Evaluation: Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions (doi-10.1109-tcyb.2013.2250954)

Version check: the source is the publisher's version of record (QUB portal PDF, CC BY 3.0; manifest sha256 dc495fe0...). Dating is correct: published online 8 April 2013 (received May 2012), so prior is before 2012-10 and [concurrent] runs 2012-10 to 2013-10. I checked the numbers below against that PDF, including its figures, which I rendered.

## Findings

1. **Major. The standing line and the Fig. 10 item miss that the journal's figures show the 2007 system.**
   - Text at fault (Verdict and verdict.json `prior_best`): "with 14.82% video-only WER where the journal has 12.11%". Also in "Where the claims outrun the evidence": "**Fig. 10** plots average weights at -30 dB, outside the tested range of -20 to 30 dB (§III-B)."
   - Evidence: Journal Fig. 10 matches Fig. 3 of the 2007 Interspeech paper point for point. The audio exponent is about 0.18 at -30 and -20 dB, about 0.24 at -10, 0.35 at 0, 0.45 at 10, 0.53 at 20 and 0.58 at 30. The video curve mirrors it, and both figures have the same -30 dB point. The 2007 paper used **eight** weightings (2007 §4) and mean-subtraction-only DCT features (2007 §3). The journal says it used six (§III-F). In journal Fig. 9 (log axis), the video-only line sits at about 14.5-15% WER at every SNR. That matches 2007's 14.82% and the journal's own 15.01% "with just mean subtraction" (§III-C). It does not match the 12.11% the text reports with variance normalisation.
   - Consequences: the 14.82 vs 12.11 contrast is not like-for-like. The matched figure in the journal is 15.01% (same normalisation as 2007), so there is no gain. The 12.11% stream likely never enters the integration experiments, which is an inference from the figures. The "-30 dB" point is not a stray value: it comes from the earlier eight-weighting system.
   - Fix: replace the 14.82/12.11 clause with "the journal's own matched video-only figure, 15.01% with mean subtraction only (§III-C), is no better than 2007's 14.82%". Rewrite the Fig. 10 bullet so it states the match with 2007 Fig. 3, including the -30 dB point and the eight weightings. State that the video-only curve in Fig. 9 sits near 15%, not 12.11%. Word both as observations from the figures. Add an author question: "Which configuration (number of weightings, visual normalisation) produced Figs. 9-14?"

2. **Major. The population is incomplete, and its boundary is not justified against the target's own reference list.**
   - Text at fault (Appendix): "population 71 unique AVSR decoders (69 prior, 2 [concurrent])". Also: "Cited by the target without source text in the collection, not counted: Estellers et al. 2012 (target reference 10), Heckmann et al. 2002 (reference 14), Gravier et al. 2002 (reference 19), Garg et al. 2003 (reference 20)." The Verdict depends on this: "none of the 15 earlier reliability-driven schemes".
   - Evidence: the population is the turbo-decoding review's filtered set, 71 of the 349 AVSR studies in the topic table. It is mostly ISCA papers, and nothing in the Appendix explains why this narrower boundary is used.
   - The target cites further AVSR decoders and reliability schemes that the Appendix does not name:
     - Adjoudani & Benoît 1996 [2], with weights as a function of audio SNR, which the target gives as its first example of dynamic weighting (§I item 1)
     - Heckmann et al. 2001 ICASSP "Optimal weighting of posteriors" [15]
     - Terry, Shiell & Katsaggelos 2008 ICIP "Feature space video stream consistency estimation for dynamic stream weighting" [16], dynamic weights driven by a video-reliability measure
     - Rajavel & Sathidevi 2010 [9]
     - Dupont & Luettin 2000 [12]
     - Nefian et al. 2002 [13]
     - Luettin et al. 2001 [6]
     - Zhang et al. 2002 [17]
     - Huang & Visweswariah 2009 [8]
   - Pre-2012 AVSR decoders with source text in the collection that are missing from the population:
     - Patterson, Gurbuz, Tufekci & Gowdy 2001, "Noise-based audio-visual fusion for robust speech recognition" (isca-patterson01-noisefusion), a noise-driven fusion design
     - the CENSREC-1-AV baseline recogniser (isca-tamura10_avsp, 2010)
     - Chaloupka 2004 (isca-chaloupka04_interspeech)
   - Fix: name every AVSR decoder the target cites, saying which have no source text. Add Patterson 2001 to the reliability-driven count, and justify the 71-study boundary or widen it. Word the Verdict's count as "at least 15". Adding Terry 2008 would also give a pre-target scheme that weights the video stream by its own reliability.

3. **Minor. The video-degradation count of 6 of 69 is low, and one design label is wrong.**
   - Text at fault (Appendix and M06 section): "Corrupted video is earlier practice too: 6 of 69 earlier decoders degrade it". In the audit, isca-potamianos03_eurospeech is labelled "no stream weighting described in the main text".
   - Evidence: Potamianos et al. 2003 Eurospeech ("Audio-visual speech recognition in challenging environments") uses a two-stream HMM. Its exponent is "set to a global, database-dependent value" and is "estimated to minimize the word error rate (WER) on a held-out dataset", so it is a static design, not "none". It evaluates real office and automobile video, where face detection falls to 84% (SA) and 72.4% (SI, automobile) and visual-only WER triples, together with degraded audio. That meets the review's own rule ("synthetic distortions or real tracking failures").
   - Dean et al. 2007 AVSP [5] says that "Video degradation through decreasing the JPEG quality factor was also considered" (results not reported). This is a borderline case and should at least be noted.
   - Fix: count 7 of 69 (8 if Dean is counted) and relabel Potamianos 2003 as static. The usual-approach total of 52 is unchanged. Cite Potamianos 2003 beside Heckmann 2003 as an earlier evaluation in which both streams are degraded, from another group.

4. **Minor. The "no shared measure" standing leaves out the nearest result from another group.**
   - Text at fault: "No other group reports this protocol, speaker-independent isolated XM2VTS digits cut at forced-aligned boundaries". The basis says "No other group reports isolated XM2VTS digits with this split".
   - Evidence: Dean et al. 2007 AVSP [5] trains on the same 200 'client' speakers and tests on the same 95 'impostors' of XM2VTS digits. Its task is continuous digits with speech-babble noise and a separate tuning session. That makes it the closest result from another group on the same speakers, and it is already cited as [5].
   - Its separate tuning session is also a useful contrast to the target's choice of the number of weightings and the Oracle weight on test speakers.
   - Fix: in the standing (verdict.json `basis` and Verdict), add "the nearest other-group result on the same 200/95 speaker split is continuous-digit recognition under babble noise [5], a different task". Cite [5] in the "Selection on the test speakers" bullet as an example of tuning on a held-out session.

5. **Minor. The State-of-the-art line describes AV-RelScore's condition wrongly and is out of date.**
   - Text at fault: "with lip occlusion and audio noise on LRS3, AV-RelScore (2023) goes from 2.95% WER clean to 9.41% at -5 dB". The same wording appears in verdict.json `today` ("LRS3, lip occlusion plus noise at -5 dB, 9.41% WER").
   - Evidence: Hong et al. Table 1 has three visual-corruption groups: Occlusion, Noise and Occlusion+Noise. 2.95→9.41 is the **Occlusion+Noise** group, where the video gets both patch occlusion and visual noise. With lip occlusion alone, the LRS3 figures are 2.91→8.70.
   - A later result beats AV-RelScore under joint corruption. DPC-Net (arXiv 2605.01673, 2026, Table VI) reports 9.1% WER on LRS2 with patch occlusion at -5 dB, against 11.3 for AV-RelScore as published (10.8 re-trained) in the same table. The published topic table already records this under the Watch-or-Listen review's key.
   - Fix: write "occlusion plus visual noise" (or use 8.70 for occlusion alone). Name the 2026 LRS2 joint-corruption result as today's frontier, or say why the LRS3 row is kept. The state-of-the-art cell stays "–".

6. **Minor. The Oracle result is called the paper's strongest without saying where it holds.**
   - Text at fault: "The new evidence is the Oracle ... it is the paper's strongest result, shown only as a log-scale plot (Fig. 9)". In the Verdict: "an Oracle of fixed weights that MWSP beats 'on average' under audio noise (§III-G)".
   - Evidence: read from Fig. 9, the Oracle curve lies at or below MWSP from 15 to 30 dB SNR. MWSP's average advantage comes from -5 to 10 dB.
   - Fix: add "below about 10 dB SNR, as read from Fig. 9; at 15-30 dB the Oracle is as good or better", marked as read from the figure.

7. **Minor. A quote from later work is given more weight than its wording supports.**
   - Text at fault: "the [later] statement that corruption of both streams 'is not well addressed' [3] overlooks this work".
   - Evidence: Hong et al. write "where audio inputs and visual inputs are both corrupted, which is not well addressed in previous research directions". "Not well addressed" is not a claim that nobody has done it. Joint corruption had been tested in 2003 (Heckmann [8]; Potamianos 2003, see finding 3) and in 2007 [2].
   - Fix: "understates HMM-era work that corrupted both streams, from 2003 [8] and by this group in 2007 [2]".

8. **Minor. Banned wording appears in the Appendix.**
   - Text at fault: "Counts: 7,345 unique studies slot-filled for M06; topic table 349 unique AVSR studies by pattern match".
   - Evidence: the writer lessons ban "pattern match" in any published text except the rendered matched_tier label, with "keyword matches" as the replacement. The whole-collection "slot-filled" total adds nothing to a design count.
   - Fix: "topic table 349 unique AVSR studies by keyword matches". Drop the 7,345 total or give it in plain words.

9. **Minor. The novelty bound for the posterior-maximisation design should be stated, and its origin credited.**
   - Text at fault: "Posterior maximisation is the rarest adaptive design: both earlier instances are by this group".
   - Evidence: a keyword check of the main text of 212 audio-visual papers from 1990-2013 in the collection ("stream posterior", "maximum posterior", "posterior union", posterior entropy or dispersion) found posterior maximisation only in the two Seymour papers. The claim therefore holds within the collection.
   - The max-over-stream-combinations idea comes from Ming et al.'s posterior union model (target ref. [24], 2006, audio subbands), whose authors include J. Ming.
   - Fix: add "within the 69-study population" and credit the posterior union model [target ref. 24] as the same group's audio-only precursor of the selection rule.

The verdicts that every component is standard are consistent with the rules. MWSP, its jitter test, the comparison with the posterior union model and the both-stream corruption all appear in the same group's 2007 paper. MSP and MPEG-4 corruption appear in the 2005 paper. Joint audio and video corruption with entropy-driven weighting dates from Heckmann 2003. No contribution was found that would earn an `ahead`. Findings 1 and 6 make the journal's added evidence weaker than the review says. The DOIs and arXiv ids checked match their titles: TCYB.2013.2250954, Interspeech.2007-282 (pp. 654-657), Interspeech.2005-375, Interspeech.2006-380 (Shao & Barker), ICSLP.2000-643 and CVPR52729.2023.01801.

Findings: 9 (2 major, 7 minor).
