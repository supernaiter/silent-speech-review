Evaluator: a language model separate from the writer

# Evaluation: Exploring Language Dependency in Ultrasound-to-Speech Synthesis (doi-10.21437-ssw.2025-25)

Work dir: /home/user/lw/exploring-language-dependency-in-ultrasound-to-speech-synthesis/. Source checked: papers/doi-10.21437-ssw.2025-25/source/ssw2025_25_text.txt (the SSW 2025 article itself, pp. 163-167; no version problem).

## Checks that passed

- **Numbers:** Table 1 MSE (0.585/0.612/0.811 against 0.774/0.878/0.851; p 0.015/0.002/0.280), Table 2 MCD (3.905/3.045/3.779 against 3.942/2.882/3.793), and Table 3 resynthesis MCD (1.549/1.371/1.466 against 1.691/1.405/1.516) all match the paper. The arithmetic is right: +32%, +43%, +5% (0.774/0.585 = 1.32, 0.878/0.612 = 1.43, 0.851/0.811 = 1.05). The Table 3 gaps are 0.142, 0.034 and 0.050, so the range 0.034-0.142 is right. Training sizes of 38-40, ten English test sentences and the "approximately 15 minutes" session also match.
- **Standing ("no shared measure"):** acceptable. No earlier ultrasound-to-speech study, and no concurrent or later one in the collection, crosses languages within a speaker. A keyword check over all ultrasound papers for Azerbaijani, cross-lingual, bilingual and similar terms found only Hu 2022, which is inversion feeding an acoustic recognizer and is correctly set aside. The Spanish study by del Blanco 2026 pretrains on English and then fine-tunes, so it is not zero-shot. The first author's 2026 tongue-ROI paper uses only English TaL speakers. The claim of 0 of 32 holds within that population (but see finding 6 on the population).
- **M03 standard verdict:** correct under the any-signal rule. Uttam 2019 is right: the paper says that "the ones that are given do not contain any language other than English", and it tested on Hindi phrases. Silva 2024 is right: "P = 0.08 and P = 0.03, two-sided Mann–Whitney U-test, for train English (Spanish) and test Spanish (English)". Both are prior. Calling the target "better-controlled, not a new design" is defensible.
- **Vocoder-bias rebuttal:** sound. Table 3 favours Azerbaijani for all three speakers, and Table 1 also favours Azerbaijani. A vocoder bias in the same direction cannot explain why the advantage "vanished" in Table 2 (Sec. 4.4). The 02az case (both stages favour L1, end-to-end favours L2: 2.882 against 3.045) is stated correctly.
- **2020 English against Hungarian vocoder test [5]:** correct. Table 1 of arXiv 2008.03152 gives mean MCD 5.37 for WaveGlow-EN and 5.38 for WaveGlow-HU. Sec. 3.3 gives MUSHRA with 22 listeners, "WaveGlow-HU was slightly preferred", and the difference was not significant.
- **[7] Conformer:** the quote "objective measurements (MSE and mel cepstral distortion) showed no statistically significant improvement", together with the MUSHRA result, is right. The [concurrent] label is right: arXiv v1 is 2025-06-04 and the target was published 2025-08-24.
- **Citations:** all seven DOIs resolve to the stated titles, venues, pages and years: SSW 2025 163-167; Interspeech 2019 136-140; Nat. Biomed. Eng. 8(8) 977-991; ICASSP 2023 1-5; Interspeech 2020 2727-2731; Interspeech 2026 6856-6860; Interspeech 2025 5578-5582. The arXiv ids 2008.03152 and 2506.03831 match their titles.
- **Format:** English only. The gates report 0 FAIL and a body of 6,833 characters; the only WARN is the read budget. No banned words appear before the Appendix or in the JSON values ("wiki_commit" is a key and "preprint" was a false hit). The `short` field has no slot codes. The Verdict has 5 sentences.

## Findings

1. **Major. M12 usual-approach count and "routine in this group's work".**
   - Text at fault: "Listener tests are routine in this group's work: 7 earlier ultrasound-to-speech studies ran one, 5 from the group" and the table cell "Listener test, of 32 prior (25 unclassified) (7)". The Verdict repeats it: "Evaluation (M12) is behind the group's own practice".
   - Evidence: the 25 unclassified studies can be classified at once, and the result changes the picture in two ways.
     - More listener or recognizer tests than counted: Gosztolya 2020 APH (MUSHRA, 12 listeners; the target cites it as [20]), Zainkó/Csapó 2021 Tacotron2 adaptation (arXiv 2107.12051, Sec. 3.1 "Subjective listening test"), Hueber 2012 trajectory HMM (XAB test, 10 listeners), Jaumard-Hakoun 2016 (listening tests, 84 subjects), TaLNet AAAI 2021 (naturalness and intelligibility tests plus ASR), Zhang 2023 (arXiv 2304.05574, ASR WER), the Mandarin TNSRE 2024/25 study (subjective tests plus CER) and TaL 2021 (ASR as an intelligibility proxy). That makes at least 15 of 32, 7 of them from the group.
     - Group papers that ran no listener test: Tóth 2018 multi-task ("here we skipped this tedious step"), Csapó 2021 3D-CNN, the 2021 adversarial-training paper, Shandiz 2021 speaker embeddings, Tóth 2023 STN adaptation, and the first author's own SSW 2023 augmentation study, which used only "informally listening" plus PESQ.
   - Consequence: the group's practice is mixed, and its recent papers lean to objective-only scoring. "Routine" is wrong. The `behind` verdict can still stand on the ≥3-priors rule with [5] read, but not as "behind the group's own practice".
   - Fix:
     - Classify all 32 and report the result, e.g. "listener or recognizer scoring in at least 15 of 32 prior studies, 7 of them from the group; at least 6 group studies, including the first author's 2023 study, used spectral distance only".
     - Change the table to "Listener or recognizer test, of 32 prior (15)".
     - Change the Verdict to "behind the best comparable practice, including the same authors' concurrent MUSHRA study [7]".
     - Update the audit's `dated_counts` note to match.

2. **Minor. The M12 "undoes a named conclusion" argument mixes two things.**
   - Text at fault: "This undoes a named conclusion: that the vocoder's language bias 'explains why the L1 advantage ... vanished'".
   - Evidence: Tables 2-3 undo the vocoder explanation by internal logic, whether or not listeners were used. What the missing listener test undoes is the premise that the L1 advantage "vanished" in the synthesized speech, because that rests on MCD alone. [7] shows that MCD can miss differences a MUSHRA test detects.
   - Fix: say that the missing listener test leaves open whether the L1 advantage really disappears in the audio ([7]), and move the Table 2-3 logic to "Where the claims outrun the evidence" as an internal inconsistency.

3. **Minor. A concurrent zero-shot cross-language decoder is not named.**
   - Text at fault: the M03 Appendix gives the [concurrent] window 2025-02 to 2026-02 but names no zero-shot work in it.
   - Evidence: Zero-AVSR (arXiv 2503.06273, March 2025; "a scenario in which no speech data in the target language is used at training") is an audio-visual decoder inside the inclusion rule. The audit excludes it as "first public after the [concurrent] window ([later])", which is wrong for this target.
   - Fix: list it as [concurrent] in the M03 Appendix (and optionally in one clause of the State of the art line). The verdict does not change.

4. **Minor. Unit of MCD is assumed.**
   - Text at fault: "MCD gaps of 0.034-0.142 dB" and "0.01 dB MCD difference".
   - Evidence: the target never gives a unit for MCD (Secs. 4.3-4.4, Tables 2-3). [5] does say dB.
   - Fix: drop "dB" for the target's gaps, or write "MCD units".

5. **Minor. M12 state-of-the-art cell is not like-for-like.**
   - Text at fault: "[[6]](#ref-6) (2026): 15.93% WER, one speaker".
   - Evidence: that WER is for English TaL1, Whisper-scored, with no language transfer. It is not a result on the target's task or condition, and the format rule allows a state-of-the-art cell only for the same task and condition.
   - Fix: use "–", or a design-only cell such as "recognizer WER on synthesized speech (2026)" with no number. Keep the number in the prose, where its conditions are stated.

6. **Minor. The ultrasound-to-speech population leaves out two decoders the target cites.**
   - Text at fault: "Ultrasound-to-speech subset: 32 prior unique studies".
   - Evidence: the target's references [16] (Juanpere & Csapó 2019, Acta Acustica, CNN/RNN ultrasound SSI) and [6] (Trencsényi & Czap 2024, ultrasound- and MRI-based synthesis) are ultrasound-to-speech decoders, but they are not in the population or the collection. The writer lessons say not to drop known studies for lack of a source.
   - Fix: count them as studies with no source text (34 prior, 2 unclassified for M12), and note that neither is described by the target as crossing languages.

7. **Minor. An inference is stated as fact.**
   - Text at fault: "the Azerbaijani test sentences translate the Rainbow Passage, which also feeds the training material (Sec. 2)".
   - Evidence: Sec. 2 lists the Rainbow Passage among the sources of the 50 Azerbaijani sentences and says the test set is Rainbow Passage sentences. It does not say that other Rainbow sentences are in training.
   - Fix: "the Rainbow Passage is also listed among the sources of the Azerbaijani material (Sec. 2), so training may include sentences from the same passage". The question to the authors already covers this.

8. **Minor. The confound is stated more strongly than the evidence.**
   - Text at fault: "so the 5-43% MSE increase measures non-native articulation as much as language".
   - Evidence: nothing in the paper or the field gives the split between the two. The design only makes them inseparable.
   - Fix: "cannot separate non-native articulation from language".

9. **Minor. An internal inconsistency in the paper is missed, and an author caveat is not credited.**
   - Evidence:
     - Sec. 4.3 says "the mean MCD value is actually lower for English (i.e. L1) than for Azerbaijani (L2)", which reverses the paper's own L1/L2 labels.
     - The authors themselves say the Table 3 result "contradicts the expectation that the vocoder, trained on English, would perform better on English speech" (Sec. 4.4). The bullet "the bias favours Azerbaijani, which the vocoder never saw" presents this as the review's own finding.
   - Fix: add the mislabel to "Where the claims outrun the evidence" or to the questions, and credit the authors' "contradicts the expectation" sentence (Sec. 4.4) in that bullet.

Count: 9 findings (1 major, 8 minor).
