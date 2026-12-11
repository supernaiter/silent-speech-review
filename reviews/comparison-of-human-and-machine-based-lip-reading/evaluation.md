Evaluator: a language model separate from the writer

# Evaluation: comparison-of-human-and-machine-based-lip-reading (isca-hilder09_avsp)

Sources checked: target text (wiki papers/isca-hilder09_avsp/source/text.txt); Movellan 1995 (NIPS 7 PDF, papers.nips.cc); Shillingford et al. (arxiv-1807.05162 text, Sec. 4 and Table 1); Jain and Harte 2026 (arxiv-2606.07435 text, Table 3); Cox et al. 2008 (isca-cox08_avsp); Ma and Leijon 2009 (isca-ma09_avcon); Matthews et al. 1998 Table 2; Lan et al. 2009; published topic tables on origin/main (components/M12/human-lipreader-baseline.json; components/M06/avletters2-speaker-independent-letter-recognition.json and other M06 lip-feature tables); Crossref for all six DOIs.

Counts checked and found consistent: "1 of 77" (M12). The published M12 table has 7 includes, none of them prior to 2009-03 inside the collection; Movellan 1995 is added from outside the collection through Luettin 1996's citation, and Luettin, Baldwin 1999 and Movellan 1999 are correctly labelled as quoting a human figure. The count holds for the population, but 61 of the 71 "no human panel" labels rest on the absence of a keyword match. "2 of 77" (M06): there is no published table for this topic. No published M06 lip-feature table lists another matched shape-only against appearance comparison before 2009-03, and Luettin 1996 and Matthews 1998 check out (Matthews Table 2: ASM ID best 26.9, AAM 37 best 41.9). Movellan figures check out: 89.58% for the best network and 89.93% for the normal-hearing subjects on the first four digits, Tulips1, leave-one-subject-out, 96 trials. Shillingford's figures check out: 92.9 ± 0.9 and 86.4 ± 1.4 WER for professionals, 40.9 ± 1.2 for V2P. All DOIs match their titles, and the ISCA and NIPS URLs resolve to the right titles.

## Findings

1. **Major. The headline is said to hold "only" for shape-only displays, but the paper's own Table 4 contradicts this.**
   Text at fault (Verdict): "The headline "the automated system outperforms human lip-readers" holds only for shape-only displays of six letters by talkers the machine had trained on".
   Evidence: In Table 4 and Sec. 4.3.3, the machine leads at phone level (80.27% against 31.6%) and at viseme level (91.6% against 35.4%), p < 0.002. Those viewers saw real video of one talker and had four one-hour training sessions on that talker (Sec. 4.2). The four-class letter result (88.1% against 60.7%, p < 0.0002, Sec. 3.3) is also unmentioned, though it is shape-only. The review's objection to the phone-level comparison is a different one: the human phone scores come from whole-word written responses, and the machine runs a phone recognizer with no lexicon. That is a scoring-mismatch argument. It does not show that the claim holds "only" for shape-only displays.
   Fix: Replace "holds only for ..." with a statement covering both experiments. For example: the machine's letter lead is significant only with shape-only displays; its phone and viseme lead in the word task compares scores derived from viewers' written words with a lexicon-free phone recognizer, so neither result shows a like-for-like advantage. Mirror the change in verdict.json "position".

2. **Major. The "today" anchor and the standing sentence misstate later work and set unlike measures side by side.**
   Text at fault (Verdict sentence 1; verdict.json standing.today): "today's comparisons use open-vocabulary sentences, with professional lipreaders at 92.9% WER against 40.9% for the machine". Also in M12, State of the art: "against 40.9% for the model on one held-out set".
   Evidence:
   - The latest same-item comparison, Jain and Harte 2026 (arxiv-2606.07435), uses isolated words, not sentences. It appears in the review's own list of five later comparisons in the Appendix. On 2,189 MaFI words, humans score WER 0.83 against 0.65 for Auto-AVSR-Large (Table 3), and the paper cites the target as its reference [17]. This is the closest later match to the target's open-set isolated-word task (Table 4: viewers 18.42% word accuracy).
   - Shillingford's professional figures are not on the same items as the 40.9%. The lipreaders transcribed subsets of 274 clips (without context) and 153 clips (with context, given the first six words, the title and the category). They saw whole-head crops and could replay each clip up to 10 times. V2P's 40.9% is on the full test set, with a language model (Sec. 4, "Professional lipreaders"; Table 1).
   - The sentence puts closed-set % correct (six letters, speaker-dependent), % correct on four digits (speaker-independent) and open-vocabulary WER in one line. The basis field says "no shared measure", but the prose reads as a progression.
   Fix: Name Jain and Harte 2026 [later] as the today anchor for the word task: humans WER 0.83 against 0.65 for the best of three VSR systems on the same MaFI words. Keep Shillingford as the sentence-level case, stating its conditions (lipreader subsets of 274 and 153 clips, whole-head crop, model with a language model). Remove "today's comparisons use open-vocabulary sentences". Update standing.today and the M12 State of the art line.

3. **Major. The review misses a prior on the same recordings, which weakens "no shared benchmark" and the M06 "departure".**
   Text at fault: "The six-letter task has no shared benchmark" (Verdict). "The paper departs by training one AAM per talker (Sec. 3.1)" (M06). "test shape-only and full features on all 26 letters with per-talker and pooled AAMs" (next steps).
   Evidence:
   - The target's letter data match AVLetters2 as described by the same group in Cox et al. 2008, "The challenge of multispeaker lip-reading" (AVSP 2008, isca-cox08_avsp, prior): five speakers, a Thomson Viper FilmStream HD camera, 1920x1080 at 50 Hz, seven repetitions of each letter. Cox 2008 already ran speaker-dependent AAM and HMM recognizers on all 26 letters with seven-fold leave-one-repetition-out cross-validation. In its multi-speaker runs, the AAMs are built only from the training speakers (Sec. 3).
   - The published table components/M06/avletters2-speaker-independent-letter-recognition.json already lists the target as an AVLetters2 study ("letters A-F only, repetitions as folds") alongside Cox 2008.
   - The paper's A-F task is therefore a subset of an existing corpus, with a same-group, speaker-dependent, per-speaker-AAM prior on the full 26 letters. Cox 2008 has no shape-only arm, so the "2 of 77" matched count stands.
   Fix:
   - Verdict: say the letters are the A-F subset of the group's AVLetters2 recordings, and that no earlier result uses that subset.
   - M06: replace "departs by training one AAM per talker" with "uses per-talker AAMs, as the group's Cox et al. 2008 did on all 26 AVLetters2 letters, but adds a shape-only arm".
   - Next step: reword the 26-letter experiment so it is plainly an extension of Cox 2008 (add the shape-only arm), not a new design.
   - Add Cox 2008 to the references and to the Appendix read list.

4. **Minor. Movellan is described imprecisely, and "only earlier" is not bounded.**
   Text at fault: "Movellan's 9 subjects, untrained viewers at 89.93% against 89.58% for the HMM" (M12). "the only earlier same-sample comparison had an HMM level with untrained viewers" (Verdict).
   Evidence: In Movellan Sec. 4, 9 subjects were tested. The 89.93% is the mean of the six untrained normal-hearing adults. The three trained hearing-impaired subjects averaged 95.49%, "significantly better than our network". So the network was level only with untrained viewers and behind trained ones, which matters for a paper that tested only untrained viewers. "Only" holds within the 77-decoder population. A candidate outside it is Benoit, Guiard-Marigny, Le Goff and Adjoudani (1996), "Which components of the face do humans and machines best speechread?", a chapter in the Stork and Hennecke volume that is the target's own reference [1]. Jain and Harte 2026 cite it ([19]) among human-and-machine comparisons. It bears both on "only" and on "viewers shown a rendering of the machine's features 0", because Benoit's group showed viewers synthetic lip models driven by measured lip parameters.
   Fix: Write "six untrained normal-hearing subjects at 89.93% ... three trained hearing-impaired subjects at 95.49%, significantly above the network". Then either check Benoit et al. 1996 or write "the only earlier same-sample comparison among the 77 prior decoders".

5. **Minor. "On the machine's test items" overstates the match between the two sides.**
   Text at fault: "17 and 19 untrained viewers on the machine's test items" (M12 slot and table). Also the question "Was the repetition shown to viewers also a test fold for the machine?"
   Evidence: Viewers saw one repetition of each letter per talker (30 items per stimulus type, Sec. 3.2). The machine's figure is "the mean over cross-validation folds" across all seven repetitions (Table 1 caption). Under leave-one-repetition-out, every repetition is a test fold, so the question has a trivial answer. The real gap is that the machine score is not computed on the viewers' 30 items. Separately, the 19 word-task viewers were trained before the Table 4 comparison (Sec. 4.2), so "untrained" is wrong for them.
   Fix: Use "a one-repetition subset of the machine's test items" and "17 untrained and 19 briefly trained viewers". Change the question to: "What is the machine's accuracy on the 30 items the viewers saw?"

6. **Minor. The word task does not uniformly side with the field.**
   Text at fault: "the paper's own word task reverses it (Sec. 4.3.3)" (Verdict). "On the word task shape and appearance is significantly better (p < 0.02, Sec. 4.3.3), so the paper's own data side with the field" (M06). "on whole words viewers lead, 18.42% against 3.75% (Table 4)" (claims section).
   Evidence: In Table 4, word accuracy is 5% shape-only against 3.75% full, so appearance helps only at phone level (72.97 to 80.27) and viseme level (88.11 to 91.6). The paper does not say at which level p < 0.02 applies. The machine's best word score is 5%, not 3.75%.
   Fix: "at phone and viseme level (Table 4), though word accuracy falls from 5% to 3.75%"; "viewers lead, 18.42% against at most 5%".

7. **Minor. The reason given for the M12 verdict does not fit the rule.**
   Text at fault: "Verdict: standard. Same-sample comparison dates to Movellan, and the new stimulus is used once, on six letters."
   Evidence: The review itself finds the point-light design absent in 0 of 77 priors, and the condition is repeated across 17 viewers and five talkers, so "used once" is not accurate. The defensible reason is the one the review gives earlier: the display is unfamiliar, so the condition confounds shape with familiarity (the authors themselves say "more likely", Sec. 3.3), and the appearance arm is not feature-matched.
   Fix: Base the "standard" verdict on the confound, or apply rule (a) and give "ahead" by design while keeping the confound as the main reservation. Drop "used once".

8. **Minor. The concurrent Ma and Leijon line leaves out a condition that decides the result.**
   Text at fault: "a [concurrent] Swedish consonant study put the visual-only HMM at 59% against 28% for ten listeners".
   Evidence: In Ma and Leijon Sec. 4, the HMMs were trained on all three sets of nonsense words, and testing "selected one set of data from the training data". The 59% is therefore not a held-out score. The authors then degraded the visual HMM to 25% to match the humans (Table 1).
   Fix: Add "scored on its training recordings", or drop the line from State of the art.

9. **Minor. The M06 Usual approach line gives a comparison count, not the field's default design, and its tier label is inconsistent.**
   Text at fault: "Usual approach: 2 of 77 earlier decoders compare shape-only and appearance-bearing features" and table cell "Appearance-bearing features; matched shape-versus-appearance tests in 2 of 77 prior (2)".
   Evidence: The usual feature design at the time (how many of the 77 used appearance-bearing against shape-only features) is not counted. "Appearance-bearing features" rests on 2 of 2 matched comparisons. The M06 and M12 audits label usual_approach tier "pattern match", while slots.json says "confirmed (unique studies, checked design)".
   Fix: Give the design count of prior decoders using appearance-bearing against shape-only features, or reword the cell to "Matched comparisons favour appearance (2 of 2)". Align the tier labels.

10. **Minor. The body is over the length cap if the table is counted.**
    Text at fault: the whole body before the Appendix.
    Evidence: 7,208 characters including the 13-components table (7,164 without the calc markers); 5,661 without the table.
    Fix: If the checker counts the table, trim about 250 characters, for example by shortening the claims bullets or the M12 State of the art line.

Count: 10 findings (3 major, 7 minor).
