Evaluator: a language model separate from the writer

# Evaluation: eeg-decoding-of-spoken-words-in-bilingual-listeners (wiki pid pmc-4319403-bilingual)

Version check: the wiki source text is the Frontiers in Psychology version of record (PMC4319403; received 24 June 2014, published 6 February 2015). Numbers checked against it: 0.511 (550-600 ms), 0.508 (850-900 ms), 0.507 trend at 400 ms (uncorrected), within-language peak 0.537 at 225 ms, 32/16 trials per word within language, 48 trials per word across language, 200 label permutations, binomial test n = 16, p = 0.05, FDR, 62 channels at 250 Hz, ICA components classified by visual inspection, "was minimized", "are relatively low", "Future studies including different sets of words, languages ...". All match. Chan 2011 (67.7%, 5 of 9; 57.5%, 3 of 9) and Simanova 2010 (0.66 audio, four selected subjects; 40 ms windows) match the quoted passages in notes.json. Arithmetic (1.1 and 0.8 points; six pairs from four nouns) is correct and marked.

Scope: in scope. The paper trains and tests a linear SVM that identifies which heard word was presented from single-trial scalp EEG; listening-based neural word decoding is a primary target of the collection, and the review correctly treats it as a decoder paper rather than skipping it.

On the specific questions:
- Is 0.511 significant? By the authors' test, yes: a 200-permutation test per listener, then a binomial count of significant listeners over 16, FDR-corrected across windows. But that count needs only a few listeners: with n = 16 and p = 0.05, 3 significant listeners give p = 0.043 and 4 give p = 0.007 (evaluator's arithmetic). So "significant" here means a minority of listeners, not a reliable group-mean shift. The paper never reports how many listeners were significant at 550-600 ms.
- Is a first-demonstration `ahead` warranted at that effect size? Rule (c) allows `ahead` "at any accuracy", and no earlier EEG or MEG decoder of translation equivalents was found. That includes the 2021 review of cross-language brain decoding (Xu, Li and Li, Brain and Language 215:104922), whose Table 1 lists this paper as the only EEG study. So M03 `ahead` can stand. Two things must be added: the subject-level basis that rules.txt requires, and the later failed EEG attempt (finding 1).
- Earlier EEG/MEG cross-language or cross-modal word decoding: no earlier EEG/MEG cross-language decoder was found. Chan 2011 is a fair nearest cross-modal prior. Two non-invasive cross-modal priors that meet the review's own inclusion rule are missing (finding 3). An earlier item-level cross-language decoder (fMRI, reading) predates the group's fMRI study (finding 4).

## Findings

1. **major. The standing claim "no later figure" is wrong, and a later EEG test of the same idea failed.**
   - Text at fault: Verdict, "a task with no earlier or later EEG or MEG figure (Appendix)". M03 State of the art, "no study in the population, earlier or later, reports item-level cross-language decoding ... from scalp EEG or MEG ... so 0.511 (2015) stands alone on its task". verdict.json `standing.today: null`.
   - Evidence: Cho, J., Brennan, J. R. "Decoding of lexical items and grammatical features in EEG: A cross-linguistic study." Neuropsychologia 213, 109150 (2025), doi:10.1016/j.neuropsychologia.2025.109150. A first version appeared at CogSci 2024 as "Neural decoding of words and morphosyntactic features within and across languages". In 18 Korean-English bilinguals, EEG decoding of lexical items worked within language, but "decoding of lexical items and tense did not generalize between the two languages". Only grammatical number transferred. The words were written, not heard, so this is not a matched condition. It is still the closest later EEG attempt at item-level transfer across languages, and its null result bears directly on how robust the target's one-window 0.511 is.
   - Fix:
     - Add Cho and Brennan 2025 as [later].
     - Reword the Verdict to: "a task on which the only later EEG attempt, with written words, found no cross-language transfer of lexical items [n]".
     - Fill `standing.today` the same way.
     - Add one sentence in M03.
     - Trim elsewhere to stay under 7,000 characters, because the body is already at 6,993.

2. **major. The `ahead` verdict does not say what repetition supports it, and "significant" is not explained.**
   - Text at fault: M03, "The verdict is ahead under first demonstration: no earlier EEG or MEG decoder named a heard concept across languages at any accuracy (Appendix)". Claims section, "group significance counts listeners passing a 200-permutation test with a binomial test over 16 listeners".
   - Evidence: rules.txt says "ahead needs repetition across seeds/subjects/datasets ... state which." The group test is a binomial count with n = 16, p = 0.05. 3 significant listeners reach p = 0.043 and 4 reach p = 0.007 (evaluator's calc), before FDR. The paper reports neither per-listener accuracies nor the count in the 550-600 ms window (Methods, "Group level statistics were calculated based on the overlap of significant subjects ..."; Fig. 4B). The review's own wording ("weak signal") already points this way, but the verdict paragraph never states the repetition basis.
   - Fix: keep `ahead` under (c), and add: "Repetition is across 16 listeners, but the group test is a count of individually significant listeners, which three or four of 16 can satisfy<!--calc-->; how many passed at 550-600 ms is not reported, and the only later EEG attempt did not transfer (finding 1)." Move the binomial-threshold point into the claims bullet as well.

3. **minor. The usual-approach population leaves out two priors that meet the review's own inclusion rule.**
   - Text at fault: M03 Usual approach, "4 of 4 earlier non-invasive decoders ... 2 of 4 also test transfer of meaning to another input form at category level". Appendix, "Prior population: 4 unique studies (confirmed)".
   - Evidence:
     - Simanova, Hagoort, Oostenveld, van Gerven, "Modality-independent decoding of semantic information from the human brain," Cerebral Cortex 24:426-434, online 2012-10, doi:10.1093/cercor/bhs324. fMRI category decoding across spoken words, written words, pictures and sounds, with cross-modal generalization.
     - Akama, Murphy, Na, Shimizu et al., "Decoding semantics across fMRI sessions with different stimulus modalities," Frontiers in Neuroinformatics 6:24 (2012), doi:10.3389/fninf.2012.00024. Spoken, written and picture stimuli, cross-modal.
     - Both are non-invasive decoders of the meaning of heard words, so they fall inside the stated rule.
   - Fix: include both, which makes the prior population at least 6 and category-level transfer at least 4 of 6. Or narrow the rule explicitly to EEG/MEG for that count. The verdict does not change.

4. **minor. The credit for the design is attributed too narrowly.**
   - Text at fault: Verdict, "the design is the group's own fMRI design". M03, "1 of 4, the group's fMRI study, tests transfer between translation equivalents for single concepts".
   - Evidence: Buchweitz, Shinkareva, Mason, Mitchell, Just, "Identifying bilingual semantic neural representations across languages," Brain and Language 120:282-289 (2012), doi:10.1016/j.bandl.2011.09.003. It reports item-level cross-language decoding of concrete nouns (Portuguese-English, fMRI) at 0.68 and 0.72 against chance 0.5, as reported in Xu et al. 2021, Table 1. It is outside the heard-word rule because the words were written, but it is where train-on-one-language, test-on-the-translation started. The target does not cite it.
   - Fix: add one clause, "the train-on-one-language design dates from fMRI with written nouns [Buchweitz 2012] and was carried to heard words by the same group [3]", and cite it as prior.

5. **minor. The references contain process notes and padding.**
   - Text at fault: References 8-13 and the matching `references[].citation` entries in the row JSON, "Later; read for the cross-language topic table; outside this target's task."
   - Evidence: these are process notes ("read for", "topic table"), which writer_lessons bans in published text and JSON. The six works (lip reading, ECoG) are cited only in the Appendix sentence "Earlier reads of the topic table ...", which is itself a process note.
   - Fix: delete that Appendix sentence and references 8-13, or keep them only with a substantive note (for example, "cross-language transfer in lip reading; different signal").

6. **minor. The LipSound2 year is wrong.**
   - Text at fault: ref 9, "IEEE Transactions on Neural Networks and Learning Systems, 2022".
   - Evidence: the version of record is TNNLS 35(2):2772-2782, 2024 (online 2022).
   - Fix: "2024, 35(2), 2772-2782". This is moot if finding 5 removes the reference.

7. **minor. The authors' hedge is stated as a firm attribution.**
   - Text at fault: "The authors attribute the late windows (850-900 ms across languages) to the paradigm, such as subvocal rehearsal [1]".
   - Evidence: the Discussion says these windows "may reflect effects specific to our paradigm ... may have led to e.g., subvocal rehearsal".
   - Fix: "The authors suggest the late windows may reflect the paradigm, for example subvocal rehearsal [1]".

No other problems found:
- Format: English only. No pipeline words before the Appendix. Body is 6,993 characters (6,960 without comments). `short` has no slot codes. There is no M12 section, and the M12 note does not undo a conclusion. State-of-the-art cells are "–" except M03.
- DOIs: all checked against the publisher records (target, Chan 2011, Correia 2014, Simanova 2010, Suppes 1997, Silva 2024, Chen and Blanco-Elorrieta 2026, Makin 2020, Ma 2022, Zinonos 2023, Metzger 2023). The arXiv ids 2005.03846, 2112.04748, 2202.13084 and 2303.09455 match their titles.
- Chronology: prior and later labels are correct. Correia 2014 was online 2013-12-31, which is still prior.

Count: 7 findings (2 major, 5 minor).
