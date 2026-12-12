Evaluator: a language model separate from the writer

# Evaluation: Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition (isca-ma19b-lombard; arXiv 1906.02112)

Sources checked: target text (papers/isca-ma19b-lombard/source/text.txt, ISCA archive version, Tables 1-2, Secs. 1-6, reference list); Marxer et al. 2018 (open-access copy, White Rose eprint 130687, Secs. 1, 4.2, 6.2-6.4, Table 4); Heracleous et al. 2010 (papers/isca-heracleous10_avsp, Sec. 3); Petridis et al. 2018 (papers/arxiv-1802.06399); AVSRBench (papers/arxiv-2609.10366-avsrbench, Secs. III, IV-C, Tables V-VI); cvpr26-huang-mldvc; the two topic audits, notes.json, slots.json, verdict.json, <slug>.json. DOIs checked against the DOI registry and arXiv ids against the arXiv API.

Confirmed correct: Table 1 (23.57 / 26.05 / 25.59) and Table 2 (25.00 / 27.84 / 27.66 frontal; 39.45 / 47.61 / 47.47 profile); the 0.46, 0.18 and 0.14 point gaps; relative gains of 10.2% and 17.1%; Marxer Table 4 (41.3 / 45.9 / 51.0% keyword accuracy, std. error 0.7) and the 9.4% keyword-error reduction; Marxer's leave-one-out design (model trained on 54 x 49 utterances, every test speaker seen); Heracleous 2010 with two speakers and 100 Lombard sentences added to clean training; Petridis 2018 absolute drops of 3.3 and 8.3 points, subject-independent, not cited by the target; the "opposite sign" point (see finding 6); "NL, 0.25L" = 125% of the plain set; all DOIs and arXiv ids match their titles; chronology labels (Michelsanti arXiv 2018-11 prior; AVSRBench 2026-09 later) are right.

## Findings

1. **major. The `ahead` verdict on M04 rests on two read priors, not three.**
   Text at fault: "ahead of the four earlier Lombard recognition studies, none of the three read holding speakers out (Appendix)" (Verdict); "None of the three read holds speakers out (Appendix)" (M04); Appendix "held-out speakers in the three read: 0".
   Evidence: the four earlier Lombard recognition tests are Huang & Chen 2001 [6], Heracleous et al. 2010 [5], Heracleous et al. 2013 [7] and Marxer et al. 2018 [2]. The audit's read entries for this review are Marxer 2018, Heracleous 2010 and Petridis 2018 (arxiv-1802.06399), and the Appendix list of papers read is [2], [5], [8], [4], [9]. Petridis 2018 is a speaking-mode study, not a Lombard test. So only two of the four Lombard tests were read. Heracleous 2013 is known only through Marxer's one-line description ("two sub-studies one with only 4 speakers and the other with 3"), which does not give the speaker split. Huang & Chen 2001 is marked "speaker split not stated" in the audit. With four- and three-speaker sub-studies, leave-one-speaker-out testing in Heracleous 2013 is plausible, and nothing read rules it out. The rules require the deciding priors behind an `ahead` by design to be read.
   Fix: read Heracleous 2013 (CSL 27(1), doi:10.1016/j.csl.2012.06.003) and Huang & Chen 2001 at the method passage, add them to read_fulltext as role prior, and state their speaker split. If either cannot be read, bound the claim to what was read: "none of the two earlier Lombard tests read, [5] and [2], holds speakers out; [6] and [7] do not report a split in the passages available". Correct "three read" to "two" in all three places either way.

2. **major. The usual-approach count is a keyword count presented as a design count, and its label is false for part of the population.**
   Text at fault: "161 of 166 earlier lip-reading and audio-visual recognizers in the Appendix population train and test on speech recorded in quiet" (M04, and the same count in M01); table cells "Speech recorded in quiet, 161 of 166 prior recognizers (161)" and "Training on speech recorded in quiet only, 161 of 166 prior recognizers (161)"; slots.json M01/M04 `matched: 161`.
   Evidence: in candidate_decisions the 161 entries are labelled "speech recorded in quiet; Lombard and noise-produced speech not named in the main text", so the class is the absence of a keyword. The Appendix calls it "pattern match, main-text keyword classification". The class includes broadcast-TV recognizers such as Lip Reading Sentences in the Wild (arxiv-1611.05358), Lip Reading in the Wild (w2594690981-lrw) and zero-shot in-the-wild keyword spotting (arxiv-1807-08469). Their speech was not "recorded in quiet" under controlled conditions; it is simply not Lombard-elicited by design. The rules say table counts are design counts and that mention or keyword counts are labelled as such or carry `matched=null`.
   Fix: reword the design as what the classification measures, e.g. "no Lombard-elicited or noise-produced speech in training or test data (161 of 166, keyword classification of main texts)", and drop "recorded in quiet". Otherwise set `matched` to null in slots.json and remove the count from the table cells. Also remove the duplicated "(161)" after "161 of 166 prior recognizers".

3. **minor. The novelty of the M04 design should be stated against the group's own 2018 protocol.**
   Text at fault: "Verdict: ahead, by design, repeated over 12 test speakers and two camera views."
   Evidence: Petridis et al. 2018 had already trained end-to-end lip readers on one speaking style and tested held-out subjects on another ("We conduct subject independent experiments ... train on one speech mode and test on all other modes"). The review handles this fairly by calling it the closest design and noting that the target does not cite it. But the `ahead` sentence does not say that what is new is the Lombard condition, not the held-out-speaker style-mismatch protocol.
   Fix: "ahead, by design: the first held-out-speaker test on Lombard speech; the held-out-speaker style-mismatch protocol itself comes from the group's 2018 study [8]."

4. **minor. The AVSRBench model is described wrongly in verdict.json and notes.json, and its test set is not shown to be Lombard-only.**
   Text at fault: verdict.json `standing.today` "64.88% frontal video-only WER for an LRS3-trained model scored on all speakers"; notes s1 "LRS3-trained Auto-AVSR". In the body: "the closest later figure, 64.88%" and "the later 64.88% frontal figure ... on Lombard speech".
   Evidence: AVSRBench Sec. III says Auto-AVSR "is trained on 3,448 hours of AV data (LRW, LRS2, LRS3, VoxCeleb2, AVSpeech)". Table VI gives 64.88 frontal VO, and Sec. IV-C says "Results include the entire dataset". The benchmark does not state that the corpus's plain utterances were excluded. The value 64.88 itself is right, and so is "trained elsewhere / on other data" in the body.
   Fix: in verdict.json, write "an Auto-AVSR model trained on 3,448 h of other audio-visual data, scored on the whole Lombard GRID corpus without in-domain training". In the body, write "scored on the whole corpus" instead of implying a Lombard-only test.

5. **minor. A later in-domain Lombard GRID result is missing from "today".**
   Text at fault: "no later study varies the share" and "No later result on the same split" (standing.today).
   Evidence: cvpr26-huang-mldvc trains Auto-AVSR on Lombard GRID data and reports an offline audio-visual WER of 4.93% (and 3.06% CER) on its Lombard-Grid test set before video-conference transmission. It is not video-only and its split is not the target's, so it does not change the video-only standing. But it is the best later audio-visual figure on the corpus, while the target reports audio-visual results only as curves.
   Fix: add one sentence or a reference [later] in the M04 or M01 state-of-the-art line, labelled as audio-visual, on a different split and with in-domain training, or say why it is excluded.

6. **minor. The "correct estimate" bullet argues against a claim that the data support.**
   Text at fault: "**"Correct estimate" of visual performance (§5.2, §6).** It rests on gaps of 0.14 to 0.18 points from one run per condition; Marxer et al. report a standard error of 0.7 points on this corpus."
   Evidence: a gap smaller than any plausible spread is consistent with "NL-NL is a correct estimate of NL-L", so a missing run spread cannot undo that conclusion. Marxer's 0.7 is the standard error over utterances of GMM-HMM keyword accuracy, not a run-to-run spread of WER, so it is a cross-metric yardstick. The real overreach is elsewhere. §5.1 reads a worse result as "a slight improvement", which the review already establishes correctly: Table 1 gives NL-L 26.05 against NL-NL 25.59, so WER is higher on Lombard test speech, and Table 2 has the same sign. And the paper does not explain why it contradicts Marxer's significant +4.6-point keyword gain (t = 3.97, p < 0.001).
   Fix: replace the bullet with the unexplained contradiction: "Marxer et al. found plain-trained lip readers significantly better on Lombard speech (+4.6 keyword points, t = 3.97, p < 0.001); the paper's plain-trained models are slightly worse on it in all three comparisons and the paper does not reconcile the two beyond 'not entirely consistent' (§5.1)." Keep M12 out of it, per the rule on M12.

7. **minor. A replication is asserted across metrics and protocols.**
   Text at fault: "The Lombard-training gain replicates the earlier corpus study in relative terms, about 10% fewer word errors here against about 9% fewer keyword errors there" (Verdict), and the similar sentence in M01.
   Evidence: the first figure is the relative WER reduction on all six words with held-out speakers. The second is the relative reduction in keyword (letter and digit) errors with seen speakers. The rules say not to compare numbers across different metrics or protocols as like-for-like. Both arithmetic results are right.
   Fix: "points the same way as the earlier study (relative error reductions of about 10% in WER here and about 9% in keyword errors there, on different metrics and speaker splits)".

8. **minor. An absence claim has no support.**
   Text at fault: "no later study varies the share" (M01, State of the art).
   Evidence: the M01 audit has no later-work search for share sweeps; its recall sample is empty and `fulltext_pattern` is null. cvpr26-huang-mldvc trains on the mixed corpus without varying the share, which is consistent with the claim but was not cited for it.
   Fix: refer to the Appendix count of later Lombard-trained recognizers checked (name them), or drop the clause.

9. **minor. The LinkedIn summary file is missing.**
   Evidence: there is no linkedin.txt in /home/user/lw/investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition/, nor in the mount work dir. 186 sibling work dirs under /home/user/lw/ carry one. Nothing therefore records that the paper is also on arXiv (1906.02112, v1 2019-06-05, v2 exists), and there is nothing to check against the review.
   Fix: write linkedin.txt in the sibling format: title with authors, venue and date; standing; against the field; reservations. Give the arXiv id with the Interspeech DOI, and use the corrected wording from findings 1, 4 and 6.

10. **minor. The bibliographic line repeats the year.**
    Text at fault: "Interspeech 2019, 2019."
    Fix: "Interspeech 2019."

Format: English only; no banned or pipeline words before the Appendix (checked: slot-filled, pattern match, keyword match, ledger, wiki, (inference), single run, not read, inherited, triage, metadata); body is 6,774 characters as the gate counts it (within 2,500-7,000); `short` has no slot codes; there is no M12 section; state-of-the-art cells are filled only for M04 on its own task.

Count: 10 findings (2 major, 8 minor).
