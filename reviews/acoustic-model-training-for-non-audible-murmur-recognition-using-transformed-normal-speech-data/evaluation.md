Evaluator: a language model separate from the writer

Evaluation of the review of Babani, Toda, Saruwatari, Shikano, "Acoustic Model Training for Non-Audible Murmur Recognition Using Transformed Normal Speech Data", ICASSP 2011 (wiki pid icassp2011-babani-transformed-nam-sat, merged with naist-babani-nam-sat / oa-W2270281106). Date: 2026-12-12.

Sources checked: the ICASSP text and PDF (Fig. 5 and Fig. 4 rendered and measured at 400 dpi), the thesis NAIST-IS-MT0951142 text and PDF (Figs. 17 and 19 rendered), Jou et al. 2004 (Secs. 2.1-2.2, 3.2-3.6), Toda et al. 2009 (Secs. 5.1-5.2, Table 1), Nagai 2009 thesis (front matter, evaluation set), the M03 audit candidate decisions, Crossref records for all six DOIs and for the target's reference 7.

## Findings

1. **major. Standing omits the best result of the merged first-public version.**
   Text at fault: "At publication the best system reached about 70.6% word accuracy [1]" (Verdict, first sentence; also `standing.paper`, `short`, M03 State of the art "about 70.6% (2011) is the latest value"), and the Appendix/ref. 1 framing "the first author's master's thesis reporting the same experiments".
   Evidence: the review dates the target by the thesis (first public 2011-02-02) and merges the two records, but the thesis does not report the same experiments only. Thesis Fig. 19 (p. 31) has a fourth bar, "SAT+MAP", at about 71.2% word accuracy on the same 41-speaker test set (bars read: 68.8, about 70.4, about 70.6, about 71.2), and Sec. 6.4 says "Gain in accuracy was increased even more when SAT with factorized transforms was combined with MAP adaptation." The abstract of the thesis also lists MAP among the proposed additions. Under the review's own dating, the best figure first made public is about 71.2%, not 70.6%, and the ICASSP paper drops the MAP variant. The review never mentions MAP at all.
   Fix: either (a) keep the thesis as first public and give the standing as about 71.2% (SAT with factorized transforms plus MAP, thesis Fig. 19, read from the figure, no interval shown) with the ICASSP subset at about 70.6%, or (b) date the standing by the ICASSP version and say the thesis reports a further MAP variant at about 71.2%. In both cases correct "reporting the same experiments" to "reporting these experiments plus a MAP variant", and add one sentence in the claims section that the ICASSP paper omits its best thesis variant (and that the MAP bar carries no interval, so its gain over 70.6% is unsupported). Keep the comparison with 72.58% [2] labelled as another protocol; 71.2% is still below it.

2. **minor. The M03 verdict reasoning does not state why a design difference the review itself establishes is not `ahead`.**
   Text at fault: "New among the 21 earlier studies (Appendix) is only the estimator: the mapping is learned without parallel recordings, inside SAT ... 0 of 21" and "Verdict: standard. A 2004 idea with a better-founded estimator".
   Evidence: SKILL step 4 rule (a) and review-format rule 7 allow `ahead` by design when none of N earlier studies has the design and the deciding prior was read; the Appendix reports 0 of 21 and Jou et al. was read. The strict rules also require repetition, and the paper reports one corpus with no per-speaker breakdown, so `standard` is defensible, but the review never names which repetition is missing; it rests the call on the 2004 idea instead.
   Fix: one sentence: "The estimator is new (0 of 21, Appendix), but its gain is shown on one test set with no per-speaker results or second corpus, so the component stays standard." Alternatively grade it `ahead` (design) and keep the near-touching intervals as a separate finding.

3. **minor. Jou et al. already ran constrained-transform SAT on the transformed normal-speech data; the review leaves this to the reference note.**
   Text at fault: "Jou et al. estimated their regression on simultaneous close-talking and throat recordings of normal speech, so it changed the channel only [3]. Babani et al. need no parallel data and let the transforms absorb the change ... none of the 21 earlier studies estimates such a mapping without parallel recordings or inside SAT".
   Evidence: Jou Sec. 3.4 confirms the regression is estimated on parallel normal-speech recordings ("To find the phone-based transformations, the normal speech data are used ... we applied it to the BN data to simulate the throat microphone data for re-training"), and Sec. 3.5 then applies FSA-SAT ("speaker adaptive training (SAT) can be applied together with FSA to the re-training procedure, and it is called FSA-SAT"), FSA being constrained model-space adaptation. Jou Sec. 3.3 also retrains on Broadcast News passed through a hand-set sigmoidal low-pass filter, i.e. a transform of the training data that needs no parallel recordings (designed, not estimated). The review's distinction (the domain mapping is itself the SAT transform, estimated without parallel data, covering speaking style) survives, but it is narrower than the body suggests.
   Fix: add to the M03 section: "Jou et al. also trained FSA-SAT on the regressed data (Sec. 3.5) and tried a fixed low-pass filter on the training data (Sec. 3.3); what is new here is that the normal-to-murmur mapping is the SAT transform itself, estimated without parallel data."

4. **minor. Interval width read slightly low.**
   Text at fault: "intervals of about 0.7 points" (M03 section; notes t3; verification_status).
   Evidence: measured on ICASSP Fig. 5 (gridlines 0.5 points apart, 73 px per point at 400 dpi): bar tops 68.7 / 70.3 / 70.55, upper whiskers 69.49 / 71.08 / 71.37, i.e. half-widths of about 0.78, 0.76 and 0.82. The qualitative statements hold: the conventional upper whisker (about 69.5) and the Sec. 4.1 lower whisker (about 69.55) almost touch; the 4.1 and 4.2 intervals overlap almost entirely. Bar readings 70.4 and 70.6, and "about 1.6 and 1.8 points", are correct.
   Fix: "intervals of about ±0.8 points".

5. **minor. Target's reference 7 mislabelled [concurrent].**
   Text at fault: Appendix "the target's reference 7 (IEEE TASLP 2010, [concurrent])".
   Evidence: Heracleous, Tran, Nagai, Shikano, IEEE TASLP 18(6), doi 10.1109/TASL.2009.2037398; the Crossref record was created 2009-12-01 (early access), print 2010-08. First public about 2009-12 is more than 6 months before 2011-02, so it is prior. It probably belongs among the "normal-speech initial model then adaptation" designs, changing 19 of 21 to 20 of 22 if included.
   Fix: relabel as prior, add it to the prior denominator (or state why it is excluded), and update the counts in the M03 section and slots.json.

6. **minor. Absence claim about later work not backed by an Appendix figure.**
   Text at fault: "no later study reports this task" (Verdict) and "No later study reports multi-speaker murmur dictation" (M03 State of the art); `standing.today` is null.
   Evidence: the claim appears correct (in the collection, later NAM papers are enhancement, conversion, whisper recognition with VTS [ISCSLP 2012] or Tamil wheelchair commands [2016], none on multi-speaker Japanese murmur dictation), but the Appendix gives counts for prior and concurrent studies only, and the format rules require absence wording to refer to an Appendix count.
   Fix: add the number of later candidates and how they were decided to the Appendix, refer to it in the sentence, and fill `standing.today` (e.g. "no later result on multi-speaker murmur dictation; about 70.6% (71.2% with MAP in the thesis) remains the last value").

7. **minor. Body slightly over the cap.**
   Text at fault: the whole body before "## Appendix".
   Evidence: my count with citation links collapsed to [n] and calc markers removed is about 7,116 characters (7,310 raw), against the 2,500-7,000 limit. The counting rule of check_review.py may differ (table handling), so verify with the gate.
   Fix: if the gate agrees, trim, e.g. merge the "Motivation" bullet into the "Unseen triphones" bullet and shorten the M03 "Usual approach" paragraph; finding 1 adds text, so trimming is needed anyway.

8. **minor. Process wording in the Appendix and a duplicated label.**
   Text at fault: "(topic table, appended)" in the Appendix; reference 7 reads "Later; ... [later]".
   Evidence: writer lessons ban process notes in the Appendix ("appended" describes how the table was handled, not the literature); the double label is cosmetic.
   Fix: drop "appended"; keep one [later] label.

## Points checked and found correct

- Standing "no shared measure": confirmed. Toda et al. 2009 Sec. 5.1: 58 speakers, 20 test utterances each, 6-fold cross-validation, 60k-word trigram, 2,189 shared states, iterative MLLR from SAT-SI-Normal, 72.58±11.24%. Nagai 2009 uses the same 58-speaker set. The target uses 42 training / 41 test speakers, 1,023 test utterances, 63k-word bigram, HDecode with CMLLR (thesis Sec. 6.2 says the decoder and silence models changed). No earlier or later paper in the collection (Nakajima, Heracleous, Toda, Nagai, Tran, or later NAIST work) uses the 41-speaker bigram set; the thesis and the ICASSP paper are the only reports.
- Jou et al. 2004 did transform normal-speech training data and retrain (Sec. 3.4, quoted above); "cited only as a throat-microphone example (Sec. 1)" is correct for both the ICASSP paper ([2]) and the thesis ([11]).
- Other precedents: Heracleous ASRU 2003 (iterative MLLR from normal-speech models) is described correctly; the target credits NAM-to-speech conversion [11] in Sec. 1, as the review says; the style-mixed ("pooled multi-style") model of Toda 2009 Sec. 5.2/Table 1 exists (one speaker).
- Dating: thesis dated 2011-02-02; the same month an IPSJ SIG report (2011-SLP-85) appeared; ICASSP May 2011. First public 2011-02 and the window 2010-08 to 2011-08 are right.
- Baseline selection: thesis Fig. 17 is titled "Change of WACC for test data over SAT-SI-Normal iterations" and the text takes "The best accuracy with this method was 68.8 %"; the review's point stands.
- Table 1 figures (298 speakers, 46,980 utterances, 84.4 h; 42 / 8,893 / 15.5 h; 41 / 1,023 / 1.83 h), 3,300 triphones, 16 Gaussians, 104 / 110 transforms, 256 style transforms, 1,115 unseen triphones, "slight improvement", "approximately 2%", footnote on differing conditions: all match the text. Relative error cuts of 5-6% check out.
- DOIs and venues: all six DOIs match title, venue, pages and year in Crossref (ICASSP 2011 pp. 5224-5227; Interspeech 2009 pp. 632-635; Interspeech 2004 pp. 1493-1496; ASRU 2003 pp. 73-76; ICSLP 2002 pp. 653-656; Interspeech 2014 pp. 2420-2424). Nagai thesis number and repository URL match.
- No Japanese, no banned pipeline vocabulary before the Appendix, `short` has no slot codes, state-of-the-art cells are all "–", no M12 section.

8 findings: 1 major, 7 minor.
