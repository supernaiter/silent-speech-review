Evaluator: a language model separate from the writer

Evaluation of `teng-based-self-powered-silent-speech-recognition-interface-from-assistive-communication-to-immersiv.md` (Lin et al., Nano-Micro Letters 18:143, 2026), with verdict.json, slots.json, the M05 audit, claims.md, notes.json and plan.json. Date: 2026-12-11.

Checked and found correct (no finding):
- First public date 2026-01-12: Crossref gives published-online 2026-01-12; the PMC record gives received 2025-07-02; no preprint turned up in a web search. Prior cut-off 2025-07-12 and the [concurrent] label on Hong 2026 (published 2026-03-23) are right.
- All seven DOIs match their titles, venues, volumes and years (Crossref). arXiv 2311.15683 is the Tang textile-strain paper.
- Numbers against the target text: 95.83%, 94.44% at 87.5% overlap, 90.28% CNN, 94.17% validation, 91.13% on 10 phrases across 3 people, 97.22% on 3 commands, 31 V vs 8 V at 29 N, 1 V/N and 4.6 V/N up to 24 N, "120 samples for each class", 30 repetitions x 10 groups, NI 1252A, "high jaw movements". All present at the cited locations.
- The overlap was chosen on test accuracy: "we applied different step sizes to the training set and tested the resulting CNN–LSTM performance (Fig. 4c) ... test accuracy gradually improved, peaking at 95.83% with a 75% overlap" (Sec. 3.4). The criticism stands.
- <!--calc--> arithmetic checks out: 12 test samples per class fits 91.7% = 11/12 and 10% of 120; 1.39 points of 360 = 5 samples; 5.55 points = 20 samples; 97.4 − 95.83 = 1.6; 30/93 ≈ one third; 300 vs 120.
- M05 priors (check 2): Lu 2022 is a triboelectric decoder (two contact-separation films at the mouth corners, 94.5% on 20 classes, silent and voiced lip motion compared). Li 2024 is a single-electrode contact-separation triboelectric sensor in a mask mouthpiece that picks up whisper airflow ("aeroacoustics signals"), with a CNN followed by an LSTM, 90.6% on 100 words. Kang 2025 is a PZT element under the chin measuring "minute vibrations and pressure changes in the chin skin", 94.38% (SNN) on eight silently spoken letters from PZT alone. The target cites none of the three (no match in its JATS reference list). So the M05 `standard` and M06 `standard` verdicts rest on correctly described priors.
- Body length as the gate counts it (first `##` to Appendix, calc markers removed): 6,914 characters. That is inside 2,500–7,000, but close to the cap.
- No banned or pipeline words before the Appendix; `short` has no slot codes and is ≤ 200 characters.

## Findings

1. **Major: the M05 state-of-the-art cell and line use a different condition.**
   - Text: table cell "85.8%, 26 words, held-out participants, 2026 [[4]]"; slots.json M05 `sota`; the **State of the art:** line "across held-out participants, 85.8% on 26 words ...".
   - Evidence: the paper's headline is a within-set test with no stated speaker count. Hong 2026 is subject-independent stratified 5-fold ("a stratified 5-fold cross-validation scheme under a subject-independent setting"). These are different conditions, and the rule allows a state-of-the-art cell only for the same task and condition. Hong is also [concurrent], so it gives no standing at publication. The cell also makes the field's best look lower (85.8%) than the per-user best that the Verdict names (97.4%).
   - Fix: set the M05 `sota` cell to the per-user best, "97.4%, 93 words, per user, 8 people, 2024 [@liu2024lip]", or to "–". Keep Hong only as a [concurrent] mention of the cross-participant test the paper lacks. Update `state_of_the_art` in extra.json to match.

2. **Minor: the standing basis leaves out the condition differences.**
   - Text: Verdict sentence 1, "below the best earlier per-user result from a wearable mechanical sensor, 97.4% on 93 words ..."; verdict.json `standing.basis`.
   - Evidence: Liu 2024 participants "spoke the word displayed on the screen ... in their natural speaking manner". That is voiced speech, with three inertial units (lip, chin, head). The target calls its words silent speech but does not state the production mode. "Below the best" still holds within the declared setting (mechanical sensors, any voicing), since 93 words at 97.4% is stronger than 30 words at 95.83%.
   - The closest prior for silent, single-channel use, with a comparable vocabulary, is Tang 2024 at 95.25% on 20 silent words (one-channel strain choker, already cited as [6]). Lu 2022 is the closest triboelectric prior. The target sits at about the same accuracy as both, on a slightly larger vocabulary.
   - Fix: add "voiced" and "three channels" to the Liu clause, and name Tang 2024 (95.25%, 20 words, one channel, silent) as the silent single-channel anchor next to Lu.

3. **Minor: the triboelectric population misses one prior.**
   - Text: "2 of 15 earlier mechanical-sensor speech decoders were already triboelectric" (Verdict; Appendix "triboelectric 2").
   - Evidence: Yao et al., "Deep learning-enhanced anti-noise triboelectric acoustic sensor for human-machine collaboration in noisy environments", Nature Communications 16:4276, published 2025-05-08, doi:10.1038/s41467-025-59523-6. It is a contact-separation triboelectric sensor on the laryngeal cartilage, used with voiced speech by 3 participants: 99.8% on 5 phrases and 99.3% on 10 commands in quiet. It is prior and meets the inclusion rule, but it is not in the collection.
   - Its vocabulary is smaller, so it does not change the standing. It does change the count to 3 triboelectric of 16, and it strengthens `standard` for M05. No other triboelectric or pressure silent-speech word result before 2026-01 beats 95.83% on ≥ 30 words in what I found.
   - Fix: add it to the population, or bound the count in the Appendix to the collection searched.

4. **Minor: the "today" per-user claim is not checked against later work.**
   - Text: `standing.today` "per user, 97.4% on 93 words [@liu2024lip]".
   - Evidence: the population's own excluded list holds later 2026 mechanical-sensor systems: Nano 16:520, a seven-channel strain array at 98.75% on silent phrases, and pmc-13396449, a textile scarf at 98.7%. A triboelectric e-skin in Nano-Micro Letters reports 98.75% on 15 categories. All of these appear to use vocabularies smaller than 30, but the review never says so.
   - Fix: add one Appendix sentence saying that later systems report up to 98.75% on smaller vocabularies, and that none tests ≥ 30 words (after checking their vocabulary sizes).

5. **Minor: the M12 verdict and cell understate a documented defect.**
   - Text: M12 cell "Split and speaker count not stated"; verdict `not_reported`.
   - Evidence: the overlap selection on the test set is reported by the paper itself, so it is a stated practice, not an omission. It bears directly on the headline: the best of five settings scored on test, a 1.39-point margin of 5 samples. A `behind` verdict would need at least 3 earlier comparable studies that select on held-out data, with the best read, and the review has not established that. So `not_reported` is defensible for the missing split and speaker count, but the cell hides the main point.
   - Fix: change the M12 choice to "Window overlap chosen on test accuracy; split and speaker count not stated". Alternatively, establish three priors that select on validation data or use fixed folds (Liu 2024 uses fixed 30/70 folds) and set `behind`, naming the conclusion it undoes (the 95.83% headline).

6. **Minor: "per-user" is asserted for the paper without support.**
   - Text: M03 choice "Per-user training"; `standing.task` "per-user models".
   - Evidence: the paper never states how many people recorded the 30 words, or whether models are per user. The review itself says "neither the number of speakers nor the split behind 95.83% is stated".
   - Fix: change M03 to "Training population not stated; 3-person phrase test" (verdict `not_reported`). Drop "per-user models" from the standing task, or write "speaker count not stated".

7. **Minor: the Fig. 2a value is attributed to the wrong film.**
   - Text: "What is new is the film: 31 V against 8 V for a flat film at 29 N (Fig. 2a)".
   - Evidence: 31 V belongs to the non-porous pyramid ("compared ... flat and pyramid structures"). The porous film is introduced later (Fig. 2d). Pyramid microstructures are themselves a routine way to raise triboelectric output.
   - Fix: "a non-porous pyramid gave 31 V against 8 V for a flat film at 29 N (Fig. 2a), and the porous pyramid raised sensitivity to 1 and 4.6 V/N (Fig. 2d)".

8. **Minor: the channel tally disagrees with the population list.**
   - Text: "8 use one mechanical channel" (usual approach; Appendix "one 8, several 7").
   - Evidence: in `filtered_population_<slug>`, 9 members carry mechanical_channels "1": Sci Adv 2016, ncomms14579, s41467-019-10465-w, s22010299, Lu 2022 "1 (two films in series)", the hydrogel sensor, Tang, Li 2024, and Kang "1 mechanical plus 1 EMG". That leaves 6 with several.
   - Fix: either recount as 9 / 6, or reclassify Lu or Kang explicitly as several and say so in the Appendix.

9. **Minor: M06 is a changed component without its own section.**
   - Text: plan.json `changed: ["M05","M06"]`; there is only a `### M05` section.
   - Evidence: the format requires one `###` per changed component, opening with **Usual approach:** and **State of the art:**.
   - Fix: add a short `### M06` section. Usual approach: a neural classifier on windows. Prior: Li 2024's CNN followed by an LSTM on triboelectric signals. Also note that the "significantly outperforming" claim has no repeated runs. Or reclassify M06 as inherited.

10. **Minor: the Appendix carries non-informative or stale figures.**
    - Text: "slot-filled 7,329 unique studies" and "Known-item recall: 0.5 for the topic table's seeds".
    - Evidence: 7,329 is the whole-collection slot fill, not a topic count. The 0.5 is the value stored in the topic table's `known_item_recall`; it was not this review's own run. Its two missed seeds are sEMG patches, which this review's rule excludes anyway.
    - Fix: drop both figures and keep the review's own recall (0.8, 4 of 5 seeds; Liu 2024 missed by the topic wording).

Count: 10 findings (1 major, 9 minor).
