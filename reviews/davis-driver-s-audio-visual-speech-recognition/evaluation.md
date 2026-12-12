Evaluator: a language model separate from the writer

# Evaluation: DAVIS: Driver's Audio-Visual Speech Recognition (isca-ivanko22-davis)

Version check: the wiki text (isca-ivanko22-davis/source/text.txt, ISCA archive PDF, pp. 1141-1142) is the target Interspeech 2022 show-and-tell paper. It contains no table, accuracy, error rate, split or test condition. "No shared measure" and `prior_best: null` at publication are correct.

Checked and found correct: RUSAVIC LREC 2022 64.09% lip reading and 87.26% audio, "train and test sets were splitted 80 to 20 %", "still a lot of place for improvement", and 60 fps / 1920x1080 (lrec22-rusavic sc_text). The [concurrent] label is right: LREC was June 2022, about 3 months before Interspeech in September 2022. CI-AVSR Table 4: Wav2Vec2 noisy CER 12.75% audio-only, 7.19% audio+video. It splits by speaker (3+3 test speakers). arXiv v1 was 2022-01, more than 6 months before 2022-09, so "prior" is right. The 2023 ITMO paper gives 83.46%, RTF 0.183 and a test set of "4241 video recordings of three speakers" (train 13, val 2), on the same 62 RUSAVIC commands. Its [later] label is right (Aug 2023). The Yu et al. quote matches arxiv-2109.04894. The IEEE Access corpus paper does store "vehicle speed, vehicle acceleration, noise level" per recording. The target quotes match ("rather high performance", "the angle of the face ...", "tested for its functionalities and user interface", "free available by request"). DOIs 10.63317/46wjh8y2d29k, 10.63317/23hae8o2v53q, 10.17586/2226-1494-2023-23-4-767-775, 10.21437/ICSLP.2000-643, 10.1109/MMSP53017.2021.9733452 and 10.1109/ACCESS.2021.3062752 resolve to the cited works.

## Findings

1. **Major. "Today" standing and the M06/M12 state of the art miss the same group's later audio-visual RUSAVIC results.**
   Text at fault:
   - Verdict: "the best [later] RUSAVIC lip reader reaches 83.46% on three unseen speakers".
   - M06: "no audio-visual fusion result on RUSAVIC exists in the comparison set; the best figure on the task is lip reading alone (2023), 83.46% ...".
   - verdict.json `today`: "...; no audio-visual result on RUSAVIC".
   - M06 and M12 table cells.

   Evidence: two later papers from the same group report audio-visual results on the same 62 RUSAVIC commands.
   - Axyonov, Ryumin, Ivanko, Kashevnik, Karpov, "Audio-Visual Speech Recognition In-The-Wild: Multi-Angle Vehicle Cabin Corpus and Attention-Based Method", ICASSP 2024, pp. 8195-8199, doi:10.1109/ICASSP48485.2024.10448048. Its project page gives these test accuracies: 3DResNet18+SA+BiLSTM video 83.46% (the same figure as the ITMO paper, so very likely the same split), 2DResNet18+SA audio 95.61%, and cross-modal-attention audio-visual 98.65%. Concatenation fusion gives 98.63%.
   - Ryumin, Axyonov, Ryumina, Ivanko, Kashevnik, Karpov, "Audio-visual speech recognition based on regulated transformer and spatio-temporal fusion strategy for driver assistive systems", Expert Systems with Applications 252 (2024) 124159, doi:10.1016/j.eswa.2024.124159 (AVCRFormer). It reports 98.87% audio-visual on RUSAVIC, with 95.75% audio and 84.03% video. Its split is not stated on the project page.

   Several wiki papers already cite AVCRFormer, for example pmc-11436096-avater.

   Fix:
   - Make "today" the audio-visual figure: 98.65% on the stated test split [ICASSP 2024], or 98.87% [ESWA 2024] once its split is checked. Give the audio-only and video-only figures beside it.
   - Rewrite the M06 State-of-the-art line and the M06 and M12 cells to match.
   - Drop "no audio-visual fusion result on RUSAVIC exists".
   - Add both papers as [later] references, read at the results table.

2. **Major. The fusion-versus-single-modality comparison is borrowed from CI-AVSR when RUSAVIC itself has one.**
   Text at fault: "With in-car noise added after recording, audio plus video cut character error from 12.75% to 7.19% on CI-AVSR's held-out speakers [3], the fusion-versus-single-modality comparison DAVIS omits."

   Evidence: CI-AVSR is a Cantonese, open-transcription CER benchmark. Its speakers recorded at "their own place" through a website, not in a car, and the noise was added afterwards. The ICASSP 2024 paper (Finding 1) gives the same comparison on DAVIS's own task and corpus: 95.61% audio to 98.65% audio-visual, about 3 points, against 83.46% video.

   Fix:
   - Use the RUSAVIC figures for the "what DAVIS omits" point.
   - Keep CI-AVSR only as the closest prior in-car command corpus, and say it was recorded off-car with simulated noise.
   - In the Verdict, call it "a Cantonese in-car-command dataset recorded at home with added car noise", not "in-car audio-visual command system".

3. **Major. Same-group priors and concurrent works on the same task are missing, including the target's own ref. [13].**
   Text at fault: Appendix, "Cited by the target outside the comparison set: Ivanko et al. 2018 ..." (only ref. 12 is named).

   Evidence: these same-group RUSAVIC-command lip-reading papers exist:
   - Ivanko, Ryumin, Axyonov, Kashevnik, "Speaker-Dependent Visual Command Recognition in Vehicle Cabin: Methodology and Evaluation", SPECOM 2021, LNCS pp. 291-302, doi:10.1007/978-3-030-87802-3_27. Prior (Sept 2021). It is cited as ref. 61 in pmc-9967234-mobileav.
   - Ivanko, Ryumin, Kashevnik, Axyonov, Karpov, "Visual Speech Recognition in a Driver Assistance System", EUSIPCO 2022, pp. 1131-1135. [concurrent]. It is the target's own ref. [13].
   - Axyonov et al., "Method for visual analysis of driver's face for automatic lip-reading in the wild", Computer Optics 46(6), Dec 2022. [concurrent]. It also reports the 64.09% maximum on the 62 commands.

   The rules require searching the authors' own earlier papers and the target's reference list, then naming them. SPECOM 2021 may hold a prior (speaker-dependent) lip-reading figure on these commands, which bears on `prior_best`.

   Fix:
   - Name these in the Appendix with labels.
   - Check SPECOM 2021 for a number. If it has one, state it in `basis` as a speaker-dependent prior lip-reading figure, while keeping "no shared measure" because DAVIS gives none.

4. **Minor. linkedin.txt should not exist for this review.**
   Evidence: RUNBOOK.md allows LinkedIn posts only when a review of a new arXiv paper is published. This is a 2022 ISCA paper, so no post is permitted and the file is not needed.

   The file is also inconsistent with the corrected standing. It says "a later lip reader reaches 83.46% on three unseen drivers" and implies that is the best today.

   Fix: delete linkedin.txt from the work dir. If it is kept for any reason, correct the "today" sentence as in Finding 1.

5. **Minor. M06 `standard` is fair, but one reason is overstated.**
   Text at fault: "a new input with no measured effect is not a difference the evidence can carry."

   Evidence:
   - 10 of 135 prior audio-visual recognisers in the audit use reliability-guided weighting, so the design existed before (from Potamianos 2000 to Yu 2021). The weighting algorithm is the group's own 2018 method (ref. 12), so rule (a) "ahead by design" fails, and there is no result for (b) or (c). Standard is correct.
   - The label count is a keyword-based table label, not a design reading. The 120 "none named" studies are defaulted, not inspected.
   - The table cell's "(120)" is fine as a usual-approach count, but the text should say the 10 and 120 are keyword-based labels from the main text. At present only the Appendix tier says "pattern match".

   Fix: add "by keyword-based labels" once in the M06 Usual-approach line, or leave as is. The verdict stands.

6. **Minor. Mischaracterised citation.**
   Text at fault: "3DResNet-18 is credited to a memory-based video-to-speech paper (ref. 9)".

   Evidence: Kim, Hong, Park, Ro, "Multi-modality associative bridging through memory: Speech sound recollected from face video", ICCV 2021, is a lip-reading (visual speech recognition) paper. It recalls audio features from memory to improve VSR, uses a 3D-conv plus ResNet-18 visual front end, and evaluates word and sentence lip reading, not speech synthesis. Citing it for 3DResNet-18 is unusual but not unsupported. The BiLSTM-to-MobileNetV3 (ref. 10) and ASR-to-driver-behaviour (ref. 11) points stand.

   Fix: "3DResNet-18 is credited to a memory-augmented lip-reading paper (ref. 9) rather than to its origin".

7. **Minor. Process wording before the Appendix.**
   Text at fault: "exists in the comparison set" (M06 State of the art).

   Evidence: this scopes the claim to the review's own search, which is a process qualifier that review-format rule 3 bans. Finding 1 also shows the claim is false in any case.

   Fix: remove the phrase as part of Finding 1's rewrite.

8. **Minor. Body length at the cap.**
   Evidence: Verdict through "Questions for the authors" is 7,107 characters by my count, including the table. If check_review counts the same way, this is over the 7,000 limit.

   Fix: when applying Findings 1-3, trim rather than add. For example, shorten the Yu et al. paragraph or the "claims outrun" citation bullet.

9. **Minor. CI-AVSR metric in the Verdict standing sentence.**
   Text at fault: Verdict lists "7.19% character error" alongside 64.09%/87.26% command accuracy and 83.46%.

   Evidence: these use different metrics (open-vocabulary CER against closed-set accuracy), different languages and different recording conditions. Rules forbid presenting such numbers side by side as a standing comparison.

   Fix: drop CI-AVSR from the standing sentence. Keep it only in M01/M07 as the prior in-car command corpus. Replace the standing sentence with the RUSAVIC concurrent, prior and later figures (Findings 1 and 3).

10. **Minor. Ref. 2 title differs from the registered DOI title.**
    Text at fault: "Multi-Speaker Audio-Visual Corpus RUSAVIC: Russian Audio-Visual Speech in Cars".

    Evidence: this is the title on the paper's first page and in the target's ref. [7], so it is acceptable. The DOI record and the LREC anthology list "RUSAVIC Corpus: Russian Audio-Visual Speech in Cars".

    Fix: optional. Keep the first-page title, and add the anthology title in the .bib note if consistency checks compare against the DOI record.

Count: 10 findings (3 major, 7 minor).
