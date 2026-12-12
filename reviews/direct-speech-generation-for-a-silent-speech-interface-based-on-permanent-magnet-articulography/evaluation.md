Evaluator: a language model separate from the writer

# Evaluation: Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography (doi-10.5220-0005754100960105)

Sources checked: target text (wiki source/sc_text.txt, published SCITEPRESS version, pp. 96-105); CSL 2016 journal paper (doi-10.1016-j.csl.2016.02.002, accepted version) and its published review; TASLP 2017 (doi-10.1109-taslp-2017-2757263); Bocquelet 2015, Bocquelet 2014, Aryal 2015, Berry 2014, Maier-Hein 2005, Gosztolya 2020, Aryal 2016 (CSL), Iberspeech 2024 PMA study, Gonzalez 2018 (rlfa); DOIs via Crossref/doi.org.

Points the caller asked about, confirmed correct:
- Distinct from the CSL 2016 paper: yes. CSL uses TIDigits for 3 speakers (M1 231, M2 385, F1 308 sentences) plus 958 CV syllables, listener tests (XAB, MOS, transcription), and no cross-session experiment; the target has 5 TIDigits speakers, 420 Arctic utterances, an oracle system and the cross-session compensation (§5.1, §5.5, §5.6). Not a duplicate. See finding 7 for a shared-data caveat.
- 6.07 dB: Table 1, non-oracle, 260 ms, Arctic, speaker M1, 64-component MFA. Correct.
- 10.49% to 17.49% relative (§5.4), "catastrophic", "only slightly worse", "very similar" to MLP-25 (§5.6), 308 second-session sentences (§5.1), headset designed for M1 (§5.4), Fig. 7 values plotted only, adaptation set size not stated (§4 says only "some of the utterances" / "a small fraction"): all accurate.
- Janke 2012 (cross-session EMG-to-speech, MCD "only slightly worse", no adaptation) is described correctly through Gosztolya 2020. Berry 2014 speaker-specific calibration: correct. All 12 DOIs resolve to the stated titles, venues and pages.

## Findings

1. **major — standing.** Text at fault: verdict.json `"at_publication": "no shared measure"`, `"basis": "... so no matched value exists before or after."`, and Verdict sentence 1 "had no comparable prior value; today ... a measure this paper never took."
   Evidence: MCD is a shared measure in this setting: EMA synthesisers report it (Aryal and Gutierrez-Osuna 2016, CSL 36, 9.8% MCD reduction; Toda 2008, which the target reimplements). The paper itself has a matched in-paper baseline: Toda's GMM on the same TIDigits folds, tied above 15 latent dimensions (§5.4, Fig. 4). After publication, the same group reports Arctic MCD on PMA for six speakers, M1 included (TASLP 2017, Fig. 4a about 5.5-7.0 dB averaged; Fig. 5 per speaker about 5.0-6.5 dB, plotted only; STRAIGHT features at 5 ms, so the setup is not identical). Iberspeech 2024 also reports PMA MCD, 9.41-12.4 dB. So "no matched value exists ... after" is wrong, and the 92% listener figure is not the closest same-measure comparison for today.
   Fix: `at_publication`: "no matched prior on PMA; within the paper the MFA ties a reimplemented Toda GMM (Fig. 4)". `today`: keep 92% words correct (listeners), and add that the 2017 follow-up's Arctic MCD is about 5.0-6.5 dB per speaker (Fig. 5, plotted, different frame rate and vocoder), so it is not like-for-like. Rewrite the basis sentence to match.

2. **major — M03 `ahead`.** Text at fault: "ahead as a first demonstration but shown for one speaker and one session pair" (Verdict), "Verdict: ahead, first demonstration in articulography synthesis" (M03), and slots M03 `"verdict": "ahead"`.
   Evidence: (a) The rules say an `ahead` needs repetition across subjects, sessions or datasets, and that a single-participant study needs some other form of repetition, stated explicitly. The writer lessons add: "A novel component shown once is 'standard'". Here the result is one speaker (M1), one session pair and one configuration (64-component MFA, 200 ms; §5.6), with no repeated runs. The 95% intervals in Fig. 7 are within that one run. The review names no repetition. (b) Bocquelet et al., Interspeech 2015 (Sept 2015, [concurrent]), addresses the same problem: "we focus on different sensor setups across sessions (for the same speaker)". It does this with a supervised articulatory-to-articulatory calibration network ahead of an articulatory-to-acoustic DNN, used in real time on silent speech. "First demonstration" therefore holds only against prior work, and only for PMA or offline synthesis. It was concurrent with an equivalent EMA demonstration. (c) Maier-Hein 2005 had already used feature-space adaptation, a feature-space transform after sensor repositioning, for the same problem in EMG recognition. The cross-signal design idea was not new.
   Fix: change M03 to `standard`, saying "new in articulography synthesis, shown once (one speaker, one session pair); concurrent with an equivalent EMA calibration [8]". If `ahead` is kept, name the form of repetition that justifies it. None appears in the paper. Either way, name [8] in the Verdict sentence beside "absent from all 11 earlier".

3. **minor — Bocquelet 2015 description.** Text at fault: "a calibration network for a new EMA sensor setup [8]".
   Evidence: correct as far as it goes, but it hides that [8] is the same-speaker, cross-session problem the target solves (Bocquelet 2015 §1, §2.2.1: "differences across the reference session and the test session in terms of sensor positioning ... the speaker was the same").
   Fix: "a supervised calibration network mapping a new session's EMA sensor setup onto the reference session, same speaker [8] [concurrent]".

4. **minor — 92% figure.** Text at fault: "92% words correct for the best of 6 speakers and 74.81% on average" (M06 state of the art) and verdict.json `today` "best of 6 speakers".
   Evidence: TASLP 2017 Table III gives 92.00±3.41% for speaker M4 only. M4 was chosen as "the speaker who achieved the best objective results in Fig. 5". The other speakers' intelligibility scores are not reported, so "best of 6" in intelligibility is not established. 74.81±4.54% (Table II, RNN, whispered, all speakers) and 67.69% (RNN, predicted excitation) are correct.
   Fix: "92.00% for speaker M4, the best speaker by distortion (Table III)".

5. **minor — state-of-the-art cell condition.** Text at fault: table M06 cell "92% words correct, best PMA speaker [2]".
   Evidence: the format rule allows a state-of-the-art cell only for the same task and condition. The 92% figure is listener intelligibility for one different speaker, using an RNN with whispered excitation. The target's M06 result is MCD from an MFA versus GMM comparison.
   Fix: use "–", or a like-for-like MCD statement from TASLP 2017 Fig. 4a/5 with its conditions named.

6. **minor — Maier-Hein numbers.** Text at fault: "adaptation lifted accuracy from 76.2% after electrode repositioning to 87.1% [7]".
   Evidence: 87.1% is the SC&VN row of Table 3: sharing training data across sessions plus variance normalisation, not feature-space adaptation. The abstract says "normalization and adaptation methods".
   Fix: "normalisation and cross-session training lifted accuracy from 76.2% to 87.1%; feature-space adaptation, a transform like the target's, was among the methods [7]".

7. **minor — shared recordings with the concurrent journal paper.** Text at fault: "The [concurrent] journal paper reuses the model [11]".
   Evidence: the TIDigits sets for M2 (385 sentences, 10.5 min) and F1 (308 sentences, about 8.5 min) match in both papers. The MFA-versus-GMM TIDigits result is probably the same data, so it is not independent repetition across the two papers.
   Fix: add "and, apparently, the same TIDigits recordings for M2 and F1 (§5.1; [11] §3)".

8. **minor — length.** Text at fault: the body from `## Verdict` to `## Appendix`.
   Evidence: 7,112 characters by my count, above the 7,000 cap. The gate count may differ.
   Fix: trim about 150 characters, for example the M08 sentence "Whispered output suits a sensor blind to the glottis, as the 2017 result confirms", which repeats the state-of-the-art line.

No banned or pipeline words found before the Appendix. English only. `short` has no slot codes. There is no M12 section. Prior, concurrent and later labels follow the ±6-month window from 2016-02. Bocquelet 2015, Aryal 2015 and CSL 2016 are correctly [concurrent], and TASLP 2017 and Gosztolya 2020 are correctly [later].

Count: 8 findings (2 major, 6 minor).
