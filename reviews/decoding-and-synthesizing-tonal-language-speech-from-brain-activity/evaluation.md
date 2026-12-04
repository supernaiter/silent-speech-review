# Evaluation: Decoding and synthesizing tonal language speech from brain activity (Liu et al., Sci. Adv. 2023)

Evaluator: a language model separate from the writer
Date: 2026-12-01
Inputs checked: the review .md, slots.json, extra.json, verdict.json, row.json, claims.md, the three *.audit/ files; target text (WIKI papers/doi-10.1126-sciadv.adh0478/source/text.txt); comparator passages in the wiki (Zhang 2024, Berezutskaya 2023, Metzger 2023, Hueber 2007/2008, Tran 2009, Arthur and Csapó 2021, Tan 2023); published component tables in REVIEWS/components; Crossref for all 15 DOIs.

Summary: 3 must-fix, 7 should-fix, 5 minor. The two verdicts (M06 standard, M12 behind) survive. But the label-driven synthesis novelty claim, the M12 state-of-the-art line and the framing of the "which labels" critique need rewriting. The verdict should rest on precedents, not on "untested". The quotes I checked match the source exactly ("This is the first attempt to apply modulization…", "Our experiment results confirm…", 81.7–92.3%, 2.67–3.19 dB, 15.6–33.4%, 37.1–53.8%, 55.7–75.6%). All 15 DOIs resolve on Crossref with matching titles, volumes and pages. The bioRxiv DOI 10.1101/2023.11.05.562313 was posted on 2023-11-05.

---

## Must-fix

### 1. "Label-driven synthesis … none of 13 prior" holds only inside an intracranial boundary, and that boundary is not justified for a novelty claim
- **Location:** Verdict, sentence 3. M06 paragraph ("The synthesizer fed with decoded tone contours and syllable one-hots has no counterpart among 13 prior intracranial synthesizers…"). Table M06 note. slots.json M06 note ("labels fed to synthesizer: 0 of 13 prior"). Appendix, setting sentence ("the two synthesis topics cover the intracranial subset, the target's own signal").
- **Evidence:**
  - The rules say published reviews count precedents from any signal when deciding novelty, or the review must justify a narrower boundary explicitly. The tone topic in this same review uses any signal. Only the synthesis topics are cut to intracranial, and the stated reason ("the target's own signal") is not a justification. Its effect is to make the "0" possible.
  - The wiki holds earlier recognize-then-synthesize systems that use other signals:
    - Hueber et al. 2008 (isca-hueber08_segvocoder), ultrasound and lip video: "an HMM-based visual phone recognition step which provides target phonetic sequences … The phonetic target constrains the search for the optimal sequence of diphones that maximizes similarity to" the input. Decoded phonetic labels plus the residual input features drive synthesis. This is structurally the same hybrid as the target's tonal-syllable labels plus non-discriminative electrodes.
    - Hueber et al. 2007, Ouisper (icphs2007-hueber-ouisper): "Given the predicted phonetic sequence, speech synthesis can subsequently be envisioned as selecting phonetic units in the audiovisual corpus."
    - Tran et al. 2009, NAM (doi-10.21437-interspeech.2009-230): "HMM-based synthesis of the recognized context-dependent phone sequence".
    - Arthur and Csapó 2021 (arxiv-2104.14467) names the "indirect approach, meaning that lip-to-text recognition is followed by text-to-speech synthesis" as an established category, citing three works.
  - The published component table REVIEWS/components/M06/emg-to-speech-intermediate-target.json treats "text or phoneme" as an intermediate-target class for EMG-to-speech (26 of 54, pattern match, all years).
  - The published intracranial screening that this review reuses excluded "classification of 13 imagined words with playback of the class sound; no acoustic decoding" (M12 table, arxiv-2112.08569). A pure label-to-sound design is therefore removed from the 13 by construction, so the "0" partly reflects how the population was defined.
  - The closest intracranial counterpart is concurrent: Metzger et al. 2023 (Nature, 2023-08, doi 10.1038/s41586-023-06443-4) train an RNN "to predict a temporal sequence of discrete speech units" and synthesize from them.
- **Suggested fix:**
  - Verdict sentence 3 → "Driving the synthesizer with decoded labels is recognize-then-synthesize, used before in ultrasound and NAM interfaces [Hueber 2008; Tran 2009]; among intracranial synthesizers it has no prior (0 of 13) and one [concurrent] unit-based counterpart [Metzger 2023], and its benefit is not tested, so it is standard." Base the verdict on the precedents, not on "untested".
  - In the M06 paragraph, add one clause naming Hueber 2008 as the any-signal precedent.
  - In the Appendix, either justify the intracranial cut for M12 only (null practice is signal-specific) and state that the M06 novelty count was checked across signals, or report the any-signal precedents.
  - Add the new references (Crossref-check them; the wiki pids are above).

### 2. The Verdict contradicts itself on which labels drove the synthesizer, and the Methods do name decoder outputs
- **Location:** Verdict sentences 1 and 5. "Where the claims outrun the evidence" bullet 1. Question 1. extra.json open_items.
- **Evidence:**
  - Verdict sentence 1 says "decoded labels drive the synthesizer". Sentence 5 says "the paper does not say which labels drove the synthesizer at test".
  - The Methods (Mel spectrogram synthesis model) state: "The first input stream was a combination of the outputs of the tone decoder and the syllable decoder, so-called tonal syllable labels." The Discussion adds "the labels from all the discriminative electrodes as the input layer". As written, the paper says decoded labels. What it does not say is which trained model and which trials produced the 160 scored sounds, and whether training used ground-truth (teacher-forced) labels.
  - The bullet's strong form ("listeners could not recover the tone this often") ignores two alternatives. First, the scored sounds may come from a best run: Results report "the highest accuracy was 91.4% (PA5)" against means of 55.7–75.6%. Second, the non-discriminative stream may carry pitch.
  - The two ranges are also cut differently. 81.7–92.3% is the range over the four tones (Results: "The mean IA of the four synthesized tones ranged…"). 0.60–0.81 is the range over participants (Fig. 3B). The argument still holds, because even the lowest per-tone IA exceeds the highest per-participant accuracy, but the text should say how each range is cut.
  - The point is stronger than the review makes it. Synthesized IA (81.7–92.3%) almost matches ground-truth IA (85.3–93.1%), and per-sound IA of synthesized and real speech correlate (r = 0.70, n = 160, Fig. 4D). That is what one expects if the tone in each scored sound followed the participant's actual production, not a decoder that is wrong on 19–40% of trials.
- **Suggested fix:**
  - Verdict sentence 5 → "…more often than the neural tone decoder was right (0.60–0.81 across participants, Fig. 3B), and almost as often as for real speech (85.3–93.1%). The Methods name decoder outputs as synthesizer input but not which model run or trials produced the 160 scored sounds."
  - Change "could not" to "would rarely".
  - Reword Question 1 to: "Did the scored sounds use labels decoded for that trial by the mean-accuracy model, a best run, or ground truth (as in training)?"

### 3. The M12 state-of-the-art line cites a text-decoding WER, not a synthesis evaluation, and leaves out the deciding conditions
- **Location:** M12 "State of the art" line. Table M12 SOTA cell. extra.json M12 state_of_the_art.
- **Evidence:**
  - Zhang et al. 2024 report "WER for 10 offline-decoded tonal sentences with a vocabulary of 40 high-frequency Chinese characters is 21% (chance: 95.3%) averaged across five participants". This is brain-to-text with a language model, and no speech is synthesized.
  - The rules require the SOTA line to cite a result on the slot's own step, here a null for synthesized speech, and to state guidance or LM, vocabulary, number of classes and chance. The line omits the LM, the 40-character vocabulary and the 10 sentences.
  - The same group's later work does not synthesize speech, so it cannot show the state of the art in null references for synthesis.
- **Suggested fix:** Cite a later intracranial synthesis study that scores synthesized output against a decoder-level null, with its conditions. One option is the published M12/M06 synthesis tables' later entries, such as pmc-12369848-voice-synth-np (2025: listener WER 43.75% open transcription, 94.34% in a six-option choice, one participant with ALS, 256 intracortical electrodes); check whether it reports a null. If Zhang 2024 is kept, move it to the M06 paragraph and give its full conditions.

---

## Should-fix

### 4. Berezutskaya et al. is prior by preprint date but is treated as concurrent and is missing from the 13
- **Location:** Appendix M06 synthesis and M12 topics. extra.json prior_period_counts (13 studies). Synthesis audit, "concurrent_decoders_2023": "doi-10.1088-1741-2552-ace8be (2023)".
- **Evidence:**
  - The published M12 table records Berezutskaya et al. (J Neural Eng 2023, doi 10.1088/1741-2552/ace8be) with "first_public": "2022-08" (bioRxiv). That is before this review's cutoff of 2022-12-09.
  - It reconstructs mel spectrograms from HD ECoG and tests them "against a non-parametric permutation null".
  - The rules judge timing by first public date including preprints, so it is prior. With it, the M12 count becomes 10 of 14 and the M06 synthesis count gains one spectrogram-regression study (verify against its Methods).
- **Suggested fix:** Add it to both prior populations and update the Verdict, table, Appendix and extra.json counts. The verdicts do not change.

### 5. The authors' "first" claim is paraphrased, not quoted, and its support covers only tone-addressing decoders
- **Location:** Verdict sentence 2 ("the authors' claim to the first ECoG tonal-language decoder holds (Appendix)").
- **Evidence:**
  - The paper says: "This study is the first attempt at speech sound synthesis and text decoding from ECoG in a tonal language." (Discussion, para. 2). The rules ask for claims to be quoted in full.
  - The supporting count (none of 5 prior tone decoders is intracranial) covers only decoders that address tone. An intracranial Mandarin decoder that ignores tone would also falsify the claim. I found no prior one in the wiki.
  - Tan et al., "Decoding Chinese phonemes from intracortical brain signals…" (arxiv-2305.08354, 2023-05), is an intracortical Mandarin phoneme decoder and tone does not appear in its text. It is [concurrent] and not ECoG, so it does not falsify the claim, but it should be named as concurrent tonal-language intracranial decoding.
  - Lu et al. 2023 (same group, ECoG) is also [concurrent]. Crossref shows no earlier preprint of it. A 2022-04 bioRxiv on laryngeal motor cortex (10.1101/2022.04.12.487725) concerns perceptual decision, so it is outside the setting.
- **Suggested fix:** Quote the sentence. Add to the Appendix: "no prior intracranial decoder of a tonal language in the wiki, whether or not it addresses tone; [concurrent]: Tan et al. 2023 (intracortical, phonemes), Lu et al. 2023."

### 6. An outside-ledger prior found by the audit is not named
- **Location:** Appendix, tone topic ("Outside the ledger: Guo and Chen 2022").
- **Evidence:** The tone audit's outside_ledger_prior also lists Zhang, Li and Chen 2020, "EEG-based Classification of Imaginary Mandarin Tones" (EMBC 2020, doi 10.1109/EMBC44109.2020.9176608; Crossref: Zhang, Li, Chen, 2020-07). The rules say to name priors that are missing from the ledger.
- **Suggested fix:** Add it next to Guo and Chen 2022 as tone-only classification from EEG, outside the ledger.

### 7. The tone "usual approach" counts only decoders that discuss tone explicitly, so "tone implicit 1" is an artefact
- **Location:** M06 "Usual approach" line. Table M06 cell. Appendix prior designs.
- **Evidence:**
  - The inclusion rule needs the tone term three or more times outside the references. Mandarin word or character decoders that leave tone implicit are therefore mostly excluded as mentions. One example is "Using Lip Reading Recognition to Predict Daily Mandarin Conversation" (ieee-9777678-dmclr, 2022, excluded as a mention). CMLR and LRW-1000 lip readers and Mandarin sEMG word recognizers are others.
  - Before 2022-12, the most common way a tonal-language decoder handled tone was probably to fold it implicitly into word or character targets, not to classify tone alone (2 of 5).
- **Suggested fix:** Say "Of 5 prior decoders that address lexical tone explicitly…" and add a short clause that Mandarin word and character decoders leave tone implicit and are not counted.

### 8. Appendix inclusion counts disagree with extra.json, and one concurrent decoder is unnamed
- **Location:** Appendix tone topic ("12 included (5 prior, 3 [concurrent], 4 [later] read or merged versions)").
- **Evidence:**
  - extra.json lists 3 [later] decoders (Zhang 2024, Qian 2025, LTA-L2S). The 4th is the Zhang 2024 preprint, which the audit marks "same study". Unique studies are therefore 11 included, or the sum does not match the "versions merged" claim.
  - The third concurrent decoder (Wu et al. 2023, sEEG tone classification, doi-10.1101-2023.11.12.566678) appears in extra.json but not in the review.
- **Suggested fix:** Give unique counts (5 prior, 3 concurrent, 3 later, plus 1 merged version) and name Wu 2023 [concurrent] in the Appendix.

### 9. row.json has empty or wrong metadata fields
- **Location:** decoding-and-synthesizing-tonal-language-speech-from-brain-activity.row.json, "en" block.
- **Evidence:** "speaker": "Not stated", "session": "Not stated", "mode": "Not stated", and empty task, vocabulary, key_result and limitations. The paper does state these: per-participant models; one intraoperative session; overt, offline; 8 tonal syllables (ma/mi × 4 tones); tonal-syllable accuracy 55.7–75.6% and MCD 2.67–3.19 dB.
- **Suggested fix:** Fill the fields from notes.json, for example speaker "Speaker-dependent (5 participants)", session "Single intraoperative session", mode "Overt, offline", vocabulary "8 tonal syllables".

### 10. The "too weak for general DNN" critique leans on a citation that does not carry it, and the data size is understated
- **Location:** "Where the claims outrun" bullet 3.
- **Evidence:**
  - Lu et al. 2023 report pairwise tone decoding that peaks at 66.7% (chance 50%). This shows that linear decoding is possible, not that it beats the target's deep baselines. The valid point is that no linear or shallow baseline was run.
  - "Trained on 160 trials" is also incomplete. Each trial holds three repetitions ("60 repetitions … per tonal syllable", Methods, Experimental task), and the snippets are cut per consonant onset. That makes up to 480 samples per participant.
- **Suggested fix:** "…the baselines are deep networks on 160 trials (480 repetitions); no linear classifier is reported." Drop the Lu clause, or keep it only as "[concurrent] same-group linear decoding". This also saves characters.

---

## Minor

### 11. Process wording in JSON and the Appendix
- **Location:**
  - slots.json M12 matched_tier "pattern match (published screening, redrawn)".
  - slots.json notes "Inherited." (M01, M03, M04, M08, M11, M13).
  - extra.json tiers "designs from the published screening" and "null design from the published screening".
  - extra.json open_items: "were not available", "Guo and Chen 2022 is cited from its abstract".
  - Appendix: "(published table, appended)", "Every study was screened on content".
- **Suggested fix:**
  - matched_tier → "pattern match".
  - Replace "Inherited." with a content note, for example "Cued overt syllables, 160 trials".
  - Reword open_items as facts about the sources: "Supplementary fig. S1 and the code deposit (restricted access) not consulted; Guo and Chen 2022: abstract only."
  - Drop "(published table, appended)" from the Appendix.
  - Keep the recall figures; the rules require them.

### 12. The M12 denominator includes 2 unclassified studies
- **Location:** M12 usual approach, table, Appendix.
- **Evidence:** "Null or chance reference 9, no null 2, unclassified 2."
- **Suggested fix:** Write "9 of 11 classified (13 in the population)", or 10 of 12 after finding 4.

### 13. The CSSMCM precedent is a cascade, not parallel streams
- **Location:** Verdict sentence 2, M06 paragraph.
- **Evidence:** CSSMCM predicts tone from "both video and pinyin sequence" (Sec. 1). The tone stream depends on the decoded segmental stream, whereas the target decodes tone in parallel from disjoint electrodes. It is still a valid precedent for a separate tone module.
- **Suggested fix:** "a separate tone sub-network (cascaded after pinyin) already exists…". Only about 20 characters.

### 14. Electrode selection by discriminability is named as part of the change but never compared
- **Location:** Verdict sentence 1.
- **Evidence:** Selecting speech-responsive or discriminative electrodes is common in prior intracranial decoders. The review offers no count or precedent.
- **Suggested fix:** Drop "over electrodes chosen by discriminability" from the change statement, which saves characters, or note that it is common practice.

### 15. The Feng et al. range needs its unit made explicit
- **Location:** M06 paragraph ("38.48-52.75%, 407 syllables").
- **Evidence:** These are per-participant tone prediction accuracies, four tones, chance 25%. Chance is not stated, unlike for Lu.
- **Suggested fix:** Add "chance 25%".

---

## Checks that passed
- **Tone topic plausibility:** 343 pattern matches resolve to 12 included, 272 excluded and 59 later not screened, which sums correctly. The exclusion reasons add to 272. Five prior decoders that address tone explicitly is plausible. With item 6 the count is 6, and Guo and Chen is a 7th outside the ledger. CSSMCM, Li and Chen 2020, Srisuwan 2020, SSRNet and LipSound2 are correctly dated and classed.
- **First-ECoG claim:** I found no counterexample before 2022-12-09. Other Chinese sEEG and ECoG decoders (Feng, Wu, Tan, Lu) are concurrent.
- **M12 "behind":** at least 3 comparable priors are named (Anumanchipalli 2019, Angrick 2019, Herff 2019). The best of them, Herff 2019, was read, and its quote "We repeated this approach 1,000 times for each participant to establish a baseline of randomized reconstruction" matches. The rule is stated explicitly ("9 earlier studies meet the condition"). The verdict follows the rules.
- **"First modularization" quote:** exact ("This is the first attempt to apply modulization of the different steps in speech-language BCI.", Discussion para. 4). The contradiction by Anumanchipalli 2019 (two-stage) and Moses 2021 (separate detection, classification and LM modules) is sound. Both are prior and read.
- **Electrode-selection leakage:** correct. Methods (tone and syllable discriminative electrode selection) give F and t tests over all time points with no train/test restriction.
- **Qian 2025 SOTA line:** like-for-like. Four tones, chance 25%, median 69.1%, one participant, no LM, 394 syllables, and the target's per-participant tone accuracy is given beside it. Adding "overt reading, 10-fold CV" would complete the conditions, at about 25 characters.
- **No disclaimers or model names** in the review body.

## Character budget (body 6,949 / 7,000)
Fixes 1, 2, 3 and 5 add about 350–450 characters. Suggested cuts, about 600 characters in total:
- Shorten "CSSMCM predicts tones before characters (CER 32.48% against 34.07% without tone) [2], and Guo and Chen 2022 [8] decode tones and vowels as separate four-class problems from fNIRS." (199 characters) to "Guo and Chen 2022 [8] classify tones and vowels separately from fNIRS." (about 75 characters).
- Delete the "4 × 416 extension" bullet (185 characters). It mostly restates the authors' own caveat on naturalistic speech, and the 32% result already appears in the M06 paragraph.
- Delete Question 3, "What MCD does a class-mean spectrogram reach?" (47 characters). It is already covered by the inference sentence and by "needs next" M12.
- Drop the Lu clause in bullet 3 (item 10, about 75 characters).
- Drop "over electrodes chosen by discriminability" in the Verdict (item 14, about 45 characters).
- Trim the M04 "needs next" bullet to "M04: test the tone stream on attempted or mimed speech." (about 80 characters saved).
