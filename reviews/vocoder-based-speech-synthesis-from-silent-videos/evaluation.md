# Evaluation: Vocoder-Based Speech Synthesis from Silent Videos (revised review)

Evaluator: a language model separate from the writer

Date: 2026-12-10. Scope: the review .md, compact.md, claims.md, notes.json, slots.json, verdict.json (`standing`), extra.json, refs, row JSON, plan.json and both audits (new M06 topic, M02 topic table with this slug's key). Numbers were checked against the source texts of the target (isca-michelsanti20-vid2voc), Kefalas et al. arXiv 2306.15464 and 2307.16584, Ephrat et al. 2017 (arXiv 1708.01204), Vougioukas et al. 2019, Lip2Wav (arXiv 2005.08209), Mira et al. (arXiv 2104.13332), Tóth et al. 2018 and Kim et al. 2023. Gates were run read-only: check_review.py 0 FAIL, 1 WARN (9 papers read besides the target, budget 8; the extra two come from the reused M02 table, which is acceptable); verify_quotes.py 101 found, 0 missing, 15 unchecked (see finding 7).

## Verified as correct

- First public 2020-04 (arXiv 2004.02541 v1). The window is right: prior before 2019-10, [concurrent] 2019-10 to 2020-10. Lip2Wav (arXiv 2020-05) is correctly [concurrent]. Kefalas 2023 (both papers) and Kim 2023 are correctly [later]. Ephrat 2017, Vougioukas 2019 and Tóth 2018 are correctly prior.
- Target Table 3 values:
  - Seen speakers: M-VSR 1.90 / 0.455 / 15.1%; M 1.89 / 0.448; F 1.85 / 0.439; F-VSR 1.88 / 0.447 / 14.4%; [17] 1.71 / 0.329.
  - Unseen speakers: M-VSR 1.23 / 0.227 / 51.6%; M 1.20 / 0.214; F 1.19 / 0.202; F-VSR 1.25 / 0.210 / 69.3%; [17] 1.24 / 0.198.
- Text-head deltas are correct: 0.007 / 0.008 / 0.013 / 0.008, or 1.6% / 1.8% / 6.1% / 4.0% relative. 0.455 / 0.329 is 38% higher.
- Kefalas 2306.15464 Table IV (GRID 4 seen):
  - Vid2Voc 1.61 / 0.650 / 0.455 / 9.29.
  - WGAN 2018 1.47 / 0.570 / 0.329 / 19.94.
- Kefalas 2306.15464 Table VII (GRID 33 unseen):
  - Vid2Voc 1.26 / 0.541 / 0.227 / 38.15.
  - WGAN 2018 1.26 / 0.494 / 0.198 / 32.76 (PESQ 1.26 for both, as stated).
  - WGAN 2022 16.05.
- Kefalas 2307.16584 Table III: 3.67% is "AV2A-WaveGAN with audio pre-training + modality dropout (GT audio)". GT audio is used in training only, so the system is still video-only at test.
- Ephrat 2017 averages: the Lin-synth ESTOI rows are 0.263, 0.462, 0.354 and 0.462, which average 0.385 (the calc is correct). The Mel-synth rows average 0.380.
- Kim 2023 Table 1 gives 60.54 against 84.27, a 28.2% relative difference. The "- Feature-level C.S." row keeps output-level ASR supervision. Tóth 2018 reports "about 7%" in both tasks. Vougioukas 2019 Table 2 reports 26.6% WER.
- M06 prior population: 10 classified, 5 parametric (STRAIGHT 2: Le Cornu 2015 and 2017; LPC/LSP 3: Vid2Speech, Kumar 2018, Lipper), 4 spectrogram (Ephrat 2017, Lip2AudSpec, Hush-Hush Speak, LipSound), 1 waveform. Each route was checked in the source text and is correct. MyLipper is cited by the target and absent from the collection.
- Recall: the target cites 10 earlier synthesizers. 9 are in the collection, and all 9 are in the candidates.
- Body length is 6,620 characters. There is no pipeline vocabulary, slot code or internal tag before the Appendix. `short` is 195 characters with no slot codes. "single run" does not appear. There is no M12 section. The plan.json "inherited" key is allowed.
- DOIs of refs 1, 2, 3, 5, 6 and 8 resolve to the stated titles; for ref 3 the volume and pages (32, 2255-2268) also match.

## Findings

### 1. Major: the WER standing ignores a second one-recognizer re-scoring that reverses the order

- **Location:** Verdict sentence 1; M06 section ("Re-scoring the released samples ... halves the WER"); `short`; verdict.json `standing`; slots.json M06 note; row `en.summary` and `en.key_result`.
- **Evidence:** Mira et al. (end-to-end WGAN, arXiv 2104.13332, Table III, "GRID subset (4 speakers) with a seen speaker split", with one GRID ASR at 4.23% on real audio) lists:
  - "GAN-based [53] 1.70 0.539 45.37 21.11 %"
  - "V ocoder-based [33] 1.90 0.553 46.64 22.14 %"

  Under that recognizer the target's WER (22.14%) is worse than the 2019 GAN's (21.11%), and STOI is almost level (0.553 against 0.539). Only the Kefalas scoring (9.29% against 19.94%) gives the target the lead. The related published review (end-to-end-video-to-speech-synthesis-using-generative-adversarial-networks) already reports both values: "Vid2Voc goes from 22.14% (Table III) to 9.29% on its authors' samples, passing the 2019 GAN (19.94%)". The ESTOI lead (0.455 / 0.448 against 0.329 in the target and in Kefalas) is the robust part of the standing.
- **Fix:**
  - Rest "new best" on ESTOI.
  - Report the WER lead as scorer-dependent: "9.29% against 19.94% on the authors' released samples [Kefalas], but 22.14% against 21.11% in an earlier re-scoring [Mira]".
  - Make the same change in `standing.basis`, the slots note and `short`.

### 2. Major: the "today" figure is not like-for-like in training data, and the table cell drops the condition

- **Location:** Verdict sentence 1 ("today the best is 3.67%"); M06 **State of the art** line; 13-components table M06 State of the art cell ("WER 3.67% ... GRID seen speakers, one recognizer"); `short` ("best today 3.67%"); audit `state_of_the_art`; extra.json.
- **Evidence:**
  - The 3.67% row (Kefalas 2307.16584, Table III) uses about 3,500 hours of audio-only pre-training and ground-truth audio during training.
  - The same table, and Table IV of 2306.15464, list "End-to-end WGAN (2022) [12] 1.76 0.662 0.468 4.07". That system is trained only on paired GRID video and audio, the same data regime as the target.
  - The shared topic table components/M06/video-to-speech-synthesis.json records 4.07% as its state of the art. So do the published reviews of VCA-GAN, RobustL2S and Le Cornu and Milner 2017 (slug-suffixed `state_of_the_art_*` keys), and so did the previous published version of this review.

  The prose names the 3,500 hours, but the table cell, the Verdict sentence and `short` do not. Rule: State of the art cells only for the same task and condition; SOTA lines must name the extra data.
- **Fix:**
  - Give 4.07% (end-to-end WGAN of Mira et al., first public 2021-04, re-scored by Kefalas et al.) as the best without extra data.
  - Keep 3.67% as "3.67% with 3,500 hours of audio pre-training". In the cell, for example: "WER 4.07% [Mira] (3.67% with extra audio pre-training [4]) against 9.29%, GRID seen speakers, one recognizer".
  - Add Mira et al. as a reference. It is also the "end-to-end GAN of 2022" behind the 16.05% unseen figure, which is currently described but not cited.

### 3. Major: the headline and the M06 credit cite the transcript-trained row, not the label-matched row

- **Location:** Verdict sentence 1 (ESTOI 0.455); slots.json M06 note ("ESTOI 0.455 against 0.329, one-recognizer WER 9.29% against 19.94%"); verdict.json `standing.paper`.
- **Evidence:**
  - vid2voc-M-VSR (0.455) is trained with transcripts through the CTC head. The 2019 GAN is not.
  - The label-matched row is vid2voc-M, at 0.448 (Table 3). The M06 section uses it correctly ("still reaches 0.448 ... so extra labels do not carry it"), but the Verdict, the slots note and `standing` do not.
  - The 9.29% WER is for the released samples, whose ESTOI (0.455) identifies them as the M-VSR model. That WER comparison is therefore not label-matched, and no label-matched WER exists.

  New rule: no gain is credited without label-matched sides; cite the label-matched baseline row.
- **Fix:**
  - Verdict and `standing.paper`: "ESTOI 0.455 (0.448 without the text head) against 0.329".
  - slots.json M06 note: cite 0.448 against 0.329.
  - Add one clause saying the re-scored WER is for the model trained with transcripts.

### 4. Major: the deciding counterexample is placed on "other GRID speakers"; it shares three of the four

- **Location:** M06 section ("a 2017 spectrogram system on other GRID speakers with an 80/20 split [6], reaches ESTOI 0.462 on single speakers but averages 0.385"); verdict.json `standing.basis` ("a 2017 system on other GRID speakers").
- **Evidence:**
  - Ephrat 2017 (Sec. 6.1) uses "speakers S1 − 3 (male) and S4 (female)".
  - The target uses s1, s2, s4 and s29 (Sec. 2.1). Three speakers overlap; the split (80/20 against 90/5/5) and the speaker set differ.
  - 0.462 is reached on two of the four speakers (S2 and S4, Lin-synth).
  - 0.385 is the Lin-synth mean. Taking the better synthesis per speaker gives 0.396; the Mel-synth mean is 0.380. All three stay below 0.448.
  - Lip2Wav (Table 2), which is [concurrent] but whose re-scoring of prior systems is usable evidence, scores Ephrat et al. at ESTOI 0.376 and the GAN at 0.361 on the 4 GRID speakers. This supports the review's conclusion.
- **Fix:** "on GRID speakers 1-4 (three shared with the target) with an 80/20 split, reaches ESTOI 0.462 on two speakers but averages 0.385<!--calc-->". Optionally add the 0.376 from Lip2Wav's re-scoring. Make the same correction in `standing.basis`.

### 5. Major: the M02 usual-approach count is an all-years mention count with no denominator

- **Location:** M02 **Usual approach** ("10 synthesis studies add a phoneme, phone-state or CTC loss (Appendix)"); 13-components table M02 cell ("Acoustic targets only (text loss in 10 synthesis studies)"); Appendix M02 entry.
- **Evidence:**
  - The 10 come from 34 keyword-matched studies of all years (audit `usual_approach.note`). The denominator of synthesis studies is not given anywhere, and the audit lists only 5 of the 10 pids.
  - Rules: judge the usual approach at the target's time, never with all-years counts; every count carries its denominator.
  - At the target's time the count is one: Tóth 2018. The topic table's own key `usual_approach_at_target_time_towards-voice-reconstruction-from-eeg-during-imagined-speech` lists 3 synthesis studies with an auxiliary unit loss before 2022-07, one of which is this target.
  - Boundary cases checked:
    - LipSound (2019-09) trains its CTC back-end on generated spectrograms as a second stage, not as a shared-encoder loss, so it is correctly outside the rule.
    - Kumar et al. 2018 trains its text classifier separately (target Sec. 1).
- **Fix:**
  - State the at-time count with its population, for example: "before 2019-10, 1 of the N earlier non-acoustic-to-speech synthesizers (Tóth 2018) adds a phone-state loss". N comes from the M02 population restricted to prior synthesis studies, or from the M06 prior population plus the ultrasound and EMG synthesizers.
  - Keep the all-years 10 only in the Appendix, labelled as keyword matches with its denominator.
  - Change the table cell accordingly; `matched` stays null.

### 6. Minor: extra.json records a different M02 state of the art from the review

- **Location:** extra.json and <slug>.json `component_review.topics.M02/...state_of_the_art`.
- **Evidence:** It records `isca-lee26v_interspeech`, "silent-EMG WER, Gaddy test split ... 25.14%". This is the topic table's top-level value for another task. The review's M02 line uses Kim 2023 (LRS2, 60.54 against 84.27), and the table cell is "–".
- **Fix:** Set this review's M02 state_of_the_art to the Kim 2023 ablation, or to null with a note. Write it under a slug-suffixed key in the topic table, not by copying the top-level value.

### 7. Minor: five notes entries carry the comparator values under a non-existent paper id, so the quote gate skipped them

- **Location:** notes.json t34, t35, t36, t37 and t62. They support claims.md rows 1, 2, 8, 9 and 11.
- **Evidence:** `"paper": "isca-vougioukas19-video-driven-speech-reconstruction"`. That folder does not exist; the 2019 GAN is isca-vougioukas19_ganv2s. The quotes ("Approach in [17] 1.71 0.329 - 1.24 0.198 -" and the Sec. 3.1 filtering sentence) come from the target's text. verify_quotes.py counts them as "unchecked (no source)". The values themselves are correct.
- **Fix:** Set paper to isca-michelsanti20-vid2voc (role target, or role sota with a note that the value is listed by the target). Then rerun verify_quotes.py; it should report 0 unchecked for these entries.

### 8. Minor (publisher action): the new M06 topic replaces the shared table that still lists this slug

- **Location:** Appendix M06 entry; audit M06-video-to-speech-acoustic-route-and-grid-result; published components/M06/video-to-speech-synthesis.json `used_by`.
- **Evidence:**
  - The published shared table lists this slug in `used_by`, and `used_by` is append-only (SKILL step 10: "keep every earlier entry"). Its top-level state of the art (4.07%) now disagrees with this review (3.67%).
  - The new topic's all-years counts (49 / 41 / 16 / 3 over 165) come from that table: the audit says `"source": "video-to-speech-synthesis topic table"`. So the review still uses it, but the Appendix does not say so.
  - SKILL "Reuse first", together with the shared table's own precedent of per-review prior-time keys (`prior_time_tally_lip-to-speech-synthesis-with-visual-context-attentional-gan`, `usual_approach_learning-individual-speaking-styles-...`, `population_decisions_generating-intelligible-...`), favours appending slug-suffixed keys over a new table.
- **Recommendation to the publisher:**
  - Preferred: do not publish a separate topic file. Append this audit's content to components/M06/video-to-speech-synthesis.json as slug-suffixed keys:
    - `prior_population_vocoder-based-speech-synthesis-from-silent-videos`
    - `usual_approach_at_target_time_<slug>`
    - `state_of_the_art_<slug>`
    - `known_item_recall_<slug>`
    - `tally_<slug>`
  - Keep the slug in `used_by`, and have the Appendix name the topic "video-to-speech-synthesis (prior-time route classification for this review)".
  - If the new file is published anyway:
    - Keep the slug in the old `used_by` (it is still the source of the all-years counts, and removal would break append-only).
    - Add a slug-suffixed pointer key in the old table (for example `superseded_for_<slug>`: "prior-time route counts in components/M06/video-to-speech-acoustic-route-and-grid-result.json").
    - Add one Appendix clause naming video-to-speech-synthesis as the source of the all-years counts.
  - In either case, drop `fulltext_snippet` / `snippet` from the published candidates as step 10 requires.

### 9. Minor: the M06 table cell does not match what the verdict credits

- **Location:** 13-components table, M06 "This paper" ("WORLD features: spectral envelope, aperiodicity, F0, voicing"); Verdict sentence 3 ("The network and WORLD-feature route (M06) is ahead").
- **Evidence:**
  - The M06 section says it is untested whether the WORLD targets or the encoder carry the gain. The cell names only the targets.
  - Target Sec. 2.3 says "The video encoder is inspired by [17]". The visual front-end is close to the GAN's, which narrows the main difference to the output route and decoders. This is usable attribution evidence that the review does not use.
- **Fix:**
  - Cell: "3D-conv and GRU network with WORLD-feature decoders (SP, AP, F0, voicing)".
  - Add the Sec. 2.3 point to the attribution sentence ("the encoder follows [2] (Sec. 2.3), so the output route is the main change; no variant isolates it").

### 10. Minor: the text does not say how rule (b) is met

- **Location:** M06 section, final sentence ("Verdict: ahead, by result on the matched seen-speaker condition").
- **Evidence:** Rule (b) needs the margin to exceed the run spread known for the benchmark. The text gives no spread and does not say that none is published. The label-matched gap is 0.119 ESTOI, from 0.448 against 0.329<!--calc-->.
- **Fix:** One clause: the label-matched gap of 0.119 ESTOI, with the same speakers and split ratio, is several times any reported GRID run-to-run ESTOI difference. Alternatively state that no spread is published and that the gap survives the independent re-scoring.

### 11. Minor: own arithmetic without the calc marker, and an ambiguous phrase

- **Location:**
  - M06 section: "reproduces both ESTOI values and halves the WER (Table IV)".
  - Verdict: "moves ESTOI by 0.007 to 0.013".
- **Evidence:**
  - "halves" is the reviewer's ratio (9.29 / 19.94 = 0.47). It reads as if re-scoring halved some earlier WER.
  - The ESTOI deltas are computed by the reviewer.
- **Fix:** "and gives it under half the GAN's WER (9.29% against 19.94%)<!--calc-->". Add <!--calc--> to the Verdict delta sentence.

### 12. Minor: "lone run" is stated as fact, and the "too small" judgment has no spread behind it

- **Location:** Verdict sentence 4; M02 section ("Each is a lone run ... too small to carry the authors' statement"); row `en.limitations`.
- **Evidence:**
  - The paper reports no seeds or repetitions (notes t75-t78). It does not say that each configuration was run once.
  - "too small" cites no run spread.
  - All four ESTOI deltas and all four PESQ deltas have the same sign across two inputs and two splits. The previous version said so ("All eight signs agree"); the revision dropped it, although it is the only repetition evidence the paper offers.
- **Fix:**
  - "with no repeated runs reported".
  - Restore the sign-consistency sentence, and either cite a GRID run spread or say the deltas cannot be separated from run-to-run variation because none is reported.

### 13. Minor: an authors' caveat is not credited

- **Location:** "Where the claims outrun the evidence", bullet 3 ("'Improvement over existing video-to-speech approaches' (Abstract) holds for seen speakers only").
- **Evidence:** In Sec. 3.2 the authors say the gap to [17] "is not as large" on unseen speakers, that ESTOI is "slightly better" and that "the PESQ scores are similar". Sec. 4 says "generally higher". The authors qualify the unseen result themselves. The review's own addition is the WER reversal from Kefalas.
- **Fix:** "The authors themselves call the unseen-speaker ESTOI gain slight and PESQ similar (Sec. 3.2); under one recognizer the GAN's speech has the lower WER [3]."

### 14. Minor: the M06 audit records decisions only for included candidates

- **Location:** audit M06 `candidates` (187, all `decision: null`) and `prior_population_<slug>`.
- **Evidence:**
  - Writer lessons require an include or exclude decision for every candidate. Only the 10 included priors, MyLipper and Lip2Wav are recorded.
  - Several prior-era candidates have no recorded exclusion reason: isca-hollenstein13_avsp ("Visual Control of HSMM based Acoustic Speech Synthesis", 2013), arxiv-1804.04121 and arxiv-1907.04975 (audio-visual enhancement), isca-milner07-viswien, isca-tamura18_avvc and isca-csapo17_ussynth. Each should be excluded under the stated rule (text-driven or marker input, audio input at test, or other sensor), but this is not shown.
- **Fix:** Add `population_decisions_<slug>` with one include or exclude reason per candidate first public before 2020-10, and per null-year candidate.

### 15. Minor: same-group priors are not recorded

- **Location:** M06 audit and Appendix.
- **Evidence:**
  - The target borrows its WORLD feature reduction and normalisation from its co-authors' earlier vocoder-based work (Sec. 2.2: "As done in [27]", "as in [28]"). [27] is Blaauw and Bonada 2017; [28] is Chandna, Blaauw, Bonada and Gómez, "A vocoder based method for singing voice extraction", ICASSP 2019.
  - Rule: search the authors' own earlier papers and count distinct earlier designs as same-group priors.
  - These works predict vocoder features from audio, so they fall outside the video population. The exclusion should still be recorded.
  - The review could credit the lineage: the WORLD-feature prediction design is the group's own, moved from audio input to video.
- **Fix:** Add a same-group line to the audit and the Appendix: "same-group priors: [28] (2019) and [27] (2017), vocoder-feature prediction from audio; excluded, audio input".

### 16. Minor: known-item recall wording

- **Location:** Appendix M06: "Known-item recall 1.0 (9 of 9 earlier synthesizers cited by the target)".
- **Evidence:** The target cites 10 earlier synthesizers ([10], [11], [13]-[15], [17], [19]-[22]). One, MyLipper [20], is not in the collection. The audit note says "seeds = the 9 ... present in the collection".
- **Fix:** "Known-item recall 1.0 (9 of the 10 earlier synthesizers the target cites; MyLipper not in the collection)".

### 17. Minor: claims.md spot-check

Rows 1-4, 6-9, 11, 14-16 and 18-20 match their quotes and locations. Problems:

- **Row 10:** the e2 quote displayed in claims.md does not show S4's 0.462 or S3's 0.354, which the average needs. The full notes entry e2 does contain them. The claim also says "other GRID speakers" while e1 says S1-S4 (finding 4).
- **Row 12:** t30 (Sec. 3, "four systems are trained based on the input ... and the presence of the VSR decoder") does not show that every variant keeps the WORLD targets. Sec. 2.3 / Table 2 do.
- **Row 22:** location "Sec. 2.5" with quote t79 (WER is provided). The claim's six-word grammar is in Sec. 2.1 (t-entry on the GRID structure).
- **Row 21:** duplicates t4 and t83 (the same sentence).
- **Rows 1 and 2:** t35 and t37 carry a wrong paper id (finding 7).
- **Fix:** Correct the mappings and the e1/e2 display as above.

### 18. Minor: process wording in notes.json

- **Location:** notes.json `questions[6].q`.
- **Evidence:** It begins "Triage: does Kefalas et al. re-score ...". "triage" is banned wording in any JSON value.
- **Fix:** Rephrase as "Does Kefalas et al. re-score Vid2Voc ...?".

### 19. Minor: legacy row fields contain a factual error

- **Location:** <slug>.row.json and <slug>.json, `evidence[8].statement` and `expert_true_value`.
- **Evidence:**
  - evidence[8] says the system reconstructs speech "using the STRAIGHT vocoder synthesis algorithm". Target Sec. 2.4 says "WORLD synthesis algorithm [18]".
  - `expert_true_value` claims "better quality and intelligibility than prior ... methods" without the unseen-speaker qualifier this review establishes.
- **Fix:** Replace "STRAIGHT" with "WORLD", and qualify `expert_true_value` with "on seen speakers", or drop the field.

### 20. Minor: references

- **Ref 2:** Vougioukas et al. 2019 has no pages. The DOI record gives 4125-4129.
- **Ref 7:** Kim et al. 2023 (ICASSP) has no DOI.
- **Mira et al.:** missing (see finding 2). It should be added as a reference, with a [later] label and a link to its published review.

### 21. Minor (optional): concurrent context for the standing

- **Location:** Verdict sentence 1.
- **Evidence:** Lip2Wav ([concurrent], six weeks later) reports ESTOI 0.535 on the same four GRID speakers (its Table 2; WER 14.08% with a commercial recognizer). Today's ESTOI best is not above it (Kefalas Table III maximum 0.532). This is in `standing.today` but not in the text.
- **Fix:** Optionally add: "a [concurrent] system reached ESTOI 0.535 on the same speakers within six weeks [8]".

## Answers to the specific checks

- **Dates and labels:** correct (see the verified list).
- **"New best" at first public:**
  - Supported on ESTOI, including the label-matched 0.448.
  - On WER it holds only under the Kefalas scoring of released samples; Mira's scoring reverses it (finding 1).
  - Earlier counterexamples hunted before 2020-04:
    - Ephrat 2017: averages 0.385; per speaker up to 0.462 on two speakers.
    - Le Cornu and Milner 2017: ESTOI about 0.43-0.44 on speakers 3 and 4 (listed in Ephrat Table 3).
    - Lip2AudSpec: PESQ 1.82 against 1.90.
  - None overturns the ESTOI standing.
- **Today:** 3.67% is not like-for-like in training data. 4.07% (end-to-end WGAN, paired GRID data only) is the comparable figure (finding 2).
- **Unseen speakers:** every number checks:
  - ESTOI 0.227 against 0.198.
  - WER 38.15 against 32.76 (Table VII).
  - PESQ 1.26 for both (Table VII); Table 3 gives 1.19-1.25 against 1.24.
- **The reversal and `ahead`:** it does not undo `ahead`, because rule (b) is per matched condition and the review restricts `ahead` to seen speakers. It does limit the standing sentence, which the review already does.
- **M06 `ahead`:**
  - Label-matched in the section (0.448), but not in the Verdict or slots note (finding 3).
  - Condition partly matched (same 4 speakers and split ratio for the GAN; the Ephrat condition is misdescribed, finding 4).
  - The arithmetic checks.
  - Coherent as "network plus WORLD route", once the table cell says so (finding 9).
- **M02:** the sides are not label-matched, and the review says so. The State of the art cell "–" is correct: no result with a text loss exists on the same task and condition (Kim 2023 is LRS2). extra.json contradicts it (finding 6). The usual-approach count needs repair (finding 5).
- **Audits and recall:**
  - New M06 topic: 5 of 10 confirmed, and each prior's route checks in its source.
  - Recall 9/9 is correct with the wording fix (finding 16).
  - Exclusion decisions are missing (finding 14).
  - The M02 table is append-only compliant: no published key or candidate was changed; one key was added.
  - Table replacement: see finding 8.
- **New rules:**
  - Standing comes first, with numbers: yes.
  - Pipeline vocabulary before the Appendix: none.
  - <!--calc--> marks: mostly present (finding 11).
  - `short` has no slot codes.
  - Body length: 6,620 characters.
  - `matched` is null except M06 (5 of 10, its own audit).
  - State of the art cell: M06 violates the condition rule (finding 2); M02 is correct.
  - Label-matched credit: see finding 3.
  - "single run": none.
  - M12 section: none.

## Counts

- 21 findings: 5 major (1-5), 16 minor (6-21, of which 8 is a publisher action and 21 is optional).
- Scores: procedure 7/10, final text 7/10.
