Evaluator: a language model separate from the writer

# Evaluation: Overt speech decoding from cortical activity: a comparison of different linear methods (doi-10.3389-fnhum.2023.1124065)

Files evaluated: overt-speech-decoding-from-cortical-activity-a-comparison-of-different-linear-methods.md, verdict.json, .slots.json, the two M06 audits, refs. Target source text checked: papers/doi-10.3389-fnhum.2023.1124065/source/text.txt (Frontiers version of record, received 14 Dec 2022, published 23 Jun 2023). Comparators checked in their source text: Angrick 2019 JNE, Angrick 2021 EMBC, Kohler 2021 (arXiv 2111.01457), Herff 2019, Anumanchipalli 2019, Verwoert 2022, Conant 2018, Chen 2024 bioRxiv.

Verified as correct: 0.45 linear / 0.46 ridge and PLS / 0.63 F0 (§3.1); 0.47 at −100 ms delay (§3.2); direct 0.46 / indirect fine-tuned 0.40 / no fine-tuning 0.08 (§3.3); the 13% relative loss <!--calc-->(0.46−0.40)/0.46 = 0.13; 14 articulatory features (§2.4); 500 ms of silence kept before and after speech (§2.1.2.3) with per-sentence correlation over the whole sentence (§2.6.4.2) and sample-shuffling chance (§2.6.4.2); every Figure 5 versus §3.4 value quoted in the claims bullet; the Conant 2018 description (L1-regularized linear decoding of measured articulator kinematics from vSMC high-gamma, trained and tested within 100 ms windows); the Verwoert 2022 quote; the Angrick 2019 "up to r = 0.69" quote; the Chen 2024 0.817 quote; the abstract's "never" sentence. The DOIs of refs 1-7 match their titles (Crossref checked for refs 3, 5, 6, 7).

## Findings

1. **Major. The prior-best anchor is a best-participant value, and it is not the best prior even on that basis.**
   Text: Verdict sentence 1, "below the best earlier intracranial spectral reconstruction (r up to 0.69, log-mel, deep network [[2]])"; verdict.json `prior_best`; `short` "below earlier deep-network results (0.69)".
   Evidence: in Angrick 2019 (Results, Fig. 5a) 0.69 is participant 5 of six (r = 0.19, 0.29, 0.56, 0.34, 0.69, 0.41), so the six-participant mean is <!--calc-->0.41, below the target's 0.46. The correlations are per spectral bin over the whole test recording, not per sentence. On the review's own "up to" basis, two studies in its own 17-study prior population score higher: Angrick 2021 EMBC (sEEG, multi-input CNN, first public 2021-11) reports r5 = 0.80 ± 0.10 (five-participant mean <!--calc-->0.65), and Kohler 2021 (arXiv 2111.01457, sEEG encoder-decoder) reports correlations "up to 0.8". Comparing one participant's median with another study's best participant overstates the gap. Using the best of all earlier participants is the wrong prior.
   Fix: anchor standing on the matched comparator in finding 2. If a log-mel line is kept, give both the mean and the best participant (Angrick 2019: mean 0.41, best 0.69; Angrick 2021 EMBC: mean 0.65, best 0.80) and state that these are per-bin, whole-recording correlations on words. Rewrite `short` so that it does not present 0.69 as the field's earlier level.

2. **Major. The closest earlier comparator is missing, and the standing `basis` is factually wrong.**
   Text: verdict.json `basis`: "No earlier or later study reports Mel-cepstral correlation on the same task".
   Evidence: Anumanchipalli 2019 (cited as [4]) computes "for each sentence and feature, the Pearson's correlation coefficient ... using every sample" over 32 acoustic features, 25 of which are mel-frequency cepstral coefficients (Results; Extended Data Fig. 4b). It uses ECoG, overt sentences and a per-participant decoder, which is the same construction as the target's per-sentence Mel-cepstrum correlation. The target itself sets this gap in §4: "correlations of 0.55 with DNNs and 0.45 with linear methods" for direct Mel-cepstrum reconstruction, citing Anumanchipalli 2019, Makin 2020 and Moses 2021. Herff 2019 also scores per item (per word, 40 log-mel bins: best participant 0.574, mean 0.246). The point-(1) list of candidates checks out: Akbari 2019 is heard speech and was rightly excluded, and Wairagkar 2025 is later.
   Fix: make the first Verdict sentence "below the best earlier per-sentence cepstral correlation from a deep network (Anumanchipalli 2019 [4]; about 0.55 in the authors' own comparison, §4)". Keep 0.817 [3] as today's value with its metric labelled. Replace `basis` with a sentence naming Anumanchipalli 2019 as the matched comparator and the per-word, per-bin studies as indicative. The conclusion "below the best" stands; the size and framing of the gap change.

3. **Minor. The M06 state-of-the-art cell crosses metrics.**
   Text: table M06 "[[3]] (2024): spectrogram PCC 0.817, 43 participants; other metric"; slots.json M06 `sota`.
   Evidence: the format rule allows state-of-the-art cells only for the same task and condition. Chen 2024 scores single words with a spectrogram PCC per trial, not the target's Mel-cepstrum per sentence. The same paper's best figure is 0.838 (all electrodes, N = 39), so 0.817 is the grid-only subset.
   Fix: use "–", or a per-sentence cepstral comparator. If 0.817 stays in the prose, say "grid-only".

4. **Minor. The "7 of 17 linear" count is right but presented loosely.**
   Text: "7 of 17 earlier intracranial speech synthesizers were already linear"; table "Linear model, of 17 earlier (7)"; "each linear study runs one model [[7]]".
   Evidence: the audit's design counts give linear 7, deep network 7 and unit selection 3, a tie. Of the 7 linear studies, 2 are LDA on quantized spectral bins (Angrick 2020 Interspeech, Angrick 2021 Commun Biol), which is classification rather than regression, and 1 is a Kalman filter on formants (Guenther 2009). Only 4 regress continuous spectral targets, and one of those is a dissertation (Chakrabarti 2015) that also ran a shallow ANN. "Each linear study runs one model" rests on one citation and covers Herff 2016, which has no source text. The `standard` verdict still holds.
   Fix: give the table cell as "Linear 7, deep network 7, unit selection 3 of 17". In the prose, say "4 regress continuous spectral targets, each with a single linear model where the method is reported", and drop the universal claim.

5. **Minor. The PLS novelty should be credited to the authors.**
   Text: "PLS is new to this population (0 of 17, Appendix) but it only matches ridge".
   Evidence: the authors state that PLS "was evaluated for the first time for speech decoding from cortical activity" (§4). The PLS-matches-ridge claim is verified (0.46 ± 0.09 for both, §3.1, Fig. 2C).
   Fix: "The authors' claim that PLS is used for the first time here (§4) holds: 0 of 17 earlier synthesizers use it."

6. **Minor. The authors' caveat is overstated as a concession.**
   Text: "says nothing about articulatory intermediates as such, as the authors concede (§4)".
   Evidence: §4 offers two possible reasons ("This discrepancy could possibly be due to ..."; "Another possible reason ... suboptimal estimation of the articulatory trajectories using DTW"). It does not concede that the comparison is uninformative.
   Fix: "...so the loss does not test articulatory intermediates as such; the authors themselves name both confounds as possible reasons (§4)."

7. **Minor. The Conant 2018 counterexample is valid; only the wording needs care.**
   Text: "The abstract's 'never' ... overlooks a study the paper cites [[5]]".
   Evidence: verified (Conant 2018 Methods: "we built L1-regularized linear models to relate vSMC HG to articulator kinematics within 100 ms time windows"). The target cites it only as an encoding reference (Introduction). The body's caveat ("per 100 ms window, not as sentence trajectories") is fair. The Verdict sentence carries no such qualifier.
   Fix: add "(windowed decoding of vowel kinematics)" to the Verdict sentence so that it does not overclaim against the "reconstruction" wording.

8. **Minor. The silence caveat is accurate but stated beyond its evidence and not placed against the comparators.**
   Text: "tracking speech onset and offset clears it"; Verdict "does not show spectral detail beyond speech versus silence".
   Evidence: §2.1.2.3 keeps "only 500 ms of silence ... before and after speech, although some manual adjusting was necessary". The paper reports no speech-only score, and "clears it" is an untested inference. The comparators also correlate over silence, often more of it: Kohler 2021 reports 40.8-47.7% silence in the audio, and Angrick 2019 and Verwoert 2022 correlate over whole recordings. The target-specific weakness is the chance procedure: sample shuffling destroys temporal structure, whereas Angrick 2019 and Verwoert 2022 use a circular shift that preserves it.
   Fix: "would likely clear it". Add one clause saying that the silence inflation is shared with the comparators and that the weaker point is the sample-shuffle chance against circular-shift baselines.

9. **Minor. The electrode argument is selective.**
   Text: "temporal electrodes do at least as well as frontal ones (§3.4)".
   Evidence: true for acoustics (0.41 vs 0.40 direct; 0.38 vs 0.36 indirect), but for articulatory trajectories frontal electrodes beat temporal ones (0.24 vs 0.20, §3.4, Fig. 5B), which is the result most favourable to the authors' intent reading. The Figure 5 caption/text mismatch bullet is correct as written.
   Fix: "temporal electrodes match frontal ones for acoustics, though frontal ones lead for articulatory trajectories (0.24 vs 0.20)".

10. **Minor. A real-time overreach is missed (M13).**
    Text: M13 "Offline; real-time use asserted, no latency"; note "No latency reported (§4)".
    Evidence: the headline 0.46 setting uses "210 ms of time context (10 frames of past context and 10 frames of future context)" at 0 ms delay (§3.1), so it looks about 100 ms ahead. The synthesizer adds a stated 10 ms lookahead (§2.5). §4 nonetheless says the methods are "all compatible with real-time use ... with a minimal latency". The causal −100 ms setting scores 0.47, so this does not undo the accuracy claim, but the headline configuration is non-causal.
    Fix: M13 cell "Offline; headline decoder uses about 100 ms of future neural context; only a 10 ms synthesizer lookahead stated". Add one claims bullet.

11. **Minor. The body is over the length cap.**
    Text: the whole body.
    Evidence: by this count, from "## Verdict" to "## Appendix" is 7,072 characters, against a cap of 7,000.
    Fix: trim about 100 characters, for example the "Usual approach" restatement in the articulatory section.

12. **Minor. The first-public date and a reference detail need work.**
    Text: Appendix "target first public 2023-06"; ref 3 "published in Journal of Neural Engineering (2025), doi:10.1088/1741-2552/adab21".
    Evidence: the audit records the first author's 2022 thesis (tel-03852448) covering this work. The ±6-month window is set from 2023-06 without saying why the thesis is not an earlier version. Crossref gives the JNE version a different title: "Transformer-based neural speech decoding from surface and depth electrode signals".
    Fix: state in the Appendix why the article date is used (the thesis is not a version of the article), or move the window. Give the JNE title in ref 3.

Count: 12 findings, 2 major, 10 minor.
