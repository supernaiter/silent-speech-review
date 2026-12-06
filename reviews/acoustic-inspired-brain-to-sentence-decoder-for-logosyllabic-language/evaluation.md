# Evaluator: a language model separate from the writer

Review: "Acoustic inspired brain-to-sentence decoder for logosyllabic language" (bioRxiv 10.1101/2023.11.05.562313, first public 2023-11; Cyborg and Bionic Systems 6, 0257, 2025, doi:10.34133/cbsystems.0257). Date of evaluation: 2026-12-06.

Checked against the target's text in both versions (bioRxiv version posted 2024-03-26 and the journal version), the source passages of the named comparators (Makin 2020, Brain2Char, Moses 2019, Moses 2021, Metzger 2022, Liu 2023, Zhang 2024, Qian 2025, Yuan 2026, Komeiji 2024), the four topic tables, and the published reviews of the comparators.

Summary: 17 findings: 3 high, 7 medium, 7 low. The reused M06 and M07 tables are append-only on top of origin/main: published keys, candidates and the existing read entries are unchanged, and only new entries and target-specific keys are added. Most numbers, DOIs and quotes check out. Metzger 2022 is the spelling paper ("Generalizable spelling...", Nat Commun 2022), which rescores sentences with DistilGPT-2. Brain2Char's 15-point gain, the target's 38.48–52.75% tone values, Qian's 69.1% and 73.1%, Yuan's 14.71% and Zhang's 32% and 58% all appear as stated in their sources. The problems are in the M12 verdict, one false statement about the target's citations, two misclassified priors, and conditions missing from three comparisons.

---

## 1. High: the target cites 6 of the 7 priors, not 4

- **Location:** Appendix, population paragraph ("The target cites 4 of the 7 priors, not [4], [10] or [8]"). The same claim is in the M02 topic table's target-reference note.
- **Evidence:** Both versions cite Moses 2021 and Metzger 2022. bioRxiv reference 13 is "Moses, D. A. et al. Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria. N Engl J Med 385, 217-227 (2021)". bioRxiv reference 6 is "Metzger, S. L. et al. Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis." The journal reference list carries both titles. Brain2Char is the only one of the 7 priors that the target does not cite.
- **Fix:** Write "The target cites 6 of the 7 priors; it does not cite [4]." Correct the table note in the same way.

## 2. High: the M12 verdict rests on test-time segmentation that the paper does not state

- **Location:** Verdict, sentence 3 ("test syllables are cut at annotated pronunciation boundaries (Methods §Preprocessing)"); M12 section; M12 table row.
- **Evidence:**
  - The Methods sentence never mentions test data or pronunciation boundaries: "Neural signals were segmented according to task annotations, aligning them with the pronunciation process of individual characters."
  - Audio boundary labelling is explicitly tied to training: "For training the syllable component prediction models, the start and end points of each character's pronunciation are labeled."
  - The evaluation task is cue-paced, so "task annotations" could just as well mean the cue timing: "Each character was allotted a reading time of 1.5 to 2 s, with a preparatory period of 0.3 to 0.5 s before reading each character."
  - The reading with audio anchoring is plausible because of "including a 100-ms pre-acoustic period", but it remains a reading of the text, not a statement in it.
  - The review contradicts itself. The Verdict states the segmentation as fact, while "Questions for the authors" asks "How were test syllables segmented?" and the open items say the paper does not state it.
  - The rules forbid resting a verdict on a protocol detail the paper does not state.
- **Fix:** Use `not_reported` for the test-time segmentation, with the question kept. Alternatively, keep the audio-anchored reading and mark it "(inference)" with the 100-ms pre-acoustic quote as its basis, and do not call `behind` on it. Rewrite Verdict sentence 3 to match.

## 3. High: the insertion/deletion argument and the M12 yardstick confuse the timing source with the paced task

- **Location:** M12 section ("With one segment per character, decoder and LM receive the true character count, so insertions and deletions cannot occur"); M12 Usual approach (Metzger 2022 listed as "neural detection"); "What the field needs next", M12 item.
- **Evidence:**
  - **Metzger 2022 uses the same paced, one-window-per-unit structure.** It is a prior, and its units are cue-paced fixed windows, not detected ones. Only the start of the sentence is detected neurally. Its text says: "Once an attempt to speak was detected, the paced spelling procedure began". The signals are "parceled into 2.5-s non-overlapping time windows", one per letter. The published review of Metzger 2022 also records "2.5 s per letter".
  - **The review's state-of-the-art work shares the property.** Yuan 2026 states: "For sentence-level speech, each character was allocated 3 seconds ... We segmented these with a 2-second window".
  - **The closest Mandarin works use audio-derived onsets, like the target.** Qian 2025 says: "Instead, speech onset was identified using the audio signal." Zhang 2024 reports accuracy "with both manually aligned and automatedly aligned onsets".
  - **The count comes from the task, not from audio.** The true character count follows from paced character-by-character reading. The review's own recommendation ("decode from cue-locked ... segments") would pass on the same count.
  - **The counts change.** As defined, "6 of 7 without unit-level audio boundaries" mixes two questions. Moving Metzger 2022 into a paced-window class changes the counts, and finding 4 changes them again.
- **Fix:** Separate the two issues.
  - **Timing source** (audio onset versus cue or neural detection): the target's audio-anchored reading, if kept as inference, matches Qian 2025 [later] and Zhang 2024 [concurrent].
  - **Length leakage** (one window per unit): this is a property of the paced task (M04/M12). It is shared with Metzger 2022 (prior) and Yuan 2026 [later], so it cannot by itself put the target behind those works.
  - **Next step:** change the M12 recommendation to continuous sentence reading with alignment-free decoding, or a CER that counts insertions and deletions under unpaced reading.
  - **Verdict:** recompute the M12 counts and verdict under the corrected classes.

## 4. Medium: Moses 2019 can be classified, and there are 4 overt-speech priors, not 3

- **Location:** Verdict ("6 of the 7 priors, all 3 overt-speech ones included"); M12 section; M12 row; Appendix M12 ("not classified 1"); the M12 behind basis.
- **Evidence:** The population's own label for Moses 2019 is "ECoG, overt, closed utterance sets". Its text gives the segmentation: "We used these high gamma signals to perform real-time speech event detection, predicting which time segments of the neural activity occurred during question perception ... or answer production". The published review of Moses 2019 describes its decoder as "neural speech-event detection plus phone-HMM Viterbi utterance scoring". So none of the 7 priors uses unit-level audio boundaries, and 4 of them (Herff 2015, Moses 2019, Makin 2020, Brain2Char) are overt.
- **Fix:** Classify Moses 2019 as neural detection. Change "all 3 overt-speech ones" to "all 4 overt-speech ones". Update the counts in the text, the table cell, slots (n and matched) and the Appendix, together with finding 3.

## 5. Medium: a prior intracranial sentence decoder with acoustic training targets is missing from the population

- **Location:** Appendix population ("7 studies"); M02 Usual approach ("2 add audio-derived targets"); M02, M07 and M12 counts.
- **Evidence:** Komeiji et al. 2022, "Transformer-based estimation of spoken sentences using electrocorticography" (ICASSP 2022, pp. 1311–1315, doi:10.1109/ICASSP43922.2022.9747443), was first public in 2022-05, before the window cut-off. The wiki holds the authors' 2024 follow-up (Sci Rep, doi:10.1038/s41598-024-62230-9), which describes it as follows: "Komeiji et al. 20 demonstrated the efficacy of the Transformer using overt speech with eight participants". It also reports that the 2022 work "revealed that the MFCCs used for training do not have to strictly synchronize with ECoG signals". This is an overt-speech ECoG sentence decoder with MFCC training targets, covering eight participants. Including it makes the population 8, with acoustic training targets in 3 of 8. The M02 verdict (`standard`) does not change, but the counts and the claim of a "7 prior" population do.
- **Fix:** Add Komeiji 2022 as a prior, labelled as known from the 2024 paper's account of it, and classify it for M02, M07 and M12. Alternatively, name it in the Appendix as a prior that falls outside the 7 classified studies, with its design, and say why it is not counted.

## 6. Medium: "each has a precedent" does not hold for M07 under the review's own setting

- **Location:** Verdict, sentence 1 ("each has a precedent, so all three are standard"); M07 section.
- **Evidence:** The Appendix M07 tally gives "sub-word or pinyin LM 0" among the 7 intracranial priors. The only prior precedent in the M07 section is neural-LM rescoring (Metzger 2022), and that covers only the final LLM stage. The pinyin-to-character stage has an any-signal precedent that the review already cites under M06: CSSMCM, where "video, pinyin, and tone sequence work together to predict the Chinese character sequence". The review uses an any-signal boundary for M06 and an intracranial boundary for M07. The narrower boundary is justified in the Appendix, but the precedent claim in the Verdict then needs the any-signal work named under M07.
- **Fix:** In M07, name CSSMCM [5] as the precedent for decoding through pinyin before characters, outside the intracranial population. Alternatively, base `standard` on the rule's second branch, "difference not supported well enough to call" (no 5-gram or LLM ablation), and drop "each has a precedent" for M07.

## 7. Medium: M06 omits the concurrent intracranial work with the same divide-and-conquer design

- **Location:** M06 Usual approach ("none is intracranial ... The paper follows the cascade design"); Appendix M06 [concurrent] list.
- **Evidence:** Liu 2023 (Sci Adv, June 2023, [concurrent]; bioRxiv reference 28 of the target) decodes tone and base syllable in separate streams from ECoG: "we used the sequential and parallel CNN-LSTM networks to decode the tones and syllables separately". The appended M06 table lists Lu 2023 (Nat Commun 2023; bioRxiv reference 21 of the target) as [concurrent], but the Appendix list omits it. The verdict is unaffected, but readers should learn that the intracranial form of the design appeared concurrently and is cited by the target.
- **Fix:** Add one clause to M06: "[concurrent] Liu 2023 [14], cited by the paper, decodes tone and base syllable in separate ECoG streams." Add Lu 2023 to the Appendix [concurrent] list.

## 8. Medium: the M06 state-of-the-art gap omits the largest difference in conditions

- **Location:** M06 State of the art and the sentence that follows it ("Arrays and participants differ, so the gap of at least 16.35 points ... is not like for like").
- **Evidence:**
  - **Training data:** Qian 2025 collected about 9 hours of data, with "130 syllables were read 60 times each (days 3 to 7), and 264 syllables were read 30 times each (days 8 to 11)". The target used "3 to 5 trials per syllable".
  - **Evaluation:** Qian uses 10-fold cross-validation. The target uses an 80/20 split over 20 seeds.
  - The 16.35-point arithmetic is correct.
- **Fix:** Add "30–60 against 3–5 repetitions per syllable" and the two evaluation protocols to the conditions.

## 9. Medium: the Zhang 2024 contrast describes the 32% model inaccurately

- **Location:** M06, sentence on [7] ("a monosyllable-trained tone decoder at 32% on tonal sentences against 58% when trained on sentences; the paper trains on single syllables").
- **Evidence:**
  - **What the 32% model is:** Liu et al.'s published decoder, trained on eight syllables. Zhang's Methods: "generate the syllable label based on manually aligned neural activity when participants produce eight syllables "ma (tone1), ma (tone2), ma (tone3), ma (tone4), mi (tone1), mi (tone2), mi (tone3), mi (tone4)"".
  - **What the 58% model is:** Zhang's framework uses sentence context. Its decoder is not merely trained on sentences.
  - **The target's setting differs on both sides of the contrast:**
    - The target trains on 407 syllables embedded in a carrier sentence: "each character was embedded within a carrier sentence".
    - It is tested on paced character-by-character reading, which is closer to citation-form tones than Zhang's natural sentences.
  - The implied penalty for the target is therefore not like for like.
- **Fix:** Say "a decoder trained on eight monosyllables [14] fell to 32% on natural tonal sentences, against 58% for a context-using decoder". Add that the paper's paced reading limits how far this transfers (inference).

## 10. Medium: the target's best character accuracy is described with the wrong base

- **Location:** M07, paragraph after State of the art ("averages 66.62% character accuracy ... over all 407 syllables with an open-domain corpus").
- **Evidence:** 66.62% is the mean over the 100 evaluation sentences: "the average accuracies for the 4 participants were 66.62%, 51.37%, 46.34%, and 47.56%". The test set is "100 test samples" of 2 to more than 10 characters. The 407 syllables are the training inventory, not the test base.
- **Fix:** Write "averages 66.62% character accuracy over 100 test sentences of 2 to more than 10 characters (participant 1)".

## 11. Medium: the NAR evidence differs between versions, and the authors' control and caveat are not credited

- **Location:** M02 section ("NAR models 'surpassed those of models trained without NAR' (Fig. 3I), but no sentence result without NAR is given").
- **Evidence:**
  - **The Fig. 3I control differs between versions.** In bioRxiv, Fig. 3i is "compared with scenarios where acoustic-phonetic feature labels were shuffled (Shuffled)". In the journal, Fig. 3I is "compared to scenarios without neural-audio regularization (CNN), as well as with EEGNet, SVM".
  - **The journal adds sentence-level baselines.** Fig. 1F gives "Decoding accuracy ... of all evaluating samples compared with EEGNet and SVM model". This partly answers the sentence-level question, though it is not a NAR-only ablation.
  - **An author caveat is missing.** The Discussion says that NAR depends on speech audio and proposes a remedy: "While the NAR (neural-acoustic representation) module currently uses formant features from speech recordings, it could be extended by substituting participant-specific recordings with synthetic speech generated via text-to-speech (TTS) systems". This is the main limit of M02 for silent and attempted speech, and the review does not report it.
- **Fix:**
  - State which control each version uses.
  - Credit the element-level ablation and the journal's sentence-level baselines.
  - Keep "no sentence-level NAR-only ablation".
  - Report the authors' TTS caveat (Discussion) in M02. To stay under the length cap, drop the method walkthrough in the M07 Usual approach (the sentence beginning "The paper scores 84 initial-tone units").

## 12. Low: the version note overstates what the journal adds

- **Location:** "Where the claims outrun the evidence", last bullet ("adds baselines and 5-fold CV"); component_review fixed_version ("adds EEGNet and SVM baselines").
- **Evidence:** The bioRxiv version posted 2024-03-26 already has the SVM element baseline: "we adopted support vector machine (SVM) classifiers as baseline performance for syllable elements prediction". The journal adds EEGNet, the sentence-level baseline comparison in Fig. 1F, the 5-fold cross-validation (Fig. S3) and the audio-contamination check (Fig. S2).
- **Fix:** Write "adds EEGNet and sentence-level baselines, 5-fold CV and an audio-contamination check".

## 13. Low: the published slots file contains a banned process word

- **Location:** slots, matched_tier of M01, M03, M04, M05, M08, M09, M10, M11 and M13.
- **Evidence:** The label reads "slot-filled (not ...)" followed by a word on the banned list.
- **Fix:** Use "slot-filled" alone, or "slot-filled, no topic table".

## 14. Low: the year of Brain2Char is inconsistent

- **Location:** M02 State of the art ("Brain2Char (2019)"); M02 table cell "(2019)"; References entry 4 (2020, arXiv 1909.01401).
- **Evidence:** The text and table give 2019, the first public year, while the References give 2020. The rule is one year across text, table and References.
- **Fix:** Use one convention, for example "Brain2Char (arXiv 2019; J Neural Eng 2020)", or 2020 throughout.

## 15. Low: "remains the best-documented case" implies a check of later work that the review does not show

- **Location:** M02 State of the art.
- **Evidence:** The state-of-the-art line must include later work. Later ECoG decoders keep MFCC training targets. For example, Komeiji 2024 [later] states "In this study, we applied MFCC to train our models using ECoG signals during covert speech." The state-of-the-art line names no later ablation.
- **Fix:** Drop "remains", or name the latest such ablation with its condition.

## 16. Low: Appendix population counts mix units

- **Location:** Appendix, population paragraph.
- **Evidence:** The paragraph gives "618 unique studies pattern match". The decisions then add up to 906 entries (17 + 365 + 1 + 9 + 102 + 408 + 4). These count entries, not studies, and the two bases are not labelled.
- **Fix:** Label the decisions as entries (906, including versions) or give study-level decision counts.

## 17. Low: locators, the M12 state-of-the-art cell and one supporting quote

- **Location:** M02 ("Methods §NAR"); M12 ("(Methods; Fig. 4E)"); M12 table cell; the claim-table quote for Moses 2021.
- **Evidence:**
  - **Section name:** No section is called "NAR" in either version. The bioRxiv section is "Tone and final cluster prediction model", and the journal one is "Syllable element prediction model".
  - **Figure locator:** Fig. 4E (journal) shows the articulation periods of one syllable, not the segmentation rule.
  - **Table cell:** The M12 state-of-the-art cell gives a design ("fixed 2-s cue windows") and no result with its condition.
  - **Truncated quote:** The quote supporting "WER 60.5% without and 25.6% with the LM" is cut before 60.5. The full sentence reads "...was 60.5% (95% confidence interval [CI], 51.4 to 67.6) without language modeling and 25.6% (95% CI, 17.1 to 37.1) with language modeling".
- **Fix:**
  - Correct the two locators.
  - Give a result in the cell, for example "[9] (2026): best CER 14.71%, fixed cue windows".
  - Use the full Moses sentence as the quote.

---

## Checks that passed

- **Window:** The target was first public in 2023-11 on bioRxiv. Prior means before 2023-05; [concurrent] means 2023-05 to 2024-05.
- **Window labels:**
  - Willett 2023 (bioRxiv 2023-01) is correctly prior.
  - Metzger 2023 (Nature, 2023-08), Liu 2023 (2023-06), Wu 2023 (2023-11) and Zhang 2024 (bioRxiv 2024-03) are correctly [concurrent].
  - Qian 2025 and Yuan 2026 are correctly [later].
- **Exclusions:** Anumanchipalli 2019 (synthesis only), Duraivel 2023 (nonword phoneme sequences) and Wilson 2020 (isolated units) are excluded correctly.
- **Values and quotes verified in source:**
  - Makin 2020: the MFCC auxiliary loss is discarded at test.
  - Brain2Char: "MFCC + AKT achieving a 15% absolute improvement in P2".
  - Metzger 2022: DistilGPT-2 rescoring over a 1152-word vocabulary.
  - Qian 2025: 69.1% tone (chance 25%), and 73.1% character accuracy with a 3-gram trained on the task sentences against 61.5% without it.
  - Yuan 2026: best CER 14.71% on test sentences built from 22 or 66 toneless syllables.
  - Target: tone 50.60, 52.75, 41.19 and 38.48%; mean character accuracy 66.62%; median 71.00% for participant 1.
  - Target quotes: the CLUECorpus2020 20% versus "encyclopedia-style question–answer dialogues" inconsistency, and the bioRxiv priority claim dropped in the journal.
- **DOIs and bibliographic data:** All DOIs in the References resolve to the stated works. Qian 2025's author list matches the article. The target's 16 (bioRxiv) and 14 (journal) author counts are correct.
- **Consistency:** The M06 verdict and usual approach match the published review of Liu 2023 ("Tone-only classification, of 5 prior", `standard`).
- **Published tables:** The reused M06 and M07 tables are append-only: published keys, candidate decisions and the earlier read entries are unchanged.
- **Scan of the writer's own fields:** Apart from finding 13, no listed banned or process wording, CJK characters or tooling model names appear in the writer's text or JSON fields.
- **Length:** The body is 6,948 characters by the stated method. Fixes 2–11 add text, so trims are needed, for example the M07 method walkthrough.
