Evaluator: a language model separate from the writer

# Evaluation: From Faces to Voices (arxiv-2503.16956 / cvf-kim25-facesvoices)

Version check: the source text in both wiki folders is the target article (arXiv v1 2503.16956 and the CVF open-access version; Tables 1-5 agree). Numbers below were checked against `papers/arxiv-2503.16956/source/sc_text.txt` and the comparators' source texts in the wiki.

Verified correct (no finding): UTMOS 4.031 / 3.058, listener MOS 4.49±0.11 / 2.97±0.17, intelligibility MOS 4.01 / 4.84, naturalness GT 4.54, WER 30.45 / 29.60 / GT 2.29, LRS2 UTMOS 3.921 vs 2.945 (0.976), LRS3 lead 0.973, w/o Hier 3.737 (0.679 above DiffV2S, 0.294 below the target), w/o Prosody WER 35.03, w/o FE RMSEf0 40.115, w/o Face ID GE2E 0.640, LRS2 used as test only, guidance scale chosen on validation (Table 5, β = 0.7), UTMOS above ground truth attributed by the authors to background noise (§5.2), V2SFlow-V 3.780 / DiffV2S 2.989 / w/o pitch WER 28.5, HiCoDiT 3.84 (VoxCeleb2 training) and its listing of the target at 3.99 / 30.37, SLD-L2S 4.2096 with GE2E reference-audio embedding on the official partition, ReVISE MOS 4.13 vs 4.38, LipVoicer 21.4%. Body length by the gate's own count is 6,849 characters. All DOIs resolve to the right titles and pages (CVPR 2025 15874-15884; ICCV 2023 7778-7787; Interspeech 2023 4349-4353; ICASSP 2025; AAAI 2024 2759-2767; CVPR 2023 18796-18806, proceedings title "...Speech Regeneration"); all arXiv ids match their titles and first-public dates (ImaginTalk 2025-03-19 concurrent; SLD-L2S 2026-02-12 later; HiCoDiT 2026-04-17 later; V2SFlow 2024-11 concurrent). The standing at publication holds: no prior system in the wiki reports a higher LRS3 UTMOS with the voice from video (LipVoicer 2.454 and NaturalL2S [concurrent] 3.66 in later common tables; AlignDiT [concurrent] 3.76 in the HiCoDiT table). No prior facial-expression stream was found in a separate search of the wiki's pre-2024-09 video-to-speech texts.

## Findings

1. **major. M06 "ahead, by matched result" does not isolate the decoder, and the review's attribution of the lead to the decoder is contradicted by the group's own concurrent ablation.**
   Text at fault: "Removing the whole hierarchy still leaves 3.737 (Table 4), 0.679 above DiffV2S, so most of the lead is the decoder and its training rather than the new encoder<!--calc-->." and "V2SFlow [concurrent], from the same group, found the same with rectified flow (3.780 against 2.989 for DiffV2S) [[4]]" and "Verdict: ahead, by matched result."
   Evidence: the w/o Hier variant still has the face-identity and expression inputs, HuBERT unit/timbre targets, AV-HuBERT weighted summation and guidance (§5.5, Table 4), so the 0.679 residual is not "the decoder". The comparison with DiffV2S changes encoder, targets, decoder and guidance at once; the review itself says "No ablation swaps the decoder under a fixed encoder". V2SFlow Table IV does swap it: "w/ RFM→DDIM 3.596" against 3.780, i.e. diffusion under the same encoder loses only 0.184 UTMOS, far less than the 0.79 V2SFlow-DiffV2S gap the review cites as agreement.
   Fix: drop the "most of the lead is the decoder" inference (or word it as an inference and give the V2SFlow Table IV counter-evidence: rectified flow → DDIM costs 0.184 UTMOS, 28.5 → 28.9 WER). Re-base the M06 `ahead` on first demonstration (0 of 38 prior systems, V2SFlow concurrent), stating the system-level lead over DiffV2S as supporting evidence that is not decoder-specific; or, if the verdict must rest on a matched component result, downgrade to standard. Update the Verdict sentence ("ahead by a matched result repeated on LRS2 and with listeners") and the slots.json note accordingly.

2. **major. The M02 state-of-the-art line is stale and not the best in the declared setting.**
   Text at fault: "**State of the art:** Intelligible (2023), 29.60% LRS3 WER in the target's table against 30.45% [[3]]."
   Evidence: the state-of-the-art line must be the best work now. V2SFlow-V [concurrent], same group, units + pitch + speaker decomposition, voice from video, LRS3: WER 28.5% (V2SFlow Table I, Whisper-scored like the target); HiCoDiT [later] 29.41% in a table that lists the target at 30.37% (HiCoDiT Table 1); under a common AUTO-AVSR scorer SLD-L2S Table 1 gives V2SFlow 27.55% (reference audio) and Intelligible 27.73%. Intelligible also uses reference audio, unlike the target.
   Fix: name V2SFlow-V (2024, [concurrent]) 28.5% LRS3 WER with the voice from video and Whisper scoring as the matched best, mention HiCoDiT [later] 29.41% (VoxCeleb2 training), and state the speaker-source and recognizer conditions; keep Intelligible only as the reference-audio prior.

3. **major. Usual-approach counts in the body and table are keyword mention counts, not design counts.**
   Text at fault: "Of 38 video-to-speech systems public before September 2024, 23 name adversarial training, 6 a normalizing flow ..."; "27 of the 38 earlier systems name a mouth or lip crop, 13 a face-identity cue"; "27 of the 38 earlier systems name a mel-spectrogram target"; table cells "Adversarial training (23)", "Mouth or lip crop (27)", "Mel-spectrogram target (27)"; slots.json `matched` 23/27/27 with `matched_tier` "pattern match". Appendix: "Design counts are keyword matches in the main text, mentions included (upper bounds)."
   Evidence: evaluation rule 2 and the writer brief ("A count in the table must be a design count: studies in the stated population that use the named usual design"). A paper that cites GAN-based baselines or mentions mel-spectrograms as a comparison is counted. Only the expression-stream count (4 matches → 0 designs) was classified.
   Fix: classify the 38 prior systems by design for the three usual approaches (decoder training objective, visual input crop, training target) and report design counts with the unclassified number, or set `matched` to null and remove the counts from the table, keeping them in the Appendix labelled as mention counts.

4. **major. The overreach bullet attacks a quotation whose claim holds where it is made.**
   Text at fault: "\"Significantly outperforming existing methods on both naturalness and intelligibility\" (§5.1): not for WER, where Intelligible leads on LRS3 and ties on LRS2 (39.53% against 39.37%)."
   Evidence: §5.1 is the subjective evaluation; the sentence refers to Table 1, where the target does lead on intelligibility MOS (4.01±0.15 against 3.40±0.20 for Intelligible and 3.16±0.19 for DiffV2S). WER is in §5.2 / Table 2, which claims only "clear improvements over standard VTS systems". On LRS2 the target's WER is lower (39.37% against 39.53%), not tied.
   Fix: quote the Abstract instead ("outperforming existing methods by a significant margin") and conclude: true for listener MOS and UTMOS, not for LRS3 WER (30.45% against Intelligible's 29.60%, reference audio), and a 0.16-point lead on LRS2 WER. Keep the LipVoicer point (see 8).

5. **minor. Own arithmetic wrong: the expression-stream pitch effect is 2.8%, not 2.7%.**
   Text at fault: "moves pitch error by 2.7% in one run<!--calc-->" (Verdict) and "A new design shown once with a 2.7% effect is not enough to credit<!--calc-->."
   Evidence: (40.115 − 39.013) / 39.013 = 2.82% (2.7% only if divided by the ablated value 40.115, which is not the convention for "rises by"). Also, removing face identity raises RMSEf0 more (40.751, +4.5%) than removing expressions.
   Fix: write 2.8% in both places.

6. **minor. "Today" standing omits that the target's WER has since been beaten in the same condition.**
   Text at fault: "today it stays above V2SFlow-V [concurrent] (3.780) [[4]] and HiCoDiT [later] (3.84) [[5]]" (Verdict; verdict.json `today`).
   Evidence: V2SFlow-V 28.5% WER (voice from video, LRS3) and HiCoDiT 29.41% against the target's 30.37% in HiCoDiT Table 1; V2SFlow-V listener naturalness 4.60±0.10 (a different listener test). V2SFlow is concurrent, so "today" should lead with the later HiCoDiT.
   Fix: add "but HiCoDiT [later] has lower WER (29.41% against the target's 30.37% in its table)" to the first sentence and to `standing.today`.

7. **minor. "The group's two papers disagree" compares different manipulations.**
   Text at fault: "Removing the prosody stage raises WER to 35.03% (Table 4); in V2SFlow [concurrent] removing pitch left WER at 28.5% [[4]], so the group's two papers disagree."
   Evidence: w/o Prosody removes the pitch-and-energy stage together with its mapper and the expression conditioning (§5.5); V2SFlow "w/o cp" removes only the pitch input to the decoder. These are not the same ablation.
   Fix: "the two ablations differ (stage with mapper vs pitch input alone), so the WER cost of prosody modelling is unresolved."

8. **minor. LipVoicer's 21.4% is set against Whisper-scored WERs without naming the different recognizer.**
   Text at fault: "LipVoicer, cited (§2.1) but not compared, reported 21.4% LRS3 WER with lip-reader text [[7]]."
   Evidence: LipVoicer scores WER with a different ASR (the one used in ReVISE), not Whisper Medium. A common-scorer comparison exists: SLD-L2S Table 1 (AUTO-AVSR) gives LipVoicer 20.62% against Intelligible 27.73% and DiffV2S 35.81%. Also the target cites LipVoicer in §1 and §2, not only §2.1.
   Fix: add "with its own recognizer; under one AUTO-AVSR scorer later work gives 20.62% against 27.73% for Intelligible [[6]]".

9. **minor. M07 table row contradicts its slot.**
   Text at fault: M07 "Lexicon and LM | Speaker characteristics from face identity | Speaker embedding from audio or video"; slots.json note "No lexicon or language model."
   Evidence: the system has no lexicon or language model; speaker characteristics belong to M05/M02.
   Fix: M07 choice "None (no lexicon or language model)", usual approach "None for video-to-speech", verdict not applicable.

10. **minor. Author initials inconsistent.**
    Text at fault: header "Kim, J.-H., Choi, J., Kim, J., ..." vs reference 1 "Kim, J., Choi, J., Kim, J., ...".
    Evidence: first author Ji-Hoon Kim, third Jaehun Kim.
    Fix: use "Kim, J.-H." in reference 1 and the .bib as well.

11. **minor. "Of 38 ... 3 diffusion ([[2]], [[7]])" names two of the three.**
    Evidence: the audit's diffusion list is DiffV2S, LipVoicer and RobustL2S (arxiv-2307.01233), which is not cited.
    Fix: write "3 diffusion, among them [[2]] and [[7]]".

Count: 11 findings (4 major, 7 minor).
