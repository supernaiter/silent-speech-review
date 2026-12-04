# Evaluator: a language model separate from the writer

Review: meg-sensor-selection-for-neural-speech-decoding (Dash, Wisler, Ferrari, Davenport, Maldjian, Wang; IEEE Access 8:182320-182337, 2020; doi:10.1109/ACCESS.2020.3028831).
Date: 2026-12-04. Inputs checked: review .md, draft.md, slots.json, verdict.json, extra.json, plan.json, refs.json, notes.json, claims.md, both audits, row.json; the target text (pmc-7668411-megsel) and the source text of every named paper at the cited passage; Crossref for all 12 DOIs; published topic tables under silent-speech-review/components/M05.
Gate re-run: check_review.py 0 FAIL, 1 WARN (10 papers read besides the target; budget 8); body 6,998 characters.

Summary: 3 high, 7 medium, 8 low (18 findings).

Checks with no finding:
- Dating. Target: Crossref created 2020-10-06, IEEE Access early access; no preprint in the wiki. Concurrent window 2020-04 to 2021-04 is correct. Frontiers phrase paper (doi:10.3389/fnins.2020.00290): received 2019-08-11, accepted 2020-03-13, published 2020-04-07, so it is [concurrent] (at the window edge); no preprint version in the wiki. NeuroVAD (doi:10.3390/s20082248): received 2020-03-19, accepted 2020-04-14, [concurrent]. [12] carries [concurrent] in the text and References. No concurrent or later work is counted as prior.
- Target numbers: 45.46% and 76.62% (all 196 sensors), 54.34% and 81.67% (nine sensors), 57.92% and 82.08% (autoencoder, ±SE), maxima at 30 and 32 sensors, p = 0.001 and 0.03, 1,176 features, 240 training trials, 12 test trials per phrase per fold, 20% theoretical chance: all match the source (§III-B, §III-E, §IV-B, §IV-D). Derived values 8.88 and 5.05 points, 19.5% and 6.6% relative, are correct and marked (inference). "Fewer features, not placement" is marked (inference) in both places.
- Quotes: the abstract "provided higher decoding accuracy compared to using all channels" and §III "not significantly lower" are exact. The OPM caveat is the authors' own (§V-D: "the reproduction of these results with OPM sensors is necessary"; also §V-A). The test-retest caveat is the authors' own (§V-D). Both are credited to the authors.
- Kellis 2010 (13.5 ± 5.2 points, one patient), Sridhar 2010 (80.6% vs 79.6%, 5 of 11), Deng 2014 (subset search with a basic model), Wang 2015 (re-test on MOCHA-TIMIT), Salari 2019 (selection on the training set of each fold), Martin 2017 (inner-loop selection), Rekrut 2025 (50% of 64 channels): quotes are in the sources.
- SOTA M05: Alba Diaz et al. 2026: 7.4 ± 4.6 sensors, 85.8% vs 62.1% with all 203, binary yes/no, seven participants, chronological 70/30 hold-out. The values are verified, and the review draws no gap ("Tasks and chance differ").
- DOIs: all 12 resolve. Crossref title and authors match for every DOI that Crossref indexes. The EPFL thesis DOI resolves through doi.org to infoscience.
- No CJK characters in any work file. No banned phrase in the review body except finding 8.

---

## 1. High: an MEG study is in the prior population, so "none is MEG" and "the MEG claim holds" are wrong

- Location: Verdict sentence 2; M05 Usual approach ("none is MEG"); Appendix ("0 MEG"); slots.json M05 `field` ("none MEG"); verdict.json `position`; row.json `expert_take_long`; extra.json `prior_meg: 0`; M05 audit `target_time_population` (pmc-25146-brainwave labelled `signal: "EEG"`).
- Evidence: Suppes, Lu, Han 1997 (pmc-25146-brainwave), which the audit includes as a prior, recorded 148-sensor MEG at the same time as EEG for subjects S1-S5. Their step list has "7. Select best EEG and MEG sensors." The paper states: "we compared recognition rates for the best EEG and MEG sensors for each subject (S1-S5) and condition ... the best MEG sensor was only 49 percent correct (S2, Internal speech, E/O)" (Results, "MEG Data"). This is per-subject best-sensor selection on MEG for internal speech. The target's own claim, "To our knowledge, this is the first MEG sensor selection for neural speech decoding work" (§VI), is untested in the review.
- Fix: relabel Suppes 1997 as EEG + MEG and set the prior MEG count to 1. Replace "so the MEG claim holds" with a sentence saying that best-single-sensor selection on MEG for internal-speech word recognition dates to 1997 [Suppes], while multi-sensor wrapper selection on MEG is new against the Appendix population. Cite Suppes. Update slots M05 `field`, verdict.json, row.json and extra.json to match.

## 2. High: the 2026 study selects inside the training set, and the review says the opposite

- Location: M12 State of the art ("the 2026 MEG study selects on hold-out accuracy [5] ... leave the gap open"); slots.json M12 `sota` ("Still selected on hold-out scores"); M12 audit and extra.json `state_of_the_art.unit` ("selection scored on hold-out accuracy"); notes s1b.
- Evidence: Alba Diaz et al. 2026, §2.6.1, the sentence immediately before the quoted one: "The algorithm was run separately for each participant, speech segment, and classifier using only the training set. Beginning with an empty set, it iteratively adds the single gradiometer that maximizes hold-out accuracy ..." §2.5 adds: "This approach preserves the temporal structure of the MEG data, avoids data leakage". The notes quote s1b leaves out the "using only the training set" clause. As the authors describe it, the "hold-out" inside selection is an internal split of the training set.
- Fix: quote both sentences. Report that the authors say selection uses only the training set, and that their 70/30 test block is chronological. Do not say the gap is left open. If the reviewer still doubts the split, put it as a question with "(inference)". Revise the slots M12 `sota` (for example: "selection inside the training set, chronological 30% test [@alba2026optimal] [later]") and the audit `state_of_the_art`.

## 3. High: the concurrent 93.24% comparison crosses protocols and leaves out the same paper's like-for-like result

- Location: "Where the claims outrun the evidence", bullet 3 ("so the 45.46% baseline reflects RMS features with an SVM, not the full array").
- Evidence: in the concurrent Frontiers paper [12], a shallow ANN on the same 1,176-dimensional RMS features from the same 196 gradiometers reached 80.83 ± 3.00% for imagination ("With the shallow ANN (the baseline approach) ... imagination stage (80.83 ± 3.00%)", Results). So the features are not what holds the target at 45.46%. The 93.24% SST-CNN figure used scalogram images, threefold data augmentation by 100 and 200 ms shifts, a 70/15/15 split, eight subjects, and a stated chance level of 30%. The target used 5-fold CV, seven subjects and 20% chance. The two are not like-for-like, and the sentence states its conclusion as fact without "(inference)".
- Fix: compare with the ANN on identical RMS features first (80.83% vs 45.46%, [concurrent], different split and cohort), then give the CNN figure with its conditions. State the conclusion as "(inference)": the gap points to the SVM and evaluation protocol, not to the features or the full array. Keep [concurrent] on both values.

## 4. Medium: the population misses two in-wiki priors already classified in a published table

- Location: Appendix population (16 prior; 11 ECoG, 5 EEG); M05 Usual approach counts; slots M05; extra.json `design_counts_prior`.
- Evidence: (a) Torres-García, Reyes-García, Villaseñor-Pineda 2012, "Toward a silent speech interface based on unspoken speech" (wiki doi-10.5220-0003769603700373). It decodes imagined words from 4 of 14 Emotiv channels (F7, FC5, T7, P7) chosen by the Geschwind-Wernicke model. That is an a-priori anatomical subset, first public 2012. (b) The CVC-vowel speech-imagery EEG study (doi:10.1007/s11571-019-09558-5, wiki pmc-6974026-vowelcvc; Crossref online 2019-10-04). "The frontal and temporal lobe electrodes were analyzed exclusively", which is prior. The published topic table components/M05/imagined-speech-eeg-a-priori-electrode-subset.json already lists (b) as an included a-priori subset and names (a) in its usual_approach note. The brief says published tables are reused append-only. With both added, the population is 18 prior (7 EEG), anatomical subsets go from 4 to 6, and the usual approach is data-driven filter 7 against anatomical 6, a near tie that the text should state.
- Fix: add both studies, recount, and state the narrow margin, or a near tie, in M05 Usual approach. Reference the published table. Torres-García et al. 2016 (fuzzy multi-objective channel selection) is not a wiki paper; that is confirmed. It therefore stays an open item for the wiki, worded as in finding 8.

## 5. Medium: Kern 2019 does not keep selection inside training data, so the "behind" rule is met more narrowly than stated

- Location: M12 closing sentence ("at least three earlier studies, four named above, keep selection inside training data"); M12 State of the art ("or no preselection [11]").
- Evidence: Kern et al. 2019 avoid preselection: "the preselection of significant channels from the single-electrode-based decoding would bear the risk of overfitting and exaggerated results" (Results). Their multivariate decoder uses no selected subset, so they keep no selection inside training data. Of the rest: the Yoshimura 2016 quote covers nested CV for VBMEG hyper-parameters, not the sparse selection itself, which is embedded in SLR training. Salari 2019 decodes articulator movements, not speech, which the plan.json inclusion rule ("produced, attempted, imagined or covert speech") does not cover; only the Appendix wording adds "articulator movements". Leuthardt 2011 (separate screening run) was not read. The best comparable prior is not named.
- Fix: say Kern avoids selection rather than keeping it inside training data. Name the best comparable prior (for example Martin 2017: feature selection inside an inner CV loop, Sec. 3.3.4). Say how the ≥3 rule is met: Martin, Salari and Yoshimura, with Salari's boundary status stated. Align the plan.json inclusion rule with the Appendix ("articulator movements").

## 6. Medium: the M12 tally labels as "not stated" priors that state selection on scored accuracy, and Suppes used a selection-aware null

- Location: M12 Usual approach ("11 of the 16 ... do not state whether selection was kept off the scored data ... The paper is one"); M12 audit labels; slots M12.
- Evidence: Kellis 2010: "Selecting the five electrodes over FMC with best overall accuracy improved average classification accuracy compared with using all 16 electrodes" (§3.3). The selection uses the reported accuracy, and the paper says so. Suppes 1997 picks the best sensor by recognition rate and then computes "The extreme order statistic for the best sensor performance ... for this null hypothesis" (Results), which is a chance level corrected for best-of-n selection. The target itself states its procedure (§III-D), so it does not belong in a "not stated" bucket. "The paper is one" contradicts the next sentence.
- Fix: split the 16 into: selection on scored data, stated (Kellis, Suppes, and others if applicable); selection kept off scored data; not stated. Count Suppes's order-statistic null as a selection-aware control, which bears on "No nested estimate, permutation null ..." Rewrite "The paper is one" to say the paper is in the "selection on scored data, stated" group.

## 7. Medium: the M05 deciding prior Martin 2017 selects features, not channels

- Location: Verdict ("forward selection with the decoder ran on ECoG in 2017 [3]"); M05 Usual approach ("1 forward selection with the decoder [3]"); verdict.short ("wrapper selection precedes it on ECoG/EMG").
- Evidence: Martin 2017 §3.3.4 first keeps electrodes above the 95th percentile of an activation metric, which is a filter. It then runs "forward sequential feature selection" over electrode × time-lag features ranked by Fisher score, inside an inner CV loop. The wrapper works on features, not whole electrodes.
- Fix: write "forward selection of electrode-lag features with the decoder, after an activation filter on electrodes". Then give the M05 "standard" verdict its other support: the cross-signal wrapper precedents (finding 9) and Kellis's best-subset result.

## 8. Medium: banned wording in extra.json open items and in the published Appendix

- Location: extra.json and <slug>.json `verification_status.open_items[0]`: "hand-decided full-text search of the wiki; ... studies absent from the wiki, such as Torres-García et al. 2016 ... are outside the counts." open_items[3]: "Figures of the target were not inspected visually". Review Appendix (published): "Cross-signal precedents outside the count". Appendix: "no preprint found".
- Evidence: "outside the counts" is banned, and "absent from the wiki" is a variant of the banned "not in the wiki"; both are process wording. The Appendix phrase is the singular of the banned phrase. Torres-García 2016 is confirmed not to be a wiki paper, so leaving it out of the count is correct, but the open item has to be worded as a fact about the literature.
- Fix: open item: "Torres-García et al. 2016 (EEG imagined words, fuzzy multi-objective channel selection; Expert Syst. Appl. 59:1-12) is a prior on M05 to add to the wiki; the 16-study population does not include it." Appendix: "Cross-signal precedents (not in the neural population): ..." or "Surface-EMG and EMA precedents, compared separately: ...". Replace "no preprint found" with "no earlier preprint". Replace "not inspected visually" with "Fig. 10 values taken from §IV-D text".

## 9. Medium: the review uses EMG and EMA precedents for its verdict without justifying the neural-only boundary

- Location: M05 body (Sridhar [8], Deng [7], Wang [9]); slots M05 `note` ("precede it on ECoG and EMG"); verdict.short; Appendix ("non-neural sensors excluded").
- Evidence: rules.txt says published reviews count precedents from any signal when deciding novelty, unless a narrower boundary is justified explicitly. The Appendix excludes non-neural sensors without giving a reason, yet the verdict rests partly on them. The published table components/M05/emg-speech-electrode-subset.json gives wrapper search over trained models as the usual approach on surface EMG (n = 10, pattern match, of 42). That is the strongest cross-signal support for "standard", and the review does not cite it.
- Fix: add one Appendix sentence justifying the neural-only count (for example: array geometry and source mixing differ, so the count is kept to neural recordings, and cross-signal precedents are reported separately). Cite the EMG topic table's usual approach with its count as a separate line.

## 10. Medium: the M12 "State of the art" line gives no result on the step

- Location: M12 `**State of the art:**`.
- Evidence: the line lists four priors (2016-2019) and two later studies but no result that shows what selection kept off scored data achieves now. After finding 2, the 2026 MEG study is the best current example of selection inside the training set with a chronological test block: 85.8% vs 62.1%, binary, seven participants.
- Fix: open the line with the 2026 study's protocol and result and its conditions (binary yes/no, 50% chance, seven participants, chronological 70/30). Move the list of priors to the evidence paragraph.

## 11. Low: section locations for the set-size choice

- Location: Verdict ("each step and the choice of nine are scored on the reported cross-validated accuracy (§III-D)"); M12 Usual approach ("the set size is fixed where the seven-subject average saturates (§III-D)").
- Evidence: §III-D describes the search up to 50 sensors. The choice of nine is in §IV-B ("we considered the 9 sensors as the optimal set", after "the gain in performance is somewhat minor relative to the cost increase associated with the 21 additional sensors") and §V-A ("We chose nine ... as the performance plateaued").
- Fix: cite §III-D for the step scores and §IV-B and §V-A for the set size.

## 12. Low: Kellis's gain is set beside the target's gain without its conditions

- Location: M05 body ("beat all 16 by 13.5 ± 5.2 points in one patient [2]; here nine sensors beat all by 8.88 points").
- Evidence: Kellis's 13.5 ± 5.2 is an average over word-combination sizes from 2 to 10 words, so chance runs from 50% to 10% ("ranged from 4.0 percentage points ... up to 20.0 percentage points"). Electrodes over FMC were chosen from 16 micro-electrodes. The target uses 5 classes, 196 sensors and seven subjects. The two starting points differ.
- Fix: add the conditions on both sides ("averaged over 2- to 10-word sets, 16 micro-electrodes, one patient") and say the gains are not like-for-like.

## 13. Low: the authors' own autoencoder-parity statement is not credited

- Location: Verdict ("an autoencoder fed all 196 sensors reaches 57.92%, pointing to fewer features"); "Where the claims" bullet 2.
- Evidence: the authors themselves report the parity. Abstract: "the forward selection algorithm achieved similar performance to dimensionality reduction using a stacked-sparse-autoencoder". §IV-D: "These accuracies were similar to those obtained with 9 optimal sensors". They read it as confirming the chosen sensors.
- Fix: say first that the authors report the parity (abstract, §IV-D) and read it as support for the sensors, then give the reviewer's opposite reading with "(inference)".

## 14. Low: two questions the paper already answers

- Location: Questions 1 and 4; row.json `en.session` ("Not stated").
- Evidence: Q1 (whether the forward-selection scores used the same folds) is answered by §III-B and §III-D, which the review cites as fact in M12. Q4: §II-D states "The whole experiment lasted for about 45 minutes per subject", one recording.
- Fix: drop Q1, or change it to ask whether a nested estimate exists. Change Q4 to ask how the folds were formed (block or random trials), and set row.json `session` to "One ~45-min recording per subject; 5-fold CV within it".

## 15. Low: an uncited study in the Appendix, and a missing page range

- Location: Appendix ("The group's Interspeech 2019 MEG study uses 196 of 204 gradiometers"); References [8].
- Evidence: the Interspeech 2019 study (isca-dash19_interspeech) is named but has no [n] or locator. Sridhar et al. 2010 has pages 1205-1208 in Crossref, missing from the reference.
- Fix: cite the Interspeech 2019 paper with a reference, or remove the sentence. Add the pages to [8].

## 16. Low: the Appendix "Read" list disagrees with extra.json, and the read budget is exceeded

- Location: Appendix M05 "Read: [2], [3], [8], [7], [9] (prior); [5], [6]". extra.json `papers_read_in_full` ("pmc-12263900-elecred, isca-sridhar10_interspeech, isca-deng14b_interspeech (quotes reused from published topic tables)").
- Evidence: the Appendix lists [6], [7] and [8] as read, but extra.json records them as reused quotes. The gate WARN shows 10 papers read besides the target (budget 8).
- Fix: either read the passages and record them, or list [6], [7] and [8] in the Appendix under "from published topic tables". Answer the budget WARN in the hand-off.

## 17. Low: process notes and a model name in work-file JSON

- Location: plan.json `topics[].rebuilt_from_prep`, `dropped_prep_topics`; notes.orig.json `reader_model` (a model name).
- Evidence: the brief bans process notes and model names in every JSON field, plan.json included.
- Fix: remove `rebuilt_from_prep` and `dropped_prep_topics`, or reword them as neutral design notes (for example `"scope_note": "cross-signal neural topic; MEG-only set too small for a usual approach"`). Drop `reader_model` from notes.orig.json, or keep that file out of every published set.

## 18. Low: the M05 SOTA line for the 2025 EEG study lacks its deciding conditions, and two first-public months are off

- Location: M05 State of the art ([6]); M05 audit `first_public` for Kern 2019 and Yoshimura 2016.
- Evidence: the [6] line gives "50% of 64 channels without significant loss" but no number of classes, datasets, chance level or protocol. Crossref dates Kern 2019 to 2019-03-26 (audit: 2019-04) and Yoshimura 2016 to 2016-05-03 (audit: 2016-04). Neither error changes the window.
- Fix: add the class count, the number of datasets (three) and the protocol to the [6] line. Correct the two months.
