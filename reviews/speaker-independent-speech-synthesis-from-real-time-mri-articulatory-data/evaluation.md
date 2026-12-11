Evaluator: a language model separate from the writer

# Evaluation: Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data (isca-otani26_interspeech)

Sources checked: target text in the wiki (sc_text.txt, Tables 1-4, Secs. 1-6, reference list); MRI2Speech arXiv 2412.18836v1 (Tables III-IV, Sec. IV); Li et al. arXiv 2503.06588v1 (Sec. 3.1); V2SFlow and DiffV2S wiki texts; Shandiz 2021 wiki text; arXiv 2206.02284v3, 2302.07203v1, 2309.14586v1, 2509.14479v1, 2611.33786v1 (abstracts and split passages); Crossref for all 17 DOIs; arXiv API for all 11 arXiv ids. Gate: check_review.py gives 0 FAIL, 1 WARN (read budget), body 6,778 characters.

## What holds (checked, no change needed)

- Standing "no shared measure" vs MRI2Speech is correct. MRI2Speech's held-out-speaker numbers (Table III: F3 12.67, F5 11.71, M5 18.5% WER) are WER of text predicted by AV-HuBERT on USC-TIMIT (10 speakers), scored against corpus transcripts; the target reports dWER of synthesized audio on USC 75-Speaker against ASR transcripts of the original audio. Corpus, reference construction and output differ, so no gap can be stated. Li et al. 2025 split 8:2 without naming the unit and report no intelligibility score (Sec. 3.1; MOS, MCD-type metrics only). No later MRI-to-speech system with an intelligibility score was found.
- Table 4 reading is numerically right: sub11 row 0.95/0.95 (sub11/sub55), sub22 row 0.96/0.96 (sub20/sub22), sub55 row 0.95/0.95, sub20 row 0.95 vs 0.94. "Three of four rows tie, the fourth 0.01 lower" is exact.
- All other target numbers check: dWER 8.2-23.5 (Table 1), read 4.5-11.1 (Table 2), F0 corr 0.38-0.57, RMSE 28.4-59.5 Hz, copy synthesis lower (Table 3), SECS 0.95-0.96, 24 of 75 removed (2 + 22), 43/4/4, 33M parameters, 4 hours, 83.28 fps, 84x84. "Nearly threefold" (23.5/8.2 = 2.87) is marked as own arithmetic.
- M03 "7 of 21" input-derived: the seven unique priors (Shandiz 2021, arXiv 2305.14359, DiffV2S, V2SFlow, arXiv 2503.16956, arXiv 2602.01879, LipSody 2602.01908) are real and dated before 2026-03; "standard" for M03 is defensible, since the design exists in several earlier systems and the target gives no ablation showing that it works.
- All DOIs and arXiv ids match their titles; venues, pages and years agree with Crossref.

## Findings

1. **Major. M12 design counts miss four earlier MRI-to-speech systems, three of them with held-out speakers.**
   Text at fault: Verdict "held-out test speakers (M12) were used by two of nine classified earlier MRI-to-speech systems (Appendix)"; M12 "Six of nine classified earlier MRI-to-speech systems train and test on the same speaker"; Appendix "Included: 12 earlier systems, 9 classified: per-speaker models 6 ..., held-out speakers 2"; slots.json M12 n=9, matched=6.
   Evidence: the CMRI2SPEC group published three further dynamic-MRI-to-spectrogram/audio systems, all tested leave-one-subject-out: arXiv 2206.02284 (June 2022, "Tagged-MRI Sequence to Audio Synthesis via Self Residual Attention Guided Heterogeneous Translator"; "leave-one-out evaluation is used in a subject-independent manner"), arXiv 2302.07203 (Feb 2023, "Synthesizing audio from tongue motion during speech using tagged MRI via transformer"; "leave-one-out evaluation in a subject-independent manner", 43 + 20 subjects), arXiv 2309.14586 (Sep 2023, "Speech Audio Synthesis from Tagged MRI and Non-Negative Matrix Factorization via Plastic Transformer"; "subject-independent leave-one-out", 29 subjects). Tagged MRI is dynamic vocal-tract MRI, inside the stated inclusion rule ("real-time, dynamic or cine"). In addition, arXiv 2509.14479 (Sep 2025, USC Long Single-Speaker dataset) benchmarks articulatory synthesis from one speaker's rtMRI, a per-speaker system. Corrected counts: per-speaker 7, held-out speakers 5, pooled split 1, of 13 classified (still majority per-speaker, so the M12 usual approach and the "standard" verdict stand).
   Fix: update the Verdict to "held-out test speakers ... were used by five of 13 classified earlier MRI-to-speech systems", the M12 usual-approach line to "Seven of 13", the State-of-the-art line to "Held-out speakers were tested before with spectrogram error on two short utterances in cine and tagged MRI (2022-2023) [...]", the Appendix tallies and slots.json (n=13, matched=7), and add the four records with timing labels. If the writer wants to exclude tagged-MRI motion fields, the inclusion rule must say so explicitly, and CMRI2SPEC's sister papers must then be listed as excluded with the reason.

2. **Minor. One "unclassified" M12 system is classified by the target itself, and the reason given is a process note.**
   Text at fault: Appendix "3 unclassified because their speaker setting is not stated in the target's description [[15]], [[16]], [[17]]".
   Evidence: the target, Sec. 1: "Considering that F0 can be obtained from rtMRI videos in a speaker-dependent manner [15, 16]"; target [15] is the review's [17] (Otani, ICASSP 2025). The audit note for this record already says "the target describes it as speaker-dependent". 
   Fix: classify [17] as per-speaker (together with finding 1: per-speaker 8 of 14), keep [15] and [16] unclassified, and write "2 unclassified: speaker setting not stated" without reference to the target's description.

3. **Minor. The MRI2Speech anchor is quoted from three of ten folds, and the "LJSpeech voice" clause attaches audio to the held-out result.**
   Text at fault: Verdict "11.71-18.5% WER"; M12 State of the art "with 11.71-18.5% WER of predicted text on USC-TIMIT, voiced in the LJSpeech voice (2024)"; verdict.json `prior_best`.
   Evidence: MRI2Speech Table III shows only F3, F5, M5; the text gives the ten-fold mean: "On average, across all ten folds, our approach achieves (CER: 13.56%, WER: 17.06%) on the USC-TIMIT MRI dataset". The LJSpeech-voice WERs (15.18-17.32%, Table IV) are synthesized-speech scores for M4, F5, M5 from the model "trained on noisy audio-text pairs from both datasets", that is, the per-speaker 90/10 split, not held-out speakers. No WER of synthesized audio for held-out speakers is reported.
   Fix: "11.71-18.5% WER on the three folds shown (17.06% mean over ten held-out-speaker folds) for text predicted from the MRI; MRI2Speech scores synthesized audio (15.18-17.32% WER, LJSpeech voice) only for speakers seen in training". Apply the same wording in verdict.json.

4. **Minor. M03 names DiffV2S as the cosine-alignment prior, but V2SFlow is the exact match and already has the ablation the review asks for.**
   Text at fault: M03 "a video-derived embedding trained by cosine loss against an audio speaker embedding [[4]], the alignment the target uses"; V2SFlow cited only as state of the art.
   Evidence: V2SFlow (arXiv v1 Nov 2024, prior), Sec. II-B: "The speaker encoder ... generates a single global speaker embedding by averaging the output features along the temporal dimension. To train this speaker encoder, we apply a cosine similarity loss ... Ls = 1 - cos(cs, ĉs)", against a frozen GE2E speaker-verification embedding; this is the target's Eq. 1 design (temporal pooling, cosine loss to a frozen audio embedding). Its Table III ablation "w/o cs" gives SECS 0.587 vs 0.664 and WER 28.7 vs 28.5: the speaker path moved speaker similarity but not intelligibility. DiffV2S's cosine term is between the vision-guided embedding and an audio embedding of the predicted mel-spectrogram, used as guidance in sampling, which is a looser match.
   Fix: name V2SFlow [[6]] as the closest prior design in M03 (keep DiffV2S as the earlier instance), and cite its "w/o cs" ablation as evidence that the missing ablation decides the SECS claim, not the dWER claim.

5. **Minor. The Verdict presents the authors' own within-gender caveat as the review's finding.**
   Text at fault: Verdict "The speaker-identity claim holds only down to gender: speech generated for sub22 is as close to sub20 (0.96) as to sub22, and sub11 as close to sub55 (0.95) as to itself (Table 4)."
   Evidence: Sec. 5: "However, within-gender pairs (sub11/sub55 and sub20/sub22) show mutual similarity comparable to the diagonal, suggesting that speaker discrimination within the same gender remains limited"; the Abstract and Sec. 6 repeat it. The "claims outrun" bullet credits the authors, the Verdict does not. What the authors do not say, and what the review can add: the cross-gender values (0.88-0.93) sit only 0.02-0.08 below the diagonal on the same x-vector type the MRI path was trained to imitate, and in the sub20 reference column sub22's generated speech (0.96) scores higher than sub20's own (0.95).
   Fix: "As the authors concede (Sec. 5), within-gender pairs score like the diagonal (Table 4); beyond that, cross-gender pairs score only 0.02-0.08 lower<!--calc-->, on the same x-vector type the model was trained to match, so even the gender separation rests on a small margin."

6. **Minor. A concurrent held-out-speaker MRI-to-speech study is missing.**
   Text at fault: Appendix M12 "1 [concurrent] from the same group [[18]]; no later system"; Verdict "no later system reports one".
   Evidence: arXiv 2611.33786 (v1 25 Nov 2026, within ±6 months), "Evaluating Cine and Tagged MRI-to-Speech Synthesis with Complementary Metrics and MRI-Free Controls": leave-one-subject-out folds, 44 subjects; an MRI-free cohort template matched or beat every trained configuration on Corr2D, cepstral distance and ESTOI. It reports no WER, so the standing is unchanged, but it is a concurrent held-out-speaker system and its MRI-free controls are the kind of control the review asks for.
   Fix: add it as [concurrent] to the M12 population (held-out speakers) and cite it in "What the field needs next" for an MRI-free or speaker-path-free control.

7. **Minor. Whether "ahead" by first demonstration applies to M12 is not answered.**
   Text at fault: M12 "Standard: held-out speakers predate the target. What is new is a recognizer score on directly decoded audio of held-out speakers, but without an anchor".
   Evidence: the review names a new capability and then gives "standard" without saying why rule (c) does not apply. The case against (c) exists and should be stated: earlier systems decoded audio for held-out MRI speakers (CMRI2SPEC and the tagged-MRI series, finding 1), and MRI2Speech produced intelligible speech for unseen speakers through predicted text and claims "generating high-quality, intelligible speech from rtMRI video, even for unseen speakers" (Sec. IV-B). What the target adds is the measured intelligibility of direct (non-text) decoding, a measurement rather than a new capability.
   Fix: add one sentence giving this reason, so the "standard" verdict is justified rather than defaulted.

8. **Minor. M03 population misses one prior speaker-label system in the collection.**
   Text at fault: Appendix M03 "21 classified: reference audio 12, derived from the input signal 7, speaker label 2".
   Evidence: Let There Be Sound (arXiv 2308.15256, Aug 2023; in the collection) is a multi-speaker lip-to-speech synthesizer that injects "speaker identity to the conformer encoder through an embedding table" (Method), i.e. a speaker label. V2SFlow's Table I groups it with video-derived systems in a later version, so check the version; under the first version it is speaker label.
   Fix: add it (speaker label 3, 22 classified); the usual approach (reference audio 12 of 22) and the verdict are unchanged.

9. **Minor. Process wording in References and Appendix.**
   Text at fault: reference 1 "no preprint found"; Appendix M12 "8 added from the target's reference list and an arXiv check".
   Evidence: rules.txt bans process narration anywhere outside plain data.
   Fix: reference 1: "First public September 2026 (Interspeech 2026)." Appendix: "8 added from the target's reference list and arXiv".

Count: 9 findings (1 major, 8 minor).
