Evaluator: a language model separate from the writer

# Evaluation: Reconstructing Speech from Real-Time Articulatory MRI Using Neural Vocoders (arxiv-2104.11598)

Sources checked: target text (wiki papers/arxiv-2104.11598/source/text.txt, arXiv v1 23 Apr 2021), Csapó 2020 (arxiv-2008.00889 / isca-csapo20_interspeech), Toutios 2016, Otani 2023, Otani 2026, Wu 2023 (arxiv-2307.02471), Gaddy & Klein 2020 (arxiv-2010.02960), the M08 audit population, arXiv API (MRI2Speech 2412.18836 and other later ids), Crossref and the Springer chapter page for every DOI.

## Findings

1. **major — Standing at publication hides that the headline number trails the prior on the shared speakers and metric.**
   Text: verdict.json `"at_publication": "first of its kind"` and `basis` "so no earlier number shares the condition".
   Evidence: the headline metric is MCD, which scores the spectral envelope; the recorded-vs-predicted excitation that defines "first of its kind" barely enters it. Csapó 2020 (Table 2) reports 4.40 dB (f2) and 4.51 dB (m2) on the same USC-TIMIT speakers and corpus; the target's best network gives 5.84 dB (F2) and 5.40 dB (M2) (Table III). The authors make this very comparison themselves (Sec. IV: "he reported MCD scores around 4.5 for speakers 'F2' and 'M2'"). Scorers do differ (Csapó excludes the 0th MGC-LSP coefficient, 24th-order MGC-LSP; the target's MCD recipe is unstated; splits differ), so a strict "below the best" is not fully matched either, but "first of its kind" alone leaves the reader thinking there is no comparable number.
   Fix: `at_publication`: "below the best prior on MCD for the two shared speakers (5.84/5.40 vs 4.40/4.51 dB; scorers differ), first with excitation from the images". State the same in the first Verdict sentence, comparing the target's F2/M2 values rather than its four-speaker mean 5.51 against per-speaker priors.

2. **major — M08 `ahead` is inconsistent with the review's own M06 logic and with the one-setting rule.**
   Text: "Ahead, as a first demonstration on this signal; the design already worked on ultrasound, where F0 rides inside the mel spectrum [4]" and M06 "Standard: a known design moved from ultrasound".
   Evidence: the output route (mel target, pre-trained WaveGlow, F0 inside the mel spectrum) was published by the same group for ultrasound in August 2020 (Csapó et al., arXiv 2008.03152, abstract: "F0 is included in the mel-spectrogram representation"). Excitation generated from an articulatory signal by a neural vocoder also predates the target in EMG (Gaddy & Klein 2020, arXiv 2010.02960, WaveNet conditioned on predicted MFCCs, Sec. 3.3). The rules require novelty to be judged across signals unless a narrower boundary is justified explicitly; no justification is given, and moving a known design to a new sensor is exactly what M06 is marked standard for. The "demonstration" itself rests on one spectrogram with no F0 or voicing measure, which the review itself says.
   Fix: change M08 to `standard` (known route moved from the group's ultrasound system [4]; first application to MRI, F0 never measured), or add an explicit, argued MRI-only boundary and apply it to M06 too. If M08 becomes standard, rule (b/c) still lets the paper keep no `ahead`, which matches a result below the prior MCD (finding 1). Update verdict.json, slots.json, the short line ("First speech ... with pitch taken from the images") and the Verdict sentence.

3. **major — The "today" figure is stale: a later USC-TIMIT result with far better intelligibility is in the population but unread.**
   Text: standing `today` "PESQ 2.07 on speaker M3 ... 102.6% WER [@otani2023speech]"; M08 State of the art line; table SOTA cell.
   Evidence: MRI2Speech (Shah et al., arXiv 2412.18836, Dec 2024; ICASSP 2025) reports "a 15.18% Word Error Rate (WER) on the USC-TIMIT MRI corpus" (abstract), against 102.6% for Otani 2023. The audit lists arxiv-2412.18836 as an included later system, "unclassified". Two more included-but-unclassified later papers address this very component: Otani et al., "Investigating F0 Estimation in Speech Synthesis from Real-time MRI Articulatory Data" (ICASSP 2025, doi:10.1109/ICASSP49660.2025.10890069) and "Speech synthesis from real-time MRI articulatory data with precise F0 reproduction" (Acoust. Sci. Tech., doi:10.1250/ast.e25.75). Otani 2026 itself cites MRI2Speech as prior work. MRI2Speech goes through text and a TTS voice, so it is not the same output route, but for "where the headline task stands today on USC-TIMIT" it is the strongest number.
   Fix: read MRI2Speech and the two Otani F0 papers; set `today` to the best USC-TIMIT intelligibility (15.18% WER, text-bottleneck route, conditions named) plus the best same-route figure, and use the F0 papers for the M08 state of the art on pitch from MRI. Classify these three in the Appendix counts.

4. **minor — Wrong concurrency label for the 3D-CNN source.**
   Text: "the 3D variants taken from the group's [concurrent] ultrasound work [9]"; reference 9 "[concurrent]".
   Evidence: Tóth & Shandiz, ICAISC 2020, LNCS 12415 — Springer "First Online: 07 October 2020"; target arXiv v1 23 April 2021, i.e. 6.5 months later. The arXiv copy (2104.11532, same day as the target) is a later version, not the first public.
   Fix: label [9] as prior (same group).

5. **minor — "negligible" attributed to the MCD gap.**
   Text: "the three variants differ by 0.07 dB MCD, which the authors themselves call negligible (Sec. IV)".
   Evidence: "negligible" refers to the MAE comparison ("the differences are negligible, and the average loss values are equivalent on the test set"); for MCD they write "the difference is minimal".
   Fix: "which the authors themselves call minimal (Sec. IV)".

6. **minor — Prior-best mean over a different speaker set.**
   Text: verdict.json `prior_best` "4.02 dB mean MCD (4.40 and 4.51 dB on F2 and M2)".
   Evidence: 4.02 is Csapó's mean over f1, f2, m1, m2 (Table 2), including f1 at 2.82 dB; the target used F2, F3, M2, M3.
   Fix: drop 4.02 or label it "over speakers f1, f2, m1, m2"; lead with the two shared speakers.

7. **minor — PESQ comparison across unknown PESQ variants.**
   Text: "PESQ 2.07 ... against 1.81 for the target on M3 (Table IV), on another random split".
   Evidence: Otani 2023 states "PESQ narrowband" (Sec. 4.5) and enhanced references (NVIDIA Maxine, Sec. 4.2.2); the target states neither the PESQ variant nor that its split is random (Sec. III gives only "4 ... for validation and 2 for testing").
   Fix: "on another split, narrowband PESQ against enhanced references; the target's PESQ variant is unstated".

8. **minor — Row fields contradict the paper.**
   Text: <slug>.json `en.speaker: "Not stated"`, `en.session: "Not stated"`, empty `task` and `key_result`.
   Evidence: Sec. II-A: "we created speaker-dependent models, that is, separate models for each speaker".
   Fix: speaker "Speaker-dependent, 4 speakers"; task "MRI-to-speech (mel spectrum + WaveGlow)"; key_result "5.51 dB MCD, STOI 0.43, PESQ 1.75 (4-speaker mean)".

9. **minor — Process note in JSON.**
   Text: extra.json / <slug>.json verification_status "the paper itself is not in the collection".
   Evidence: process wording about our holdings, which the format bans in JSON values.
   Fix: "The excitation source of Tanji et al. 2021 is as described by Otani et al. 2023 (Sec. 2.2)."

Checked and correct: Toutios F0 ramp 250→160 Hz (Sec. 2.4); Csapó recorded LP residual (Sec. 2.2) and 0th-coefficient exclusion; Otani 2023 PESQ 2.07, F0 RMSE 27.6 Hz, V/UV 17.2% vs 12.0%, copy-synthesis PESQ 3.15, WER 102.6%, "13 frames" credit; Otani 2026 dWER 4.5-11.1% on read speech; Wu 2023 MCD 7.31 vs 6.64 and CER 84.7% vs 69.2%; target Tables II-IV values, 0.07 dB and the 1.44/0.89 dB gaps; all DOIs, arXiv ids, pages and years match their titles; body 6,869 characters, English only, no banned words before the Appendix, no slot codes in `short`, no M12 seed point.

Count: 9 findings (3 major, 6 minor).
