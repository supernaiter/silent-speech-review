Evaluator: a language model separate from the writer

# Evaluation: Speaker dependent articulatory-to-acoustic mapping using real-time MRI of the vocal tract (arxiv-2008.00889)

Source checked: the wiki source text for arxiv-2008.00889 (arXiv v1, 3 Aug 2020, same content as Interspeech 2020 pp. 2722-2726). Comparators checked in their source texts: Toutios et al. 2016 (isca-toutios16_interspeech), Yu et al. 2021 (arxiv-2104.11598), Otani et al. 2026 (isca-otani26_interspeech), Otani et al. 2023 and Wu et al. 2023 (MRI, for a stronger same-route result), and MRI2Speech (arXiv 2412.18836v2, PDF fetched from arXiv). All ten DOIs resolved against Crossref.

Points requested by the caller:
- "First trained rtMRI-to-speech mapping" (M06 ahead): holds. The only earlier MRI-driven synthesizer (Toutios 2016) uses tracked air-tissue contours and Maeda's simulator. Its F0 is a 250-to-160 Hz line, and it gives no objective number: the NRMSE it attempted is described only as "not at par". The target's other MRI references are recognition, inversion, gestural synthesis or video synthesis. The later rtMRI-to-speech papers (Yu 2021, Otani 2023) treat this paper as the earlier work. No counterexample was found. Four speakers give subject-level repetition. The author makes the novelty claim himself (Abstract; Sec. 1, "has not been used yet"), and the review never credits that claim to him (finding 6).
- MCD against Yu 2021: the F2/M2 pairing is matched by speaker (Yu Table III: 3D-CNN+BiLSTM gives 5.84 and 5.40 dB; this paper gives 4.40 and 4.51 dB). Test sets and speaker sets do not match (finding 3). The review states the excitation caveat correctly and correctly credits it to Yu Sec. IV.
- 15.18% WER from MRI2Speech: the number is in the source, but its conditions are not the ones stated or implied, and it is not comparable (finding 1).
- m1 desync at 74%: in the source (Abstract; Sec. 4, "68 recordings out of 92 (74% of the data) are out of sync"). Correct.
- DOIs: Toutios 2016 = 10.21437/Interspeech.2016-596. Crossref gives the matching title and Interspeech 2016, pp. 1492-1496. The paper cited as "Liu" in the review is CMRI2SPEC from 2022, not a 2016 paper: 10.1109/ICASSP43922.2022.9746381, matching title, ICASSP 2022, pp. 1481-1485. No Liu 2016 is cited. All other DOIs also match.

## Findings

1. **major — the "today" claim and the M06 state-of-the-art cell rest on an MRI2Speech number whose conditions are not stated and which is not comparable.**
   Text at fault (Verdict sentence 1): "today USC-TIMIT speech reaches 15.18% WER through text predicted from the images [3]". The same claim appears in the M06 State of the art paragraph ("15.18% WER (2025) on USC-TIMIT through text predicted from the MRI and a text-to-speech voice"), in the table cell "15.18% WER via predicted text [3]", in slots.json M06 `sota`, and in verdict.json `standing.today`.
   Evidence (MRI2Speech v2, Table IV and Sec. IV-B):
   - 15.18% is the best of three single-speaker results (M4; F5 gives 15.25% and M5 17.32%).
   - The speech is synthesized in an LJSpeech voice, not the speaker's own. In the speaker's own voice the WER is 65.65% (M4), 77.15% (F5) and 76.88% (M5).
   - The model is trained on several speakers, with 10% of each speaker's samples held out.
   - The route goes through AV-HuBERT text prediction and a TTS decoder.

   The target's task is a per-speaker spectral mapping scored by MCD, so this is a different task, metric, voice and speaker set. The rules allow a state-of-the-art cell only for the same task and condition, and require the deciding conditions to be named. The Appendix also lists [3] as read at the abstract only, so the "today" claim rests on a paper not read past its abstract.
   Fix:
   - Put "–" in the M06 table cell and in slots.json `sota`, or use the same-route result (Yu 2021, 5.51 dB mean MCD, with its conditions).
   - In the Verdict and in `standing.today`, either drop the WER figure or qualify it: "15.18% WER for one speaker (M4), resynthesized in an LJSpeech voice through text predicted from the images by a model trained on several speakers; 65.65% in the speaker's own voice". Say that it is not on the paper's metric.

2. **minor — the CNN-LSTM is credited to the wrong prior paper.**
   Text at fault: "the CNN-LSTM inside it is the author's ultrasound design [5]" (Verdict). Also: "the route its author used for ultrasound [5]" (M06 Usual approach).
   Evidence: [5] is Csapó et al. 2017, which uses fully connected DNNs. Sec. 2.3 of the target says the CNNs and recurrent networks come from Moliner & Csapó 2019, Acta Acustica united with Acustica 105(4):587-590 (target ref. [12]). Only the use of consecutive frames goes back to [9, 10, 12], where [9] = [5].
   Fix: attribute the CNN-LSTM to Moliner & Csapó 2019 (target ref. [12]), or reword to "the stacked-frame input comes from the author's ultrasound work [5]".

3. **minor — the Yu 2021 comparison omits that the test sets and speaker sets differ.**
   Text at fault: "the later system on this route scores 5.84 and 5.40 dB on speakers F2 and M2 against 4.40 and 4.51 dB here" (Verdict). Also: "the later per-speaker system reaches 5.51 dB mean MCD" (M06).
   Evidence:
   - Yu holds out "From the 92 sentences of each subject, 4 were used for validation and 2 for testing" (Sec. II-B). The target uses a 430/20/10 sentence split.
   - Yu's mean of 5.51 dB is over F2, F3, M2 and M3. The target's 4.02 dB is over f1, f2, m1 and m2.
   - Yu's MCD is computed from neural-vocoder output; the target excludes c0. It is not shown that both papers compute MCD the same way.

   The excitation caveat itself is stated and credited correctly.
   Fix: add "on different test sentences and splits" to the F2/M2 comparison. Say that the 5.51 dB mean covers a different speaker set (F2, F3, M2, M3).

4. **minor — the M05 row contradicts itself.**
   Text at fault: "M05 Sensors | Midsagittal rtMRI, 68×68 px, 23.18 fps | Ultrasound or point tracking | – | standard".
   Evidence: within the declared population (MRI-to-speech systems), the one earlier system, Toutios 2016, also uses midsagittal USC rtMRI. So the usual approach in this setting is rtMRI, 1 of 1. If the usual approach were really ultrasound or point tracking, the paper would depart from it, and "standard" would need a reason.
   Fix: change the usual-approach cell to "Midsagittal rtMRI (1 of 1)" so it uses the same setting definition as M06.

5. **minor — the recurrence-versus-context point does not credit the author's own wording.**
   Text at fault: "that recurrent networks suit MRI better, which is confounded with the CNN-LSTM's ten-frame input" (Verdict), and the "Recurrence or context" bullet.
   Evidence: the author motivates the CNN-LSTM by the hypothesis that "using multiple consecutive images as input can increase the accuracy" (Sec. 2.3.3). Sec. 3.2 concludes "having multiple images as input is advantageous". Only Sec. 3.1, Sec. 4 and Sec. 5 attribute the gain to recurrent networks. The confound is real, but the author partly names it himself.
   Fix: add one clause: "the author's own Sec. 3.2 attributes the preference to multiple input images, while Secs. 4-5 credit recurrence".

6. **minor — the novelty claim is not credited to the author.**
   Text at fault: "This is the earliest trained mapping from vocal-tract MRI to speech" (Verdict).
   Evidence: the Abstract and Sec. 1 make this claim ("Real-time MRI (rtMRI) of the vocal tract has not been used before for this purpose"; "rtMRI data has not been used previously for direct articulatory-to-acoustic mapping"). The review confirms the claim, but the rules ask that the authors' own claims be credited to them.
   Fix: "As the author claims (Sec. 1) and the search confirms, this is the earliest trained mapping …".

7. **minor — an inference is stated as fact.**
   Text at fault: "the CNN-LSTM's mean of 66 against 85 for vocoded speech (Fig. 3) is an upper bound on what the images deliver".
   Evidence: the figures 66 and 85 match Fig. 3 (average panel). The "upper bound" is the reviewer's reasoning; the paper does not measure it.
   Fix: "is likely an upper bound" or "should be read as an upper bound".

8. **minor — a reference in the M06 Appendix is not part of the MRI population.**
   Text at fault: "earlier entries of this topic table: [7], [10]", with [10] = Wu et al. 2022, "EMA features fed directly to an autoregressive HiFi-GAN".
   Evidence: [10] is an EMA-to-speech system, which the inclusion rule excludes ("non-MRI decoders are excluded"). Listing it among the papers read for the MRI topic is confusing.
   Fix: drop [10] from the M06 Appendix line and the reference list, or state why it is relevant (the EMA comparison in "What the field needs next" item 3 does not cite it).

9. **minor — the body is over the length cap.**
   Text at fault: the section from "## Verdict" up to "## Appendix" is about 7,026 characters without the calc markers (7,059 with them), against the 2,500-7,000 limit.
   Fix: trim about 100 characters or more. Shortening the Questions list (five items, two of which repeat points made in "Where the claims outrun the evidence") would do it.

Checked and correct:
- The table values 4.02, 4.67 and 4.61 dB, the per-speaker MCD values, and the NMSE values.
- 0.65 dB / 13.9% <!--calc--> (0.65/4.67 = 13.9%).
- "within 0.6 dB" (5 − 4.40 = 0.60).
- Yu's three variants within 0.07 dB (5.56, 5.58, 5.51).
- m1's CNN-LSTM at 4.34 dB against the FC-DNN's 4.32 dB.
- No significant network difference for m1 in listening (Sec. 3.2).
- 68 of 92 recordings out of sync, 74%.
- Ten listeners and the 430/20/10 split.
- Otani 2026: 4.5-11.1% dWER for read speech.
- Toutios 2016: rule-set glottis and the F0 line.
- The prior/later labels: Yu's arXiv v1 (April 2021) is more than 6 months after August 2020, so "later" is right.
- No banned words appear before the Appendix, and `short` has no slot codes.

Count: 9 findings (1 major, 8 minor).
