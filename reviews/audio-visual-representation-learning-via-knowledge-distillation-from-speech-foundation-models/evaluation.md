Evaluator: a language model separate from the writer

Evaluation of the review of Zhang, Wan, Gao, Ling, "Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models" (Pattern Recognition 162, 111432, 2025; arXiv:2502.05766v1, 9 Feb 2025). Sources checked: the target text in the wiki (arXiv v1, sha256 efa818bd...), RAVEn (arxiv-2212.06246) Table 1, USR (arxiv-2411.02256) Table 4, USR 2.0 (arxiv-2602.19316) Table 2 and Table 13, u-HuBERT (arxiv-2207.07036) Table 15, Lip2Vec (arxiv-2308.06112) Sec. 3–4, AV-data2vec (arxiv-2302.06419) preprocessing, and Crossref for all DOIs.

Version check: the wiki source is the target's arXiv v1 (31 pages), and it matches the journal title. Tables 1–6 and Sec. 4.1–4.3 were checked against the review.

## Findings

1. **Major: the standing at 1,759 h / 30 h uses a different rule from the "today" anchor, and an earlier result that beats it is left out.**
   Text at fault (Verdict, sentence 1; verdict.json `standing`): "At publication this was the best lip reader pre-trained without transcripts on LRS3 with 30 h of labels: ... 30.2% against 30.8% with 1,759 h ...; today USR 2.0 reaches 23.7% in the 1,759 h setting".
   Evidence: USR 2.0 gets its 23.7% by pseudo-labelling the unlabelled 1,759 h with only the 30 h of human labels. That is the review's own task definition (no extra transcripts, no external LM). Under that definition, RAVEn with self-training already reached 24.8% VSR without an LM (23.8% with an LM) at Large, 1,759 h unlabelled and 30 h labelled, in December 2022 (RAVEn Table 1). AV-HuBERT with self-training reached 28.6%. Both beat the target's 30.2%. So the review either admits pseudo-labelling, and then 30.2% was not the best at publication (RAVEn 24.8%; also the concurrent USR at 26.9%, USR Table 4), or excludes it, and then USR 2.0 is not a like-for-like "today" anchor. Measured this way, USR 2.0's 23.7% is 1.1 points below RAVEn's 2022 result, not a new frontier<!--calc-->.
   Fix: restrict "new best at publication" to 433 h unlabelled / 30 h labelled, Large: 33.2% (33.3% with WavLM alone) against AV-data2vec's 40.5%. No earlier self-training result exists at 433 h Large, so the claim holds there. For 1,759 h, say that the paper is 0.6 points ahead of the best result without self-training (AV-data2vec and BRAVEn, both 30.8%), but that RAVEn with self-training (24.8%, 2022) and the concurrent USR (26.9%) were already lower. Update `standing.prior_best`, `standing.basis`, `short` and linkedin.txt to match.

2. **Major: the headline is called "pre-trained without transcripts", but 33.2% uses a teacher trained on transcribed speech.**
   Text at fault (Verdict sentence 1; `short`: "Best transcript-free lip reader ... (33.2% vs 40.5% WER)"; linkedin.txt line 1: "the best lip-reading result of its time on LRS3 with 30 h of labels: 33.2% WER against 40.5% for the best earlier transcript-free method").
   Evidence: 33.2% and 30.2% are the ensemble rows (Tables 1 and 3). The ensemble includes iFLYTEK-speech, "trained on over 200,000 hours of proprietary speech data" for "speech recognition and speech translation" (Sec. 4.1). The review itself says this in "Where the claims outrun the evidence": "Only the WavLM rows of Table 3 are label-free". The comparison class also contains Lip2Vec, whose frozen wav2vec 2.0 is an ASR model fine-tuned on transcripts that maps to a 32-character vocabulary (Lip2Vec Sec. 3). The class "without transcripts" is therefore not the class that is actually being compared. The linkedin.txt sentence also drops the 433 h condition: the paper's own 30.2% at 1,759 h is lower than 33.2%, and RAVEn's 24.8% is lower still.
   Fix: make the transcript-free headline the WavLM-only 33.3% (Large, 433 h / 30 h, Table 3). Give 33.2% as the ensemble with a supervised teacher. In `short` and linkedin.txt, name the 433 h unlabelled condition, e.g. "best result with 433 h of unlabelled video and 30 h of labels".

3. **Major: the "ahead by result" verdict for M02 does not say which comparisons are data-matched, and the lead does not repeat across conditions.**
   Text at fault (M02): "Ahead by result. At 433 h unlabelled, 30 h labelled, Large, WavLM alone (33.3%) beats AV-data2vec (40.5%) and Lip2Vec (55.4%)".
   Evidence: AV-data2vec uses only the 433 h of audio-visual data. WavLM adds 94,000 h of audio, so that comparison is matched in video and label hours but not in data. M02 is the use of outside speech models, so the matched test of the component is against earlier works that also use one: Lip2Vec (55.4% at 433 h / 30 h Large; 50.1% at 433 h / 433 h), VATLM (48.0%, Base, with 3,846 h of extra audio), LiRA and LiteVSR. The paper wins those comparisons clearly, and that is what supports "ahead". The lead also does not repeat everywhere:
   - Base, 433 h / 433 h: 34.3% against the authors' own AV2vec-MLM at 34.4% (Table 2).
   - 1,759 h / 30 h: 0.6 points ahead (finding 4).
   - 1,759 h / 433 h: behind Lip2Vec (26.2% against 26.0%).

   Under rules.txt, the repetition is across label sizes and model sizes at 433 h unlabelled only.
   Fix: in M02, name Lip2Vec, VATLM and LiteVSR as the outside-data comparators that decide "ahead". Call the AV-data2vec gap data-unmatched. State that the repetition holds at 433 h unlabelled (Base and Large, 30 h; Large, 433 h) but not at Base 433 h / 433 h or at 1,759 h.

4. **Minor: the spread used to judge the 0.6-point lead comes from an unmatched condition and is worded as a range.**
   Text at fault: "u-HuBERT's five fine-tuning runs vary by 0.12 to 0.29 points" and "The 1,759 h, 30 h lead over AV-data2vec is 0.6 points, about twice u-HuBERT's largest fine-tuning spread".
   Evidence: 0.12 and 0.29 are standard deviations of VSR WER after fine-tuning on 433 h (u-HuBERT Table 15), not ranges, and not for 30 h. USR 2.0, which the review already cites, reports three seeds in the matched condition (LRS3, 30 h labels, Base): 37.6±0.7 for USR and 36.2±0.5 for USR 2.0 (Table 13). Against that, a 0.6-point lead is within one standard deviation.
   Fix: write "standard deviations of 0.12 and 0.29 points (433 h fine-tuning)", and add USR 2.0's ±0.5 to ±0.7 at 30 h. Conclude that the 1,759 h lead is within seed spread.

5. **Minor: BRAVEn, an earlier self-supervised lip-reading encoder, is missing from the population and the standing.**
   Evidence: BRAVEn (Haliassos et al., ICASSP 2024, arXiv:2404.02098, April 2024, so prior) reports 43.4% (Base, 433 h / 30 h), 30.8% (Large, 1,759 h / 30 h, tying AV-data2vec), 36.0% (Base, 433 h / 433 h) and 26.6% (Large, 1,759 h / 433 h). These numbers are in USR Table 4 and USR 2.0 Table 2, both in the wiki. The target does not cite BRAVEn. The 19-encoder prior population in the M02 and M03 audits has no BRAVEn entry. It does not change the 433 h standing, but `prior_best` at 1,759 h should read "AV-data2vec and BRAVEn, 30.8%". The prior count should be 20, with BRAVEn under regression to teacher features.
   Fix: add BRAVEn to the population and the references, labelled as prior and as not cited by the target, and update the counts (9 regression of 20).

6. **Minor: the concurrent USR is cited only at Base.**
   Text at fault: "At Base on LRS3 alone, USR [concurrent] and USR 2.0 report 36.0% and 36.2% against 37.2% here".
   Evidence: USR Table 4 also reports Large, 1,759 h / 30 h: 26.9% against the target's 30.2%. High-resource Large is 22.3% against 26.2%. This is the more relevant concurrent comparison.
   Fix: add "and 26.9% against 30.2% at Large, 1,759 h".

7. **Minor: Afouras et al. 2020 is excluded, although its teacher is the same kind as the target's iFLYTEK-speech.**
   Text at fault (Appendix): "Outside the population: ... [[17]](#ref-17) (ASR teacher, supervised-style)"; also M03 "loss on all frames with soft cluster assignments 0".
   Evidence: Afouras et al. train a lip reader on unlabelled VoxCeleb2 video with no human transcripts. The targets come from a frozen ASR teacher, through a frame-level KL loss to the teacher's posterior distributions plus a CTC loss on the teacher's transcripts. The target's iFLYTEK-speech is also a supervised ASR teacher, and its new KL term is also a KL loss to soft teacher distributions on all frames. The boundary "separate pre-training stage" is defensible, but a reader cannot see that the nearest earlier use of soft ASR-teacher distributions on unlabelled video dates from 2020.
   Fix: in M03, add one sentence saying that frame-level KL to a frozen ASR teacher's soft outputs on unlabelled video goes back to [17] (2020), and that the target's step is soft assignments over teacher k-means centroids within a pre-training stage.

8. **Minor: "gone with 433 h of labels" leaves out the unlabelled condition, and the conclusion drawn from it is an inference worded as fact.**
   Text at fault (Verdict): "is gone with 433 h of labels (26.2% against Lip2Vec's 26.0%): outside audio substitutes for audio-visual data rather than adding to it".
   Evidence: 26.2% against 26.0% is at 1,759 h unlabelled. At 433 h unlabelled with 433 h labels, Large, the lead is 5.9 points (31.5% against 37.4%, Table 2)<!--calc-->.
   Fix: write "is gone at 1,759 h unlabelled with 433 h of labels", and soften to "which suggests that outside audio substitutes for audio-visual data".

9. **Minor: "transcribed" is the reviewer's inference.**
   Text at fault (Verdict): "over 200,000 h of proprietary transcribed speech".
   Evidence: Sec. 4.1 says "proprietary speech data". The model is described as supervised and as "designed for ... speech recognition and speech translation", so transcripts are likely, but the paper does not say so. The claims section calls it "a supervised recognizer", which is supported.
   Fix: write "over 200,000 h of proprietary speech for a supervised recognizer".

10. **Minor: an inconsistency in the paper's comparison table is not raised.**
    Evidence: target Table 1 lists RAVEn, Large, 1,759 h / 30 h, as 33.1%. RAVEn Table 1 reports 32.5% without self-training and 24.8% with it. The target also omits all self-training rows, which hides finding 1.
    Fix: add this to "Where the claims outrun the evidence": the comparison table misquotes RAVEn Large (33.1% against the reported 32.5%) and leaves out the self-trained 24.8% from the same table.

11. **Minor: the face-versus-mouth adjustment is extrapolated from a different configuration without saying so.**
    Text at fault: "the student sees whole faces ... which the paper's own ablation values at 2.8 to 3.8 points (Table 5)".
    Evidence: Table 5 uses Base with the iFLYTEK-speech teacher only. The headline is Large with the ensemble. The arithmetic is right (40.8 − 38.0 = 2.8; 38.6 − 34.8 = 3.8; 45.2 − 40.8 = 4.4), and the "about half" comparison is consistent within Base. Carrying the value over to Large is an inference. AV-data2vec (96×96 mouth crop, 88×88 random crop) and Lip2Vec (mouth crops) are correctly described.
    Fix: add "(Base, iFLYTEK-speech teacher)" after "Table 5".

12. **Minor: format.**
    (a) Body length is about 7,050 characters, counting from the first "## " to the Appendix with citations collapsed to [n]. That is at or over the 7,000 cap, and rule 11 says the cap is not a target. Trimming the ensemble sentence in M02 or the duplicated M03 state-of-the-art line would bring it under.
    (b) In the components table, the M02 cell reads "Targets from the same audio-visual corpus (12 of 19 prior) (12)", so the count appears twice. Drop the "(12 of 19 prior)" from `field`.
    (c) The M03 usual-approach cell "Unit prediction 8, regression 8 of 19 prior (8)" shows a tie as a single usual design. Say "no single usual design (8/8/3 of 19)".

    No banned pipeline words appear before the Appendix. "slot-filled" and "keyword matches" appear only in the Appendix. M12 is correctly not raised as a separate section.

13. **Citations: no errors found.**
    Crossref resolves every DOI to the stated title and venue: 10.1016/j.patcog.2025.111432, 10.1109/ASRU57964.2023.10389642, 10.52202/079017-4432, 10.52202/068431-1538 (pages 21157–21170), 10.1109/ICASSP48485.2024.10448428, 10.1109/ICASSP48485.2024.10448047, 10.1109/ICASSP49357.2023.10096445, 10.1109/ICASSP49357.2023.10095029, 10.1109/icassp.2019.8682524, 10.21437/Interspeech.2021-1360 (3011–3015), 10.1109/ICCV51070.2023.01409 and 10.1109/ICASSP40776.2020.9054253. The arXiv ids match. The prior / [concurrent] / [later] labels are right: USR, 4 Nov 2024, falls in the window of 9 Aug 2024 to 9 Aug 2025; USR 2.0 is from Feb 2026.

## Numbers verified without findings
- 33.3% (WavLM, Large, 30 h).
- 40.5 − 33.3 = 7.2 and 55.4 − 33.3 = 22.1.
- 37.2% against 39.4%.
- 3.8% / 3.1% ASR.
- 33.3→33.2 and 31.2→31.5.
- 40.2→38.1, 38.5, 38.0, 38.3 and 34.8→34.7.
- 12.8% (Chang et al., about 100,000 h).
- 5.3–10.3 days on 8 A100 GPUs.
- 94,000 h (WavLM).
- USR 2.0 23.7% and 36.2%; USR 36.0%.

Count: 13 findings (3 major, 10 minor; finding 13 is a check with no errors).
