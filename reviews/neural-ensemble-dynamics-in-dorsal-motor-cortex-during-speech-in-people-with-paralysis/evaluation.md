# Evaluator: a language model separate from the writer

Date: 2026-11-28. Target: Stavisky et al., "Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis", eLife 8:e46015, 2019 (doi 10.7554/eLife.46015; first public bioRxiv 10.1101/505487, 2018-12-30). Review evaluated: `neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis.md` with `claims.md`, the three topic audits, `population.json`, `extra.json`, `external_sources.json`.

Sources read for this evaluation: the target's PMC text (`pmc-6954053-t5t8/source/text.txt`, all sections plus the decision letter and author response), and the passages behind the comparator claims in Tankus 2012, Ibayashi 2018, Kellis 2010, Ramsey 2018, Mugler 2014, Leuthardt 2011 and Willett 2023. I also read two later works that are in the wiki but not in the review: Wilson et al., J. Neural Eng., doi 10.1088/1741-2552/abbfef (same group, T5 hand-knob arrays, 39 phonemes), and Roussel et al. 2020, J. Neural Eng., doi 10.1088/1741-2552/abb25e (acoustic contamination).

Version check: the wiki folders hold the target article itself (the eLife v1 PDF, sha256 recorded in `external_sources.json`, and the PMC full text with the same title, authors and data). This check passes.

## Claim table

| # | Claim (review location) | Where checked | Result | Note |
|---|---|---|---|---|
| 1 | Two 96-electrode Utah arrays in the hand knob (M05) | Target Methods, Neural recording | correct | "two 96-electrode Utah arrays (1.5 mm electrode length…) … dorsal 'hand knob' area". The arrays were placed for arm/hand BCI goals, not chosen for speech (same section). The review does not say so. |
| 2 | Syllables 84.6% (T5, 10 classes, chance 10.1%), 54.7% (T8); words 83.5%, 61.5% | Target Results, "Speech can be decoded…" | correct | Exact. T8 syllables have 11 classes, chance 8.6%. |
| 3 | "Both participants decode above chance" (Verdict) | Target Results / Fig. 3 legend | correct, insufficient quote | The text says "During speaking, decoding accuracies for all individual sounds were above chance (p<0.01, shuffle test)", but claims.md row 1 quotes only prior papers (c2, c4, c6, c14), and none of those quotes supports a statement about the target. |
| 4 | Features are ten 100 ms bins from -0.5 to +0.5 s around a hand-marked AO; HLFP is 125–5,000 Hz | Target Methods (t-SNE, Speech decoding; Neural recording) | correct | AO was "manually determined by visual and auditory inspection of the recorded audio". The overlap with the voice band is marked (inference), as the skill requires. |
| 5 | No decoding control separates the signal from voice or movement artifact | Full target text (grep: contamina*, artifact, microphon*) | correct for the target | The target has no acoustic-contamination analysis. Two partial controls exist and are only half credited: decoding the prompt epoch, when the same sounds play from loudspeakers, gives 11.1–16.6%, which argues against room-level pickup of airborne sound; and the breathing analysis argues against micromotion artifact (Fig. 2—figure supplement 2 legend). |
| 6 | 13/22 sorted units in T5 modulate | Target Results, first section | correct | "73/104 T5 electrodes' TCs (13/22 SUA)". |
| 7 | Prompt-epoch decoding near chance | Target Results | correct | 11.1–16.6%, "marginally better than chance", p<0.05 in 3 of 4 datasets. |
| 8 | Two later T5 five-word sessions feed only the condition-invariant/rotation analyses; no held-out-session decoding is reported | Target Methods, Prompted speaking tasks; Results, Fig. 4—figure supplement 1; author response | correct | T5-5words-A and T5-5words-B (5 words plus silent, 33–34 trials per condition) were recorded 28 months after implant, against 14 months for T5-words. They appear only in the dPCA/jPCA supplements. They were added at revision "using the exact same analysis parameters". A cross-session test was possible on the 5 shared words. |
| 9 | Leave-one-trial-out, chance from 101 shuffles; SVM "not heavily optimized" | Target Methods, Speech decoding | correct | The authors state the not-optimized caveat themselves, and the review credits it. |
| 10 | "Compare favorably" sentence and "likely suboptimal" | Target Discussion | correct | Quoted in full in the target. The next sentence ("arrays placed in ventral motor cortex would be expected to yield even better") is also credited. |
| 11 | Mugler: all phonemes 20.4% (chance 7.4%) | Mugler 2014 Results 3.1 | correct | Exact. |
| 12 | Ramsey: four phonemes plus rest, 75.5% (chance 26.4%); electrodes at or above the hand knob excluded | Ramsey 2018 Results 3.1; Methods 2.1 | correct | The exclusion applied to one subject (L3, top 7 rows). "One ECoG study excluded" is accurate, but it is a single grid. |
| 13 | Kellis: ten words 48% | Kellis 2010 Results 3.3 | correct (condition missing) | 48% with the best five FMC electrodes, a fixed 15/15 trial split and a PCA nearest-centroid classifier, not an SVM, although Kellis is counted under "SVM mentions". |
| 14 | Tankus: five vowels 93% from pooled units, depth microwires, 11 patients, temporal and medial frontal | Tankus 2012 Results, Methods | correct | Tankus also states "no electrode was placed in the primary or pre-motor cortex". That sentence is useful support for M05 and is not used. |
| 15 | Ibayashi: microneedles over vSMC, five vowels 59% | Ibayashi 2018 Abstract, Methods | correct | Needles are 1.5/2.5 mm, so penetrating is right. |
| 16 | Leuthardt: 16-microwire microgrid over dorsal premotor cortex, phoneme-based cursor control, one patient | Leuthardt 2011 Methods 2.2, Results | correct | The target cites Leuthardt 2011 itself as evidence that the hand knob was "not previously known to be active during speaking". |
| 17 | "T5 … exceeds the read small-set priors with more classes" (M06) | Tankus 93% / 5 classes vs T5 84.6% / 10 | wrong as worded | Raw accuracy does not exceed Tankus (93%). The claim holds only after correcting for chance, which the review does not do. |
| 18 | "T8 (54.7%, 61.5%) does not exceed Ramsey et al. on five" | Ramsey 75.5% / 5 classes / chance 26.4% vs T8 11 classes / chance 8.6–9.3% | contradiction | This ranks accuracies across class sets, which the review criticises the authors for doing one section later ("class set, unit and task differ"). Above chance, T8 words gain 52 points over 11 classes against Ramsey's 49 points over 5 (inference). Drop the ranking or normalise it. |
| 19 | Willett 2023: 50 words 94% from 6v; ventral array better; area 44 below 12% | Willett 2023 Results, Fig. 1d–e, Extended Data Fig. 3 | correct (conditions incomplete) | The classifier is a Gaussian naive Bayes on threshold-crossing rates 0–1,000 ms after the go cue, with chance 2%. The M06 state-of-the-art line names neither the classifier nor the chance level. |
| 20 | Willett 94% on 50 vs T5 83.5% on 11: "higher accuracy on a set about 4.5 times larger" (M06 SoA) | as above | correct number, wrong slot | The gain comes from a different site, participant and task (M05/M04). The classifier family is simpler (naive Bayes vs SVM), so the comparison says nothing about M06. |
| 21 | Population: 20 decoders before 2018-06; Mugler 2018 bioRxiv 2017-11, Ramsey online 2017-10, Livezey arXiv 2018-03 | population.json; outside knowledge | correct (dates plausible) | All three dates match what I know (bioRxiv 220723, NeuroImage online Oct 2017, arXiv 1803.09807). Exact days are unverified. Boundary inconsistency: Bouchard et al. 2014 (J. Neurosci., vSMC ECoG vowel-acoustics decoding, `pmc-4166154-vowelvsmc`) is a decoder in the earlier published Ramsey-time population (P11) but is absent from these 20, while Conant 2018 of the same design is included. Matthews 2012 (thesis) is the same participant and implant as Brumberg 2011 and may be a duplicate report. Neither changes M05. |
| 22 | Surface 15 (slot-filled), penetrating 5 reports / 3 implants, dorsal penetrating 0 | M05 audit site_designs | correct | It is labelled slot-filled, consistent with the audit. The mention counts (3 dorsal-term, 14 ventral) are labelled as pattern matches. |
| 23 | SVM 9, LDA 8; k-fold 11, LOO 4, held-out session 3 (mentions) | M06 / M12 audits | correct as tallies | They are labelled pattern match and mentions. "Small closed set" is not counted, because class-set size was read for only 6 of the 20, and several of the 20 are continuous or full-inventory designs (Guenther, Herff, Brumberg, Mugler, Livezey, Conant). |
| 24 | "None of the three mentioning held-out sessions tests a closed-set classifier across sessions" | M12 audit note_heldout | insufficient evidence | Matthews 2012 (thesis) was not read in full. Guenther 2009 is an online closed-loop test across sessions, which is a held-out test, though not of a closed set. |
| 25 | EMBC 2018 report labelled [concurrent], not cited by the target | Target reference list; Crossref date in audit | correct | It is absent from the target's references. July 2018 falls inside the 2018-06 to 2019-06 window. |
| — | "One accuracy per dataset, no interval or seed" | claims.md row 24 | correct, insufficient quote | Quote t52 belongs to a different analysis (neural-distance shuffles). Leave-one-out is deterministic, so "seed" adds nothing; the real gap is that no confidence interval is given on accuracy. |

## Counterexample hunt for M05 "ahead"

I looked for penetrating or intracortical arrays in dorsal (arm/hand) motor cortex used for speech, first public before 2018-06. I found none.
- Guenther 2009 and Brumberg 2011 used a Neurotrophic Electrode in left ventral precentral or premotor cortex.
- Tankus 2012 used depth microwires in STG and rACC/MOF, and states that no motor or premotor electrodes were placed.
- Ibayashi 2018 used microneedles over vSMC.
- Leuthardt 2011 used a surface microgrid over dorsal premotor cortex.
- Kellis 2010 used micro-ECoG over face motor cortex.
- Chan et al. 2014 (cited by the target) used a Utah array in STG during listening, which is perception, not production.
- The dorsal laryngeal work (Dichter 2018, concurrent by date; Chartier 2018) used ECoG over vSMC, which is surface and ventral.
- The same group's EMBC 2018 report is [concurrent].
- The authors themselves state that the area is "not previously implicated in speech" (eLife digest/Abstract) and that "speech-related activity has not previously been reported in this cortical area" (Introduction), citing Breshears 2015, Dichter 2018, Leuthardt 2011 and Lotte 2015.
- Earlier BrainGate hand-knob reports (for example Hochberg et al. 2006) may have mentioned activity during conversation, but I cannot locate any decoding of speech in them, so this is unverified and not a required fix.

Repetition rule: the rule asks for repetition across seeds, subjects or datasets, and it is met by two participants with two tasks each (four datasets), all above shuffle chance. The review should say in one clause that this is how the rule is met. The one-session-per-task limit concerns level and stability, not existence, so "ahead on existence of the signal, not on accuracy" is coherent with "judge the protocol, not results". The verdict is the reviewer's own position, but it repeats the authors' own novelty claim, and that claim must be credited (fix 3).

Later replication supports the existence claim. Wilson et al. ([later], same group, T5 and T11 hand-knob arrays) classify 39 phonemes at 29.3% (chance 6%). Decoding from 500 ms pre-voice windows reaches 34.8% over 18 classes, against 54.9% for windows centred on voice onset. "ahead" stands.

## Required fixes, by impact

**High**
1. **Strongest confound: add the later evidence and the second confound.** The confound section stops at "(inference)" although the wiki holds two later works that test it, and both bear directly on how far the M05 accuracy level can be trusted.
   - Wilson et al. ([later], doi 10.1088/1741-2552/abbfef) are the same group with the same T5 arrays. They find audio-correlated power on a subset of medial-array electrodes, and a tuning-fork positive control shows the setup can pick up mechano-acoustic artifact. Pre-voice windows keep decoding well above chance (34.8% vs 54.9%, 18 classes), and LRR re-referencing lowers 39-phoneme accuracy only from 29.3% to 25.8%. They also show that HLFP (125–5,000 Hz) carries most of the information: 29.3% vs 14.8% for threshold crossings in T5.
   - Roussel et al. 2020 ([later], doi 10.1088/1741-2552/abb25e) find acoustic contamination in the high-gamma band and above in several ECoG and intracortical datasets.
   - Add the confound the review misses. A hand-marked acoustic onset shifts each class's window by a class-dependent articulatory lag. Wilson et al. measured a 12.9% relative drop when they realigned to neural onset.
   - State the position plainly: the signal exists (M05 "ahead" holds), but the 84.6%/83.5% levels include an unquantified acoustic and alignment share.
2. **M06 internal contradiction and a wrong ranking.**
   - "T5 … exceeds the read small-set priors" is false against Tankus (93% on 5 vowels).
   - "T8 does not exceed Ramsey on five" ranks raw accuracy across class sets, the same move the review faults in the authors' "compare favorably".
   - Replace both with a chance-referenced statement, or drop the ranking. The verdict stays standard.
3. **Credit the authors' own claims and caveats.**
   - The M05 novelty is the authors' claim (Abstract/eLife digest; Introduction; Discussion, first finding). Say so before the Appendix-based confirmation.
   - "Feasibility, not competitive accuracy" echoes the authors' "only a first step in establishing the feasibility" (Discussion). Credit it.
   - "T8 is 35% below T5" restates the authors' "We also observed worse decoding performance in participant T8, highlighting the need for future studies in additional participants" (Discussion). Credit it or cut it.

**Medium**
4. **M06 state-of-the-art line.** Name the classifier and conditions: Gaussian naive Bayes on threshold-crossing rates, 0–1,000 ms after the go cue, area 6v, one participant with ALS, chance 2%. Also say that the gain over T5 reflects site, participant and task rather than the classifier family. As written, it is a cross-slot comparison placed under M06.
5. **Missed caveat: cortical remapping.** The authors state that "an important unanswered question … is to what extent these results were potentially influenced by cortical remapping due to tetraplegia" and that resolving it "would require intracortical recording from this eloquent brain area in able-bodied people" (Discussion). This limits how far the M05 finding generalises (to able-bodied people, or to anarthria from ALS or stroke). Add it, credited, in M05 or "Where the claims outrun the evidence".
6. **Partial controls under-credited.** Prompt-epoch decoding near chance, while the same sounds played from loudspeakers, is a partial acoustic control for airborne pickup at playback level. It is more than a perception-versus-production result. The breathing-unit analysis argues against micromotion artifact. Credit both as partial, then say what they leave open: the participant's own louder, bone-conducted voice and articulator movement.
7. **Claim table quotes.** In row 1 (Verdict), replace the prior-paper quotes with the target's "During speaking, decoding accuracies for all individual sounds were above chance (p<0.01, shuffle test)" (Fig. 3 legend) and the Appendix tally. In row 24, replace t52 with a quote from the Fig. 3 legend, where chance is given as a min/mean/max box and accuracy has no interval, and drop "seed".
8. **M12 absence sentence.** "None of the three mentioning held-out sessions tests a closed-set classifier across sessions" rests partly on Matthews 2012, which was not read in full. Either read it or reword the sentence to cover the two that were read, stating that Guenther 2009 tests online across sessions on a continuous output.

**Low**
9. M05 usual approach: say that the arrays were placed for arm BCI goals (Methods, Neural recording). The site is reused opportunistically, not designed for speech, which sharpens "likely suboptimal".
10. Population boundary: either include Bouchard et al. 2014 (vSMC vowel-acoustics decoding, in the earlier published population), which makes surface grids 16 of 21, or state why it is excluded while Conant 2018 is included. Check whether Matthews 2012 duplicates Brumberg 2011.
11. Kellis 2010 is counted among the "SVM mentions" but classified by PCA nearest centroid. This is harmless as a mention count, but do not cite Kellis as an SVM prior.
12. The whole-wiki pattern ("hand knob | arm/hand area | dorsal motor cortex") does not cover "dorsal premotor", "precentral gyrus" or "area 6d". Leuthardt was found by reading, not by the pattern. Widen the pattern or note its scope.
13. "No interval or seed": drop "seed", because leave-one-out is deterministic.

Not required (unverified outside knowledge): a later within-participant hand-knob versus ventral comparison may exist (for example, multi-array studies after 2023). I could not locate one, so "Willett et al. compared arrays only within 6v" stands.

Checks passed: English only; no model names; no process notes or disclaimers; [concurrent] and [later] labels correct (EMBC 2018 concurrent, Willett 2023 later); no later work treated as prior. The DOIs, volumes and pages I checked are correct: eLife 8:e46015; NeuroImage 180:301–311; J. Neural Eng. 11:035015, 8:036004, 7:056007; PLoS ONE 4:e8218; Front. Neurosci. 5:65 and 12:221; Nat. Commun. 3:1015; Nature 620:1031–1036; EMBC 2018 93–97.

## Scores

- Procedure: 7/10. The target was read fully, the deciding priors for M05 were read, the population is dated and the tiers labelled. Points are lost for not using two later works already in the wiki that test the central confound, for two claim-table quotes that do not support their claims, and for one absence sentence resting on an unread prior.
- Final text: 6/10. M05 "ahead" is correct and survives the counterexample hunt, and the M12 replication-session point is verified. Points are lost for a factual error and a self-contradiction in M06, for authors' novelty and caveat statements presented without credit, for a missed authors' caveat (remapping), and for an M06 state-of-the-art line without conditions.

## Counts

- Claims checked: 26. Correct: 22 (six of them with an insufficient quote or an incomplete condition: rows 3, 13, 19, 21, 23 and the unnumbered row). Wrong: 1. Contradiction: 1. Insufficient evidence: 1. Correct number placed in the wrong slot: 1.
- Required fixes: 13 (high 3, medium 5, low 5).
- Verdicts: M05 ahead, upheld (the repetition rule is met by 2 participants × 2 tasks). M06 standard, upheld. M12 standard, upheld.
- Counterexamples to M05 before 2018-06: 0 found. The same-group EMBC 2018 report is concurrent.
