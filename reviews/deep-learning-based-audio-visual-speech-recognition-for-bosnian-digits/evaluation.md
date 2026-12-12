Evaluator: a language model separate from the writer

# Evaluation: Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits

Target checked against the journal PDF text (wiki doi-10.17576-jkukm-2024-36-1-14, source/sc_text.txt, Jurnal Kejuruteraan 36(1) 147-154, available online 2024-01-30). Comparators checked at the passages used: Lu and Li 2019 (doi-10.3390-app9081599), Jeon and Kim 2022 Sensors 22(20) (doi-10.3390-s22207738), Jeon and Kim 2022 Sensors 22(8) (doi-10.3390-s22082938), Jadczyk 2018, Shashidhar and Patilkulkarni 2021 preprint, Aripin and Setiawan 2024, and the later Assamese digits study (stj-13-1-18-assamese-lip).

Answers to the three requested checks, in short:
- (1) Standing. Lu and Li 2019 is described correctly (ten English digits, six speakers, three male and three female, "up to 100 times" each, random 80/20 division, VGG19 with attention LSTM 88.2%, CNN-LSTM 84.9%; no augmentation mentioned). It is a fair closest prior (same task, visual-only, self-recorded, CNN-LSTM, random division) and "no shared measure" is right. Two wording problems (findings 5, 6).
- (2) M12. `standard` is not well supported. On the review's own labels the target (test set kept apart on paper) departs from the usual design, and on the axis the review actually raises (copies of a test recording in training) 3 of the 6 earlier studies meet the condition the target fails. `behind` is the better-founded verdict (finding 1).
- (3) M06. `standard` is correct: convolutional front-end plus recurrent back-end is the largest design class (4 of 8; the other 4 split 3 and 1), and Lu and Li 2019 already has the same design, so neither `ahead` nor `behind` applies. The fusion point is right in substance (audio-visual 100% only equals audio 100%), but "never tested with noisy audio" misstates the paper (finding 2).

## Findings

1. **Major. M12 verdict rests on a wrong count and the wrong axis.**
   Text at fault: "Verdict: standard; behind would need at least three earlier studies in this population with a stricter verified division, and none exists (Appendix)." and Verdict: "Evaluation (M12) is standard: none of 6 earlier studies with source text keeps a test set apart".
   Evidence: (a) The review's own Appendix labels the target "test set kept apart on paper", while the usual design is "no test set kept apart ... or not stated" (6). By those labels the target does not match the usual approach, so `standard` cannot rest on "matches the usual approach"; it rests on the leak, which is a different condition. (b) On the condition the review raises (no augmented or repeated copy of a test recording in training), 3 of the 6 earlier in-population studies meet it as stated: Lu and Li 2019 divide distinct utterances 80/20 with no augmentation (Sec. 3.2); Jeon and Kim, Sensors 22(20), hold out utterances "21–30, 51–60, and 81–90" and augment "throughout the training phase" (Sec. 4.1); Jeon and Kim, Sensors 22(8), "adopted the data augmentation approach ... for the training data". Jadczyk 2018, cited by the target, adds held-out speakers. So "none exists" is false and the `behind` rule (3 earlier comparable works, best read) is met; the M12 rule is also met because the leak undoes a named claim (see finding 3). (c) "none of 6 ... keeps a test set apart" counts 4 studies that state no division as lacking one.
   Fix: set M12 to `behind`: "3 of 6 earlier studies keep copies of a test utterance out of training (Lu and Li 2019; Jeon and Kim 2022 twice), the best, Jeon and Kim's held-out repetitions with training-only augmentation [3], read; Jadczyk [6], cited by the target, holds out speakers." Change the Verdict clause to "of 6 earlier studies, 1 uses a train/test division, 1 a train/validation division and 4 state none". Update slots.json (verdict, field, n/matched for the new condition), verdict.json and the Appendix M12 entry. If `standard` is kept instead, delete "and none exists" and state that the paper's nominal three-way split is offset by the leak, so the protocol is no better than the field's.

2. **Major. "never tested with noisy audio" contradicts the paper.**
   Text at fault: Verdict "the score-sum fusion is never tested with noisy audio"; M06 section similar.
   Evidence: the paper adds "different types of noise" to all 150 recordings, giving 750 samples (Methodology, Participants), and the 75-sample audio test set (Fig. 8) is drawn from those 750, so four fifths of the test clips are noise-augmented. The review itself asks which modality received the noise (Questions). What is missing is a condition in which audio alone errs, not noisy audio as such.
   Fix: "the score-sum fusion is never tested where audio alone makes errors (audio already scores 100%), for example at graded low SNRs as in [3] and [6]".

3. **Major. The conclusion named as undone by M12 is the wrong one; the leak is stated as fact.**
   Text at fault: "the paper's 10% test set is drawn after noise augmentation ... That undoes the conclusion that the combination "was successful" (Conclusion)"; short: "on a test set drawn after augmentation"; M12 table cell "random 80/10/10 division of 750 noise-augmented clips".
   Evidence: the "successful" fusion is undone by the audio ceiling (audio 100% = audio-visual 100%), which the review already says in "Where the claims outrun the evidence"; it would hold with or without a leak. What the leak undoes is the paper's statement that the test part is "used to evaluate the performance of the model on unseen data" (Results and Discussion) and therefore the 100% audio and audio-visual figures as recognition of new utterances. The paper never states the order of augmentation and division; the order is inferred from the 75-clip test set. Table 2 supports the inference for vision too: the per-class sensitivities (for example 10/13, 5/12, 3/9) imply class test counts summing to roughly 75.
   Fix: Verdict: "The 75-clip audio test set (Fig. 8), 10% of 750, shows that the division ran over the noise-augmented samples, so copies of one recording almost surely sit on both sides; that undoes the claim that the test part measures performance "on unseen data" (Results and Discussion)." Keep "was successful" only in the fusion bullet. In short and the M12 cell, write "apparently drawn after augmentation" or give the 75-clip evidence.

4. **Minor. Jeon and Kim numbers placed in the wrong condition.**
   Text at fault: "with café noise, audio-visual 98.17 ± 0.52% against 92.90 ± 1.64% for audio, a gain of 5.27 points".
   Evidence: Jeon and Kim give these figures "at the clean level" of the café-noise sweep (Sec. 5.5, Table A3b); at lower SNRs the gain is far larger (for example 55.77% audio against 91.16% audio-visual).
   Fix: "in the café-noise sweep, audio-visual 98.17 ± 0.52% against 92.90 ± 1.64% at the clean end and 91.16% against 55.77% at a low SNR [3]".

5. **Minor. Standing basis and short overstate comparability.**
   Text at fault: verdict.json basis "under the same kind of random division"; short "trails 84.9% for the same design on English digits".
   Evidence: Lu and Li divide distinct utterances with no augmentation; the target divides augmented copies, which favours the target. Different language, corpus size and speakers.
   Fix: basis "... reports 12.9 to 16.2 points more with a random division over distinct utterances; the target's division over augmented copies favours it, so the gap is a lower bound". Short: "72% lip-only on five speakers' Bosnian digits, 12.9 points below the same design on a larger English digit corpus; ...".

6. **Minor. Later matched digit result missing from "today".**
   Text at fault: "and that remains the closest comparison today"; verdict.json "today".
   Evidence: the review's own population lists the [later] Assamese digits study (Science and Technology Journal 13(1), Jan 2025): self-recorded digits, 30 volunteers, CNN with LSTM, 83%. It does not beat 88.2%, but it is the closest later matched task.
   Fix: add "a [later] Assamese digit study with the same design reports 83%" with a reference, and keep Lu and Li as the highest.

7. **Minor. Pipeline wording before the Appendix and in JSON.**
   Text at fault: "earlier studies with source text" (Verdict; M12 Usual approach; position in verdict.json, <slug>.json, row.json).
   Fix: drop "with source text" or write "of 6 earlier studies whose division could be checked".

8. **Minor. M12 table count mixes unknowns with a design.**
   Text at fault: M12 row "No test set kept apart from training and tuning data, or division not stated (6)", matched 6.
   Evidence: 4 of the 6 state no division. After finding 1 the field and count change anyway; give the denominator split in the Appendix (1 train/test, 1 train/validation, 4 not stated).

9. **Minor. Authors' plan misattributed.**
   Text at fault: "M11: release of the Bosnian corpus, with more speakers, as the authors plan (Conclusion)".
   Evidence: the Conclusion plans "a broader range of words" and "more subjects"; it says nothing about releasing the corpus.
   Fix: "M11: a public release of the corpus; the authors plan more words and speakers (Conclusion)".

10. **Minor. Quote location.**
    Text at fault: ""Res Net performed better" (Table 2)".
    Evidence: the sentence is in Results and Discussion and refers to Table 2.
    Fix: "(Results and Discussion, on Table 2)".

Checked and correct: all other numbers (72%, 63%, 100%, 150 to 750, 75 test clips, 1280 x 720 at 30 fps, 48 kHz, 300 epochs, 84.9/88.2, 92.38%, 95.42%, Jadczyk 36% to 24.76% WER at 0 dB); calc items (16.2 and 12.9 points, about 99.8%, 54 vs 47 correct, standard error about 5 points, about seven clips); quotes "are comparable to those obtained from a similarly sized English dataset", "was successful", "depend on the nature of the dataset"; concurrent label for Aripin and Setiawan (published 2024-04-18, within six months of 2024-01-30); DOIs and venues of [1]-[6]. Body is 7,230 characters including the rendered table (5,390 without it); trim if the cap counts the table.

Count: 10 findings (3 major, 7 minor).
