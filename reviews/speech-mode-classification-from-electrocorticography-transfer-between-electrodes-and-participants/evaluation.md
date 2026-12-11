Evaluator: a language model separate from the writer

Evaluation of `speech-mode-classification-from-electrocorticography-transfer-between-electrodes-and-participants.md` (target lirias-90c2-ecogmode, J. Neural Eng. 22(4):046033, online 2025-07). Date 2026-12-11.

Checks run: target text (§1-§5) against every number and quote in the review; Schippers et al. in both versions (medRxiv v1, pmc-10854295-falsepos; JNER 2025, pmc-12362870-falsepos / doi-10.1186-s12984-025-01689-7); Proix et al. 2022 (doi-10.1038-s41467-021-27725-3); de Borman et al. 2024 transfer section; Herff 2012 summary (oa-W2975100131 Sec. 3.3); Sharon & Murthy 2020 Sec. 4; scans of the other included earlier studies for tests on unseen participants; Crossref for all 10 DOIs plus Proix and Verwoert; arXiv for 2511.13739 and 2010.05497; the bioRxiv API for medRxiv versions of Schippers. Gate: check_review.py 0 FAIL, 1 WARN (9 papers read besides the target, budget 8); body 6,826 characters.

## Findings

**1. (major) The standing "level with the best" is not a matched comparison. It should be "no shared measure".**
Text at fault: Verdict sentence 1, "is level with, not above, the best earlier ECoG result, 91.68% mean (88.31 to 95.30%) over five subjects [2], whose unbalanced classes put chance near 68% against 33% here". The same claim appears in `verdict.json` `standing.at_publication` = "level with the best", in `short` ("Level with the best earlier ECoG result…"), in the M08 State of the art line ("so its 96.49% for one participant is level, not ahead"), and in the M08 table cell.
Evidence: the two numbers differ on every condition that decides a result.
- Statistic: one participant's maximum (P8, §3.2) against a five-subject mean.
- Stimuli: sentences or words (§2.3) against the seven sung syllables "Do"–"Ti" (Schippers, Methods).
- Class balance: classes balanced by undersampling (§2.5) against up to 210 rest epochs per task kept against at most 70 active epochs, with the imbalance kept on purpose (Schippers, Methods).
- Validation: 10-fold cross-validation against leave-one-out.
- Electrodes: clinical grids over the whole cortex against one high-density grid over the left SMC.
- Chance: 33% against about 68%.
The review's own `standing.basis` already says "neither is ahead on a matched condition". With a matched condition missing, "level" is not a finding. Also, a chance-corrected reading would not give parity: (91.68−68.34)/(100−68.34) ≈ 0.74 for the prior mean against (96.49−33.3)/(100−33.3) ≈ 0.95 for the target maximum. This is evaluator arithmetic, and it is not a valid comparison either, because it sets a maximum against a mean.
Fix: set `at_publication` to "no shared measure". `first of its kind` would also be defensible, for the five-mode output with reading. Rewrite Verdict sentence 1 along these lines: "No earlier study reports the target's task. The nearest, Schippers et al.'s three-way perception/production/rest classifier (91.68% mean over five subjects, leave-one-out, rest-dominated classes) [2], differs in stimuli, class balance, validation and statistic, so the target's best-participant 96.49% (three classes, balanced, chance 33%) [1] cannot be ranked against it; no later study reports either task." Update `short` so that it opens with the same point. Set the M08 State of the art cell to "–", or keep it with every condition named.

**2. (major) The prior is cited as the 2024 preprint, but two of its numbers come from the 2025 journal version, which is concurrent with the target.**
Text at fault: "91.68% mean for overt and 90.82% for mimed production" (M08 State of the art), and "chance near 68%" (Verdict). Notes s1 and s2 both point to `pmc-12362870-falsepos`, the JNER version.
Evidence:
- The JNER version (doi:10.1186/s12984-025-01689-7) was published 2025-08-19, one month after the target, so it is [concurrent]. It reports "90.82% (range 86.39 − 95.36%)" for mimed speech and "mean chance level 68.34% and 68.39%".
- The medRxiv preprint (doi:10.1101/2024.01.21.23300437) has only v1, dated 2024-01-22 (bioRxiv API). It reports "91.68% (range 88.31% - 95.30%) and 90.69% (range 87.34% - 95.07%)" and gives no chance level for the three-way classifier. Its only chance levels, 63.42% and 53.59%, belong to the eight-way syllable decoder.
- The quote stored in note s2 is the eight-class sentence ("theoretical chance level of 12.5%"). It does not contain 68.
The writer lessons say: "Standing at first public must use the numbers of the first public version, not a later revision."
Fix: use 90.69% for mimed speech from the preprint. Either drop the 68% chance, or replace it with an imbalance computed from the preprint's epoch counts (≤70 active and ≤210 rest per task) and mark it `<!--calc-->`. If the JNER figures are kept, cite the JNER version separately and label it [concurrent]. Repoint notes s1 and s2 to pmc-10854295-falsepos, and give s2 a quote that actually contains its number.

**3. (major) The M08 "ahead by design" call misses a prior the target cites: Proix et al. 2022 classified listening against overt against imagined speech from ECoG.**
Text at fault:
- M08 section: "None of the four joins a perception mode with covert production, and none has a reading class (Appendix). Verdict: ahead by design."
- Appendix: "perception and covert production in one classifier 0".
- Verdict: "the first classifier to put listening and reading in one decision with speaking, mouthing and imagining, which none of the 4 earlier mode classifiers among 40 earlier speech-state studies did".
Evidence:
- Proix, Delgado Saa, Christen, Martin, Pasley, Knight et al. published "Imagined speech can be decoded from low- and cross-frequency intracranial EEG features" in Nat. Commun. 13:48 on 2022-01-10 (doi:10.1038/s41467-021-27725-3; wiki doi-10.1038-s41467-021-27725-3 / pmc-8748882-lcf). It is prior work, cited by the target in §4.
- Its Fig. 2b caption reads: "Discrimination among tasks (listening vs overt vs imagined) using classification with power features for study 1 … A linear discriminant analysis classifier was trained using 5-fold cross-validation." Its Results add: "The power spectrum differences between overt and imagined speech were sufficiently reliable to accurately classify which task the participants were engaged in."
- This is the target's sentence-paradigm class set (speaking, listening, imagining) with the same classifier family. The Appendix excluded it as "imagined content decoding", but the inclusion rule admits any classifier "whose output is … a choice among speech modes".
- Schippers' mimed three-way classifier also puts perception in one decision with silent articulation (mouthing). So "none joins a perception mode with covert production" is false if covert includes mimed, and ambiguous otherwise.
- After these corrections, the only design element without a prior is reading as a class, together with all five modes in one cohort.
Fix:
- Include Proix 2022 in the population: mode discrimination becomes 5 of 41 earlier studies, 4 of 33 with source text; the usual design becomes 29 of 33. Name it as a deciding prior and read it at Fig. 2b.
- Delete "perception and covert production in one classifier 0" and the sentence "None of the four joins…".
- Narrow the claim to what is new. For example: "Earlier classifiers already separated listening, overt and imagined speech from ECoG [Proix 2022], and perception, production and rest [Schippers 2024]; the target adds reading as a class and puts mouthing and imagining in the same cohort-wide class set (Appendix)."
- Then decide explicitly whether adding a reading class is a design change that earns `ahead`. If the writer judges it is not, the verdict becomes `standard`. Update `short` ("first to mix listening and reading with mouthing and imagining"), the slots M08 note, and Verdict sentence 2 to match.

**4. (minor) "One decision with speaking, mouthing and imagining" assumes that some participant had all five modes.**
Text at fault: Verdict sentence 2 and the slots M08 choice "Up to six speech-mode classes".
Evidence: §2.3 says "Not all speech modes were collected for each participant (see Supplementary Table 1)". The main text never reports a classifier that holds all five modes plus silence. "Six" is the review's own inference from five modes plus silence, and the M08 table cell has no `<!--calc-->`.
Fix: either confirm from Supplementary Table 1 that at least one word-paradigm dataset holds all five modes, or write "five modes across the cohort, at most N per participant". Ask the authors in Questions which datasets contain all five modes.

**5. (minor) M03 credits single-electrode cross-participant transfer to the target, although the same group did it in 2024. The count of three earlier unseen-participant tests holds.**
Text at fault: "The paper adds per-electrode models borrowed from another participant's best electrode within 2 cm (§2.6)…"
Evidence: de Borman et al. 2024, section "Transfer between subjects", says: "the single-electrode accuracies in transfers between subjects … We first trained the imagined speech detector on one subject and tested it on another subject (Fig. 7a)." Subjects were grouped by electrode region. The target's new element is the 2 cm neighbour rule with hemisphere mirroring, not single-electrode transfer between participants.
On the count: I checked the other included earlier studies for tests on unseen participants. Dash et al. 2020 (NeuroVAD) states "we focused this work on subject-dependent prediction". MindGPT 2024, AJILE12 behavioural-state decoding 2024, IAD-DTW 2024 and Ko et al. 2024 (imagined speech state classification) report within-participant results only. Kamavuako 2018 and Verwoert 2024 are per participant. I found no fourth earlier test, so "3 of 32" stands. Including Proix (finding 3) changes the within-participant count to 30 of 33.
Fix: "…extends the group's earlier single-electrode subject-to-subject transfer [3] with a 2 cm neighbour rule and hemisphere mirroring (§2.6)…".

**6. (minor) Both State of the art table cells name results on a different task and condition, where the rule calls for "–".**
Text at fault:
- M03 cell: "EEG, held-out subject: AUC 0.801 with 10% calibration [12] [concurrent]". This is scalp EEG, binary imagined speech against idle, with calibration. The target's task is ECoG, four-class mode transfer.
- M08 cell: "HD-ECoG, five subjects: 91.68% mean [2]". This is a three-way task with unbalanced classes (finding 1).
Fix: set both cells to "–". If an ECoG reference point is wanted in the M03 prose, use de Borman et al. 2024's cross-subject single-electrode detection [3], with its conditions stated.

**7. (minor) The wording on transfer overstates one point and leaves out an internal inconsistency.**
Text at fault:
- Verdict: "the only source-blind model fell below chance for some participants (§3.4)".
- M03: "so its parity with no transfer (p = 0.2345) uses target labels".
Evidence:
- "Full transfer" of binary classifiers (Fig. 6b) also does not pick its source from target accuracy as described, and §3.4 does not say how its source participant was chosen. "The only source-blind model" is therefore not supported.
- §4 says full multiclass transfer "did not yield satisfying results although performance remained above chance level". §3.4 says the leave-one-subject-out model was "in some cases even performing below chance level". This contradiction is a paper-side finding the review can add.
- Mixed transfer chooses sources "based on the accuracy on the training data of the target subject". That is calibration with labelled target training data, not selection on test data, and it is the same kind of calibration the review accepts in Ko et al.'s 10% calibration.
Fix:
- Verdict: "…and the leave-one-subject-out model, which uses no target data, fell below chance for some participants (§3.4)".
- M03: "…so its parity with no transfer requires labelled target training data, i.e. calibration".
- Add to "Where the claims outrun the evidence": the §4 statement "above chance level" against the §3.4 "below chance level".

**8. (minor) The headline compares datasets with different class counts.**
Text at fault: "the headline 96.49% [1] is the best participant of 34 datasets".
Evidence: the 96.49% is a three-class result (speaking, listening, silence; §3.2). §2.3 says three sentence-paradigm participants "could not imagine speaking", so for them "only speaking and listening trials were included". Datasets therefore ran with 3 to 6 classes, and a maximum taken across them mixes class counts. The paper's normalized accuracy (§2.5) is the measure meant for this.
Fix: "…the best of 34 datasets, from a three-class dataset (datasets have 3 to 6 classes, §2.3)". Or quote the normalized accuracy instead. Add a question to the authors on whether P8 had imagining trials.

**9. (minor) Reading against listening may be separating visual from auditory input rather than speech modes. This bears directly on the one remaining new class.**
Text at fault: none; this point is absent. The "Where the claims outrun" section raises the timing of silence but not stimulus modality.
Evidence: §2.4 defines reading and listening trials as "1s-windows taken directly after the apparition of the cue for the instruction modes". A reading trial is a word on screen and a listening trial is audio through headphones, so they can be separated by sensory cortex alone. The STG (auditory cortex) was the best region (§3.1).
Fix: add one bullet saying that reading against listening confounds speech mode with stimulus modality, and that a control is needed, for example listening against a non-speech sound, or reading against a non-word visual stimulus. If M08 stays `ahead` on the reading class, state this caveat in the M08 section.

**10. (minor) The Verwoert et al. journal issue is wrong.**
Text at fault: Reference 4, "published in Cell Reports 44(7):116241, 2025". The same string is in the .bib and in refs.json.
Evidence: Crossref doi:10.1016/j.celrep.2025.116241 gives Cell Reports volume 44, issue 9, article 116241, September 2025.
Fix: change "44(7)" to "44(9)" in refs.json, then rebuild the .md and .bib.

Other checks passed:
- All quoted target passages match the text: 96.49% (P8), 88.89%, 60.91% with chance 25% and 23 participants, 243 of 732 electrodes, 739 in the Fig. 4 caption, p = 0.2345, "did not yield satisfying results", "is feasible", "usually only take two outcomes", the 2 cm radius, undersampling, the block design, silence defined as the window before listening, the right-hemisphere statement and "speculative".
- Prior numbers match their sources: Kamavuako 95.14%, Herff 61% (thesis Sec. 3.3), the Moses quote, the Verwoert right-hemisphere quote, and Sharon's leave-one-subject-out evaluation.
- Chronology labels are right: Kwon (2025-09) and Ko (arXiv v1 2025-11-11) are [concurrent]; Verwoert (bioRxiv 2024-12-03) is prior.
- All other DOIs and arXiv ids match their titles, venues and years.
- Format: English only, no pipeline vocabulary before the Appendix, `short` free of slot codes, no M12 section, body within 2,500-7,000 characters.

Count: 10 findings (3 major, 7 minor).
