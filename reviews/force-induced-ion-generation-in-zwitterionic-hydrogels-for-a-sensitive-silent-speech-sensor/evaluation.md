Evaluator: a language model separate from the writer

Target checked against the PMC source text (pmc-9839672-silentsensor/source/text.txt and jats.xml), which is the Nature Communications 14:219 article itself.

## Specific points asked

- **Morse reading: confirmed.** The paper (Results, throat-worn sensor) says users "could easily control their tongue movements after simple training; thus, driving the sensor without opening their mouths or uttering any sounds. The communication instruction recognition of the sensor was based on the Morse Code ... short-time and long-time vibrations are represented as dots and dashes". The recognizer compares "time thresholds of the peak width to distinguish between sharp and wide peaks" (TW-SSRS section). The review's description (two pulse durations, tongue-driven, letters) is accurate.
- **Word or speech recognition the review omitted: none.** Every word result in the paper is spelled with the same letter code: "TJU" and "OK" (Fig. 5f), "MOON" (Movie 1), the six emotion words of the 12-volunteer test (Fig. 6c). The paper says the letters "could be combined into words, phrases, and sentences". It has no articulated-word or phoneme classifier. The 27-point throat mapping (Fig. 5d-e, one female and one male volunteer) is a signal-site map, not a recognition result.
- **M12 section: justified.** It undoes three conclusions the paper names, and the quotes check out. The introduction says "superior recognition accuracy (95%), universality, more privacy, and motion suitability". The 26-instruction test (Fig. 6b, "Each instruction is repeated for 90 times") states no participants. The 12-volunteer result is "recognized these words from all volunteers", with no number. Methods: "five instructions were selected, each instruction was repeated ten times". The paper does cite Fig. 5b for the 95% result.
- **The "24 earlier spellers" count:** see findings 3 and 4. The count is a curated set made for a 2021-06 cutoff, with two studies added. It is not rebuilt for this target's 2022-07-13 cutoff.

All other numbers match the paper: 5.92 ± 0.45 vs 1.15 ± 0.29 kPa−1, N ≥ 3, Fig. 3c; 92% walking/running; >95% at ~90 dB; 54.6% on 15 classes and one subject in one sitting (Ravenscroft); 85.8% on 26 NATO words, 6 participants, 5,186 samples (Hong 2026). DOIs, titles, venues and years for all six references were checked and are correct. Prior, concurrent and later labels are correct.

## Findings

1. **Major. Target-cited throat vibration sensors were dropped from the M05 population.**
   - Text at fault (Appendix, M05): "four voiced-sound sensors (vibration e-skin, laser-induced-graphene throat, piezoelectric acoustic sensor, suprasternal-notch device) have no record in the collection and are excluded". This exclusion also makes the Verdict's "2 of 24 earlier wearable word classifiers already used one mechanical channel on the throat" and "the closest earlier throat-worn strain recognizer" wrong.
   - Evidence: the review's own rule includes "skin-mounted strain, pressure, piezoelectric ... sensors ... silent or voiced". Missing source text is not a reason to exclude a known study. Two of the four are skin-mounted single-sensor vibration recognizers on the neck that the target cites and compares against in Fig. 6e: Lee S. et al., Nat. Commun. 10:2468 (2019), doi:10.1038/s41467-019-10465-w (ref. 39), and Tao L.Q. et al., Nat. Commun. 8:14579 (2017), doi:10.1038/ncomms14579 (ref. 40). Both are earlier than the target and both are one mechanical channel on the throat.
   - Fix:
     - Decide include or exclude for each of refs. 39, 40, 48 and 49 on design. Jung 2020 (ref. 48) is a free-standing acoustic sensor and is likely out. Lee K. 2020 (ref. 49) is out if it classifies no words.
     - Count the included ones as members with no source text.
     - Recount "one mechanical channel on the throat" (likely 4 of 26) and the denominator.
     - Rewrite the Verdict sentence to "the closest earlier throat-worn mechanical recognizers ..." and name them.

2. **Minor. The M05 "usual approach" cell mixes two counts.**
   - Text at fault: "Surface EMG, several channels (19)", and "20 of 24 ... used surface EMG and 19 of 24 several channels".
   - Evidence: the 19 counts several-channel studies of any sensing type, including the eight-sensor strain mask (doi-10.1145-3519391.3519399). Surface EMG on several channels is 18 of 24 (audit breakdown: sEMG several 18, one 1, unresolved 1).
   - Fix: use "Surface EMG, several channels (18 of 24)", or change the field to "Several channels (19 of 24)".

3. **Minor. The M04 prior population is not rebuilt for this target's cutoff.**
   - Text at fault: "Prior population 24 unique studies (the table's 22 curated prior systems plus two from 2022-03 and 2022-04)".
   - Evidence: the 22 were curated for a cutoff of 2021-06-22. That topic table explicitly left out "pmc-8226883-p300autoencoder, pmc-7916479-ssvepdataset" because their 2021 month was unresolved. At this target's 2022-07-13 cutoff they are certainly prior: one is a P300-speller detector and the other an SSVEP dataset whose participants "perform a 40-target spelling task". pmc-5454068-tfsk-ssvep (2017, SSVEP encoding for spellers) also has no recorded decision. So "8 use evoked potentials" may be undercounted.
   - Fix: record include or exclude for each of these and recount the evoked-potential count and the denominator. Verdicts are unaffected.

4. **Minor. The "0 of 24 use Morse" count conflicts with the review's own evidence.**
   - Text at fault: "none of the 24 uses a binary or Morse code", and the table cell "Evoked potentials or articulated letters (8)".
   - Evidence: the 2011 survey [4] tabulates built Morse systems driven by sip-and-puff (its ref. 17), EMG (ref. 18) and EOG (ref. 58). The 24 contain no switch-based augmentative-communication system at all, so the 0 reflects what the collection holds, not practice at the time. The cell's "(8)" stands for two separate designs of 8 each. The slots tier says "pattern match" although the count is curated by design.
   - Fix:
     - Say the 24 contain no switch-based systems, and name the survey-cited Morse systems as priors described through [4].
     - Write the cell as "Evoked potentials (8 of 24) or articulated letters (8 of 24)".
     - Label the tier as a design count.

5. **Minor. The Fig. 6e comparison is overgeneralized.**
   - Text at fault (Verdict): "the comparison with EMG, EEG, lip-reading and ultrasound systems (Fig. 6e), which decode articulated words".
   - Evidence: the compared set (refs. 39-46, 48, 49; text refs. 28 and 45 for EEG) includes hand-gesture recognition from a depth camera (ref. 42), voice and acoustic sensors (refs. 39, 48) and a cortical-mapping study (ref. 28). Not all of them decode articulated words.
   - Fix: "which decode speech, voice or gestures by other means, while this system detects two pulse durations".

6. **Minor. The known-item recall contradicts the population.**
   - Text at fault: "3 of 3 decoders the target cites that have a record in the collection are in the population (1.0)", next to "AlterEgo ... are members".
   - Evidence: the audit note says "AlterEgo (ref. 26) has no record", yet AlterEgo (doi-10.1145-3172944.3172977) is listed as a dated member. The collection has no folder for it.
   - Fix: state that 4 cited decoders are members, one without source text, and update the recall line. After finding 1, add refs. 39 and 40 to the seeds.

7. **Minor. A later Morse comparator is missing.**
   - Text at fault (M04 state of the art): "No later study measures Morse-coded letters from a throat sensor".
   - Evidence: the review's own Morse search found a later wearable mask that takes Morse input from short and long breaths with a humidity sensor (pmc-12412612-hsrm, 2025, Fig. 4f-h). It reports no per-letter Morse accuracy. The statement is narrowly true but leaves out the nearest later Morse-entry wearable.
   - Fix: name it under [later] in the Appendix and in the state-of-the-art line as a Morse wearable with no letter accuracy.

8. **Minor. The M12 evaluation omits the missing ethics approval.**
   - Text at fault: none; this is an omission.
   - Evidence: the only human-subjects statement is "human research participants provided informed consent for the publication of the images in Figs. 5–6, and Movies 1–5". The paper gives no ethics-committee approval for the recognition tests.
   - Fix: add one clause to M12 or to Questions.

9. **Minor. The M12 "usual approach" rests on one example.**
   - Text at fault: "Wearable recognizers name participants and test separation, even if one subject in one sitting [[2]]".
   - Evidence: this is not a count. The M05 population of 24 is available to supply one, for example how many state participant counts.
   - Fix: give "n of 24 state participants and split", or reword it as the reporting minimum rather than the usual approach.

Format: the body is within limits (about 6,850 characters once [[n]](#ref-n) is counted as [n]). The body is in English and uses no banned phrases. All state-of-the-art cells are "–", which is correct because no study measures the same task.

Count: 9 findings (1 major, 8 minor).
