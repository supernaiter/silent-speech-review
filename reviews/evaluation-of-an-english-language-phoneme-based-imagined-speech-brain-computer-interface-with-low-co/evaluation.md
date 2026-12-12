Evaluator: a language model separate from the writer

# Evaluation: evaluation-of-an-english-language-phoneme-based-imagined-speech-brain-computer-interface-with-low-co

Sources: the target (PMC10773705 text in papers/pmc-10773705-phoneme/source/text.txt, the version of record, Front. Neuroinform. 17:1306277, published 2023-12-18); Clayton et al. 2020 (papers/isca-clayton20_interspeech); Brumberg et al. 2011 (papers/pmc-3096823-phoneme-intracortical); Jahangiri and Sepulveda 2019 (papers/doi-10.1007-s10916-018-1137-9); KaraOne-based decoders arxiv-1904.04358, arxiv-1904.05746, arxiv-2003.10433; Lee et al. 2025 (arxiv-2510.27247); Crossref for all ten DOIs.

## What holds (checked, no change needed)

- **M12 base-rate argument (focus point 1).** It is correct on the paper's own numbers. The paper has 660 trials per participant: 3 sessions × 44 phonemes × 5 trials (§2.5). That leaves 15 positive trials per phoneme against 645 others, a 1:43 split. A constant "rest" answer scores 43/44 = 97.7%, AUC-ROC 0.50 and macro F1 0.494. The paper's SVM rows report 98%, F1 0.50 and AUC-ROC 0.50 (§3.2, §3.3). The bit rate does put a binary accuracy into the 44-class formula: §2.7 sets N = 44 and P = the accuracy. P ≈ 0.967 gives the stated 5.07 bits/trial (5.07 × 60 = 304.2 bits/min), and P = 1/44 gives 0 bits. The point that a 2-s feature vector halves the rate is also correct: two 1-s windows are joined into one 1,120-element row (§2.5).
- **Comparator numbers (focus point 4).** Clayton et al. 2020: 16 English phonemes, 21 participants, 14-channel dry Emotiv EPOC+. The SVM ±consonant score for the thinking condition is 69.0 (std 13.2) (Table 4), and the paper states that "training and test sets contain an equal number of tokens of each class" (§4.5). Brumberg et al. 2011: 38 phonemes, LDA 16.9%, SVM 21.0%, FDA 17.6%, chance "1/38 or 2.6%". It uses a one-tailed exact binomial test per phoneme with Bonferroni correction, and "Twenty of 38 phonemes were classified above chance for all methods". All of these match the review.
- **Jahangiri 96.4%.** The abstract gives "four-class grand average classification accuracy dropped from 96.4% to 94.5%", so the review's description is right. The 25% chance is marked <!--calc-->.
- **Quotes and section numbers checked against the text:** "no prior work used a complete phoneme set" (§4.1), "needs to be substantially improved" (§4.2), "None of the subjects were BCI illiterate" (§3.2), "vast majority" (§4.1), "balanced" (§2.6), the glyph shown during imagery (§2.3), F3/F7 gamma (§3.4), random four blocks (§2.6). All are accurate.
- **Citations.** All ten DOIs resolve to the stated titles, venues and years. Bhadra et al.'s bioRxiv version (2023-09) is correctly labelled [concurrent] against the 2023-12 first public date.
- **Format.** The body is 6,785 characters. There is no non-English text, and no pipeline words appear before the Appendix. The Verdict has 5 sentences, `short` has no slot codes, and the M12 section names the conclusions it undoes.

## Findings

1. **Major. M04 `ahead` does not fit the headline that M12 undoes, and the scalp-EEG boundary is not justified (focus point 3).**
   - Text at fault: "Ahead by design: no earlier, concurrent or later scalp-EEG study in the Appendix records a full inventory" and the table cell "ahead".
   - Evidence: the review shows that the paper never poses a 44-way choice. It reports one-versus-rest detectors at the base rate, no combination rule (§4.3) and at most 15 positives per class. So the "design" is a recording protocol whose decodability is not shown anywhere. writer_lessons says "A novel component shown once is 'standard'". rules.txt says novelty counts precedents from any signal unless a narrower boundary is justified explicitly. Full inventories were already classified before: Brumberg 2011 (38 phonemes, intracortical) and Mugler 2014 (ECoG), both listed in the audit's absence check. The review limits the setting to scalp EEG for M04 but uses intracortical Brumberg as the M12 state of the art and in `standing`. That is two setting definitions across slots.
   - Fix: change M04 to `standard`. Use the M04 paragraph to say it is the first scalp-EEG protocol to record a full inventory, that full inventories were decoded earlier from implanted electrodes [3], and that the paper shows no 44-way decoding. Alternatively, keep `ahead` but add (a) one explicit sentence justifying the scalp-EEG boundary, e.g. electrode count and signal-to-noise limit class count, and (b) a Verdict clause saying the advance is a recording protocol that the evaluation does not test. Either way, update `short`, the table and verdict.json together.

2. **Major. The M12 table count is a mention count, and the confirmed count does not support "usual".**
   - Text at fault: the table cell "Accuracy against chance or balanced test classes (9)", slots.json M12 `matched: 9`, `matched_tier: "pattern match …"`, and the section text "9 of the 17 earlier sub-word studies mention chance".
   - Evidence: the audit decisions give 9 studies with `chance_mentioned` = true and only 5 that were confirmed at the passage. A mention count cannot be a table count (writer-brief "Component table counts"). With 5 of 17 confirmed, chance reference is a minority practice, so the design as defined is not "the usual approach". The design that is actually usual, and that the target breaks, is accuracy on class sets with equal trials per class, which makes accuracy interpretable against 1/k even when chance is not stated. Nearly every prior class set in the audit (2–7 classes with equal repetitions) has this property.
   - Fix: redefine the M12 usual design as "accuracy on equal-sized classes (chance 1/k), stated or implied". Recount it per study with a denominator, put that design count in the table and `matched`, and keep "chance stated or tested 5 of 17" as a secondary figure. If no recount is done, set `matched` to 5 with a confirmed tier, and reword "Usual approach" so it does not call a 5-of-17 practice usual.

3. **Minor. The prior population is incomplete, so every denominator is off.**
   - Text at fault: "Prior studies: 19 (17 classified, 2 unclassified)", "16 of the 17", "0 of 17".
   - Evidence: the collection holds at least three prior scalp-EEG sub-word decoders that are missing from the 19:
     - Saha et al. 2019, "Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts" (arxiv-1904.04358)
     - Saha et al. 2019, "SPEAK YOUR MIND!" (arxiv-1904.05746)
     - Panachakel et al. 2020, "Decoding Imagined Speech using Wavelet Features and Deep Neural Networks" (arxiv-2003.10433, all 11 KaraOne prompts)

     All three are KaraOne-based, and the same M12 topic table already lists all three for other reviews.
   - Known prior sub-word decoders without records are also missing: DaSalla et al. 2009 (/a/, /u/, rest), Brigham and Kumar 2010 (two syllables), Chi et al. 2011 (imagined phonemes) and Zhao and Rudzicz 2015 (KaraOne). The topic table lists the first three as unclassified for another review. writer_lessons says such studies are counted as having no source text, not dropped.
   - The review also includes arxiv-1705.07771 (Wang 2017) as a decoder of "2 vowels and rest", but another entry in the same M12 table excludes it as synthetic EEG.
   - None of these changes the M04 conclusion, since all use 7 or fewer units.
   - Fix: add the missing studies, decide on arxiv-1705.07771, and restate the counts with the new denominators (e.g. 19 of 20 classified, plus N with no source text).

4. **Minor. The "no later study" claim is stated too broadly.**
   - Text at fault: "no later scalp-EEG study scores a full inventory (Appendix)" (Verdict) and the `standing.today` sentence.
   - Evidence: Lee et al. 2025 (arXiv 2510.27247, first public 2025-10-31) decode sequences over "39 distinct phonemes and one silence class" from high-density scalp EEG. They report EEG-only phoneme accuracy of 36.83% for overt speech and 30.54% for whispered speech, against a chance level "based on the most frequent phoneme" (11%). The decoding is sentence-level, and no imagined-speech phoneme accuracy is given.
   - Fix: write "no later study scores a full inventory of isolated imagined phonemes from scalp EEG". Optionally cite Lee et al. 2025 [later] as a full-inventory scalp-EEG result in overt and whispered speech that references chance to the most frequent class, which is exactly the base-rate practice the target lacks.

5. **Minor. An inference is stated as fact, and the KNN result is described imprecisely.**
   - Text at fault: Verdict "on a 1-in-44 split, always answering "rest" scores 97.7%…", and `short` "its 97-98% accuracy equals always answering 'not this phoneme'".
   - Evidence: the paper states the classes were balanced (§2.6). The 1:43 ratio is inferred from the trial counts and the reported rows. The M12 section and open_items word it correctly as an inference, but the Verdict does not. Also, the headline KNN accuracy (97%) is below the 97.7% that a constant answer would score.
   - Fix: in the Verdict write "the reported rows match a 1-in-44 split, on which always answering "rest" scores 97.7% … <!--calc-->". In `short` write "at or below what always answering 'not this phoneme' scores".

6. **Minor. An internal inconsistency in the bit rate is missed.**
   - Evidence: §3.2 gives 5.07 bits/trial and 304.15 bits/min for KNN at 97%. §3.3 gives the same 5.07 and 304.15 "for SVM and LDA", which report 98%. With the paper's own Eq. 1, P = 0.98 gives 5.21 bits/trial and 312.6 bits/min <!--calc-->. Only P ≈ 0.967 reproduces 5.07.
   - Fix: add one clause to the first bullet of "Where the claims outrun the evidence": "the same 5.07 bits/trial is reported for 97% (KNN, §3.2) and 98% (SVM and LDA, §3.3), although Eq. 1 gives 5.21 bits at 98% <!--calc-->".

7. **Minor. The Appendix contains process notes and banned wording.**
   - Text at fault: "5,595 slot-filled unique studies; 75 unique studies by pattern match", "the topic population as first built had recall 0.67", "6,960 slot-filled unique studies; 167 unique studies by pattern match", "chance mentioned in the main text 9 of 17 (pattern match)", "Known-item recall of the topic population as first built: 0."
   - Evidence: writer_lessons bans "pattern match" outside the matched_tier label. "As first built" describes the process, not the data.
   - Fix: use "keyword matches" and drop both "as first built" recall clauses. Report only this review's own known-item recall: 1 of 1.

8. **Minor. Two confound bullets lack support from the field.**
   - Text at fault: "where temporalis and frontalis muscle activity appears" and "The phoneme stays on screen during the imagery window (§2.3), so glyph-evoked activity carries the label."
   - Evidence: the muscle claim is an outside assertion with no citation. For the glyph, the closest prior [2] shows participants "a blank screen" during the thinking epoch (Clayton et al. §2.3), so a field contrast is already available.
   - Fix: cite a source for scalp-EEG gamma contamination by cranial muscle. Add "unlike [2], whose imagery epoch uses a blank screen" to the glyph bullet.

9. **Minor. The Clayton figure omits its basis.**
   - Text at fault: verdict.json `prior_best` and the M04 state-of-the-art line, which give "16 English phonemes from 21 participants" next to 69.0%.
   - Evidence: the 69.0% is "averaged across 5 subject-dependent models" built for randomly selected subjects (Clayton et al., Table 4 and §5.2). It does not cover all 21 participants.
   - Fix: add "mean of five subject-dependent models" where the 69.0% is quoted.

Count: 9 findings (2 major, 7 minor).
