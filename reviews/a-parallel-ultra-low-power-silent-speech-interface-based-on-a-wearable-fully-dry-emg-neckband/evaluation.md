Evaluator: a language model separate from the writer

# Evaluation: A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband (arxiv-2509.21964)

Version check: the wiki source (`source/text.txt`) is arXiv:2509.21964v1 (26 Sep 2025), the first public version. The IEEE SENSORS DOI 10.1109/SENSORS59705.2025.11330464 resolves to the same title (2025 IEEE SENSORS, issued 2025-10-19). The numbers used in the review (87±3, 68±3, 64±18, 54±7, 22.2 mW, 500 SPS, 14 channels, four ground electrodes, 3 sessions × 7 batches × 160) match v1.

## Findings

1. **major: standing omits the closest matched prior, Wang et al. 2021.**
   Text at fault: Verdict sentence 1, "against 92.01% on ten silent digits for ten users with the worn AlterEgo [2], 89.04% on five silent commands [3] and 95.13% on 65 mouthed words [4]". Also `standing.prior_best`.
   Evidence: [10] (doi-10.1038-s41528-021-00119-7, first public 2021-08) is the earlier result closest to the target's own conditions. It uses dry electrodes throughout: four channels, "Each channel includes one reference electrode and one working electrode", all tattoo-like and gel-free. It has a wireless ear-mounted DAQ, silent words, one subject ("Each word was repeated ten times by subject") and tenfold cross-validation over that subject's trials. It reports 92.64% on 110 words. The target uses one volunteer, dry electrodes, a wireless system, silent words and pooled cross-validation, and gets 68% on 8 words. The three anchors named in the review all use wet or paste electrodes (AlterEgo: "we report experiments, data collection and results based on the former", meaning paste electrodes; Raugas uses Delsys bar sensors from the Meltzner data with nine speakers). They differ from the target in electrode type, number of speakers or both. Wang 2021 appears only as the M05 state-of-the-art line, labelled "adhesive soft electrodes".
   Fix: name Wang 2021 in the first Verdict sentence and in `standing.prior_best` as the best earlier result under the matched condition. For example: "against 92.64% on 110 silent words from fully dry tattoo-like electrodes, one subject, tenfold cross-validation [10]". Keep AlterEgo and Raugas as wet-electrode anchors. State that the gap is a lower score on a vocabulary about 14 times smaller<!--calc-->.

2. **major: the M05 "ahead" rests on an absence claim that is false as written, and it overlooks AlterEgo's dry-electrode version.**
   Text at fault (M05 section): "and a search of the collection finds no earlier fully dry decoder (Appendix)". Also the Verdict, "none of 23 earlier surface-EMG word or command classifiers wears every electrode, reference included, dry", and `short`, "its band is the first worn EMG sensor dry throughout".
   Evidence:
   (a) Fully dry EMG silent-speech decoders predate the target. Liu 2020 [3] used "ultrathin dry electrodes instead of wet conductive gel silver/silver chloride (Ag/AgCl) electrodes", with two measuring electrodes and a reference electrode, all bare-metal FS meshes in one patch. Wang 2021 [10] had a tattoo-like working and reference electrode on every channel, connected to an ear-mounted wireless module. The review's own Appendix rule says tattoo-like dry patches "count as dry". The sentence "no earlier fully dry decoder" therefore contradicts its own population.
   (b) AlterEgo 2018 (p. 46, "Signal Capture, Processing and Hardware") describes two versions of the worn device. One houses "passive dry Ag/AgCl electrodes", and "both electrode forms can be integrated into the system". The authors report no results for the dry version, and the reference electrode, placed "on the wrist or the earlobe", is of unstated type. A worn device with dry electrodes was therefore designed in 2018. The step the target makes is reported decoding results from a worn object in which every electrode, reference and ground included, is dry.
   (c) I searched the wiki source texts for dry, gel-free, textile, fabric or capacitive electrode wording together with EMG and speech (84 hits) and checked the EMG-titled decoders before 2025-03. Kapur et al. 2020 (PMLR 116, MS dysphonia, 15 sentences) used "pre-gelled Ag/AgCl" electrodes. Delsys-based studies (Meltzner 2008, Deng 2014) are attached and have no dry reference stated. The SilentWear Table IV prior list contains no fully dry worn device. I found no earlier worn object in which every electrode was dry and that reported results. So "ahead" can stand as a first demonstration, but only in the narrower form.
   Fix: replace "a search of the collection finds no earlier fully dry decoder" with something like: "fully dry electrodes on adhesive patches predate it (Liu 2020 [3]; Wang 2021, 92.64% on 110 silent words [10]), and AlterEgo built a dry-electrode version of its worn device but reported no results with it [2]; the first reported results from a worn object dry throughout, reference and ground included, are this band's." Write `short` as "the first worn EMG band, dry throughout, with reported decoding results". Add Kapur 2020 to the Appendix population or exclude it with a reason. It is a closed-set classifier of 15 sentences, so under the stated rule it is a member, and the count becomes 24.

3. **minor: the M12 section states inferences as facts.**
   Text at fault: "it does the opposite, since every test placement is also in training" and "the same relative loss as in 2005 is the known problem measured again".
   Evidence: the first point is correct about leakage across placements, but "does the opposite" overstates it. The pooled split does expose the model to every placement, which is what the authors mean. The second sentence compares relative drops across a different vocabulary, sensor set, classifier and speaker (Maier-Hein: seven attached channels, ten digits, audible and non-audible speech pooled). It is an inference.
   Fix: "it does not test robustness to repositioning, since every test placement also appears in training", and "a relative loss of the same size as in 2005 (different sensors and vocabulary), with no adaptation tried".

4. **minor: the M12 verdict and section meet the rules, but the usual-approach count is fragile.**
   Text at fault: "one tests after electrode repositioning [6]".
   Evidence: Maier-Hein 2005 is correctly placed and read, and its 97.3 → 76.2 → 87.1 figures match the source. Session-independent EMG work from the same group (Wand & Schultz 2011, BIOSIGNALS, doi-10.5220-0003169702950300; Wand 2014; Wand 2018) is excluded as continuous recognition. That is defensible, but the Appendix does not say so, and a reader will take "1 of 23" to mean that repositioning tests are rare in EMG speech recognition generally.
   Fix: add to the M12 Appendix line that session-independent continuous recognizers (Wand & Schultz 2011 onward) are excluded by the closed-set rule. The verdict "standard" and the "undoes a named conclusion" condition stay as they are.

5. **minor: the M13 wording goes beyond the paper.**
   Text at fault: "classification runs on the laptop (§ II-C, § II-E)" (twice: Verdict and M13), and "the necklace reports 46 mW at 1000 Hz sampling".
   Evidence: § II-C says only that the prompt script ran "on the same laptop that received the EMG data", and § II-E says the Random Forest is from scikit-learn. The paper never says where classification ran, only that it was offline and not on GAP9. Wu 2024 Table 1 gives "WANDmini Power 46 mW" as a board specification for a 64-channel-capable recorder with 13 channels used, not a measured system figure at a stated rate.
   Fix: "classification is offline (scikit-learn), not on the band's GAP9", and "the necklace's recording board is specified at 46 mW (13 of 64 channels used, 1 kS/s)". The verdict "standard" is fine.

6. **minor: the "today" part of the standing.**
   Text at fault: "today the same band reaches 77.5% silent balanced accuracy for four subjects [5] [concurrent]".
   Evidence: SilentWear (arXiv 2603.02847, early March 2026) falls within ±6 months of 2025-09-26, so [concurrent] is right. The numbers match its abstract: 77.5±6.6 silent, 59.3±2.2 held-out session, and 20.5 mW "for acquisition, inference, and wireless". It is the same group and the same band, though, and not the best silent EMG word result today. Tang 2025 (96% on 10 words, [concurrent]) is better on a similar command set but uses paste.
   Fix: add one clause: "and no fully dry worn system yet matches the earlier wet or patch results (Tang 2025, 96% on 10 words with silver paste [9] [concurrent])". In the table, label the M05, M12 and M13 state-of-the-art cells [concurrent] instead of only "(2026)".

7. **minor: the body is longer than the format limit.**
   Text at fault: the body from Verdict to the end of Questions.
   Evidence: by my count it is about 7,030 characters with the `<!--calc-->` markers removed (7,086 with them), above the 7,000 maximum. Rule 11 says the cap is not a target.
   Fix: cut about 100 to 300 characters. The State-of-the-art line of the M05 section repeats [5] from the Verdict, which is one place to cut.

8. **minor: citations.**
   Evidence: all DOIs resolve to their titles (Crossref checked for [1], [2], [3], [4], [6], [7], [8], [9]; [10] resolves). Page ranges are missing for [6] (Crossref: 331-336) and [8] (Crossref: 402-406). The Crossref title of [8] is "Towards EMG-to-Speech with Necklace Form Factor", without "a". Years, venues and the prior/[concurrent]/[later] labels are correct: [9] arXiv 2504 is [concurrent], [11] arXiv 2609 is [later], and [5] is [concurrent].
   Fix: add the page ranges. Optionally match the title of [8] to the proceedings.

9. **minor: the authors' own scoping is not credited in M05.**
   Text at fault: "The step beyond the necklace is removing its wet reference, as the authors say (§ I)".
   Evidence: in § I the authors also say "recent efforts are focused on fully-dry EMG solutions" and that epidermal devices' "integration with compact and ultra-low-power readout electronics is still not demonstrated". These sentences are the authors' own boundary, and they match the narrower novelty in finding 2.
   Fix: quote the second sentence when narrowing the claim in finding 2, credited to § I.

## Checks that passed

- Every quoted sentence in the body matches v1 (§ II-E "hence accounting for the repositioning of the sensors"; § III-A "highlights the challenges introduced by repositioning the device"; § IV conclusion and the "89.6% accuracy of [8]" passage). Liu's 89.04% (five action instructions, 30 trials each, tenfold cross-validation, silent) is correct, so the misquotation finding in "claims outrun" is valid.
- The arithmetic checks out: 14/68 = 20.6% ≈ 21%; 23/87 = 26.4%; 21.1/97.3 = 21.7%; chance on 5 classes = 20%.
- Wu 2024: 92.7% is the 10-neck-electrode mean on 11 voiced words with two speakers, and the mastoid reference is wet. Both are correct.
- Format: no pipeline words before the Appendix, English only, `short` has no slot codes, the M12 section names the conclusion it undoes, and the state-of-the-art cells are "–" where there is no matched result.

9 findings (2 major, 7 minor).
