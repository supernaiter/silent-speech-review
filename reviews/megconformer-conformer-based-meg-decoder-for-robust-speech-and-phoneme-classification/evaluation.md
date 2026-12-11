Evaluator: a language model separate from the writer

# Evaluation: MEGConformer (Odyssey 2026; arXiv:2512.01443)

Sources checked: the Odyssey text (wiki `isca-zuazo26-megconf/source/text.txt`, page footer "121 10.21437/Odyssey.2026-18", pages 121-128); arXiv:2512.01443v1 PDF (fetched 2026-12-11; Table 1 "preliminary results in the public leaderboard"); the organisers' PMLR 276 report (elvers26a.pdf, pp. 69-89, HTML `citation_publication_date` 2026/11/21); MEGState (arxiv-2512.17978), MEBM-Speech/Phoneme, Landau et al. 2506.10165, de Zuazo 2505.15355, MEG-MASC (pmc-10695966-megmasz); arXiv:2406.04328v1 PDF; Crossref for the DOIs.

Points the caller asked about:
- DOI: 10.21437/Odyssey.2026-18 is correct (printed on page 121; Crossref gives this title and pp. 121-128). 10.21437/Odyssey.2026-24 resolves to "End-to-End Intracortical Speech Decoding from Neural Activity" (pp. 165-172), so the wiki registration is wrong. The review, .bib and .json all use -18. Only notes.json `target.version` still has -24 (finding 12).
- v1 vs final: the at-publication line has to use v1. But v1 Table 1 scores the public-leaderboard holdout, and the final ranking was "computed on an independent holdout set" (Elvers et al., Sec. 2, p. 72). The review presents both as one "competition holdout" and calls them "the same system" (finding 1). The headline for today should be the final ranking (73.6%, first). The v1 figures belong only in the at-publication clause, labelled as preliminary public-leaderboard figures on a different holdout.
- prior_best null: acceptable for this benchmark. Every LibriBrain score is [concurrent] or later, and earlier MEG phoneme/voicing/speech-detection classifiers use other data, other classes and other metrics, so none is like-for-like. But "No earlier work reports this task" is not true as written, and `at_publication: "below the best"` contradicts a null prior (finding 2).
- Claim table: 18 rows are "?"-tagged. At least 10 point to the wrong notes entry or quote (finding 10).

## Findings

1. **Major. Standing mixes two holdout sets and calls two submissions "the same system".**
   Text: "F1-macro on the competition holdout, the first public version reported 65.83% against 73.82% … in the final ranking the same system is first at 73.6%". The verdict.json `paper` field also says "final ranking: 73.6% phoneme, 88.90% speech".
   Evidence: v1 Table 1 caption says "These are preliminary results in the public leaderboard." Elvers et al. (p. 72) say submissions "were scored automatically against the public leaderboard holdout set … Final rankings were computed on an independent holdout set." The 65.83% (v1) and the 73.6% (final) come from different submissions on different sets. The organisers' report gives no neural2speech speech-detection score. The 88.90% speech figure also matches v1's public-leaderboard figure, and the Odyssey Table 1's "10th place 88.89%" is the same as v1's "Top-10 88.89%". So "final ranking … 88.90% speech" is unsupported.
   Fix: write "the first public version reported 65.83% against 73.82% for the leader of the public leaderboard (a preliminary holdout; arXiv v1, Table 1); on the independent final-ranking holdout its later submission is first at 73.6% …". In `standing.task`, name both sets. In `standing.paper`, drop "final ranking … 88.90% speech", or give it as "88.90% (Odyssey Table 1; set not stated)".

2. **Major. The `at_publication` value contradicts `prior_best: null` and the concurrent-only rule. The basis sentence is factually wrong.**
   Text: `"at_publication": "below the best"`, `"prior_best": null`, and "No earlier work reports this task; at first public the paper's own Table 1 placed it below the public-leaderboard leader (73.82%, 91.66%)".
   Evidence: SKILL.md (standing; "Neither [concurrent] nor [later] counts as prior work") and review-format rule 6 both say standing is measured against the best *prior* comparable result. The 73.82% and 91.66% leaders are unnamed concurrent leaderboard entries. The task was reported earlier: Landau et al. 2025 (arXiv:2506.10165, 11 Jun 2025, [concurrent]) give the reference model at 68.04% (speech) and 60.39% (phoneme), and the paper's own v1 Table 1 repeats these.
   Fix: set `at_publication` to "no shared measure". Write the basis as: "No result on this benchmark predates the ±6-month window. The organisers' reference model (68.04% / 60.39%, [concurrent]) and the public leaderboard (leader 73.82% / 91.66% when v1 appeared) are the only earlier scores. Earlier MEG speech-unit classifiers [3], [4] and Jayalath et al. 2024 use other data, classes and metrics." Keep `prior_best` null. If the anchor is kept, rewrite the first Verdict clause to match.

3. **Major. A prior same-setting deep-network classifier is missing. "Both earlier … used linear decoders" is false.**
   Text: "Before this paper, both earlier MEG classifiers of perceived speech units used linear decoders on epoched sensor data …; none of the 2 used a Conformer (Appendix)". Also "prior 2", "Prior (of 2)", and "Known-item recall 1.0 (7 of 7 …)". All 7 recall seeds are concurrent works, except de Zuazo 2025.
   Evidence: Jayalath, Landau, Shillingford, Woolrich, Parker Jones, "The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning", arXiv:2406.04328 (v1 6 Jun 2024, prior; ICML 2025). Its v1 text says it evaluates "speech detection and voicing classification" from MEG of people listening (Armeni and Gwilliams data). It uses a "wave-to-wave convolutional encoder … adapts the implementation of the SEANet architecture". This is the same design as the SEANet baseline the target beats in Table 2, from the LibriBrain organisers' group. Two more priors also fall inside the stated inclusion rule:
   - MEG-MASC (Gwilliams et al. 2023, Sci Data, in the wiki as `pmc-10695966-megmasz`) runs "StandardScaler(), LinearDiscriminantAnalysis()" to "decode whether the phoneme is voiced or not" from MEG during story listening. That is a classifier of a phonetic feature, not a word-level-only dataset.
   - Gwilliams et al. 2022 (Nat Commun, "Neural dynamics of phoneme sequences…") decodes phonetic features from MEG during listening. It is cited by the Bitter Lesson paper as the source of the voicing task.

   None of these three is in the candidate list.
   Fix: screen and add them. The prior population becomes 4-5. Linear best or only becomes 3-4 of 4-5, convolutional (SEANet) 1, Conformer 0. Read 2406.04328 at its architecture and normalization passages. Rewrite the Usual-approach lines for M06 and M03 and the Appendix counts. Use the Bitter Lesson paper as a known-item recall seed, since it is a prior.

4. **Major. The reason given for M06 = standard ignores the isolated speech-detection result. The verdict likely meets rule (a).**
   Text: "Verdict: standard: new against the two earlier studies, but its gain on the winning task is not isolated". In the Verdict section: "both standard, because neither gain is isolated from the rest of the recipe".
   Evidence: on speech detection the Conformer gain *is* isolated. Table 2 matches data, window and stride: 87.59±0.70 against 79.67±0.50 for SEANet over ten seeds, with W=0.0, p=0.002 (Sec. 7.1.1). SEANet is the prior design (finding 3). No prior study in the population uses a Conformer, and the deciding priors were read. That is ahead-by-design under SKILL.md rule (a), with seed repetition as the extra form of repetition a single-participant study needs (rules.txt). "Not isolated" is true for phonemes only.
   Fix: either grade M06 `ahead` for the design (speech detection, matched prior architecture beaten beyond the seed spread, single participant noted), or keep `standard` and say explicitly why the matched speech comparison does not meet rule (a). Change the Verdict's "neither gain is isolated" to "the phoneme gain is not isolated".

5. **Minor. The speech rank is misstated.**
   Text: "on speech it trails three Standard-track entries", and in the basis: "below three Standard-track entries on speech".
   Evidence: the organisers list only the top three Standard entries (92.12-92.18%). The Odyssey Table 1 lists "10th place 88.89%" just under the paper's 88.90%, so about eight entries were ahead on that board.
   Fix: "on speech it is about ninth on the board in its own Table 1 (10th place 88.89%), 3.3 points<!--calc--> below the 92.18% winner".

6. **Minor. The ensemble-gain comparison mixes sets.**
   Text: "55.09 to 73.60 here, 55.74 to 68.41 for MEGState on the public leaderboard".
   Evidence: MEGState's 55.74 and 68.41 are both on the leaderboard set ("On the leaderboard set … 55.74% … ensemble … 68.41%", arXiv:2512.17978 Sec. 4). The paper's 73.60% is the final holdout, and its 55.09 is on an unstated set, which the review itself asks about in its Questions.
   Fix: say the two pairs are on different sets, or compare only the relative gains with that caveat (+33.6% stated by the authors; MEGState +22.7%<!--calc-->).

7. **Minor. "Larger Conformer" is not supported.**
   Text: "its larger Conformer scores 44.29 against 44.09 for a smaller one (Table 3)".
   Evidence: Sec. 4.1 gives the custom model as 7 layers, 12 heads, FFN 2048, kernel 127, and Conformer Small as 16 layers, 4 heads, FFN 576. Sec. 7.1.2 calls the difference "consistent with similar capacity". The gain is +0.5%, with W=16.0 and p=0.844.
   Fix: "its custom-sized Conformer scores 44.29 against 44.09 for Conformer Small (Table 3; p=0.844)".

8. **Minor. An inference is stated as fact.**
   Text: "The winning margin over MEGState is 0.6 points, smaller than this paper's own spread across five pre-ensemble seeds (±1.77, Sec. 6)".
   Evidence: ±1.77 is the spread of single models before ensembling. The spread of the five-model ensemble on the final holdout is not reported, so the sentence only suggests the margin is within noise.
   Fix: word it as an inference, e.g. "a margin within the single-model seed spread (±1.77), so the ranking order between the two teams is not shown to be stable".

9. **Minor. The organisers' report is mis-dated and unlabelled.**
   Text (Appendix): "the organisers' report [2] has a year (2026) and no month". Reference 2 carries no [later] label. extra.json `open_items` says it "is labelled [later]".
   Evidence: the PMLR v276 page gives `citation_publication_date` 2026/11/21, which is after 2026-06, so [later].
   Fix: Appendix should read "the organisers' report [2] appeared in November 2026 and is [later]". Add the [later] label to reference 2. Remove the open item.

10. **Minor. The claim table has wrong mappings.** Rows with notes entries and quotes that do not support the claim:

    | Row | Claim | Quote attached | Correct support |
    |---|---|---|---|
    | 2 | 44.29 vs 44.09 | instance-norm quote | Table 3 row "Conformer Small 44.09±4.56" |
    | 3 and 8 | usual approach | BCE/label-smoothing quote | the read entries for [3] "linear support vector machines (SVM)" and [4] "Elastic Net 76.6 ± 10.5"; for row 8, the z-score passages ([4] Sec. 2, "z-score normalization") |
    | 5 | SEANet comparison | window-length quote | Table 2 SEANet row |
    | 7 | organisers' +13 points | stride quote | Elvers Sec. 3.4.2, "largest single gain of approximately +13 percentage points" (notes r5) |
    | 9 | (empty) | none | needs [2] Sec. 3.4.2 "critical for holdout generalisation" and the MEBM "normalized separately" passages |
    | 11 | RMS values | "custom-sized Conformer" | Sec. 7.4, "mean0.64, standard deviation0.22 … test 0.51±0.09" |
    | 12 | Baseline 6.10 / 60.39 | ISNS quote | Odyssey Table 1 "Baseline 68.04% 6.10%"; Landau Table 2 "Reference Model 68.04% 60.39%" |
    | 14 | "key step" | instance-norm quote | Abstract, "a key step toward scalable brain-computer interfaces" |
    | 15 | 5.37 | "For Speech, based on Conformer Small" | Table 4 "Phoneme – 5.37±0.21" |
    | 16 | single-subject concession | Elvers +13 quote | Sec. 8, "as LibriBrain is single-subject, cross-subject generalization remains an open challenge" |

    Rows 4, 6 and 17 cite only the 88.9/73.6 abstract quote. Row 4 needs the Elvers Table 1 quote, and row 17 needs Sec. 6 "our phoneme results exceed those reported by systems submitted to the Extended track" plus Elvers "best Extended score (60.4%)".
    Fix: remap every "?" row to the matching notes entry and re-run claim_table.py with its output path set to claims.md.

11. **Minor. Row JSON `en` fields are wrong or empty.**
    Text: `"speaker": "Not stated"`, `"task": ""`, `"key_result": ""`, `"limitations": ""`.
    Evidence: the paper states one participant (Sec. 3; Sec. 8 "single-subject").
    Fix: speaker "one participant (within-subject)". Task "speech detection and 39-class phoneme classification from MEG during listening (LibriBrain 2025)". Key result "73.6% F1-macro phoneme (final ranking, first), 88.90% speech". Limitations "single participant; phoneme scores on 100-trial averages; ensemble gain not isolated".

12. **Minor. The stale DOI is still in notes.json.**
    Text: notes.json `target.version`: "DOI 10.21437/odyssey.2026-24".
    Evidence: Crossref gives 10.21437/Odyssey.2026-24 as "End-to-End Intracortical Speech Decoding from Neural Activity" (pp. 165-172). The paper prints Odyssey.2026-18.
    Fix: correct it to -18. The wiki registration for `isca-zuazo26-megconf` (doi 10.21437/odyssey.2026-24) also needs correcting by its owner. The review itself is already correct.

Checked and correct: the numbers 87.59±0.70, 79.67±0.50, W=0/p=0.002, 44.29, 44.09, 55.09±1.77, +33.6%, +200%/+17.8%/+88.2%, 0.08/0.64±0.22/0.51±0.09, 5.37±0.21, 6.10%, 60.39%, +15.4% (v1), 73.6/73/92.18/95.6/60.4/5.38/2.6%/+13 (Elvers); the quotes "transfer productively", "A key step toward scalable brain-computer interfaces" and "Our phoneme results exceed …"; the DOIs for Beach 2021 (Neurobiology of Language 2(2):254-279) and de Zuazo 2026 (CSL 99:101939); the arXiv ids 2512.17978, 2603.02255, 2603.02254, 2506.10165 and 2506.02098, with their titles and first-public months; the [concurrent] labels for MEGState (19 Dec 2025) and MEBM (27 Feb 2026). The body is English with no banned wording before the Appendix. It is about 6,860 characters with link targets stripped, under the cap.

Count: 12 findings (4 major, 8 minor).
