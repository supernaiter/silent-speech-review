# Evaluator: a language model separate from the writer

Review: Ibayashi et al., "Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex", Front Neurosci 12:221, 2018 (doi:10.3389/fnins.2018.00221; received 2017-08-19, published 2018-04-05). Checked against the target's PMC text (SHA-256 of paper.xml matches extra.json), Tankus et al. 2012, Stavisky et al. 2019, Wilson et al. 2020, Brumberg et al. 2011, the Martin 2017 thesis, the Matthews 2012 thesis, and the published topic tables on origin/main (2e76e7c).

Severity: major = a stated fact or verdict reason is wrong; moderate = a rule or consistency breach that changes what a reader takes away; minor = wording, credit or bookkeeping.

Checks that passed: reused tables M05 intracranial-speech-electrode-scale and M12 neural-speech-channel-selection-validation are append-only against origin/main (every published key, including `tally`, `read_fulltext`, `candidates` and `used_by`, unchanged; only suffixed keys and entries added). Chronology window (prior before 2017-10, [concurrent] 2017-10 to 2018-10) is right for first public 2018-04 with no preprint. Stavisky et al. is [later] on either date (bioRxiv 2018-12 or eLife 2019-12). Bansal 2012 (online 2011-12) and Blakely 2008 are prior. All 12 DOIs resolve to the named works. Table 2 arithmetic holds: per-subject best of seven averages 58.85% (Limitations lists 52, 58, 68, 60, 51, 64; the paper's 58.6% is the confusion-matrix mean), per-subject best single scale averages 47.07%, the fixed three-scale mean is 54.12%, a gain of 7.05 points or 15.0%, with losses in S1 (50.0 to 42.0) and S2 (50.0 to 44.0). S5 values are multiples of 1/45. No Japanese text in published files. No tool or model names in published JSON. M05 "0 of 19 from one device" and M06 "0 of 19 fused" hold for the stated population: Brumberg 2011 and the Matthews thesis decode spikes only, and Tankus 2012 cites LFP work but decodes spike counts only.

---

## 1. Major: the "paired" t-tests the review cites are unpaired tests; paired tests on Table 2 do not support "beats each single scale"

- Location: M06 section, "All three scales beat each single scale at p = 0.032 and 0.029, uncorrected, over six subjects"; Verdict, "the gain does not survive it".
- Evidence: the reported statistics come out exactly from an unpaired two-sample t-test (df 10) on the six Table 2 values per column: all three vs SUA t = 2.50, p = 0.031, 95% CI [1.78, 30.89] (paper: t = 2.50, p = 0.032, CI [1.76–30.8]); vs ECoG t = 2.55, p = 0.029; vs LFP t = 2.56, p = 0.028. A paired test (df 5), which the paper names (Results, Combination of signals: "paired t-test"), gives vs SUA t = 3.42, p = 0.019; vs ECoG t = 2.23, p = 0.076; vs LFP t = 2.01, p = 0.100. The same holds for SUA/ECoG: reported p = 0.048 vs ECoG and 0.047 vs LFP match unpaired tests; paired p = 0.056 and 0.154. Fixed three-scale vs each subject's best single scale, paired: t = 1.36, p = 0.23. The ANOVA "F(6,30) = 2.8, p = 0.0245" matches a between-group one-way ANOVA on 42 values (F = 2.81, p = 0.0244, df 6,35); the df 6,30 label belongs to a repeated-measures design. All of these are (inference) recomputations from Table 2.
- Fix: replace the M06 sentence with, e.g., "The reported 'paired' t values reproduce unpaired tests on Table 2; paired, the three-scale decoder beats SUA (p = 0.019) but not ECoG (p = 0.076) or LFP (p = 0.100), and not each subject's best single scale (p = 0.23) (inference)." Put it in Where the claims outrun the evidence as an internal inconsistency (Results vs Table 2). In the Verdict, replace "the gain does not survive it" with "the gain is not shown" and cite this. Add it to Questions ("Which test produced t = 2.50 for all three vs SUA?"). Add an open item to verification_status.

## 2. Major: Tankus et al. 2012 is not "the identical task" or "the same five-vowel task"

- Location: M05 State of the art ("on the identical task, five uttered vowels"); Verdict ("On the same five-vowel task units alone had reached 93%"); slots.json M05 sota.
- Evidence (Tankus, Methods and Results): "following an oral instruction, patients uttered the instructed syllable multiple times, each following a randomly spaced (2–3 s) beep" (blocked repetition of one vowel after a beep, not visually cued pseudo-random syllables); response bins aligned to speech onset (the target aligns to the visual cue, 0–600 ms); units in rostral anterior cingulate/medial orbitofrontal cortex and STG, "no electrode was placed in the primary or pre-motor cortex"; decoder input is "spike counts of all units" (606 units, 11 patients, pooled across sessions), after excluding 110 auditory-responsive units; 20% of units randomly dropped per cross-validation run. The target itself flags the different regions (Discussion, "Decoding accuracy compared to other attempts").
- Fix: "on five uttered vowels (beep-cued blocked repetition, speech-onset aligned, 606 non-motor units pooled across 11 patients) [2]". In the Verdict say "Units alone had reached 93% on five vowels, from 606 pooled units [2]". The "(inference)" on "decoded jointly" can go: the Methods state it.

## 3. Moderate: the M06 state of the art is misdescribed and is not a result on the fusion step

- Location: M06 State of the art; slots.json M06 sota; M06 audit `state_of_the_art`.
- Evidence (Stavisky, Results and Fig. 1C): T5's 10 classes are "nine different syllables, or silence", not 10 syllables. The features are threshold-crossing spikes (TCs), not sorted units, plus HLFP, in ten 100 ms bins "from 0.5 s before to 0.5 s after AO", so the window includes voiced audio. The prompt is auditory. Stavisky et al. report no spike-only or HLFP-only accuracy, so 84.6% says nothing about the gain from fusion. The rule is that a state-of-the-art line cites a result on the slot's own step. Also, the review's own M06 inclusion rule counts "spike band power" as a second scale, so Willett et al. 2023 (threshold crossings plus spike band power) is a fused decoder by that rule, with far stronger results.
- Fix: "84.6% for nine syllables plus silence (10 classes, chance 10.1%), threshold crossings plus HLFP around acoustic onset, one participant, leave-one-trial-out, no single-scale comparison [4]". Then either name the best fused decoder today under the rule (Willett 2023, with its own metric and conditions), or narrow the rule to exclude spike band power and say so in the Appendix.

## 4. Moderate: the M12 state of the art gives no result and skips the published table's later entry

- Location: M12 State of the art ("the same practice (2016) [8]"); slots.json M12 sota.
- Evidence: the reused table's `state_of_the_art` is pmc-13642280-megsensor (2026, [later]): MEG forward selection on the training set only, chronological 70/30 split, binary yes/no, 7 participants, 85.8% with 7.4 ± 4.6 sensors vs 62.1% with all 203. The rules ask for the best matching entry including later work, with the conditions that decide the result. Yoshimura 2016 is the yardstick for "behind", not the state of the art.
- Fix: state the published 2026 entry with its conditions and the gap, or say why a binary MEG result does not match and name the best matching later intracranial entry. Keep Yoshimura as the "best comparable work" yardstick in the Usual approach paragraph.

## 5. Moderate: banned wording and process narration in published text and JSON values

- Location and evidence:
  - Body Appendix: "term search" 6 times ("every candidate of the intracranial term search"; "term search 618 unique studies" twice; "by term search for unit, spike, LFP and ECoG terms in each source text with the recording section read for the 4 penetrating studies"; "A sentence-level term search"; "term search 37 unique studies").
  - slots.json `matched_tier` M05, M06, M12: "pattern (term search, … prior studies)". This uses "pattern" outside the "pattern match" tier label, plus "term search".
  - extra.json and <slug>.json `usual_approach_at_target_time.tier`: "term search" in 3 places each.
  - Audit values: "904 folders" in M05 `inclusion_rule_<slug>` and `prior_tally_<slug>.setting`, and in M06 `inclusion_rule`, `prior_tally.setting` and `usual_approach.note` ("finds 13 folders").
  - Process narration in the Appendix and the M06 audit note: "it misses the target and Stavisky et al., so it is a lower bound"; "(935 candidates, 31 of them from source text only)"; "Versions merged by title".
- Fix: use the tier label "pattern match" (for example "pattern match 618 unique studies"), set `matched_tier` to "pattern match" and JSON `tier` to "pattern match", and replace "folders" with "entries" or drop it. Cut the lower-bound sentence and the source-text clauses; give the counts as plain data. Most of these edits are in the Appendix and do not count toward the body length.

## 6. Moderate: the M06 usual-approach count disagrees across table, text and JSON

- Location: 13-components table row M06, "One signal scale, 19 prior (pattern match 15)"; slots.json M06 `matched` 15; M06 audit `usual_approach.n` 15; extra.json M06 `usual_approach_at_target_time.n` 19; body "one signal scale per decoder: field-potential power in 15 of 19 prior studies, spike counts in 4".
- Evidence: the design "one signal scale" covers all 19 of 19 prior studies, and 15 is the M05 surface-only count reused. This breaks "one quantity, one value".
- Fix: set M06 `matched` to 19 (field "One signal scale per decoder, 19 prior") and the audit `usual_approach.n` to 19, or rename the M06 usual design to "field-potential power only" with n = 15 everywhere. Align extra.json and <slug>.json.

## 7. Moderate: a third collection id for the target is missing

- Location: refs.json `ibayashi2018decoding.pid`, extra.json `component_review.target_pid`, Reference 1.
- Evidence: `doi-10.3389-fnins.2018.00221` holds the same article (publisher PDF; "published: 05 April 2018"; its author list in that entry's own description is wrong, but the paper is the same). The published M05 population P22 lists `pmc-5895763-hybridvsmc` and `doi-10.3389-fnins.2018.00221`. The rules require all ids of all versions in `pid`.
- Fix: add the id to both pid lists and rebuild references, so Reference 1 carries its link.

## 8. Moderate: the new M06 table has no decisions, and audit roles are wrong

- Location: M06 audit.
- Evidence: `tally` reports `confirmed_unique` 0 and `unread` 935. There is no `decisions` key. The 19-study population in `prior_tally.population` is keyed by author-year names without ids ("Guenther 2009", "Martin 2017 (thesis)"), so it cannot be traced to candidates. `read_fulltext` gives Wilson 2020 and Willett 2023 role "prior" with note "[later] work".
- Fix: give each population study its ids, as the published M05 `prior_tally_high-resolution-…population` does (P01–P19). Either record decisions or point explicitly to `decisions_high-resolution-neural-recordings-improve-the-accuracy-of-speech-decoding` in the M05 table as the decision set, cut at 2017-10. Set the roles of the two [later] papers to "sota" or "later".

## 9. Moderate: the chance-pass estimate for F > 2.5 is off and claims too much

- Location: M12 section, "From 2,000–3,900 combined dimensions about 100–195 would pass F > 2.5 by chance at p < 0.05 (inference), enough to fill the 100-dimension cap with features fitted to each held-out trial."
- Evidence: with 5 classes and 50 trials (df 4, 45), F = 2.5 corresponds to p ≈ 0.056, so the null pass rate is about 5.6%: about 110–220 dimensions, not 100–195 "at p < 0.05". The paper's own "p < 0.05" pairing is approximate. The figure assumes independent dimensions. The features are overlapping 12.5–200 ms bins of one 0–600 ms window and adjacent bands, which are strongly correlated, so the effective count is lower. In the Limitations, the optimal combinations of two subjects kept only 70 and 74 dimensions, so the cap was not always filled. Selection used all 50 trials, so each held-out trial is 1 of 50 trials in the F statistic, and "fitted to each held-out trial" overstates this.
- Fix: "About 110–220 of 2,000–3,900 dimensions would pass F > 2.5 by chance if independent (inference); selection saw every held-out trial." Drop "enough to fill the 100-dimension cap".

## 10. Moderate: the hemisphere confound belongs to the authors, and its link to the fusion gain is missing

- Location: Where the claims outrun the evidence, bullet "Bilateral S3 and S6 feed two arrays … hemisphere and unit count are confounded [1]".
- Evidence: the authors write "it is hard to determine whether the improvement was due to the bilateral information or the increase in total number of SUAs" (Discussion, "Decoding accuracy of feature vectors derived from a single signal modality"). As written, the review presents their caveat as its own finding. The point the review adds and does not make: the three-scale gain over each subject's best single scale is +14 (S3), +22 (S6), +18 (S4), +2.3 (S5), −8 (S1), −6 (S2). Two bilateral subjects with two arrays, which doubles the candidate pool, give 36 of the 42.3 summed points (inference, Table 2).
- Fix: "The authors concede that hemisphere count and unit count are confounded (Discussion); the same confound carries the fusion gain: S3 and S6, with two arrays each, give 36 of its 42 summed points (inference, Table 2)."

## 11. Minor: the reason for adding Tankus 2012 to M12 contradicts its own quote

- Location: M12 Appendix ("with Tankus et al. 2012 added (embedded sparse selection, as Yoshimura et al. 2016)"); M12 audit `inclusion_rule_<slug>`.
- Evidence: the quote the review uses says "with no selection of the input neurons or their features". Under the published rule ("decode from a channel subset smaller than the recorded array"), Tankus qualifies for another reason: 606 of 716 units, keeping those "not responsive during any auditory control", which were separate trials. The "behind" rule (at least 3) is met without Tankus by Leuthardt 2011, Yoshimura 2016 and Martin 2017. The intracranial subset (3 of 6) depends on Tankus.
- Fix: give the subset-on-control-trials reason, and say in the M12 section "rule met by 3 even without Tankus et al.".

## 12. Minor: the setting boundary differs across slots without justification for M05/M06

- Location: Appendix Setting; verdict.json `short` ("new to speech").
- Evidence: the reused M05 table (2022 target) used "one population for M05, M06 and M12". This review uses intracranial-only for M05/M06 and adds EEG/MEG for M12. The M12 widening is justified. The narrower M05/M06 boundary is not, although precedents from any signal count for novelty. "New to speech" in the short verdict goes beyond the 19 intracranial priors.
- Fix: add one clause ("spike and field scales exist only intracranially; fusion of non-neural channels is a different design, e.g. components/M05/eeg-emg-fusion-speech-decoding") and change "new to speech" to "new among intracranial speech decoders".

## 13. Minor: the comment on "Our report is the first" implies an overreach the authors did not make

- Location: M06, "so 'Our report is the first' holds for vowel articulation only (Appendix)".
- Evidence: the full claim is "Our report is the first to show improvement in decoding accuracy of vowel articulation when combining SUA, LFP, and ECoG" (Discussion). It is already scoped to vowels, and Bansal 2012 had no ECoG. The description of Bansal rests on its title (notes t77 quotes the title). The paper was not read.
- Fix: "Spikes, multiunit activity and LFP had been combined for reach and grasp (Bansal et al. 2012, by its title) [7]; the authors' claim, scoped to vowel articulation with ECoG, holds within the Appendix population." Shorter than the current sentence.

## 14. Minor: Wilson's HLFP and Willett's spike band power are not the target's LFP

- Location: M06, "matching the target's steadier LFP and ECoG"; M05, "spikes and high-frequency field power from the same electrodes [4], [5]".
- Evidence: Wilson's HLFP is 125–5000 Hz. The target's LFP and ECoG features are 2–240 Hz bands. Willett 2023 uses spike band power, a spike-band measure. The target found no significant difference among single scales (notes t28).
- Fix: cut "matching the target's steadier LFP and ECoG" (saves about 45 characters), and write "spikes and high-band power" in M05.

## 15. Minor: the Subject 4 inconsistency is incompletely stated

- Location: Where the claims outrun the evidence, "Subject 4's array is left in Table 1 and Table 2 but right in Fig. 4."
- Evidence: the Results SUA text also says "Subject 4 Right: 5 units". The eight MNI coordinates (Results, Electrode distribution) have five negative X values, which fits S1L, S3L, S4L, S5L, S6L, that is S4 on the left.
- Fix: "left in Tables 1–2 and the MNI list, right in the Results text and Fig. 4."

## 16. Minor: the Subject 5 45-trial point needs the paper's own exclusion rule

- Location: same section, "45 trials, not 50 folds (inference)".
- Evidence: Methods: "Trials with mis-pronunciation were omitted from the analysis". Five dropped trials give 45. The problem is that the 30% threshold and "50-fold" are stated for 50 trials. For 45 trials the binomial threshold is about 31–33% (inference).
- Fix: "Subject 5's accuracies are multiples of 1/45 (Table 2), consistent with mispronunciation exclusion, but the 30% threshold is computed for 50 trials (inference)."

## 17. Minor: "in three subjects" is quoted without reconciling it with Table 2, and the authors' own disclosure gets no credit

- Location: M06, "uncorrected … and the authors write that the gain appeared 'in three subjects'".
- Evidence: the three-scale decoder beats every single scale in four subjects (S3, S4, S5, S6). It is the optimum in three (S3, S4, S6). The authors state "no correction for multiple comparisons was used" (Results).
- Fix: if kept, "uncorrected, as the authors state"; given the length limit, drop the "in three subjects" clause.

## 18. Minor: an inference in the Verdict is not marked

- Location: Verdict, "and the combined pool is largest, so the leak grows where the gain is claimed".
- Fix: add "(inference)" or drop the clause (saves about 65 characters to spend on finding 1).

## 19. Minor: Brumberg did not "discard" the field band

- Location: M05, "Penetrating-electrode priors discarded the field band".
- Evidence: Brumberg 2011, Methods: one stream "band-pass filtered from 1 to 9000 Hz for digital storage of the wideband signal"; only the 300–6000 Hz stream was analysed.
- Fix: "did not decode the field band".

## 20. Minor: Blakely 2008 is called micro-ECoG on no stated basis

- Location: Appendix M05, "micro-ECoG 2: Kellis et al. 2010, Blakely et al. 2008".
- Evidence: the target says only "classification of four different phonemes (Blakely et al., 2008)". The title says "high spatial resolution ECoG grids". The audit records "high-resolution ECoG grid". The paper was not read.
- Fix: "high-density grid (title)" and the count "micro-ECoG 1", or keep it under surface without a subclass.

## 21. Minor: mislabels in the [concurrent] list and a date conflict with a published table

- Location: M05 audit `prior_tally_<slug>.concurrent`; M12 audit `target_time_population_<slug>.concurrent`.
- Evidence: "Salari 2018 thesis (2018-05, ECoG)" is published population P25, `doi-10.25777-yhb9-vq36`, Baker 2018 (Old Dominion University thesis). "Salari 2019 (2018-08)" is the Brain Topography paper `doi-10.1007-s10548-018-0673-4`. For `pmc-6433278-hdecog` (Ramsey 2018, NeuroImage, online 2017-10) the review's 2017-10 is right, but the published M12 entry says 2018-12. Published entries cannot be edited.
- Fix: correct the names, and add a note under the suffixed key that the published date for pmc-6433278-hdecog is superseded for this target.

## 22. Minor: the M05 state of the art gives no gap today

- Location: M05 State of the art.
- Evidence: the rules ask for the gap "at the time and today". Later penetrating arrays in ventral precentral cortex (Willett 2023, [5]) are cited only in passing, without metric or value.
- Fix: one clause giving the best later intracortical result with its metric and conditions, or state that the 93% unit result remains the best five-vowel figure in the Appendix population (only if the table shows it).

## 23. Minor: the same-group prior is not named in the Appendix

- Location: Appendix M05 "Same group: no earlier speech decoder."
- Evidence: Majima et al. 2014 (Matsuo, Kawai, Saito; visual object categories from ECoG) is cited by the target as the source of the normalization and F-statistic selection (Methods, Classification analysis). It appears only in the M05 audit note. No earlier speech decoder by Kunii, Kawai, Saito, Matsuo or Ibayashi is in the collection: the earliest is Kapeller et al. 2018, visual perception.
- Fix: in the M12 Appendix, add "Same group: Majima et al. 2014 (non-speech ECoG) supplied the selection procedure."

## 24. Minor: "[later]" is printed twice in References

- Location: References 4, 5, 6 ("[later]; state of the art for M06 … [later] [review]").
- Fix: drop the leading "[later];" from those refs.json notes and rebuild.

## 25. Minor: the four units-only priors come from two recording setups

- Location: Appendix M05, "penetrating microelectrodes with unit spikes only 4 (Guenther 2009, Brumberg 2011, Tankus 2012, Matthews 2012)".
- Evidence: the Matthews thesis (Sec. 4.4.1) evaluates "data collected in a previous study by Brumberg, Kennedy and Guenther conducted with subject ER". Guenther 2009 and Brumberg 2011 use the same participant and Neurotrophic electrode.
- Fix: add "(3 from one participant)".

---

## Length budget

The body is 6,958 of 7,000 characters. Findings 1, 2 and 3 add about 250 characters. Findings 13, 14, 17 and 18 cut about 220, and dropping "5 [concurrent] studies used surface grids (Appendix)" from M05 (the count stays in the Appendix) cuts about 50 more. Every other fix is in the Appendix, JSON or audits, which do not count toward the length.

## Counts

25 findings: 2 major, 8 moderate, 15 minor.
