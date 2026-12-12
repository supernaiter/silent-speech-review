Evaluator: a language model separate from the writer

# Evaluation: disentangling-homophemes-in-lip-reading-using-perplexity-analysis (arxiv-2012.07528)

Checked against: target text (arXiv v1, submitted 2020-11-28 per arXiv abs page), Sensors 2021 text (pmc-8659639-viseme2word), Howell 2016 text (imavis-58310-visunits), IEEE Access 2020 text (ieee-9272286-vislrs2), Peymanfard text (arxiv-2104.04784), the sibling Sensors review in /home/user/lw/an-effective-conversion-of-visemes-to-words-for-high-performance-automatic-lipreading/, the published IEEE Access review (origin/main), Crossref and the arXiv API.

Verified correct: 18.0 / 48.3% WER and 1,243 sentences / 6,660 word instances (target Table 4, Sec. 4.1); beam 50 and "arbitrary" (Sec. 3.2); "stick to" and wider-beam remark (Sec. 4.2); both Sec. 5 quotes; "does not require pre-trained lexicons" (Sec. 1); abstract "solution to the one-to-many mapping problem"; 13 Lee-Yook visemes plus silence (Table 1); Howell 92% to about 98% with a bigram from 5,000 RM sentences; Sensors Table 4 (19.1 ± 0.9 vs 9.9 ± 0.7) and Table 7 (3.1% VER -> 35.7% WER); Access 4.6% VER / 35.4% WER; all <!--calc--> values (1.93x, 2.68x, 9.2 points). Standing numbers agree with the sibling Sensors review (which also cites 18.0% / 48.3% as this paper's result and notes the GRU folds are random sentence splits, as this review's standing basis says). DOIs and arXiv ids match their titles. linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/disentangling-homophemes-in-lip-reading-using-perplexity-analysis (slug matches) and its numbers match the review; it repeats the wording at fault in finding 1. Body 5,519 characters without the table; no pipeline words before the Appendix or in the JSON.

## Findings

1. **Major. The "no neural language model" count misses the group's own prior neural viseme-to-word converter.**
   Text at fault: Verdict "none of the 13 earlier lip-reading decoders with a separate unit-to-word stage used a neural language model (Appendix)"; M07 Usual approach "none uses a neural or pre-trained language model"; Appendix "neural language model 0 ... perfect-input test of the word stage 1"; same claim in linkedin.txt.
   Evidence: Fenghour, Chen, Xiao, "Decoder-Encoder LSTM for Lip Reading", ICSIE 2019, 162-166, doi:10.1145/3328833.3328845 (Crossref: issued 2019-04-09) is an encoder-decoder LSTM that maps known visemes to words. The concurrent IEEE Access paper describes it as "an LSTM that takes visemes as an input and predicts the words that were spoken by individuals from a limited dataset ... though the individual visemes were already known" (Sec. II, ref [26]). The Sensors paper says it was trained on TIMIT (Sec. 2.2, ref [20]), and the sibling Sensors review counts it as a prior learned mapping ([4] there). It is a same-group prior with a separate unit-to-word stage and a neural model of word sequences, and also a perfect-input test of the word stage. The target does not cite it, and the population missed it because it is not in the topic table.
   Fix: add it as a prior in the M07 population (neural word model 1, perfect-input test 2, 14 decoders with a separate word stage) and cite it. Narrow the design claim to what still holds: no earlier decoder used a pre-trained language model not trained on the task's text. "Pre-trained language model 0" still holds, so `ahead` by design can stay with that wording. Change Verdict, M07, Appendix, `short`/linkedin.txt to "pre-trained" (not "neural"). Add a question for the authors: why the 2019 converter is neither cited nor run as a baseline on the same LRS2 visemes.

2. **Minor. Neural LMs already existed in lip reading outside the chosen boundary.**
   Text at fault: M07 Usual approach and Verdict as above. The boundary hides this from the reader.
   Evidence: the published IEEE Access review (same converter) counts 8 of 93 prior sentence-level decoders naming a neural LM. Afouras et al. 2018 [[10]] and [[9]], listed here only as "earlier reads", decode with an external character-level recurrent LM.
   Fix: add one sentence to M07: end-to-end character decoders already used recurrent LMs trained on corpus text [[9]], [[10]]. What is new is a general-domain pre-trained LM choosing among homophenous dictionary words.

3. **Minor. M07 verdict differs from the published review of the IEEE Access paper. This is a separate review, not a duplicate.**
   Text at fault: M07 "the same group's [concurrent] system [[6]] uses the same converter and does not take the design away. Verdict: ahead by design."
   Evidence: the Access paper (date of publication 2020-11-26, two days before arXiv v1 of the target on 2020-11-28) contains the same GPT perplexity converter, but as part of a video-to-viseme system. The target is a separate paper: it uses oracle visemes, evaluates OuluVS, covers the boundary-free scenario and works through the chunking algorithm. A separate review is therefore justified. The published Access review rates the same M07 design `standard` ("no prior lip-reading decoder names a pre-trained LM, but one LRS2 result without ablation is not repetition"). That reason no longer applies under the current rule, where `ahead` by design needs no repetition.
   Fix: in M07 say the design first appeared publicly in [[6]] two days earlier, from the same group. Keep `ahead` here, since concurrent work does not take it away. Separately, the caller should queue the Access review's M07 for revision so that the two published verdicts agree.

4. **Minor. Peymanfard is dated inconsistently, and its concurrent known-viseme result is left out of the standing.**
   Text at fault: the audit `design_counts...not_prior.later` lists arxiv-2104.04784, while ref [13] in the review says [concurrent]. The standing says "had no earlier result on the same input and corpus" and gives no concurrent comparator.
   Evidence: arXiv v1 is 2021-04-10, 4.4 months after 2020-11-28, so [concurrent] is correct and the audit is wrong. Peymanfard Table II: a GRU viseme-to-character model trained on LRS2 text gets 37% WER (26% CER) on known visemes. It gets 16% when trained on 6 million OpenSubtitles sentences, but the evaluation data for that row is unclear.
   Fix: move it to `concurrent` in the audit. Optionally add a clause to the standing: a [concurrent] learned converter trained on LRS2 text reached 37% WER on known visemes [[13]]. The 16% row should not be used for the standing unless its test set is confirmed as LRS2.

5. **Minor. A typo in the paper is presented as an inconsistency.**
   Text at fault: "the introduction defines both scenarios with unknown boundaries (Sec. 1)".
   Evidence: Sec. 1 reads "one in which the boundaries of words are unknown and the other where word boundaries are unknown". This is plainly a typo, since Sec. 3.5 defines Scenario 1 with known boundaries. It also has nothing to do with the OuluVS point it is attached to.
   Fix: drop the clause, or move it to the Questions as a wording correction.

6. **Minor. The M06 state-of-the-art cell uses a different condition.**
   Text at fault: M06 table cell "9.9% WER, boundaries given [[3]]".
   Evidence: the M06 change is lexicon segmentation without boundaries. The section's own state-of-the-art line says that for boundary-free conversion "the paper's 48.3% WER (Table 4) is the figure on record". The 9.9% is a boundary-given result, so it belongs to M07.
   Fix: set the M06 `sota` to "–", or state the boundary-free condition explicitly.

Total: 6 findings (1 major, 5 minor).
