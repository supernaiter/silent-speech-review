Evaluator: a language model separate from the writer

Evaluation of the review of Zhou et al., "Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments" (Interspeech 2021). Date: 2026-12-11.
Sources checked: the paper's text (Interspeech 2021, pp. 341-345, ISCA archive PDF; the version in the collection is the published article); Tao and Busso 2018 (Sec. 4-5, Tables 1-2); Afouras et al. 2020 (Sec. 1.1, 3.2-3.3); the M06 and M02 topic audits; Crossref for all eight DOIs; arXiv 1603.08907 and 2003.04358 for the counterexample hunt. Also checked: linkedin.txt.

Numbers that hold (checked against Tables 2 and 3): 95.73/99.16 vs 94.74/98.85; FBP vs Concat +0.55 accuracy, +0.06 AUC, about 11% fewer frame errors (0.55/5.01); 95.73 vs 95.06; CER 18.00 vs 18.71; TS gains +0.19 and +0.07; TS [28] 88.03/92.48 vs V-VAD 88.59; 94.74 - 88.03 = 6.71; 24.15% = (22.53 - 17.09)/22.53; insertions 6.90 -> 1.54, deletions 6.26 -> 7.30; 22.49 vs 22.53. Tao and Busso: 87.2% F-score (A-BRNN, tablet, noisy), two-tailed z-test, 0.3-0.5 point gaps called significant, 7,397 non-speech lip-motion frames. Afouras et al. name Li et al.'s work as closest and say its student surpasses the teacher. All DOIs resolve to the stated titles, venues and years. Prior / [concurrent] labels are right (Hou et al., Interspeech 2021, is [concurrent]). Standing "no shared measure" is correct: no other system reports on the in-house car set.

## Findings

1. **Major. The "teacher transfer counted twice" argument rests on a truncated quote and contradicts the review's own question.**
   Text at fault (M02 section): `Sec. 2.2 says the student's audio stream "initially copies from the teacher model", so the non-distilled Concat and FBP students already start from the teacher`. Also linkedin.txt: "the student already starts from the teacher's audio stream". Also the M03 table cell "audio stream copied from the teacher".
   Evidence: the full sentence (Sec. 2.2) is "the **structure** of audio stream initially copies from the teacher model, except that the final fully connected layer is removed." It names the architecture, not the weights. Sec. 3.2 instead says the A-VAD system corresponds to "the audio stream ... of the student model", which leaves weight sharing open. The review itself asks "Does the student's audio stream copy the teacher's weights or only its structure?", and the writer's open items say the paper is ambiguous on this. Stating weight transfer as fact, and building a "counted twice" criticism on it, overreaches.
   Fix: quote the full clause including "the structure of", and turn the claim into a question or a conditional: "If the copy in Sec. 2.2 includes the weights, as the A-VAD correspondence in Sec. 3.2 suggests, the Concat and FBP students already inherit the teacher, and the KL term adds only 0.07 and 0.19 points; the paper does not say which." Make the same change in linkedin.txt ("the paper leaves open whether the student starts from the teacher's weights") and in the M03 cell ("audio-stream structure copied from the teacher").

2. **Major. The usual-approach count for fusion is dated wrongly and rests on a narrow population, and the Verdict and LinkedIn present "13 earlier audio-visual detectors" as if it were the field.**
   Text at fault: M06 "**Usual approach:** Of the 13 earlier audio-visual detectors (Appendix), 9 combine unimodal decisions ..."; table cell "Decision-level combination, 9 of 13 (9)"; Verdict "new among the 13 earlier audio-visual detectors"; linkedin.txt "new among the 13 earlier audio-visual detectors".
   Evidence: the 9 decision-level designs are all from 2007-2016 (Lee 2007, Schacht 2007, Takeuchi 2009/2010, Ishi 2010, Yoshida 2010 x2, Burlick 2013, Tao 2016). Every deep-network detector in the population (Tao and Busso 2017 and 2018) concatenates modality states, as does the paper's own baseline source, AVA Active Speaker [6]. The rules ask for the usual approach at the target's time (2021), which is feature or hidden-state concatenation. The population also omits audio-visual detectors that its own inclusion rule ("speech/non-speech or active-speaker decisions") covers and that predate the target: the AVA active-speaker systems of 2019-2020 (for example Roth et al. 2019/2020 and the Active Speakers in Context model, CVPR 2020), Ariav, Dov and Cohen 2018 and Ariav and Cohen 2019 (deep audio-visual VAD), Tao and Busso 2019 (end-to-end bimodal RNN), Sharma et al. 2020 (arXiv 2003.04358, audio-visual VAD and active-speaker localisation), and Chakravarty and Tuytelaars 2016 (arXiv 1603.08907). The review lists only three outside-collection detectors (Dov 2015, Buchbinder 2017, Roth 2020). I found no counterexample to "no bilinear pooling" among these (the bilinear-pooling active-speaker transformer of Datta et al. is ICASSP 2022, [later]), so the novelty statement survives, but its denominator is the examined set, not the field.
   Fix: (a) change the usual approach to the design in use at the time: "Of the 13 earlier detectors examined (Appendix), the deep-network ones (Tao and Busso 2017, 2018 [2]) and the AVA Active Speaker baseline [6] concatenate modality features or states; decision-level rules (9 of 13) are the 2007-2016 practice." Set the M06 table cell to concatenation, with its count (5 of 13; 2 of 2 deep detectors). (b) Write "13 earlier audio-visual detectors examined (Appendix)" in the Verdict and linkedin.txt. (c) In the Appendix, list the omitted active-speaker and deep audio-visual VAD detectors, either added to the count or excluded with a stated reason, and record that none uses bilinear pooling.

3. **Major. The Verdict and LinkedIn tie the 24.15% CER reduction to the wrong comparator.**
   Text at fault (Verdict): "The 24.15% CER reduction is almost entirely removed insertions, and the KL-only baseline it is compared against ends 6.71 points below its own teacher". linkedin.txt: "The 24.15% downstream CER reduction comes almost entirely from fewer insertions, and the KL-only baseline it beats ends 6.71 points below its own teacher."
   Evidence: Abstract and Sec. 1: the 24.15% reduction is "from A-VAD", and 8.66% is "from ... the baseline AV-VAD systems". 8.66% = (18.71 - 17.09)/18.71, so that baseline is Concat, not TS [28]. The KL-only TS [28] system enters neither headline figure.
   Fix: split the sentence: "The 24.15% CER reduction is measured against the audio-only detector and comes almost entirely from fewer insertions; separately, the KL-only re-implementation of Li et al. ends 6.71 accuracy points below the audio-only detector." Apply the same change in linkedin.txt.

4. **Minor. The insertion point is arithmetically right but leaves out what it shows about the components.**
   Text at fault: "The 24.15% CER reduction (Table 3) is a segmentation effect: ... so 5.36 of the 5.44 points come from rejecting non-target sound".
   Evidence (Table 3): the net decomposition holds (-5.36 insertions, +1.04 deletions, -1.12 substitutions). However, the insertion drop comes from adding video at all, because Concat already has 1.52% insertions. The proposed components' own gain over Concat (the 8.66% claim, 18.71 -> 17.09) is almost all from fewer deletions (8.83 -> 7.30, 1.53 of 1.62 points), with insertions flat (1.52 -> 1.54). So the 24.15% headline credits FBP and TS with a gain that any audio-visual fusion gives. Also, every effect of a VAD on CER comes through segmentation, so "segmentation effect" says nothing. "Rejecting non-target sound" is an inference from Fig. 4 (music, singers) and is not marked as one.
   Fix: "Of the 24.15% reduction, the insertion drop (6.90 -> 1.54) already appears with plain concatenation (1.52); FBP and teacher-student training add the 8.66% over concatenation, almost all through fewer deletions (8.83 -> 7.30)<!--calc-->." Mark "non-target sound" as the reviewer's reading of Fig. 4.

5. **Minor. "Its own teacher" equates the A-VAD row with the 60,000-hour teacher.**
   Text at fault: "ends 6.71 points below its own teacher" (Verdict, M02) and "level with the audio teacher's 22.53%".
   Evidence: Sec. 2.1 trains the teacher on 60,000 h. Sec. 3.2 trains A-VAD "by external audio data in addition to the audio portion of the given audio-visual training corpus". The paper never says the A-VAD row is the frozen teacher.
   Fix: write "the audio-only detector (A-VAD)" instead of "its own teacher", or add "assuming the A-VAD row is the teacher".

6. **Minor. The re-implementation criticism goes past the evidence, and the authors' own explanation is not credited.**
   Text at fault: "which says more about the re-implementation than about the method" (Verdict) and "The comparison with Li et al. rests on a re-implementation at 88.03% ...".
   Evidence: Sec. 3.2 gives the authors' explanation ("much worse as it only employs KL-divergence loss for optimization without the constraint of CE loss"), and Sec. 2.3 contrasts the AV-VAD and AVSR settings. Eq. 6 with lambda = 0 is a KL-only loss, and Sec. 3.1 sweeps lambda from 0 to 1 on validation, so the KL-only row may be the lambda = 0 end of the authors' own sweep and not a weak port. Afouras et al. note that Li et al.'s teacher was trained on the same labelled data as the student, a different setting from the paper's frozen 60,000-hour teacher.
   Fix: report the authors' explanation first. Then state the doubt as a question ("Is TS [28] the lambda = 0 setting of Eq. 6, and why does it fall below the video-only detector?") instead of a judgment of the re-implementation.

7. **Minor. "Exactly as Eq. 6 does" overstates the match with Afouras et al.**
   Text at fault (M02): "Afouras et al., who weight a supervised loss against KL to the teacher posteriors exactly as Eq. 6 does".
   Evidence: Afouras et al. Sec. 3.3: L = lambda_CTC L_CTC(x_v, y*) + lambda_KD L_KD with lambda_CTC = 0.1 and lambda_KD = 10. This is a sequence CTC loss on ground-truth or ASR-generated transcripts plus frame-wise KD, with independent weights. Eq. 6 is a convex lambda/(1 - lambda) mix of frame CE on labels and frame KL. The family is the same, but the losses are not identical.
   Fix: "the same form, a supervised loss plus a weighted KL term to teacher posteriors, as Afouras et al. [4] (CTC plus frame-wise KD)".

8. **Minor. A closer M02 precedent inside detection is missed.**
   Text at fault: "None of the 13 earlier audio-visual detectors trains against a teacher ... Outside detection, audio-teacher distillation ... was established".
   Evidence: Chakravarty and Tuytelaars, ECCV 2016 (arXiv 1603.08907, first public 2016-03), train a video active-speaker detector with labels produced by an audio VAD. This is cross-modal audio-to-video supervision inside speaker-activity detection, although the student is visual-only and the loss is not KL. It supports the `standard` verdict.
   Fix: name it as the nearest prior within detection (prior; audio-derived labels supervising a visual detector, no KL term), and keep Li et al. and Afouras et al. as the nearest KL-distillation designs.

9. **Minor. M02 table cell is ambiguous about the weight.**
   Text at fault: "CE plus KL to a frozen 60,000 h audio-only teacher (weight 0.7)".
   Evidence: Eq. 6 puts lambda = 0.7 on CE, so KL gets 0.3.
   Fix: "CE weight 0.7, KL weight 0.3".

10. **Minor. M11 "not reported" sits beside a filled cell.**
    Text at fault: M11 row "In-house 6 h car test set | ... | not reported".
    Evidence: the writer checklist bans `not_reported` with a filled cell. What the paper omits is the provenance of the reference labels and the speaker split (Sec. 3.1), not the test set.
    Fix: write the cell as "In-house 6 h car test set; label provenance and speaker split not stated".

11. **Minor. Body length is at the cap.**
    Evidence: counted from the title, with citation links as [n] and markers removed, the text before the Appendix is about 7,250 characters; counted from "## Verdict", it is about 6,940. Either way it sits at or over the 7,000 cap ("the cap is not a target").
    Fix: the rewrites in findings 1-4 give room to cut. For example, drop the repeated TS-Concat/CER sentence in M06, or shorten the Appendix-style sentence on non-speech lip motion.

Format check: English only. No banned or pipeline vocabulary before the Appendix, and none of the listed process words in the review or verdict.json. `short` has no slot codes and leads with the standing. No M12 section; run spread is raised only inside M06, which is appropriate. All state-of-the-art cells are "–", which is correct given no shared measure.

Count: 11 findings (3 major, 8 minor).
