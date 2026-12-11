Evaluator: a language model separate from the writer

# Evaluation: Investigating the role of the Lombard reflex in visual and audiovisual speech recognition (isca-heracleous10_avsp)

Checked against: the target text (wiki papers/isca-heracleous10_avsp/source/sc_text.txt, AVSP 2010 ISCA Archive version, sha256 09ed73e6...); Potamianos and Neti 2003 (wiki text, Table 2 and Sec. 2.2); Ma et al. 2019 (wiki text, Tables 1-2, Sec. 5.2); notes.json; the three audits; Crossref for all six DOIs; arXiv for 1906.02112; OpenAlex for the Huang and Chen 2001 abstract.

## Findings

1. **major. M06 causal claim is contradicted by the prior the review itself read.**
   Text at fault: Verdict "behind the stream-weighted fusion of the time, which is why audio-visual recognition loses 11 to 15 points to audio alone on clean speech"; M06 "the missing weight produces this loss"; M06 state of the art "weighted fusion has not lost to audio on clean speech since 2003"; claims section "This follows from the fusion choice, not the modalities (M06 above)."
   Evidence: Potamianos and Neti 2003, Table 2. Their unweighted single-stream feature fusion also beats audio on clean speech: speaker-independent 1.52 (AU) to 1.46 (AVf), multi-speaker 0.84 to 0.81. That feature fusion projects the concatenated vector with LDA/MLLT and uses no stream weight (Sec. 2.2, "considering a single-stream"). So the stream weight is not what separates a loss from a gain. The obvious differences are elsewhere: no projection of the 54-dimensional raw concatenation, and weak geometric lip features (44% visual phoneme accuracy). The authors themselves blame "the confusions introduced by the visual input and the higher dimension of the feature vectors" (Sec. 3.6). The "since 2003" sentence is a universal claim backed by one citation.
   Fix: say it is an inference and name the actual differences: unprojected raw concatenation, no stream weight and weak visual features. Give the authors' own explanation credit. Drop "has not lost ... since 2003". Keep `behind` on design grounds only, because both weighting and projected feature fusion were available.

2. **major. M06 "usual approach" contradicts its own counts and uses a mention count as a design count.**
   Text at fault: "12 of 25 earlier audio-visual recognizers in the Appendix population weight the streams". The table cell reads "Stream-weighted multi-stream HMM, 12 of 25 prior (12)", and slots.json has `matched: 12`.
   Evidence: the audit key `dated_pattern_counts_<slug>` gives stream_weighted_fusion 12 and feature_concatenation_named 14 of 25. The Appendix says these counts include related-work mentions. By the review's own numbers, concatenation is named at least as often as weighting. The 12 is a mention count, not a count of studies that use the design.
   Fix: either classify the 25 by the fusion design each one actually uses, or set `matched` to null and describe the field as split. State the `behind` yardstick as "best comparable work". In the M06 text, name at least three earlier weighted systems that were read (the audit's read priors include Miyajima 2000, Potamianos 2003 and doi-10.1109-tasl.2008.2011515), so that the rule of at least three comparable works is visibly met.

3. **major. The "almost 10%" critique misstates what the paper averaged.**
   Text at fault: "It averages two speakers whose drops differ threefold".
   Evidence: Sec. 3.5 says "On average, a relative decrease of 9% in phoneme accuracy was obtained". That sentence sits in the male-speaker paragraph and averages 7% (70 dBA) with (44.16-38.94)/44.16 = 11.8% (80 dBA). The female 70-dBA drop is (43.19-33.78)/43.19 = 21.8%, and the text gives no female 80-dBA Lombard value. The conclusion's "almost 10%" therefore matches the male figure. It leaves out the larger female drop rather than averaging it in.
   Fix: "The conclusion's 'almost 10%' (§4) repeats the male average (§3.5) and omits the female 70-dBA drop of about 22%<!--calc-->, which the authors attribute possibly to tracking errors and missed frames (§3.5)."

4. **major. The M04 verdict and the "priority claim does not hold" rest on an abstract and on later work.**
   Text at fault: Verdict "was preceded by a 2001 test on Lombard speech ... The priority claim (§1) does not hold". M04 "Verdict: standard: not first, and not reproduced at scale". Appendix "Cited from its abstract: [[2]]".
   Evidence: the Huang and Chen 2001 abstract (OpenAlex) describes separately trained audio and visual HMMs, decoded asynchronously, and tested on "speech corrupted by various types of noise and speech with the Lombard effect". It does not say whether the video was recorded while the talker heard noise, whether visual-only recognition was tested, or what the results were. The target's claim concerns "visual-based automatic recognition experiments". The rules forbid resting a verdict on a paper that has not been read. "Not reproduced at scale" relies on [later] works (2018, 2019), which can never remove `ahead`.
   Fix: obtain and read Huang and Chen 2001. If that is impossible, narrow the wording to "an audio-visual recognizer had already been tested on Lombard speech in 2001". Remove "not reproduced at scale" from the verdict reason. Then decide rule (c) explicitly: if the 2001 work tested no visual-only condition, the first visual-only lip-reading test on Lombard speech may earn `ahead` under (c), with the later contradictions kept as a separate finding.

5. **minor. The review missed an internal inconsistency in the paper's relative gains.**
   Text at fault: "The 9% to 23% relative audio-visual gains (§4)".
   Evidence: for the male speaker, (57.4-48.09)/48.09 = 19.4%, but the paper says 16%. Also (52.24-40.41)/40.41 = 29.3%, but the paper says 23% (Sec. 3.6). For the female audio-visual baseline, (40.97-34.18)/34.18 = 19.9%, but the paper says 17%. The female Lombard-training figures (9.5% and 9.7%) match.
   Fix: add a bullet to "Where the claims outrun the evidence" showing that the stated percentages do not follow from the stated accuracies. Mark the arithmetic with <!--calc-->.

6. **minor. Own arithmetic in the first Verdict sentence is not marked.**
   Text at fault: "a 7% to 22% relative drop ... [[4]](#ref-4)." The paper states 7%. The 22% (and 11.8%) are computed by the reviewer.
   Fix: put <!--calc--> before the sentence's full stop.

7. **minor. The counts in M04 and M01 contradict themselves.**
   Text at fault: M04 "all 41 earlier lip-reading and audio-visual recognizers ... train and test on speech recorded in quiet with noise added to the audio; one tests in moving cars". The table shows "41 of 41" for M04 and M01.
   Evidence: the Potamianos 2003 CAR set has its own training partition recorded in stationary and moving cars (Sec. 3; Table 1). The M01 audit note itself says "In-car corpora train on speech recorded in real noise". Speech recorded in quiet is therefore 40 of 41 for testing and for training. The 41 is inferred from the absence of the Lombard keyword (0 of 41). It is a keyword count, not a design classification. "With noise added to the audio" is also not established for the visual-only recognizers.
   Fix: write 40 of 41 (1 in-car) for both slots, label the count as keyword matches, and drop "with noise added to the audio" or count it.

8. **minor. The state-of-the-art cells for M01 and M04 are not for the same task and condition.**
   Text at fault: the table cells "Lombard GRID, video-only, subject-independent: ... WER".
   Evidence: those numbers come from English fixed-grammar sentences, WER, an end-to-end model and unseen speakers (36/6/12 split, Ma Sec. 5.2). The target uses Japanese phoneme accuracy with speaker-dependent HMMs. The review's own standing says "no shared measure". Under the format rule the cell must be "–" when the condition differs.
   Fix: set both cells to "–" and keep the Lombard GRID comparison in the prose, with its deciding conditions.

9. **minor. The later evidence is described too strongly.**
   Text at fault: standing.basis "the later 54-speaker studies ... reach the opposite sign for mismatched visual models"; Verdict "later 54-speaker studies do not reproduce it".
   Evidence: Ma 2019, Table 2. The plain-trained model scores 27.84 on Lombard against 27.66 on plain speech. That is the same sign as the target, with a negligible size, evaluated on 12 test speakers. Only Marxer 2018 reports the opposite sign (+4%).
   Fix: "Ma et al. find a negligible drop (0.18 points WER) on 12 unseen speakers; Marxer et al. find mismatched visual Lombard speech recognized better".

10. **minor. The M01 confound is stated without the authors' counter-evidence, and its state of the art uses the less matched condition.**
    Text at fault: "no clean model with 100 more utterances is reported, so quantity and speaking style are confounded".
    Evidence: adding the Lombard utterances lowered accuracy on the clean test (male visual 44.16 to 43.41; female audio-visual 68.61 to 67.51; Secs. 3.5 and 3.6). A pure quantity effect would not predict that, so the data partly separate the two. Ma 2019 also reports a "(NL,0.25L)" condition in which a small amount of Lombard speech is added to plain training (Sec. 5.2, Fig. 4). That is closer to the target's design than L-L, which trains on Lombard speech only.
    Fix: acknowledge the clean-test drop in one clause. Use or name Ma's mixed-training condition for the M01 state of the art, or state that L-L trains on Lombard speech only.

11. **minor. Body length is at the cap.**
    Evidence: the text from Verdict to Appendix, rendered table included and comments stripped, is 7,069 characters (5,049 without the table).
    Fix: confirm how check_review.py counts the body. If the table counts, trim about 100 characters, for example the M04 "Usual approach" duplication with the Appendix.

12. **minor. There are process notes in the Appendix.**
    Text at fault: "Cited from its abstract: [[2]](#ref-2)." and "(topic table appended)".
    Fix: drop "(topic table appended)". After finding 4 is resolved, either read [2] and list it with the others, or remove the sentence.

13. **minor. Priors in the target's own reference list are not named for M01.**
    Evidence: the target cites audio Lombard ASR work: Hanson and Applebaum 1990 ("experiments with Lombard and noisy speech"), Wakao et al. 1996 and Ruiz et al. 1996 (refs [2] to [4]). Multi-style training of audio recognizers that includes Lombard-style speech dates to the 1980s (Lippmann et al., ICASSP 1987; verify before citing). The any-signal novelty rule makes these the stronger basis for M01 `standard` than the group's NAM paper alone.
    Fix: name at least one audio Lombard-training prior and label it as cited by the target where it is.

Citations checked: all six DOIs resolve to the stated titles, venues and years (Huang and Chen 2001 MMSP pp. 613-618; Marxer et al. 2018 Speech Communication 100:58-68; Heracleous et al. 2013 CSL 27(1):288-300; Ma et al. Interspeech 2019; Potamianos and Neti Eurospeech 2003; Heracleous et al. EURASIP JASP 2007:94068). arXiv 1906.02112 matches Ma et al. (v1 2019-06-05). The prior, [concurrent] and [later] labels are correct. The numbers taken from the target (44.16, 41.09, 38.94, 43.19, 33.78, 86.56, 75.46, 83.54, 68.61, 2,806) and from Potamianos (1.52, 1.29) and Ma (27.84, 27.66, 25.00) match their sources.

Count: 13 findings (4 major, 9 minor).
