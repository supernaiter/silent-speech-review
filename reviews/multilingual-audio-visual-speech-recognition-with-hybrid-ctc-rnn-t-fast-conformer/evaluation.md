Evaluator: a language model separate from the writer

# Evaluation: multilingual-audio-visual-speech-recognition-with-hybrid-ctc-rnn-t-fast-conformer (arxiv-2405.12983)

Work dir: /home/user/lw/multilingual-audio-visual-speech-recognition-with-hybrid-ctc-rnn-t-fast-conformer/ (local fallback).

Checked and correct (no finding):
- First public date. arXiv API and the abs page both give v1 "Submitted on 14 Mar 2024" (published 2024-03-14T01:16:32Z) despite the 2405 identifier; the source PDF stamp agrees ("arXiv:2405.12983v1 [eess.AS] 14 Mar 2024"). The IEEE Xplore record was created on 2024-03-18, so arXiv v1 is the earliest version. "first public 2024-03 (arXiv v1, 14 Mar 2024)" is right.
- Table 2/3/4/5 numbers quoted in the review all match the source text (0.8/0.7 AV/A, 0.9 Auto-AVSR, babble 1.2 vs 1.0 ... 6.7 vs 5.6, white 21.4 vs 24.2, 18.1 -> 12.5, 46.8 -> 23.6, 11.5 Whisper average, 63.7 -> 35.7, Table 5 1.9/1.8/47.7 -> 1.7/1.6/45.9). Arithmetic checks: 11.9/24.4 = 49%, 5.6/18.1 = 31%, 28/63.7 = 44%, 5.6/0.6 = 9.3.
- Auto-AVSR's 0.9% AV uses no language model (Auto-AVSR: "language models are not included for ASR and AV-ASR"), so the comparison with the target (no LM) is like-for-like on decoding.
- mWhisper-Flamingo Medium Table I: Es 8.1, Fr 11.3, It 10.2, Pt 10.8, De 22.0 -> 12.48, i.e. 12.5; target multilingual AV + generated: 8.2, 10.3, 9.9, 10.4, 23.6 -> 12.48. Tie is correct.
- DoubleHelix 0.68% clean LRS3 (LRS3+VoxCeleb2) confirmed in its text; no lower LRS3 AV value found in 2025-2026 sources in the collection.
- 24.4% multilingual AV-HuBERT is the best prior five-language MuAViC AV average; concurrent Intuitive Multilingual AVSR (arXiv 2310.14946) averages about 25.6 and XLAVS-R 2B about 17.5 on the same five languages (both concurrent, both worse than 12.5).
- All seven DOIs and the arXiv ids resolve to the cited titles; venues, years and pages agree.

## Findings

1. **major - Standing label "new best" overstates a 0.1-point lead.**
   Text at fault: verdict.json `"at_publication": "new best"`; Verdict "was a new best by 0.1 point over the 0.9% of Auto-AVSR"; `short` "Set a new LRS3 audio-visual best by 0.1 point (0.8% vs 0.9%)".
   Evidence: LRS3 test is 1,321 clips (0.9 h; Auto-AVSR Sec. 3.1), roughly 10k words, so 0.1 point is on the order of ten words. Neither paper reports seeds or spread (the review itself says "one run per model, with no seeds or spread in any table"). Three systems sit at 0.9% (Auto-AVSR 3,448 h public; VGG Conformer and LP Conformer on 100k h), and the target's own audio-only model reaches 0.7%, i.e. the visual stream adds nothing measurable on clean LRS3. The skill offers "level with the best" for exactly this case; a lead smaller than any plausible run spread cannot carry "new best" under the same evidence standard the review applies to M06 ("0.2 points where a spread is unknown. Standard").
   Fix: set `at_publication` to "level with the best"; Verdict: "On clean LRS3 the paper's 0.8% audio-visual WER was level with the best earlier result, Auto-AVSR's 0.9% (Table 2), a 0.1-point difference from one run each; ..."; `short`: "Matched the best LRS3 audio-visual WER (0.8% vs 0.9%, one run each), now 0.68%; ...". Keep the "New state-of-the-art" bullet under "Where the claims outrun the evidence", which already makes this point.

2. **major - M02 "ahead" leans on a one-day concurrent boundary without saying so, and understates Yeo et al.**
   Text at fault: "The [concurrent] Yeo et al. built the same pipeline for lip reading alone [7]. Ahead by result." and Appendix "prior before 2023-09, [concurrent] 2023-09 to 2024-09".
   Evidence: Yeo et al. arXiv 2309.08535 v1 is 2023-09-15T16:53Z; the ±6-month window from 2024-03-14 opens 2023-09-14, so the [concurrent] label is correct, but only by one day, and Yeo et al. was public six months before the target (both appear in ICASSP 2024). Had the window been anchored to the Xplore date (2024-03-18) it would be prior and the "0 of 16" design count would be 1 of 17. The target does not cite it. Yeo et al. already applied Whisper language identification and transcription to VoxCeleb2 and AVSpeech for French, Italian, Spanish and Portuguese lip reading; the target's additions are the audio-visual setting and German. The verdict therefore cannot rest on design novelty; it must rest on (b). Readers need the dates to judge this.
   Fix: give exact window dates in the Appendix ("prior before 2023-09-14; [concurrent] 2023-09-14 to 2024-09-14") and rewrite the sentence: "The [concurrent] Yeo et al., public on 15 Sep 2023, six months earlier and one day inside the concurrent window, applied the same Whisper labelling of VoxCeleb2 and AVSpeech to French, Italian, Spanish and Portuguese lip reading [7]; the target extends it to audio-visual recognition and German. Ahead by result, not by design." In audit `verdict_<slug>` keep rule (b) and drop the "0 of 16" clause as the ground.

3. **minor - The (b) result basis borrows a spread from a different task and is not worded as an inference.**
   Text at fault: "That gain is about nine times the ten-run standard deviation Ma et al. report for their best Spanish lip reader, 0.6 points [6] <!--calc-->."
   Evidence: 0.6 is the spread of a visual-only Spanish model on CMU-MOSEAS+mTEDx (Ma et al. Table, "44.6±0.6"), not of an audio-visual MuAViC five-language average; the German MuAViC test set is small, so its spread is likely larger. Also "That gain" follows the German sentence, so readers may take it as the 23.2-point German gain (about 39 times 0.6), not the 5.6-point average.
   Fix: "The 5.6-point average gain is about nine times the 0.6-point ten-run spread Ma et al. report for a Spanish lip reader [6], a different task, so this is only an indication that the gain exceeds run-to-run variation <!--calc-->."

4. **minor - Concurrent LRS3 result omitted from the standing.**
   Text at fault: Verdict/standing jump from Auto-AVSR 0.9% to DoubleHelix 0.68%.
   Evidence: [concurrent] Whisper-Flamingo (arXiv 2406.10082, June 2024; in the collection) reports 0.76% AV on LRS3 with 1,759 h ("achieves SOTA AVSR on LRS3 (0.76%) and matches ... Fast Conformer (0.8%) using additional data"); [later] Llama-AVSR 0.77%. No earlier (prior) AV result at or below 0.8% exists (BRAVEn reports no AV; USR is later), so this does not change the prior-best, but the target's position was overtaken within three months with less data.
   Fix: add to standing `basis`: "the [concurrent] Whisper-Flamingo reached 0.76% three months later with 1,759 h". Cite it if added.

5. **minor - M06 count is a mention count presented as a design count.**
   Text at fault: "none of 26 earlier studies that name a neural transducer trains it jointly with CTC (Appendix)"; table "No joint CTC/transducer; of 26 prior transducer studies (26)"; Appendix "others mentions or finite-state transducers".
   Evidence: the Appendix says the 26 include mere mentions and finite-state transducers, so "26 studies that name a neural transducer" and "26 prior transducer studies" contradict it, and the denominator is not a design count (rule: counts are design counts with denominators).
   Fix: count the prior systems that actually train a neural transducer (e.g. Makino et al., SimulLR, ViT 3D, LP Conformer, and any others among the 26) and write "none of N earlier lip-reading or audio-visual systems that train a neural transducer also trains it jointly with CTC; 26 earlier studies mention transducers (keyword matches)"; set slots.json M06 `n` to N, `matched` to N, tier "confirmed", or `matched: null` with the mention tier.

6. **minor - M06 conclusion understates the visual-only change.**
   Text at fault: "All three move the same way, but by 0.2 points where a spread is unknown."
   Evidence: Table 5 visual-only moves 47.7 -> 45.9, 1.8 points; only AV and A move 0.2.
   Fix: "All three move the same way, by 0.2 points for audio-visual and audio-only and 1.8 points for visual-only, with no spread reported. Standard."

7. **minor - Non-English generated hours.**
   Text at fault: "3,910 generated hours, 1,229 non-English (Table 1) <!--calc-->".
   Evidence: summing Table 1's non-English generated column gives 294+224+319+102+289 = 1,228; 3,910 - 2,681 = 1,229. The table's own rounding differs.
   Fix: "about 1,230 non-English (Table 1) <!--calc-->" or "1,228".

8. **minor - Scorer attribution for the Whisper gap is one of several explanations.**
   Text at fault: "The authors' Whisper scores French at 9.4% (Table 4), MuAViC's 12.7% [5]; with no normaliser stated, margins over copied baselines carry scoring differences."
   Evidence: MuAViC evaluated "Whisper Large V2" with default decoding; the target says only "Whisper Large". Model version and decoding differ as well as text normalisation.
   Fix: "... MuAViC's Whisper Large V2 12.7% [5]; with neither the Whisper version, decoding nor normaliser stated, margins over copied baselines may carry these differences."

9. **minor - M02 population contains entries that are hardly multilingual recognizers.**
   Text at fault: "Of 16 earlier multilingual lip-reading and audio-visual recognizers".
   Evidence: the 16 prior include LipLearner (customizable command recognition on phones), Perception Point (bilingual network learning periods), a Cantonese in-car command Kaggle report and LipSound2 (lip-to-speech pre-training); for these, "source of target-language transcripts" barely applies. Also missing from the English-only comparison: Afouras et al., "ASR is all you need" (ICASSP 2020), which distilled ASR outputs on unlabelled VoxCeleb2 before Auto-AVSR.
   Fix: either justify these inclusions in the Appendix or drop them and report the revised denominator (e.g. "none of N"); optionally name Afouras 2020 beside Auto-AVSR as an earlier English automatic-label design.

10. **minor - Body length.**
    Text at fault: text from "## Verdict" to "## Appendix" is about 7,190 characters including the rendered component table (about 5,550 without it).
    Evidence: the 7,000-character limit is exceeded if the table counts.
    Fix: confirm how check_review.py counts; if the table counts, trim (e.g. shorten the M02 "State of the art" paragraph, which repeats the Verdict).

Count: 10 findings (2 major, 8 minor).
