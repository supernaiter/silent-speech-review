# Evaluator: a language model separate from the writer

Review: silent-eeg-speech-recognition-using-convolutional-and-recurrent-neural-network (Vorontsova et al., Sensors 21(20):6744, 2021, doi 10.3390/s21206744)
Date: 2026-12-04
Gates as found: verify_quotes 100 found / 0 missing; check_review 0 FAIL, 1 WARN (read budget, from reused tables); body 6,991 characters (9 left under the 7,000 limit, so every fix below has to free space too).

Severity counts: major 2, medium 7, minor 7, info 1 (17 findings).

## Checked and correct (no finding)

- Dating: Crossref gives 2021-10-11 for the target, so first public 2021-10. Prior is before 2021-04 and [concurrent] runs from 2021-04 to 2022-04. Kumar and Scheme (ICASSP 2021, doi 10.1109/ICASSP39728.2021.9413989, Crossref issued 2021-06-06) and arxiv-2203.15250 (2022-03) are correctly [concurrent]. Milyani 2025 (2025-10-21), Jeong 2022 (2022-07) and Belfrouh 2026 are correctly [later]. No [concurrent] or [later] work is counted as prior.
- Target numbers match the source text. Table 4, 9-class: 84.51 / 82.34 / 18.91 / 13.39 test accuracy at cardinality 1 / 2 / 32 / 256, and out-of-sample 10.79 / 10.1 / 13.15 / 10.21 (range 10.1–13.15). Binary: test 87.92 / 88.21 / 89.5 / 85.18 and out-of-sample 52 / 52.3 / 51.4 / 52.3. At cardinality 32 the binary training accuracy is 70% against 89.5% test. Other values: 90.43% (Sec. 3.2), 88% (Abstract, also Sec. 5), 87.9% (Sec. 4), 53% (Sec. 3.2), 270 (Abstract) against 268 (Sec. 2.1), and 2048 samples ≈ 4 s at 500 Hz (Sec. 2.7). Trials are 3 s on screen plus 2 s blank (Sec. 2.1), and the 70/20/10 split has no stated unit (Sec. 2.8). The drop of 71.12 points (84% relative) is computed correctly. "Limited group" is the paper's own term for the within-sample test (Sec. 3.2: "training on a limited group of people, where the test sample was selected from the data of this group"). The 85% headline is the cardinality-1 row (Abstract: "after training one individual").
- The quotes "not impressive" and "almost the same as chance" are exact (Sec. 4).
- Saha et al. 2019, Table 2 (10% test data, five binary phonological tasks, KARA ONE): CNN average 64.48 and CNN+LSTM 65.89. Correct.
- Milyani and Attar 2025: 82.4% for the Transformer, 8 words, LOSO over 4 participants (Abstract). The value is correct, but see F7 for its conditions.
- Belfrouh et al. 2026: 15 subjects and five classes (BCI 2020 Track 3). Zero-shot LOSO is 19.43–21.37% against 20% chance, and 60-shot calibration reaches 53.71%. Correct.
- Deng 2010 gives a binomial bound (n = 300, p = 1/3, α = 0.001 gives 42%). Sereshkeh 2018 (thesis) gives 57.8% as the upper limit of the 95% confidence interval of chance for binary problems. Both are correct.
- Every DOI resolves on Crossref with matching title, authors and venue: s21206744, fnhum.2025.1668935, fnhum.2022.898300, Interspeech.2019-3041, Odyssey.2026-21, 1741-2560/7/4/046006 and 1741-2552/aa8235.
- No Japanese, Chinese or Russian text, and no model names, in any output file. The banned terms in the audits (for example "(index)" in candidate reasons, "triaged" and "unclassified" in earlier usual_approach notes) all come from entries already in the published tables and are unchanged. Candidates in all three audits are positionally identical to the published tables, so no earlier decision was dropped.

## Findings

### F1. Major: the prior population of 15 is not credible and disagrees with the reused published tables

- Location: Appendix ("Result: 15 prior unique studies"). Every count that depends on it: M06 10/4/2/1 of 15, M03 9 of 15, M12 8 of 15 (body, table, slots.json `n`/`matched`, extra.json `at_target_time`, the three appended `at_target_time_<slug>` and `usual_approach_<slug>` audit entries).
- Evidence:
  - The 15 come from the 167-study ledger pattern population, which holds only 13 priors before 2021-04, plus 2 added studies. That pattern population misses prior scalp-EEG closed-set imagined-speech decoders that are in the wiki:
    - Min et al. 2016 (doi-10.1155-2016-2618265; it has its own published review)
    - Yoshimura et al. 2016 (doi-10.3389-fnins.2016.00175 / pmc-4853397-covertvowel)
    - Suppes 1997 (pmc-25146-brainwave)
    - ICA imagined conceptual words 2017 (pmc-5551297-icaconcept)
    - Singh and Gumaste 2019 (arxiv-1911.04255; CNN and GRU baselines)
    - Panachakel 2020 (arxiv-2003.10433)
    - Lee, Lee and Lee 2020 Siamese CNN (arxiv-2008.12487)
    - Singh and Gumaste 2020 (arxiv-2010.03360; CNN and LSTM)
    - Clayton et al. 2020 (isca-clayton20_interspeech)
    - Li and Chen 2020 imagined Mandarin tones (isca-li20ma_interspeech)
    - Kim et al. 2020 smart home (arxiv-2002.01116)
    - Torres-García 2012, Mohanchandra 2016, Nasrabadi 2017 and the s41133 2016 study, all already listed in the M12 table
  - The reused M12 table itself counts larger populations for earlier targets:
    - 14 prior unique studies before 2018-10 (`at_target_time_speak-your-mind…`, chance term in 13 of 14)
    - 21 decoders before 2020-03 (`prior_tally_a-comparison-of-oscillatory…`, chance term in 13 of 21)
    - The 2021-04 population cannot be smaller than the 2018-10 one, yet it shares only 7 studies with those lists.
  - The reused M06 table's hybrid-review entry (53 prior before 2024-05) uses the same 167 base, so it is consistent with this review's base but carries the same blind spot.
  - The review's own M12 known-item recall is 0.0. The missed seeds include Min 2016, Suppes 1997 and Yoshimura 2016, all prior and all absent from the 15. The Appendix reports "Known-item recall 0.0" without drawing the consequence.
  - The reused tables name further priors for this setting: Jolly 2019 and Kumar and Scheme 2021 in the M06 table, and the list in the M12 oscillatory entry. Only 2 of them were added ("two prior studies named by the published tables").
- Effect: denominators and shares are wrong. With about 25–30 prior studies, the chance-term share moves toward the published 13/14 and 13/21. The M12 gap is therefore understated, not overstated. The verdicts (M06 standard, M03 standard, M12 behind) probably survive, but no count in the review can be checked against the published tables.
- Fix:
  1. Rebuild the target-time population as the union of the whole-wiki full-text pattern (not only the ledger pattern) and the prior lists already in the published M12 entries (speak-your-mind, oscillatory) and the M06 entry.
  2. Merge only true versions.
  3. Reclassify the shallow / CNN / recurrent / CNN-then-recurrent, held-out-subject and chance terms.
  4. Update the body, table, slots.json, extra.json and the appended audit entries.
  5. State the new N in one place and refer to it everywhere.

### F2. Major: "single runs" is a run count the paper does not give

- Location: Verdict, sentence 3 ("come from one or two unidentified individuals in single runs"). verdict.json `short` ("one unnamed person's single-run test"), which also appears in row.json, <slug>.json (two places), compact.md and claims.md row 2.
- Evidence: the paper gives neither seeds nor repetitions. Notes entry t36 says "number of independent repetitions, and uncertainty estimates are not reported", and t75 says "whether results were averaged over several individuals [is] not stated". No notes entry supports a single run. The M03 section words it correctly: "no spread over individuals or seeds is given".
- Fix: Verdict: "...come from one or two unidentified individuals, with no spread reported." verdict.json short: "...the 85% is one unnamed person's test with no spread reported...". Rerun fill_row.py so row.json and <slug>.json pick it up.

### F3. Medium: merging the three Saha et al. 2019 reports breaks the versions-only rule and misclassifies M03 and M06

- Location: Appendix ("the three Saha et al. 2019 reports count once"). M06 body ("1 of the 15 prior studies"). M03 count 9/6. Audit `cnn_followed_by_recurrent_pids`.
- Evidence: arxiv-1904.04352 (AAAI-19 abstract, hierarchical), arxiv-1904.04358 (ICASSP 2019, CNN+LSTM+DAE on channel covariance) and arxiv-1904.05746 (Interspeech 2019, CNN+TCNN+DAE with a CNN+LSTM ablation) are different papers with different decoders, not versions. The published M12 speak-your-mind entry and the M06 hybrid note list them separately. The merged study is represented by 1904.04352, whose pattern count for a held-out-subject term is 0. But 1904.05746 trains "on the data of 13 subjects and test[s] on the 14th subject" (Fig. 4 text), so the lineage belongs in the held-out-subject column, not the per-subject-only column (M03 6/9 is then at least 7/8). For M06, 1904.04358 has CNN followed by LSTM in its own decoder, so CNN-then-recurrent is at least 2 studies.
- Fix: count the Saha papers as separate same-group studies, as the published tables do, and redo the M03 and M06 counts (together with F1).

### F4. Medium: a CNN+GRU prior named in the reused M06 table is missing, and the [concurrent] CNN+LSTM has no locator

- Location: M06 body ("appears in 1 of the 15 prior studies ... Saha"). Appendix ("Kumar and Scheme 2021 (named by citation)"). Appended audit field `concurrent_cnn_recurrent`.
- Evidence: the reused M06 table's usual_approach note says "Kumar and Scheme 2021 (ICASSP, doi 10.1109/ICASSP39728.2021.9413989) and Jolly et al. 2019 (CNN, GRU) are further prior designs described through Tripathi 2022, Table IV". Jolly 2019 is before 2021-04 and would be a second CNN+GRU precedent, the exact pairing the target uses (ResNet18 followed by 2 GRU layers). The review leaves it out. "Named by citation" does not say which work cites Kumar and Scheme and gives no DOI.
- Fix:
  - Add Jolly et al. 2019 as a prior CNN+GRU design, described through Tripathi 2022, Table IV, and labelled as such.
  - Replace "named by citation" with "(ICASSP 2021, doi 10.1109/ICASSP39728.2021.9413989, described through Tripathi 2022, Table IV)".
  - Give Tripathi 2022 a reference entry if it is cited.

### F5. Medium: priors in the target's own reference list are not named

- Location: Appendix. The rules require naming the target's cited priors that are missing from the ledger population.
- Evidence:
  - The target cites (References 7–9, 11, 13, 14, 21, 25, 28 and 30): DaSalla 2009, Brigham and Kumar 2010, Min 2016, Balaji 2017 (bilingual unspoken speech, ANN), Cooney 2018 (MFCC), Panachakel 2019 (wavelet + DNN), Rezazadeh Sereshkeh 2017 (regularized NN), Krishna 2019 (a recurrent-network EEG study that the target's Table 1 credits with 98.61% / 99.38%), D.-Y. Lee 2020 (Siamese) and Zhao and Rudzicz 2015.
  - Of these, only the Sereshkeh thesis and Chengaiyan/Pawar (References 23–24) are in the 15.
  - Min 2016, Panachakel and D.-Y. Lee 2020 are in the wiki but excluded. DaSalla, Brigham, Zhao and Rudzicz, Balaji, Cooney 2018 and Krishna 2019 have no wiki folder.
- Fix: in the Appendix, list them as "cited by the target (Refs. 7, 8, 11, 13, 25, 30), not in the ledger population", labelled. Count the in-wiki ones (Min 2016, Panachakel, D.-Y. Lee 2020) in the population (F1). Recheck "recurrent in 2" against Krishna 2019 as the target's Table 1 describes it.

### F6. Medium: Nguyen et al. 2017 does not "test against chance"

- Location: M12 body ("tests against chance [7]"). slots.json M12 note ("Deng 2010, Nguyen 2017 and Sereshkeh 2018 bound or test chance"). refs.json note for nguyen2018inferring ("accuracies tested against chance"). notes p3.
- Evidence: Nguyen's text states chance levels (for example "C% = 50% for two classes") and computes κ against chance (Sec. 5). It also asserts "significantly above chance level" (Abstract) and "well above chance level" (Sec. 5). No test against chance is reported. Its t-tests compare methods with each other ("paired t-test score of the proposed methods and other methods", Table 4). Of the three read priors, only Deng (binomial) and Sereshkeh (binomial 95% bound) actually bound or test chance.
- Fix:
  - Reword to "a stated chance level and κ [7]". In the slots note, write "Deng 2010 and Sereshkeh 2018 bound chance; Nguyen 2017 states chance and κ".
  - The `behind` verdict still stands, because the target states no chance level at all and at least 3 read priors state one.
  - If "test" is kept as the yardstick, read and cite a third real test, such as Yoshimura et al. 2016 (significance and permutation test per the published M12 table).

### F7. Medium: the M06 state-of-the-art line omits the conditions that decide Milyani's 82.4%, and no gap is stated

- Location: M06 **State of the art:** line, the table's SOTA cell, and the audit `state_of_the_art_<slug>`.
- Evidence:
  - Milyani and Attar is a pilot: the abstract calls it "a pilot comparative study".
  - One of five participants was excluded after the fact for noise: "One participant (sub-04) was excluded ... inclusion reduced overall performance metrics".
  - The methods encode "Class labels (10 total)" with "balanced class weights" for class imbalance, although the task has 8 words.
  - Accuracy 82.4% sits beside macro-F1 0.70, and no chance level is stated.
  - These conditions decide whether 82.4% is an 8-way balanced result.
  - The review also calls the comparison "not comparable" and so never states the gap the format asks for.
  - The Jeong value omits its condition: within-subject, the first-place entry, 10 test trials per class, chance 20%, and five Track 3 items, two of which are phrases ("help me", "thank you").
  - Belfrouh 2026 reports top Track 3 entries at 40–60% subject-dependent. The review leaves this spread unmentioned.
- Fix:
  - Add "pilot; 1 of 5 participants excluded; 10 label classes with class weighting; macro-F1 0.70; no chance level" to the Milyani line, or drop it as state of the art.
  - Keep Jeong (within-subject, 10 test trials per class, chance 20%) as the like-for-like within-person yardstick and state the direction of the gap, for example 9 classes at 84.51% for one unnamed person against 5 classes at 82.6%, with the chance difference.

### F8. Medium: "indistinguishable from chance" and "at chance" overreach in the opposite direction

- Location: M12 body ("so its binary transfer result is indistinguishable from chance"). verdict.json `position` ("the claimed cross-population transfer is at chance"). verdict.json `short` ("rests on chance-level out-of-sample scores").
- Evidence: the review's own point is that the test count is missing (Sec. 2.8), so neither "above chance" nor "at chance" can be established. 51.4–52.3% against 50% is near chance, but declaring it at chance without n repeats the authors' error in reverse. The authors themselves say "a random result (almost the same as chance)" only for the 9-class one-individual network (Sec. 4).
- Fix: "so the binary transfer result is not shown to exceed chance". Use the same wording in verdict.json position and short.

### F9. Medium: the Verdict's "above-chance 9-class results" contradicts Table 4

- Location: Verdict, sentence 3, read together with sentence 4.
- Evidence: 18.91% (32 individuals) and 13.39% (256) are both above the 11.1% chance level (inference) that the Verdict itself cites, so not all above-chance 9-class results "come from one or two individuals". Sentence 4 then puts 18.91% in the same range as the out-of-sample values.
- Fix: "its 9-class results far above chance (84.51%, 82.34%) come from one or two unidentified individuals; at 32 or more individuals or on unseen people, accuracy is 10.1–18.91% against 11.1% chance (inference)".

### F10. Minor: the paper's significance test and the authors' own caveat are not credited

- Location: Verdict ("no chance level or significance test is given"), M12 table cell "No chance level or test", and the Hypothesis 1 bullet.
- Evidence: Sec. 3.1 / Table 3 report pairwise Kolmogorov–Smirnov tests on PCA/t-SNE components ("statistically significantly distinguishable"). Sec. 4 cites them as the main support for Hypothesis 1. Sec. 3.1 also concedes "On out-of-sample data, the accuracy exceeded random, but was very modest." Notes t24 records the KS claim, but the review never mentions it.
- Fix: "no chance level or significance test for any accuracy". In the Hypothesis 1 bullet, report the KS evidence the authors give (Sec. 3.1, Table 3) and the Sec. 3.1 caveat, and say why separable word distributions do not establish transfer to unseen people.

### F11. Minor: the sweep description, and the novelty implied for it

- Location: M03 body ("The paper sweeps 1, 2, 32 and 256 training individuals") and Verdict ("the sweep is the paper's real contribution").
- Evidence: Sec. 2.8 says "Each sample (from 1, 2, ..., 256 individuals)" and "we doubled the number of individuals, reaching the entire dataset", but Table 4 reports only 1, 2, 32 and 256, so 4, 8, 16, 64 and 128 are unreported. The appended M03 audit records `training_cardinality_sweep: 0` of 15, but the Appendix does not, so "real contribution" carries an unsupported novelty implication.
- Fix: "doubles from 1 to 256 individuals but reports 1, 2, 32 and 256 (Sec. 2.8, Table 4)". Either add "training-cardinality sweep 0 of N (pattern match, Appendix)" after the population is rebuilt (F1), or drop "real contribution".

### F12. Minor: process wording in the published text and JSON

- Location:
  - Appendix: "plus two prior studies named by the published tables", "(named by citation)"
  - appended audit decision reasons: "prior, named by the published table (2020-12)" and "prior, named by the published tables (2017-12)"
  - `concurrent_cnn_recurrent` ("named by citation")
  - plan.json `dropped_prep_topics`, which narrates a prep step
  - extra.json `reused_published_table` (a process flag in published metadata)
- Fix:
  - Name the works and their dates instead, for example "plus Lee et al. 2020 (2020-12) and Nguyen et al. 2017 (2017-12)".
  - Give Kumar and Scheme a DOI (F4).
  - Drop `dropped_prep_topics`, or rename it to a neutral "topics_not_used" with substantive reasons.

### F13. Minor: this review's inclusion rule is not stored in the audits

- Location: the three audits.
- Evidence: each audit's top-level `inclusion_rule` is the earlier review's rule. In M06 it is "first public before the target's concurrent window (2024-05)". This review adds `at_target_time_<slug>`, `usual_approach_<slug>` and `state_of_the_art_<slug>` but no `inclusion_rule_<slug>`, whereas the vowel-imagery review did add one to M12. The Appendix rule (before 2021-04) therefore cannot be traced to the audit.
- Fix: append `inclusion_rule_<slug>` with the plan's rule to all three audits.

### F14. Minor: the Belfrouh reference has no pages and its date is unverified

- Location: References [5] and refs.json.
- Evidence: Crossref gives pages 144–150 and a record created 2026-07-08. refs.json gives first_public 2026-06 with no source for the month. The [later] label holds either way.
- Fix: add the pages, and take the month from the proceedings or ISCA archive page.

### F15. Minor: the cohort inconsistency is larger than 270 against 268

- Location: "Where the claims outrun the evidence", cohort bullet. Notes t2 ("Table 2's subgroup counts total 268").
- Evidence: the Sec. 2.1 prose gives three groups of 27+39, 63+33 and 63+33, which sum to 258. Table 2 gives 72 female humanities participants where the prose says 63.
- Fix (optional, space permitting): "270 (Abstract), 268 (Sec. 2.1, Table 2), 258 by the Sec. 2.1 subgroup counts". Correct the t2 notes entry.

### F16. Minor: the Track 3 item description

- Location: M06 SOTA ("best five-word Track 3 result").
- Evidence: the Track 3 items are "Hello, Help me, Stop, Thank you, Yes" (Belfrouh Sec. 2.1), that is three words and two phrases.
- Fix: "five-item (words and short phrases) Track 3".

### F17. Info: regenerating the published tables' `tally` fields

- Location: the M06 and M12 audits against `REVIEWS/components/…`.
- Evidence:
  - M06 `tally.read` goes from 8 to 9, from the added Milyani read entry. Everything else in the tally is unchanged.
  - M12 `tally.read` goes from 2 to 12, `confirmed_unique` from 0 to 6, and `read_prior` is only reordered.
  - M03 is unchanged.
  - In all three tables, the tally's `usual_approach`, `state_of_the_art`, `known_item_recall`, `unread` and the counts are unchanged.
  - The M12 changes correct stale counters: the table already holds 12 unique read pids and 8 include decisions. No earlier review's usual approach or state of the art changes.
  - `used_by` does not yet carry this slug, which is expected before publishing.
- Fix: none needed. Mention the M12 counter correction in the publish note so the diff is not mistaken for an edit to earlier decisions.

## Top findings

1. F1: the 15-study prior population misses at least 10 in-wiki prior decoders. That count is smaller than the 14 (before 2018-10) and 21 (before 2020-03) that the same published M12 table already counts, and the review's own M12 known-item recall is 0.0. Every count in M03, M06 and M12 needs rebuilding. The verdicts probably hold, and the M12 gap is larger, not smaller.
2. F2: "single runs" / "single-run" asserts a run count that the paper never gives (notes t36). It appears in the Verdict and in verdict.json, row.json and <slug>.json.
3. F3 and F4: merging the Saha papers, and omitting Jolly 2019 (CNN+GRU) as named by the reused M06 table, undercount the CNN-then-recurrent precedents and misplace Saha's held-out-subject test.
4. F6: Nguyen 2017 states chance and κ but does not test against chance.
5. F7 and F8: the M06 state-of-the-art line omits Milyani's deciding conditions (pilot, 1 of 5 excluded, 10 label classes with class weighting, macro-F1 0.70), and "indistinguishable from / at chance" overreaches without a test count.
