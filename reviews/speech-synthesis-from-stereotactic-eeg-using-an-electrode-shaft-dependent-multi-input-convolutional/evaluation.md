# Evaluator: a language model separate from the writer

Review evaluated: "Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach" (Angrick et al., EMBC 2021, doi:10.1109/EMBC46164.2021.9629711, first public 2021-11). Date of evaluation: 2026-12-06.

Findings: 13 (major 1, moderate 6, minor 6). Body length is 6,979 of 7,000 characters, so every fix below has to be length-neutral or paid for by trimming elsewhere.

## Findings

### 1. Major: Verdict calls the field's decoder-level null a "retrained time-swap" null in 7 of 11
- Location: Verdict, sentence 4. The same sentence appears in verdict.json `position`, in the row's `expert_take_long` and in claim-table row 3.
- Evidence: The Verdict says "a retrained time-swap null as in 7 of 11 earlier decoders (Appendix)". The Appendix and the M12 tally give 7 of 11 for *any* decoder-level null (time swap, electrode shuffle, randomized units) and only 2 of 11 for a retrained time swap ([7], [2]). The M12 section has it right ("7 of 11 ... score ... against a decoder-level null; the group's DenseNet [7] and sEEG study [2] retrain on time-swapped audio"). The published encoder-decoder review uses the same split (7 of 8 intracranial for any decoder-level null, retrained time swap only in [7] and [5]).
- Fix: "The evaluation (M12) is standard, a decoder-level null as in 7 of 11 earlier decoders (Appendix), here the group's retrained time swap, but scored over whole runs ...". Apply it to verdict.json, the row and the claim table as well.

### 2. Moderate: the Chen et al. sEEG-vs-ECoG comparison is presented as matched and one-sided
- Location: M05 "State of the art" ("compare electrode types inside one pipeline"), Verdict ("later work measured that gap [5]"), and the second bullet of "Where the claims outrun the evidence".
- Evidence: The numbers are correct. Chen et al. (JNE 2025, Results) report a mean PCC of 0.798 for 9 sEEG-only participants against 0.825 for 43 participants with 64 ECoG grid electrodes. The models are subject-specific, use 50 target words and are evaluated offline. However, the same paragraph also says "Note that the decoding from 64 ECoG grid electrodes is from a different patient cohort consisting of 43 participants". It reports "the decrease in PCC is significant with P = 0.035. However, the differences in STOI+ and MCD are not statistically significant", with STOI+ 0.341 (sEEG) against 0.318 (ECoG). The Discussion adds "there is no statistical difference between the decoding performance from sEEG vs. from ECoG or all electrodes in terms of STOI+ and MCD". So the later evidence partly supports the target's "on par" wording. Using it only to show a gap overstates the case against the target.
- Fix: In M05, replace "inside one pipeline" with "in one pipeline but different cohorts". Add that the PCC gap is significant (P = 0.035) while STOI+ (0.341 vs 0.318) and MCD do not differ. In the Verdict, say that later work found a small PCC gap and no gap on STOI+ or MCD. Add a notes entry for the P = 0.035 sentence (Chen 2025, Results, sEEG-only paragraph).

### 3. Moderate: M06 state of the art describes what Chen et al. replaced incorrectly
- Location: M06 "State of the art": "Chen et al. (2025) [later] replace per-layout branches with electrode coordinates".
- Evidence: Chen et al. did not have per-layout branches to replace. Their Discussion says "The SwinTW removes the grid-based operations in the 3D Swin Transformer model used in our prior study", relying "on each electrode's position in the standardized brain" coordinates. The quoted phrase "any electrode layout" is exact (Sec. 2.2).
- Fix: "Chen et al. (2025) [later] replace grid indices with electrode coordinates, so one decoder takes 'any electrode layout' [5]". The difference from the target is still clear: one coordinate-aware model against one network rebuilt per patient.

### 4. Moderate: same-group prior [3] is named but left out of the M06 count, which reads "0 of 11"
- Location: M06 "Usual approach" ("branches per electrode group: 0 of 11"), the M06 verdict line ("absent from the 11 priors (Appendix)"), and the Appendix M06 entry.
- Evidence: Target Sec. I says "we base our investigations on a decoding approach similar to [15], i.e. we propose a CNN architecture that uses an electrode shaft-dependent multi-input layer". Its ref. [15] is Angrick et al., Neurocomputing 2019, an earlier same-group spectrogram regression decoder from intracranial recordings during production. That paper meets the shared inclusion rule, and the rules count distinct earlier same-group designs as priors. Leaving it out makes "0 of 11" a boundary effect. The target's own wording implies that the multi-input idea predates it within the group. The Verdict and the M06 verdict do say the design is "traced by the authors to [3]", so the conclusion (standard) holds. The count sentence still reads as an absence claim.
- Fix: Either add [3] as a labelled 12th prior, classified from the target's own description ("described in the target, Sec. I"), or keep 11 and say in the same sentence that the count excludes [3], whose design the target calls similar (Sec. I). For example: "branches per electrode group: 0 of 11, excluding the group's own [3], which the target calls the model for its design (Sec. I)".

### 5. Moderate: the critique of "has therefore not been harnessed" does not first credit the Introduction's milder wording
- Location: Verdict, sentence 2, and the first bullet of "Where the claims outrun the evidence".
- Evidence: The Abstract quote is exact. The Introduction (Sec. I, p. 6045), however, says "sEEG recordings have so far received very limited attention for speech-related BCIs". It also cites sEEG decoding of perceived speech ("sEEG recordings have been investigated in a perceived speech task ... [14]"). The fairness rule asks the review to report what the authors themselves say before criticising it. The overreach stands for production synthesis, because the group's uncited sEEG synthesis [2] (bioRxiv 2020-12, prior) is absent from the reference list. The finding is that the Abstract overstates what the Introduction concedes, not that the paper hides prior sEEG work altogether.
- Fix: In the first bullet, add "the Introduction says only 'very limited attention' and cites sEEG perception decoding (Sec. I)" before naming [2].

### 6. Moderate: the speech-versus-silence effect is asserted for the target, but it was found for a linear baseline
- Location: Verdict ("where speech versus silence dominates [4]") and the M12 body.
- Evidence: Verwoert et al. (Technical validation) write "it can be seen that the results are mostly driven by the accurate reconstruction of speech versus silence. The spectral variations within speech are not captured by the linear regression approach." That finding concerns their own linear regression baseline on their dataset, not the target's CNN. The M12 body frames it properly ("finds such correlations ..."). The Verdict states it as a fact about the target. [4] is also not labelled [concurrent] in the Verdict.
- Fix: In the Verdict, write "where a [concurrent] same-group linear baseline was 'mostly driven by' speech versus silence [4]", or mark the transfer to the target as "(inference)".

### 7. Moderate: the M12 usual approach names one metric for all 7 priors when their nulls are scored on different metrics
- Location: M12 "Usual approach": "7 of 11 earlier decoders (7 of 8 intracranial) score spectrogram correlation against a decoder-level null".
- Evidence: Anumanchipalli et al. (Methods) test significance by shuffling electrode order ("we shuffled the order of the electrodes that were fed into the decoder") on their spectral-distortion and listener measures, not on spectrogram correlation. The plan's inclusion rule says "spectrogram metric", and the published encoder-decoder review says "acoustic metric".
- Fix: Replace "spectrogram correlation" with "an acoustic metric". This saves characters.

### 8. Minor: wording in verification_status describes our access to [3], not the paper
- Location: extra.json and the row's `verification_status.open_items`. It is also visible in the published JSON.
- Evidence: The open item says the Neurocomputing paper is [a word describing whether the publisher's copy can be read without payment] and that "its abstract does not say" whether it used per-array branches. Both describe the review's own access and reading, which the rules keep out of published fields. Related: a design-source field in the JSON uses similar wording.
- Fix: Phrase it as an open question about the papers only. For example: "Whether Angrick et al. (Neurocomputing 2019, doi:10.1016/j.neucom.2018.10.080) already used one input branch per electrode array, as the target's Sec. I ('a decoding approach similar to [15]') suggests, decides whether the M06 design predates the target within the group." In extra.json, use "cited by the target (Sec. I) as the basis of its design".

### 9. Minor: Appendix uses process wording for [3]
- Location: Appendix, M06 entry: "... which the target names as the source of its design, is [not counted among the priors]."
- Evidence: the phrase describes the review's own collection rather than the population.
- Fix: Put a statement about the population there instead, for example "is not among the 11; the target calls its design similar (Sec. I)". Or carry the fix from Finding 4.

### 10. Minor: the appended table entries contradict the review's own counts and include an unconfirmed state of the art
- Location: The per-review `tally_...` entries appended to the three reused topic tables (M05 electrode type, M06 synthesis decoder, M12 null reference).
- Evidence: Append-only holds. Every published key and earlier `read_fulltext` entry is unchanged, and only new keys and new `read_fulltext` items were added. However, the new `tally_...` entries carry whole-years automatic values that differ from the keyed values for this review:
  - M05: "surface ECoG, one participant per decoder", 10 of 17, with a 2026 state of the art "frac > 0 — Conv: 0.65" whose source is marked as an unchecked candidate.
  - M06: a 2025 WER of 43.75%.
  - M12: an EEG phoneme accuracy of 36.83%.

  The keyed `usual_approach_at_target_time_...` and `state_of_the_art_...` values are correct (5 of 8, 10 of 11 and 7 of 11; Chen 2025 and Berezutskaya 2023). A reader of the published table cannot tell which values belong to this review, and the unchecked-candidate label is process wording.
- Fix: Drop the automatic state of the art from the appended `tally_...` entries, or label them as whole-years tallies that are not this review's comparison. Remove the "not yet confirmed" string.

### 11. Minor: two quotes change the case of their first letter
- Location: "Where the claims outrun the evidence", bullets 1 and 2.
- Evidence: The source reads "has therefore not been harnessed for speech-related BCIs" (Abstract) and "on par with previous results using ECoG recordings" (Sec. IV, p. 6048), both lowercase. The review quotes them with a capital first letter.
- Fix: Start each bullet with a lead-in word, for example 'The Abstract's "has therefore ..."'. Or write "[H]as" and "[O]n".

### 12. Minor: the M12 state of the art leaves out the listener test, which is the target's gap
- Location: M12 "State of the art" and the 13-components table, M12 row.
- Evidence: Besides r, VAD match and STOI against data-shift lower and target-audio upper bounds (HD ECoG, five subjects, 12 words; quotes and conditions verified), Berezutskaya et al. ran a word-identification test with behavioural participants (figure caption: "results per behavioral participant on data of each HD ECoG subject"). The M12 body criticises the target because "no intelligibility test is run", so the state-of-the-art line should show that the comparison work has one.
- Fix: Add "and listener identification" to the M12 state-of-the-art line (and to the table cell if space allows), with a notes entry.

### 13. Minor: one of the five "surface ECoG" priors also carried depth electrodes
- Location: M05 "Usual approach" (5 surface ECoG, including [10]).
- Evidence: Angrick et al. Interspeech 2020 (Sec. 2.1) recorded from "an electrode grid with 56 channels, a strip with 4 channels and 4 depth electrodes". The text does not say that the depth channels were excluded from decoding. The reference note discloses this ("grid, strip and depth contacts treated as ECoG"), but the body count reads as a clean 5. Under the inclusion rule ("mixed implants count under the type the decoder uses"), the classification is a boundary call. It also bears on the Abstract's claim that deep activity has not been used.
- Fix: Add "(one with added depth contacts [10])" to the M05 count, or move this into the Questions section. Low priority because of the length cap.

## Checks that passed

These checks need no change:
- **Window:** prior before 2021-05; [concurrent] 2021-05 to 2022-05 (target first public 2021-11). Labels are correct for [13] (2021-11), [14] (ICASSP 2022) and [4] (bioRxiv 2022-04), and [later] for [5] (2024-03) and [15] (2022-08).
- **Earlier sEEG synthesis [2]:** first public as a bioRxiv preprint in 2020-12 (journal received 2021-05-05), so it is prior. It is absent from the target's reference list, where the sEEG items are only the sEEG BCI review [12] and Krusienski and Shih's hippocampal control [13]. Its numbers match the source: r = 0.62 ± 0.15, one participant, 100 Dutch words.
- **M05 counts:** surface ECoG 5 of 8, intracortical 2, sEEG 1. The usual approach is labelled with its tier and denominator.
- **M06 counts:** flat channel vector 10 of 11, grid-shaped 1 of 11 ([7]), branches 0 of 11, with the caveat in Finding 4.
- **M12 counts:** decoder-level null 7 of 11 (7 of 8 intracranial); retrained time swap 2; listener tests 2 of 11 ([8], [9]).
- **slots.json:** `matched` values are integers or null.
- **Consistency with published reviews:** the encoder-decoder review uses the same 11/8 population and 7-of-8 null. The direct speech reconstruction review gives 8 of 13 (8 of 10 intracranial) before 2022-02, which equals these 7 plus the target.
- **M06 standard verdict:** the target builds on [3] and [7] (Sec. I) and reports no ablation, single-input baseline or saliency for the per-shaft branches. The intended "prioritize the single shafts" (Sec. II-C) and "preventing influences from unrelated brain areas" (Sec. I) are untested, as the review says.
- **Target facts:**
  - five patients, values 0.43 to 0.80, mean 0.654 (inference, arithmetic correct)
  - 60 retrained swaps per participant, 1-s pause after each utterance, ±200 ms context
  - 43,400 to 50,900 weights, per-participant networks because shaft numbers differ
  - Griffin-Lim with 8 iterations
  - chance shown only as bars (Fig. 2A)
  - 5-fold CV stated, fold construction, loss, seeds and shaft and contact counts not stated
- **Authors' caveats credited:** "not yet intelligible" and "Further work is needed ..." (Sec. IV).
- **Other numbers and quotes:** "on par" has no ECoG number in Sec. IV. The quotes "up to 0.8" (three sEEG participants [13]), "any electrode layout", "mostly driven by the accurate reconstruction of speech versus silence" and "influences from unrelated brain areas" are exact.
- **DOIs:** all 15 match the cited works (titles, venues, years).
- **Text checks:** no CJK characters and no model names in the writer's content. verdict.short is 189 characters.
