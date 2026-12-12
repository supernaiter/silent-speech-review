Evaluator: a language model separate from the writer

# Evaluation: Ravenscroft et al., Sensors 22(1):299 (doi-10.3390-s22010299)

Sources checked: target text in the wiki (`papers/doi-10.3390-s22010299/source/text.txt`, publisher PDF, sha256 5fcb5200...), Raugas 2010 (`isca-raugas10`), Zhu 2021 (`doi-10.1088-1741-2552-abca14`), Liu 2020 (`doi-10.1038-s41378-019-0127-5`), Maier-Hein 2005 (`doi-10.1109-asru.2005.1566521` article.md), Tang arXiv:2311.15683 text incl. Supplementary Table 1 and its references, Hong 2026 (`pmc-13006734-cvos-ssi`), Crossref records for all five cited DOIs and for doi:10.1002/admt.202000262.

## Findings

1. **major: the standing "level with the best" uses a definition so narrow that only the authors' own result qualifies.**
   Text at fault: verdict.json `standing.at_publication`: "level with the best"; Verdict sentence 1: "was level with the only earlier result on those words, the authors' conference version at 51% with two participants"; `short`: "Level with the authors' own earlier 51%".
   Evidence: the review's own Appendix setting (closed-set word classifiers from wearable non-acoustic face/neck sensors, silent or voiced) and its own 20-study dated population hold much stronger earlier results on small closed vocabularies. Examples: Raugas et al. 2010 (`isca-raugas10`), "a mean accuracy of 95.13% over a set of nine speakers on a 65 word closed vocabulary task" (Abstract; Table 1, session dependent). Zhu et al. 2021 (`doi-10.1088-1741-2552-abca14`) reports 86% English / 94% Chinese. Liu et al. 2020 (`doi-10.1038-s41378-019-0127-5`) reaches up to 92.7%. The writer lessons name Raugas 2010 explicitly as the anchor to check. Against the review's own setting, 55% on 15 words was well below the best at publication. The conference version is not a matched comparison either: it used a different participant set and repetition count, and the review itself says so. So even the narrow comparison cannot honestly be called "level".
   Fix: set `at_publication` to "below the best". Give `prior_best` as Raugas 2010, 95.13% on 65 mouthed words, nine speakers, session-dependent multichannel EMG, and state those conditions. Alternatively, if the review wants a sensor-matched anchor, use Jin 2020 (finding 2), a single-channel throat strain sensor at 76.7% on 6 words. Keep the 51% conference figure as a secondary, explicitly unmatched point. Rewrite Verdict sentence 1 and `short` to match, e.g. "Below the field at publication: 55% on 15 words from one throat strain gauge and one person, where multichannel EMG had reached 95.13% on 65 words (2010)...".

2. **major: an earlier skin-strain throat word classifier is missing from the population, and it is the closest sensor-matched prior.**
   Text at fault: Appendix: "Dated population: 20 unique studies ... (19 surface EMG in the collection; 1 throat accelerometer study ...)". "Where the claims outrun the evidence", bullet 1: "fails on the Appendix population: the authors' own ref. 29 had already classified the same 15 words".
   Evidence: Jin, Y. et al., "Deep-Learning-Enabled MXene-Based Artificial Throat: Toward Sound Detection and Speech Recognition", *Advanced Materials Technologies* 5, 2000262 (Crossref: doi:10.1002/admt.202000262, published 2020-07-06). It is listed in the later same-group paper the review cites as [3]: arXiv:2311.15683, Supplementary Table 1, row [4], "76.7% ... 1 [channel] 6 [words] Strain Sensor". Supplementary ref. 4 is that paper, and row [5] in the same table is the target at 54.6%. This is a single-channel throat strain sensor with a deep-learning word classifier, first public about 17 months before the target. The inclusion rule names "skin-mounted strain", yet the population contains zero strain-sensor priors. Jin 2020 also refutes the target's claim "This is the first work to quantitatively assess the performance of strain sensors by classification for speech recognition" (Sec. 3.3), and it does so with another group's work, not only the authors' own conference version.
   Fix: add Jin 2020 as a prior, described through [3]'s citation since it is outside the collection. Count it in the M06/M12 denominators (21 or 22 with the conference version) and use it in claims-bullet 1 and in the standing basis. Its first-public date is 2020-07.

3. **minor: JSON reference 2 is labelled both prior and concurrent.**
   Text at fault: `<slug>.json` references[1].citation: "Prior; the authors' conference version (target ref. 29). [concurrent]".
   Evidence: FLEPS 2021 was published 2021-06-20 (Crossref), 194 days before the target's 2021-12-31 online date. The md and the Appendix correctly call it prior.
   Fix: drop "[concurrent]" from the JSON citation, and set `timing` to "prior" if the field allows it.

4. **minor: the JSON row says speaker and session are "Not stated" when the paper states both.**
   Text at fault: `<slug>.json` / row.json `en`: "speaker": "Not stated", "session": "Not stated". `task`, `vocabulary` and `key_result` are also empty.
   Evidence: Sec. 2.2: "All recordings were made on one subject during one sitting to ensure that sensor position remained constant." Abstract and Sec. 2.2 give the vocabulary (15 W-22 words, 4 movements, 20 repetitions) and the result (55% / 85%).
   Fix: speaker "One subject (speaker-dependent)". Session "One sitting, sensor not re-attached". Vocabulary "15 W-22 words; 4 non-speech movements". Task "Closed-set isolated-word classification". Key result "55% words, 85% movements (NN, leave-one-out per class)". Mode stays "Not stated".

5. **minor: `<!--calc-->` is placed on a sentence that contains an inference, not arithmetic.**
   Text at fault: "If the words were voiced, part of the 55% may come from vocal-fold vibration absent in silent articulation <!--calc-->."
   Evidence: no number in that sentence is computed. The marker only exempts the sentence from number tracing, and the hedge "may" is the kind of wording rule 4 discourages.
   Fix: remove the marker and state the point as the reviewer's position with its basis. For example: "The paper's own wording points to voiced speech: Sec. 4 describes 'a dataset of spoken words' and sensing of 'vocal vibrations', so the 55% cannot be credited to silent articulation."

6. **minor: the M04 "not reported" verdict is accurate, but the review leaves out the strongest in-paper evidence.**
   Text at fault: "Production mode is not stated (Secs. 2.2, 3.2, 3.3): the Abstract speaks of 'spoken words' and Sec. 4 of 'vocal vibrations'...".
   Evidence: confirmed that no section states voiced, whispered or mouthed, so "not reported" is right. But Sec. 4 also says "developing a dataset of spoken words and movements", and the paper consistently calls the samples "phonation(s)" (Secs. 2.2, 3.2). Together with "vocal vibrations", this makes voiced production the likely reading. The FLEPS abstract quote "speaks, or attempts to speak" matches the review's notes (f3).
   Fix: optionally add the Sec. 4 "dataset of spoken words" quote. Keep the verdict.

7. **minor: "electrode repositioning alone" overstates what Maier-Hein et al. isolate.**
   Text at fault: Verdict: "electrode repositioning alone cost 21.1 points on ten EMG digits [4]".
   Evidence: the Abstract says "The performance drops to 76.2% after repositioning the electrodes if no normalization or adaptation is performed". That is a cross-session test, so day-to-day variation is confounded with repositioning. The 97.3 − 76.2 = 21.1 arithmetic is correct and marked.
   Fix: "a new session with re-placed electrodes cost 21.1 points".

8. **minor: there is a process note in a JSON value.**
   Text at fault: verification_status.conference_version: "numbers from the abstract of doi:10.1109/FLEPS51544.2021.9469728 (the full paper is closed access)".
   Evidence: the writer lessons ban process notes in JSON fields. This one is an access excuse.
   Fix: "Conference version: 15 words, four movements, ten repetitions from two participants; 51% words, 82% movements (Abstract)."

## Points checked and found correct

- Table 3 diagonal: 66.6 + 86.8 + 17.4 + 2.9 + 49.2 + 63.7 + 57.9 + 90 + 37.6 + 40.5 + 28.9 + 69.5 + 28.9 + 95.5 + 63.7 = 799.1, and 799.1 / 15 = 53.27%. The "53.3% against the 54.6% stated" is right and marked `<!--calc-->`. Columns are the true class (the "as" column sums to about 99.5). Up-column cells 0.7, 1.4, 0.2, 0.5 confirm that 0.2 is not a multiple of 1%, which 100 predictions per word (20 folds × 5 repeats × one test sample per class, Sec. 3.3) would require. The movement table diagonal averages 84.5, consistent with the text. The caption "noises predictions" and Sec. 4's "four different words" are quoted correctly.
- Tang 2024: 95.25% on 20 high-frequency words, "from 3 participants" (Abstract), 80/20 split per word, 100 samples per word. Correct. First public as arXiv 2023-11, so [later] is right. Crossref title, venue (npj Flex. Electron. 8, 27, 2024) and DOI match.
- Maier-Hein 2005: 97.3% with seven channels, same electrode positions; 76.2% after repositioning; ten English digits; three speakers. Correct. The DOI, title and pages 331-336 match Crossref.
- Hong 2026: 85.8% on 26 NATO words, subject-independent stratified 5-fold, 5,186 samples from 6 participants. Correct. Crossref authors are Hong, Yoo, Park; vol. 7, article 0536.
- FLEPS 2021: Crossref title, authors and date (2021-06-20, pp. 1-4) match.
- Other arithmetic: 95.25 − 55 = 40.25; 55 − 50 = 5 and 55 − 46 = 9; 55 − 51 = 4 and 85 − 82 = 3. All correct and marked.
- Quotes checked and present at the stated locations: "decided through testing" (Sec. 3.3), "not the optimal choice" (Sec. 3.3), "higher accuracies" (Sec. 1), "below what would be required for a useable system" (Sec. 4), "highly wearable" (Abstract), "spoken words" (Abstract), "vocal vibrations" (Sec. 4).
- M12 `behind` meets the rule. There are 16 of 20 earlier studies with two or more speakers, and the best comparable session test (Maier-Hein 2005) was read and named. The section undoes a named conclusion: Sec. 1 says the expanded dataset "has led to higher accuracies", but the 51% to 55% move also changed the participant count from two to one, and the conference split is unknown. So the M12 section is allowed.
- M06 `standard` stands: 3 of 20 earlier studies already compared a neural network with feature-based classifiers.
- Format: body before the Appendix is about 6,850 characters, within 2,500-7,000. The Verdict has 5 sentences. No pipeline words appear before the Appendix. `short` has no slot codes. English only. Non-applicable state-of-the-art cells are "–".

8 findings (2 major, 6 minor).
