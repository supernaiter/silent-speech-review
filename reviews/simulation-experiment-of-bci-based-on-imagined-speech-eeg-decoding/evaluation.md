Evaluator: a language model separate from the writer

# Evaluation: simulation-experiment-of-bci-based-on-imagined-speech-eeg-decoding (arxiv-1705.07771)

Checked: review .md, verdict.json, slots.json, plan.json, audits, linkedin.txt against the target text (arXiv v1, 2017-05-22, the only version), Krishna 2020 (arXiv:2002.03851), Deng 2010, Pei 2011, Ikeda 2014, Martin 2016, Willett 2023, Card 2024 and the wiki entry for Krishna 2019 (arXiv:1908.05743). arXiv API dates: LipNet 1611.01599 v1 2016-11-05; target 2017-05-22; Krishna 2020-02-06. check_review.py: 0 FAIL, 1 WARN (read budget, 25 papers), body 6,867 characters.

Confirmed correct: 0.869 / 0.469 / 0.009 (Table II); 30 of 50 trials per class and 8 channels from two 4-channel CSP sets (Sec. III-A); 128 sequences per iteration and evaluation every 100 iterations (Sec. III-C); 25,600 = 128 x 200 and 90 = 30 x 3 (marked calc); §II-C quote "avoids the reliance on sound information or segment labels"; Krishna 2020 83.34% (31 sensors, 72 sentences / 30 unique, random 20% test) and 92.55% (fourth subject held out), and Krishna cites the target as its ref. [10]; Deng "Trials were randomly partitioned into a testing set and a..." training set; Pei ten-fold, Ikeda 15-fold, Martin leave-one-out. DOIs for Herff, Moses, Martin, Pei, Ikeda match titles, venues, volumes and years. linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/simulation-experiment-of-bci-based-on-imagined-speech-eeg-decoding as required.

On the specific questions:
- "No shared measure": correct. The synthetic test exists only in this paper, `prior_best` is null and the Verdict says plainly that the 83.34% WER is a different test. Krishna 2020 is a reasonable later anchor for the same task (sentences from silent/imagined EEG). But it is not "the first real-EEG test of a CTC sentence decoder" (finding 2).
- M06 "standard": this is the honest call, but the review needs to give the right reason. The 0 of 29 count would meet rule (a) inside the population of brain decoders. Novelty is judged against precedents from any signal, though, and Deep Speech (2014) and LipNet (2016-11-05) are both read priors with the same CNN-recurrent-CTC design. The paper also does not show the design working on held-out brain data, so (b) and (c) fail. "Ahead" would mean ignoring those cross-signal priors. LipNet is a prior, not concurrent: it came out 6.5 months before the target, and the review's own window ("prior before 2016-11-22") already puts it there (finding 1).
- M12 "behind": correct and properly raised. It undoes the §V conclusion. The text says 10 of 10 earlier imagined-speech decoders with a stated split keep test trials apart, which is more than 3. Deng 2010 was read and does partition trials. One wording fix is needed (finding 7).
- M05 "not reported": wrong under the rules, because the cell is filled (finding 4).

## Findings

1. **Major — LipNet labelled [concurrent] although it is a prior.**
   Text at fault: "LipNet [concurrent] trained a convolutional-recurrent network with CTC" (M06 section), and reference 5 "Prior; target ref. [14]; ... [concurrent]".
   Evidence: LipNet arXiv v1 is dated 2016-11-05 and the target's v1 is 2017-05-22, a gap of more than six months. The review's own window (plan.json and Appendix) counts work before 2016-11-22 as prior. Reference 5 also contradicts itself ("Prior" and "[concurrent]"). This matters for the verdict: SKILL says concurrent work can never take away `ahead`, so using a "concurrent" paper to deny `ahead` is inconsistent, while a prior one justifies `standard`.
   Fix: remove "[concurrent]" from the M06 sentence and from reference 5, so it reads "LipNet (2016), a prior lipreading system, trained ...". In the reference keep "Prior; target ref. [14]; CNN-recurrent network with CTC for lipreading." Also delete the [concurrent] label in the JSON citation string.

2. **Major — M06 state of the art and the `standing.today` line misstate the later record.**
   Text at fault: "The nearest test of this design on recorded brain signals is from 2020 [later]" (M06 State of the art) and verdict.json `standing.today`: "the first real-EEG test of a CTC sentence decoder reports 83.34% WER".
   Evidence: Krishna et al., arXiv:1908.05743 (2019), trained CTC models on real EEG recorded while subjects listened to or spoke sentences. It reports CER of 32.5–69% when speaking and CTC WER of 52.6–94.9% when listening. Krishna 2020 itself says its results were "poor compared to the results demonstrated by authors in [25]", meaning arXiv:1911.11610 (2019, EEG CTC with overt speech). The review's M06 population is all electrophysiological speech decoders, intracranial included. In that population the same RNN-plus-CTC design is today's state of the art: Willett et al. 2023 (Nature, doi:10.1038/s41586-023-06377-x) reached 23.8% WER on a 125,000-word vocabulary (9.1% on 50 words), and Card et al. 2024 (NEJM, doi:10.1056/NEJMoa2314132) reached 2.5% WER. Both are in the M06 audit candidates.
   Fix: rewrite the M06 State of the art line along these lines: "The design is now the state of the art for brain-to-text: RNN decoders trained with CTC reach 23.8% word error on a 125,000-word vocabulary from intracortical arrays [Willett 2023, later] and 2.5% [Card 2024, later]. On scalp EEG of silently read sentences, the closest test of the target's task, a CTC decoder reached 83.34% word error on 30 sentences [Krishna 2020, later]." In `standing.today`, change "the first real-EEG test of a CTC sentence decoder" to "a later real silent-reading EEG test of a CTC sentence decoder". The table cell can stay as it is (same task). Optionally add "silent-reading" in linkedin.txt ("A later silent-reading EEG test ...").

3. **Minor — the reason for M06 `standard` is not stated against the rule.**
   Text at fault: "It is standard, not ahead: the design comes from speech recognition and lipreading (§II-C)" and the closing "Verdict: standard."
   Evidence: SKILL rule (a) would give `ahead` for 0 of 29 earlier brain decoders. The review rests `standard` on cross-signal precedent, as the writer lessons allow, but never says so, and the Verdict does not give the 0-of-29 count that a reader needs to see why the question arises. One more prior strengthens the call: Bashivan et al. 2015/ICLR 2016 (arXiv:1511.06448) used a recurrent-convolutional network (CNN plus LSTM) on EEG.
   Fix: in the M06 section, add "None of the 29 earlier brain decoders used CTC or a recurrent network (Appendix), but the design existed for audio [Deep Speech, 2014] and lip video [LipNet, 2016], and the synthetic test does not show it working on held-out brain data, so it is standard." Name Deep Speech in the references, since §II-C gives it as the source.

4. **Minor — M05 `not reported` with a filled cell.**
   Text at fault: the table row "M05 Sensors | 8 CSP channels per class; Table I says 118 | ... | not reported", and slots.json M05 `"verdict": "not_reported"`.
   Evidence: the paper reports its input: 4 CSP channels from each of two pairwise classifications, 8 per class, taken from the dataset of its ref. [8] (Sec. III-A). The checklist forbids `not_reported` beside a filled cell. The 118-channel figure is an inconsistency inside the paper, not a missing sensor description.
   Fix: set M05 to `standard` (inherited scalp-EEG dataset, CSP-projected). Keep the 118-versus-8 mismatch in "Where the claims outrun the evidence", where it already appears.

5. **Minor — the 118-channel figure is the authors' stated assumption, and they get no credit for that.**
   Text at fault: "Table I and Fig. 1 specify the network for 118 channels and 50-sample segments", and the M05 cell "Table I says 118".
   Evidence: Fig. 1 caption "Assume the signal has 118 channels"; Sec. II-A "we describe the EEGnet with assumption that EEG signal segment has the shape of 118 channels and 50 time samples".
   Fix: "Table I and Fig. 1 describe the network under an assumed 118 channels and 50-sample segments (Sec. II-A), while the data have 8 channels (§III-A); the configuration behind Table II is not given." In the M05 cell, write "Table I assumes 118".

6. **Minor — the §V claim is quoted in truncated form.**
   Text at fault: §V says the results "demonstrate that sentence-level semantic information can be decoded from EEG directly".
   Evidence: the full sentence reads "The results demonstrate that sentence-level semantic information can be decoded from EEG directly through a decoding network." The rules ask for claims to be quoted in full.
   Fix: quote the full sentence.

7. **Minor — the source of the test pool is stated as a fact from a section that does not state it.**
   Text at fault: "builds both its test set and 128 fresh training sequences per iteration from those pools (Sec. III-C)".
   Evidence: Sec. III-C says only "a set of test imagined speech smaples ... are generated". The recycling follows from Sec. III-A, "For each class in each classification, we used only the 30 training samples of 50 samples", because no other trials enter the synthesis. The conclusion is sound, but the citation points to the wrong place.
   Fix: "Because only those 30 trials per class enter the synthesis (Sec. III-A), the test set generated before training (Sec. III-C) and the 128 new training sequences per iteration come from the same pools."

7 findings (2 major, 5 minor).
