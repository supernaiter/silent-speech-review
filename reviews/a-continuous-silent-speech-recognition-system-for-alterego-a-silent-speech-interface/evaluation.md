Evaluator: a language model separate from the writer

# Evaluation: A Continuous Silent Speech Recognition System for AlterEgo (oa-W2992647453)

Checked against: the thesis at papers/oa-W2992647453/source/text.txt (MIT M.Eng. thesis dated June 2019, submitted 2019-05-24, DSpace hdl 1721.1/123121; the source is the target itself), and the source texts of Meltzner 2018, Deng 2014, Elmahdy and Morsy 2017, Wand and Schmidhuber 2016 (isca-wand16_interspeech), Wand, Schultz and Schmidhuber 2018 (isca-wand18_interspeech), plus the citing tables in doi-10.3390-s23125575 / pmc-10303480-speechhand.

Verified correct: the 14.8 / 10.7 / 16.4 / 11.4 / 17.3 / 11.5 / 26.2 / 102.4 / 345.8 / 40 WPM values and their locations; the 43.5% and 27.7% relative reductions and the 316.3 bits/min recomputation (Wolpaw formula, N=20, 102.4 WPM gives 316.3 for P=0.852 and 345.8 for P=0.893); CTC beats the dual classifier on all four rows of Table 5.1; Meltzner 2018 8.9% WER (2200 words, >1200 phrases) and the 5.8% "upper bound" / 6.8% grammar passage; Deng 2014 Table 6 mean 11.2% and the 199-sentence validation set; Elmahdy and Morsy 8.44% (microphone + EMG channel 1); Benster 2024 12.2% on the Gaddy benchmark (arXiv 2403.05583, first public 2024-03, correctly labelled later); the 21 / 15 / 11 / 2 / 1 / 1 / 6 tally matches the per-study decisions in the audit; no earlier CTC recognizer on silent EMG was found (Wand 2016 and Wand 2018 are DNN-HMM systems, and 2018 uses the audible part only). DOIs and arXiv ids match their titles; thesis year, degree, institution and handle URL are right. No linkedin.txt is present (correct, not an arXiv paper). Body length about 6,800 rendered characters (within limit); no banned vocabulary before the Appendix.

## Findings

1. **Major — "the defensible figure is 14.8%" (M12 section; also verdict.json `short` and `standing.paper`).**
   Evidence: the thesis gives two "final" values for the same CNN+CTC model without a language model on the 20-word set: 14.8% (Sec. 4.2.3; Table 5.1 caption "The final accuracy/error rates") and 16.4% (Sec. 4.3: "this results in a final error rate of 11.4%, rather than the 16.4% error rate without the use of a language model"). Sec. 3.3 says "most of the experiments reported in Chapter 4 use test sets evaluated during training time", and Fig. 4-2 plots test error across epochs. The thesis never says how the reported epoch was chosen, so 14.8% is as exposed to test-set monitoring as 10.7%; the lower of two "final" values is the one an epoch pick on the test set would produce. The review cites the discrepancy only as an inconsistency (claims-outrun bullet 1) and then names the lower value as the defensible one.
   Fix: replace with "no figure is free of test-set monitoring; without the language model the thesis reports 14.8% (Table 5.1) and 16.4% (Sec. 4.3), and 16.4% is the conservative value". Update `short` and `standing.paper` to "14.8-16.4% without a language model". In Verdict sentence 4, separate the two problems: the language model affects 10.7%, and test-set evaluation during training affects every reported value.

2. **Minor — "Selection adds to it" (M12) and "test sets are evaluated during training" offered as making results not held out (Verdict).**
   Evidence: Sec. 3.3 states that test sets were evaluated during training "for the sake of consistency"; it does not state that checkpoints or hyperparameters were chosen on them. That selection happened is an inference (made likely by finding 1's two "final" values).
   Fix: "the thesis evaluates test sets during training (Sec. 3.3) and does not say how the reported epoch was chosen; the two different 'final' values (14.8% and 16.4%) suggest a choice among epochs".

3. **Minor — "test sentences included" / "the n-gram counts include the 50 test sentences" (M12, Verdict, `short`) stated as fact.**
   Evidence: Sec. 4.3 says only "the bigrams and trigrams of the sentences in the dataset of interest". Inclusion of the test sentences is an inference, but a strong one the review leaves out: the 200 sentences were generated to "share very few bigrams with other sentences" (Sec. 3.2.3), and the 10-word set has a hard no-shared-bigram rule (Sec. 3.2.2). An n-gram model counted on the 150 training sentences alone would therefore halve the score of nearly every correct test hypothesis, so it could not lower error by 4.1 points.
   Fix: word it as an inference and give that argument in one sentence, e.g. "Sec. 4.3 counts n-grams over 'the sentences in the dataset of interest'; because the sentences were built to share almost no bigrams (Sec. 3.2.3), counts from the training sentences alone would penalize correct test transcripts, so the 4.1-point gain implies the 50 test sentences are in the counts." With this, the M12 conclusion about 10.7% stands. Combined with finding 1, it undoes 10.7% as a held-out result, but it does not leave 14.8% as a clean figure.

4. **Minor — "CTC decoded ... throat EMG with a microphone in 2017 [5]" (Verdict) and "Elmahdy and Morsy ... murmured phrases ... 8.44% word error with a microphone plus one throat EMG channel" (M06).**
   Evidence: Elmahdy and Morsy have subjects murmur at "12 ± 2 dB" with a close-talk microphone. The microphone alone reaches 9.44% WER and adding EMG gives 8.44% (Sec. III, Tables 1-2), so their CTC model mainly decodes audible acoustic input. As a CTC precedent on a silent sensor it is weak. It is also the only "CTC 1" in the earlier-study count, even though the inclusion rule requires "silently articulated speech".
   Fix: describe it as "CTC on audible murmurs recorded by a close-talk microphone, with one EMG channel adding 1 point (9.44% to 8.44%)". Either move it out of the silent count (CTC 0 of 14 classified) or flag it as a boundary case in the Appendix.

5. **Minor — M06 verdict reasoning does not address the first-demonstration route to `ahead`.**
   Text: "The thesis is the earliest in this population to train CTC on EMG alone (Appendix), but a 20-word vocabulary does not show it outperforming those systems. Verdict: standard."
   Evidence: review-format rule 7 allows `ahead` for a first demonstration, so not outperforming earlier systems is not the deciding test. The review's own finding (no earlier CTC on silent EMG; confirmed above against Wand 2016/2018) is a candidate first demonstration. Its result is repeated across four datasets, but the number of users is unstated.
   Fix: state the rule explicitly. Moving a known objective (CTC in acoustic ASR, and in silent lip video in 2016 [4]) to a new signal, shown for an unstated number of users (probably one) in one session per dataset, without repetition across users or sessions, does not meet the repetition requirement for `ahead`. Keep `standard` on that basis.

6. **Minor — missing concurrent same-group study: "[concurrent]: 0" (Appendix) and M13 "ALS and MS use without data".**
   Evidence: Kapur, Sarawgi, Wadkins, Wu, Hollenstein and Maes, "Non-invasive silent speech recognition in multiple sclerosis with dysphonia" (Machine Learning for Health workshop, NeurIPS December 2019; PMLR 116, 2020) falls inside the 2019-06 to 2020-06 window. The thesis author is a co-author. Citing surveys in the collection (doi-10.3390-s23125575; pmc-10303480-speechhand) summarize it as 15 sentences, three MS patients, CNN, 81% accuracy. It is a whole-sentence classifier on the same device. It is not in the collection, but under the lessons ("do not drop known studies ... count them as having no source text"; "count the same group's earlier papers") it should be counted.
   Fix: add it to the Appendix as [concurrent], whole-sentence classification, no source text, so the concurrent count is 1. In M13 or claims-outrun, note that the patient data appear in this concurrent paper, not in the thesis.

7. **Minor — population boundary: "21 earlier silent sentence or phrase recognizers on non-video sensors" (M06 Usual approach) and the Appendix rule "non-video sensors".**
   Evidence: two of the 11 HMM studies, Hueber et al. 2010 (doi-10.1016-j.specom.2009.11.004) and the Silent Speech Challenge (arxiv-1709.06818), use ultrasound together with lip video, per the audit's own reasons.
   Fix: write "non-video or ultrasound-plus-video" in the rule and the sentence, or exclude both (HMM 9 of 13 classified). The verdict does not change.

8. **Minor — altered quotation (claims-outrun bullet 2).**
   Text: "This action does not result in any sound or visible movement" (Sec. 1.2.2). The source reads "Importantly, this action does not result in any sound or visible movement."
   Fix: quote "this action does not result in any sound or visible movement" with a lower-case "this".

9. **Minor — row.json fields contradict the review.**
   Text: `"session": "Not stated"`, `"mode": "Not stated"`. The thesis states test data were "collected during the same recording session as the training data" (Sec. 3.3), and it defines the mode as internal articulation without visible movement (Sec. 1.2.2), which the review calls "asserted rather than measured".
   Fix: session "Within-session (test recorded right after training, Sec. 3.3)"; mode "Internal articulation as described; movement not measured". Fill task and vocabulary ("sentence transcription; 10 digits / 10 words / 20 words").

10. **Minor — BibTeX entry type for the target.**
    Text: `@phdthesis{wadkins2019, ... school = {Master of Engineering thesis, Massachusetts Institute of Technology}` (refs.json `"type": "phdthesis"`).
    Evidence: the title page says "Master of Engineering in Electrical Engineering and Computer Science ... June 2019".
    Fix: `@mastersthesis{wadkins2019, school = {Massachusetts Institute of Technology}, type = {M.Eng. thesis}, year = {2019}, month = jun, url = {https://hdl.handle.net/1721.1/123121}}`.

Count: 10 findings (1 major, 9 minor).
