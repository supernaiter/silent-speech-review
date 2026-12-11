Evaluator: a language model separate from the writer

# Evaluation: Menezes et al., Interspeech 2025 (radar + OPG phoneme recognition)

Scope checked: review .md, verdict.json, slots.json, <slug>.json, M05 audit, claims.md, notes.json, plan.json, linkedin.txt; target text (papers/isca-menezes25-radaropg/source/text.txt); comparators in the collection (Menezes 2022 Interspeech text and PDF Fig. 6-7; RVTALL arXiv and Scientific Data texts; Lee 2023 IEEE Access; Uraga & Hain 2006; Wrench & Richmond 2000); abstracts of Birkholz 2018 and Menezes ICASSP 2025 (Semantic Scholar); Crossref for all DOIs.

What holds:
- Every number from the target checks against Tables 2-4 and Sec. 2-3 (88.48, 90.06, 70.61, 85.40, 86.55, 1.58/1.79%, 1.15/1.35%, 12.75 -> 5.80, 93.44, 94.32/91.07, 88.94). Own arithmetic checks: 93.44-90.06 = 3.38; 88.94-86.55 = 2.39; per-speaker gains 1.37 / 0.80 / 2.55; class gains 2.04 / 0.87 / 0.03; 1.15% of 780 tokens = 9.
- Prior-best anchor: Birkholz 2018 abstract gives "93% and 85% ... for the two subjects" (mean 89%), 25 phonemes. No stronger matched prior exists in the collection: Menezes 2022 (same 25-phoneme SFCW task) peaks near 0.83 in Fig. 6 and 78.77% in the Fig. 7 cells; Lee 2023 (IR-UWB) uses 8 vowels / few classes, contactless, not matched; Dong 2023 (9 phonemes, magnetic skin) is another sensor. "Level with the best" is a fair call for 90.06% vs 89% across different speakers, phoneme sets and hardware.
- [concurrent] tag for ICASSP 2025 is correct: online 2025-03-12 (Crossref "created"), target 2025-08-17, about 5 months apart.
- "The paper never says the speech was silent" is correct: "silent" appears only in the title and in the term "Silent Speech Interface"; Sec. 2.1-2.2 never state the speaking mode, and Sec. 2.2 segments each target phoneme from "the Radar audio recordings".
- Body is 6,892 characters (gate count); no banned or pipeline words before the Appendix; English only; `short` has no slot codes; DOIs all resolve to the stated titles, venues and years.

## Findings

1. **Major. M05 `ahead` by design rests on an RF-only boundary that is never justified, and the closest cross-modality priors are missing.**
   Text at fault: "Sensing, the one component the paper changes, is ahead by design: none of the 12 earlier radio-frequency recognizers adds a sensor inside the mouth" (Verdict) and "What is new is the in-mouth partner" (M05).
   Evidence: the rules require following "precedents from any signal when deciding novelty ... or justify a narrower boundary explicitly". Fusing an electromagnetic articulatory sensor with a palate sensor for phone recognition is in the collection twice, long before 2025: Wrench & Richmond, ICSLP 2000 (isca-wrench00_icslp, Sec. 3.4: "The combined articulatory feature vector was built by taking the first 4 EPG principal components ... concatenated with 30, 36 or 42 principal components derived from the EMA data"), and Uraga & Hain, Interspeech 2006 (isca-uraga06_interspeech, Sec. 4.3, Table 2: "information derived from EPG data yields another 1.5% absolute PER reduction"). The 2006 EPG increment is the same size as this paper's OPG gain (1.15-1.58 points), which is directly relevant to the review's "buys about one point" position. The target's own introduction (Sec. 1) also lists earlier multimodal articulatory pairings (EMA+UTI, PMA+Video, UTI+Video).
   Fix: in M05 and the Appendix, either (a) state the narrower boundary and why it holds (radar senses transmission through the head without tracked coils; EMA coils are themselves partly intraoral, so EMA+EPG is a different design class), name Wrench & Richmond 2000 and Uraga & Hain 2006 as the closest non-RF precedents and say the palate gain here matches the 2006 EPG gain; or (b) move M05 to `standard` with "radar is a new partner for a palate sensor; the fusion design and its one-point gain repeat EMA+EPG work from 2000-2006". In either case remove the implication that pairing an external electromagnetic sensor with an in-mouth sensor is new, and adjust the LinkedIn line "Adding a sensor inside the mouth to radar is new among radio-frequency recognizers" only if (b) is chosen.

2. **Major. The "today" standing, the M05 state-of-the-art cell and the 3.38 / 2.39-point gaps rest on values seen only in the target's own Sec. 3; the ICASSP 2025 conditions are not established.**
   Text at fault: "today the same group's [concurrent] radar-only study reports 93.44% mean over eight speakers [3], 3.38 points above the fused system"; "reaches 93.44% mean single-speaker and 88.94% with eight speakers pooled under the same nested-SVM protocol [3]"; slots.json M05 sota "93.44% mean single-speaker, radar alone, 8 speakers".
   Evidence: the ICASSP 2025 abstract gives no number; it says "One emitting and two receiving antennas were placed on the cheeks of each speaker in three different configurations". Whether 93.44% is the best of three configurations (a selection over configurations), how many phoneme classes were used, and whether the corpus matches the 26-phoneme logatome set are unknown. extra.json verification_status itself records that these values come "from their abstracts and from the target, Sec. 3". The rules say a state-of-the-art line must state the deciding conditions and not rest on an unread paper.
   Fix: read the ICASSP 2025 results passage and record phoneme count, configuration and whether 93.44% is a best-configuration value; if it cannot be read, attribute the number to the target ("the target reports [3] at 93.44% ...") and drop the exact point gaps from the Verdict's first sentence, keeping the comparison qualitative with "different speakers, configuration unstated".

3. **Minor. Birkholz 2018 anchor conditions are thin.**
   Text at fault: "89% mean over two speakers and 25 phonemes [2]".
   Evidence: abstract: Vivaldi antennas on the cheek and below the chin, transmission and reflection spectra 2-12 GHz, LDA, "recognition rates of 93% and 85% ... Although these results are speaker- and session-dependent". The mean is the reviewer's (or the target's) average.
   Fix: write "89%, the mean of 93% and 85% for two speakers (LDA, session-dependent)" and mark <!--calc--> or attribute the mean to the target (Sec. 3).

4. **Minor. "almost all of it on consonants" overstates.**
   Text at fault: Verdict, "almost all of it on consonants<!--calc-->".
   Evidence: Table 1 has 12 consonant, 8 tense-vowel and 6 lax-vowel classes; weighting Table 4 gains by class count gives 24.5 of 29.9 point-classes from consonants, about 82%.
   Fix: "about four fifths of it on consonants<!--calc-->".

5. **Minor. The significance critique misses the internal inconsistency and misstates the token pool for single-speaker tests.**
   Text at fault: "An independent t-test is applied when normality holds, although radar and fusion runs on shared folds would be paired"; Verdict "50 cross-validation repetitions of the same 780 tokens".
   Evidence: Sec. 2.3: "an independent t-test in case of normality or by a Wilcoxon signed-rank test otherwise"; the fallback is a paired test, so the procedure switches between unpaired and paired designs depending on a normality check. Per-speaker tests (Sec. 3, "individual speakers ... all significantly different") use 260 tokens each; 780 applies to the pooled test only.
   Fix: add "and the fallback Wilcoxon signed-rank test is paired, so the procedure mixes paired and unpaired designs (Sec. 2.3)"; write "the same 780 pooled tokens (260 per speaker)<!--calc-->".

6. **Minor. M12 verdict and table note do not match the text.**
   Text at fault: slots.json M12 "standard" with note "50 repeated nested CV runs; speakers pooled, none held out".
   Evidence: the review's own section argues that the named conclusion "adding OPG information improves Radar results significantly" (Sec. 4) is not supported by the test; that is the case rule 10 reserves for M12. `behind` would need three comparable works, which were not assembled.
   Fix: keep `standard` if no three-work basis is added, but make the table note say "significance tested over CV repetitions, not tokens or speakers; does not support the Sec. 4 significance claim".

7. **Minor. "the group's palate device" is a different device.**
   Text at fault: "With the group's palate device, speaker-independent word accuracy was 56% to 62% against 97% to 99.5% speaker-dependent [7]".
   Evidence: Stone & Birkholz 2020 use electro-optical stomatography (contact electrodes plus optical sensors, 4 speakers, 30 and 10 command words), not the 15-sensor OPG palate used here.
   Fix: "With the group's earlier electro-optical stomatography palate, speaker-independent command-word accuracy was 56% to 62% ... [7]".

8. **Minor. Credit wording.**
   Text at fault: "The authors do report what holds up: the gain has the same sign for all three speakers (Table 2)."
   Evidence: the authors never state this; it is visible in Table 2 only.
   Fix: "Table 2 does show what holds up: the gain has the same sign for all three speakers."

9. **Minor. "Silent" point could be stated as the inference it is.**
   Text at fault: "'Silent' describes the sensors, not the speech: every phoneme is cut from the audio of its own utterance, and the speaking mode is not stated (Sec. 2.2)."
   Evidence: correct as far as it goes; the stronger, checkable point is that locating each target phoneme in "the Radar audio recordings" (Sec. 2.2) requires an audible signal, so the logatomes were at least partly voiced. Birkholz 2018 [2] also segments produced phonemes, so the standing comparison is like-for-like on this point, which the review could say.
   Fix: add "which requires audible production<!--calc-->" and, in the standing basis, "both studies used produced, not mouthed, phonemes".

10. **Minor. "today" for a study that appeared before the target.**
    Text at fault: "today the same group's [concurrent] radar-only study reports 93.44%".
    Evidence: ICASSP 2025 was online 2025-03-12, five months before the target, and the target cites it (Sec. 3).
    Fix: "the same group's [concurrent] radar-only study, online five months earlier and cited by the paper, reports ...; no later result on this task is higher".

11. **Minor. RVTALL versions differ in design and title.**
    Text at fault: ref 4 and "RVTALL, fuses UWB radar with lip video [4]".
    Evidence: the arXiv version 2303.08295 ("A large-scale multimodal dataset of human speech recognition") fuses UWB with mmWave radar only ("a sensor fusion scheme that combines data from mmWave radar and UWB radar"); the video+UWB fusion (Figs. 12-13) is in the Scientific Data version (2023-12). Both are prior, so the verdict is unaffected.
    Fix: cite the fusion to the Scientific Data version and note that the arXiv record carries an earlier title.

12. **Minor. Appendix population figure is not a topic count.**
    Text at fault: "Slot-filled 7,329 unique studies".
    Evidence: that is the whole-collection M05 fill, not RF recognizers; the brief bars such totals as design counts.
    Fix: drop it or label it "all studies with any sensor recorded (not the topic population)".

13. **Minor. Author initial.** Ref 1 gives "Fietkau, A." while the header and paper give "A.-L." Fix in refs.json.

Count: 13 findings (2 major, 11 minor).
