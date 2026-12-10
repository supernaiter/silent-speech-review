# Evaluator: a language model separate from the writer

Review: EMA2S (Chen et al., IEEE ISCAS 2021, doi:10.1109/ISCAS51556.2021.9401485, arXiv 2102.03786 v1 2021-02-07). Files checked: `<slug>.md`, `compact.md`, `claims.md`, `notes.json`, `<slug>.slots.json`, `verdict.json` / `<slug>.verdict.json` (identical), `<slug>.json`, `<slug>.row.json`, `extra.json`, `refs.json`, `<slug>.refs.json`, `<slug>.plan.json`, `<slug>.audit/*`. Sources: `work-aux/<slug>/src-v1/v1.txt` (v1, sha256 0a184009…, the same text as wiki v2 apart from the stamp), and the source text of Taguchi & Kaburagi 2018, Wu 2022, Wu 2024, Angrick 2018/2019 and Cao 2018 (`work-aux/<slug>/src-cao18`).

Gates rerun on a copy: check_review 0 FAIL, 1 WARN (read budget 20, caused by the append-only topic tables); verify_quotes 83 found, 0 missing, 12 unchecked; audit_tally OK on all three audits. Audits compared with `silent-speech-review/components/` at origin/main d9f4840: every published key and every `read_fulltext` entry is kept, the only added keys end with the slug (M02: 2, M06: 3, M12: 0), and there are no null pids. All 8 DOIs resolve to the stated titles. All Table I numbers in the review match v1 exactly (baseline 7.815/1.279/0.696/0.818; S I 8.264/1.259/0.679/0.796; S II 7.334/1.320/0.702/0.841; S III 8.445/1.303/0.697/0.831; EMA2S 7.176/1.350/0.716/0.868). The calc-marked arithmetic is correct: 5.7%, 11.3%, 8.2%, 2.2% and 3.2%. The body is 6,689 characters. `short` is 190 characters and has no slot codes. The Verdict opens with the standing and gives numbers.

Severity counts: High 3, Medium 8, Low 9 (20 findings).

---

## 1. High: the baseline-strength confound is missing
- **Location:** Verdict, sentences 1 and 3; M06 section ("so the final 8.2% MCD gain is not the end-to-end design's"); Where the claims outrun the evidence.
- **Evidence:** In §IV-B the authors state: "Note that we skip the dynamic features (delta features) and maximum likelihood parameter generation algorithm used in [15] because we have already considered the forward and backward time series of the input EMA data." notes.json already records this ("omits delta features and maximum-likelihood parameter generation"), but the review never uses it. The original system reported 4.801 dB mel-cepstrum distortion on mngu0 (Taguchi & Kaburagi 2018, Table 1, 1st–40th order mcep). The authors' re-implementation scores 7.815 dB on the NTT corpus. The only comparator in the standing is therefore a weakened re-implementation, so this is the strongest confound in the paper.
- **Fix:** In the Verdict, or as the first claims bullet: "The baseline is the authors' re-implementation without the delta features and MLPG of [2] (§IV-B), so the 0.64 dB MCD margin is over a weakened baseline<!--calc-->." Add a question asking for the baseline with MLPG.

## 2. High: the standing prose says "shared no measure", but MCD is a shared measure
- **Location:** Verdict, sentence 1 ("so it shared no measure with earlier work at publication and shares none today"); `verdict.json` `standing.basis`.
- **Evidence:** Earlier speaker-dependent EMA-to-speech work reports MCD. Taguchi & Kaburagi 2018: 4.801 dB on mngu0, with GMM-MMSE at 5.59 dB on MOCHA (their Table 1). Cao et al., Interspeech 2018 (text in `src-cao18`): 4.895 dB with WORLD. Liu et al. 2016 is target reference [14]. What is unshared is the corpus and split, not the measure. The category `no shared measure` can stand, because no matched corpus exists and MCD across corpora (and across MCD definitions; EMA2S does not state its order range) is not like-for-like. Taguchi says this about its own comparison: "more detailed comparison of different estimation methods using a unified articulatory-speech dataset is required". The prose sentence is still false as written. On "today": the review is right that Wu 2022's 18.5% listener WER is not like-for-like. It is on MNGU0, uses F0 extracted from the recorded speech with CREPE (Wu 2022 §4.1), adds palate-distance features and uses a different measure.
- **Fix:** Rewrite as "on a three-speaker NTT corpus that no other EMA-to-speech study reports on, so no matched comparison exists; earlier speaker-dependent EMA systems reported 4.8–5.6 dB MCD on other corpora [2] (and Cao 2018 if added), which cannot be set against 7.176 dB". Change `basis` to match.

## 3. High: the M02 "usual approach" tie (3 vs 3 of 7) is an artifact of the candidate pool, and the setting is not the one the audit claims
- **Location:** M02 Usual approach; 13-components row M02 ("Direct regression, tied with autoencoder latent (3)"); Appendix M02; M06 audit `tally_at_target_time_<slug>.setting`.
- **Evidence:** The M02 population is limited to candidates matched by latent, bottleneck or autoencoder wording (31 slot-filled, 40 keyword). That gives 7 earlier studies, so direct spectral regression shows up only 3 times. In the review's own M06 population, all 8 earlier EMA/PMA synthesizers with source text regress acoustic features directly and none uses a latent target. Every lip, ultrasound and EMG synthesizer outside the keyword pool does the same. The M06 audit states "Setting (one definition for M02, M06 and M12 in this review): decoders that synthesize speech audio from measured point-tracking articulography (EMA or PMA)". M02 actually uses all non-acoustic signals (video, ECoG, ultrasound) and M12 uses 16 multi-signal studies, so the stated single setting is not applied.
- **Fix:** Either use the M06 setting for M02 ("direct regression in 8 of 8 earlier EMA/PMA synthesizers with source text; latent target 0"), with cross-signal latent-target precedents named separately as in M06, or justify the wider population in the Appendix and drop the "tied" wording. Correct the `setting` string in the slug-suffixed M06 key to say what each slot really uses.

## 4. Medium: an auditory-perception study is counted as a production-system precedent
- **Location:** Verdict ("three earlier video and ECoG systems"); M02 Usual approach; Appendix M02 (speech-autoencoder latent 3 [5] [6] [7]).
- **Evidence:** Akbari et al. 2019 (Sci Rep, [6]) reconstructs speech from auditory cortex while participants listen, which is perception. The rules exclude perception studies when the setting is production, and EMA2S is voiced production. The remaining precedents are two video studies: Lip2AudSpec (arXiv 2017-10) and Uttam et al. (Interspeech 2019-09). The `standard` verdict survives on Lip2AudSpec.
- **Fix:** "two earlier lip-video systems [5] [7] (and one auditory-perception ECoG study [6], counted apart)". Update the Appendix counts (2 of 6 in production, or label [6]).

## 5. Medium: the M06 absence claim covers 24 studies but only 8 were classified; two target-cited or fetched priors are missing
- **Location:** Verdict ("the pretrained neural vocoder (M06) is new among EMA and PMA synthesizers (Appendix)"); Appendix M06.
- **Evidence:** The Appendix says 8 of 24 have source text and 16 are unclassified. The M06 audit has `fulltext_pattern: null` and an empty `recall_sample`, so the absence was never run as a keyword step over the whole collection with a recall sample. The 24-study list omits Cao et al., Interspeech 2018 (articulation-to-speech from EMA, WORLD; its text is in `work-aux/<slug>/src-cao18`) and Toda, Black & Tokuda 2004 (target reference [11], GMM mapping). Both are parametric, so the verdict does not change. The list does include isca-cao17_interspeech, which is a TTS system that integrates articulatory information. Whether that fits the inclusion rule ("synthesize speech audio from measured articulatory kinematics") is doubtful.
- **Fix:** "none of the 8 earlier EMA/PMA synthesizers with source text (of 24) used a neural vocoder". Add Cao 2018 and Toda 2004 to the population, or name them as missing priors. Run the main-text keyword step for neural vocoders over the whole collection and record a recall sample before calling it "new".

## 6. Medium: "a three-speaker NTT EMA corpus that no other study reports on" is unbounded
- **Location:** Verdict, sentence 1; `standing.task`; `standing.basis`.
- **Evidence:** The corpus comes from NTT (Okadome & Honda 2001, target reference [41]). Kaburagi & Honda, ICSLP 1998 (target reference [10]; the wiki record notes a 9-coil EMA at 250 Hz at NTT with articulatory-to-spectrum mapping) used NTT EMA material from the same laboratory. The authors' own arXiv 2011.01691 (target reference [38], Nov 2020, concurrent) uses EMA in speech enhancement. The sentence does not limit itself to EMA-to-speech results on this split, and nothing in the audits supports a corpus-level absence.
- **Fix:** "that no other EMA-to-speech study reports results on" (304/50 split), or name [10] as the closest NTT-corpus prior. Name the authors' [concurrent] 2020 study as same-group work.

## 7. Medium: the M12 row contradicts its own verdict, and "16" has no denominator (rule 10 judgment)
- **Location:** 13-components row M12 ("Listener tests in 16 earlier studies" | standard); `slots.json` M12 (`matched: null`, `matched_tier: "confirmed (prior to target)"`, a count inside `field`); Appendix M12.
- **Evidence:** On rule 10, removing `behind` is acceptable. The listener-test gap does not undo a conclusion the paper states. The paper's subjective claim is a quality preference: the A/B test is meant "to determine which one brings better signal quality" (§IV-A), and 10 participants chose between baseline and EMA2S on 15 pairs, giving 83% vs 17% (§IV-C.3). The intelligibility claim rests on STOI and CCR (§IV-A), and the review's critique does not reverse the relative ordering on those. The review describes the preference test correctly. The row, however, now says the usual approach is a listener test, which the paper does not run, while the verdict says `standard`. The 16 is also a precedent count from a topic whose inclusion rule admits only studies with listener tests, so it has no denominator and cannot show what is "usual". The Appendix reports 16 under "Prior to the target" with no population, and `field` shows a count although `matched` is null.
- **Fix:** Rewrite the usual approach so that the verdict follows from it ("objective scores; listener transcription in some earlier EMA/PMA systems, e.g. [2]"), give the EMA/PMA denominator (how many of the 24 ran a listener test), and take the number out of `field`. Keep the critique in "Where the claims outrun the evidence", where it is.

## 8. Medium: the first claims bullet aims at the wrong comparison and contradicts the second
- **Location:** Where the claims outrun the evidence, bullets 1–2.
- **Evidence:** The abstract claims that "joint mel-spectrogram and deep feature loss training can effectively improve system performance". That is EMA2S vs S II, and it improves all four metrics (7.334→7.176, 1.320→1.350, 0.702→0.716, 0.841→0.868). The bullet answers with S III vs S I ("the deep feature loss alone raises MCD from 8.264 to 8.445 dB"). S III has no mel loss and, per §IV-C.2, also adds the stage-1 spectral encoder (L(1)spec), which pretrains the shared decoder. Bullet 2 says exactly this ("its gains are not the loss's alone"), so the MCD loss cannot be the loss's alone either. The objection that holds is one run per system with 2–3% margins.
- **Fix:** "The joint-loss gain over S II is 2.2% MCD and 3.2% CCR from one run each; without the mel loss, the encoder-plus-deep-feature configuration (S III) is worse than S I on MCD (8.445 vs 8.264 dB)". Drop "alone".

## 9. Medium: the M02 state of the art is a different loss, superseded in the topic table, and reported selectively
- **Location:** M02 State of the art; M02 body ("The later reuse raises WER for tri-modal MRI-to-speech"); table row M02; `extra.json` M02 `state_of_the_art`.
- **Evidence:** In Wu et al. 2024 (§3.4) the deep feature loss aligns unimodal articulatory encoder outputs with each other ("to align unimodal encoder outputs"). The decoder target is HuBERT-Soft. EMA2S instead pulls an EMA embedding toward a spectral encoder's embedding, so calling it "this loss" overstates the match. The published M02 topic table has `state_of_the_art_history` marking this value as superseded by arxiv-2305.19603 (speech-unit targets, 50.7% LRS3 WER). The review restores the old value without saying why. Wu 2024 Table 4 also shows CER worsening with the loss (18.342 vs 17.240), and Table 3 shows it helping bi-modal MRI-to-speech (33.434 vs 39.239 WER). The revision cites only the adverse tri-modal MRI pair. The published version's "three of four pairs" was the balanced summary.
- **Fix:** Either use the topic table's current state of the art for speech-latent targets, or keep Wu 2024 as "a [later] cross-modal deep feature loss inspired by EMA2S" and report both tables evenly (WER lower in 3 of 4 pairs; CER higher in the tri-modal EMG pair).

## 10. Medium: known-item recall is copied from the stored tables and is internally inconsistent
- **Location:** Appendix M02, M06 and M12 ("Known-item recall 1.0"); `extra.json` `topics.*.known_item_recall`.
- **Evidence:** No audit has a slug-suffixed known-item key, so all three 1.0 values come from the stored tables. The writer lessons require this review's own run. The stored M02 record reads `recall 1.0` but lists four missed items, including pmc-6822609-3dcnn (Angrick, cited here as [4]). `extra.json` copies the same entry with `missed: []`.
- **Fix:** Run known-item recall for this review's seeds, store it under slug-suffixed keys, and report what it gives. Make `extra.json` agree.

## 11. Medium: the legacy row fields contradict the review
- **Location:** `<slug>.row.json` and `<slug>.json`: `expert_true_value`, `canon_before`, `delta_from_canon`, `position_in_field`, `practical_value`, `axes_moved`.
- **Evidence:** "Provides a more natural and intelligible ... baseline", "end-to-end neural vocoder architecture", "incremental but well-documented gains", "a significant improved lab baseline". The review finds intelligibility not shown by listeners, a frozen pretrained vocoder, single-run gains and a weakened baseline.
- **Fix:** Rewrite these fields in English to match the Verdict, or empty them as earlier fix_row runs did.

## 12. Low: "unadapted" and "voices a 513-bin spectrogram" go beyond the text
- **Location:** M06 Usual approach ("EMA2S voices a 513-bin spectrogram with Parallel WaveGAN pretrained on the Japanese JNAS corpus, unadapted (§III-A, §IV-A)").
- **Evidence:** §IV-A says only "The PWG used in this work was pre-trained under the Japanese corpus JNAS", with no statement either way about adaptation. §III-A says "This spectrogram will be transformed into a mel-spectrogram and then reconstructed back to waveform by the PWG model."
- **Fix:** "voices the mel-spectrogram derived from its 513-bin output with a Parallel WaveGAN pretrained on JNAS; no adaptation is reported".

## 13. Low: "the recognizer behind CCR is unnamed" needs to be precise
- **Location:** Where the claims outrun the evidence, bullet 3; Questions, item 1.
- **Evidence:** §IV-A cites [24], the "Speech recognition (version 3.8)" Python package (a wrapper around several engines). The package is named; the engine is not.
- **Fix:** "the engine behind the cited SpeechRecognition wrapper [24 of the paper] is unnamed".

## 14. Low: the "end-to-end" overreach is not raised
- **Location:** Where the claims outrun the evidence.
- **Evidence:** The title and abstract say the system "directly converts articulatory movements to speech signals", yet every loss (Eq. 1–2) is computed on spectrogram, mel-spectrogram or embeddings, and the PWG is pretrained on JNAS and used as given. §I only says the neural vocoder "allows further development in an end-to-end trainable system".
- **Fix:** Add one bullet: no training signal passes through the vocoder, so the system is a two-stage mapping and the "end-to-end" label describes inference only.

## 15. Low: reference details
- **Location:** References [2], [4], [5].
- **Evidence:** For [2], Crossref gives Interspeech 2018, pp. 2499–2503; the pages are missing. For [4], the text says "in 2018", but the entry gives only the 2019 journal version. The bioRxiv version 478644 was "posted November 27, 2018" (source text). For [5], the key is `akbari2018lip2audspec`, but the entry is arXiv 2017 only. The paper also appeared at ICASSP 2018 (believed pp. 2516–2520, doi:10.1109/ICASSP.2018.8461856; unverified here, so check it).
- **Fix:** Add the pages to [2], add the preprint line to [4], and add the ICASSP 2018 version to [5] after checking it.

## 16. Low: banned wording and a process note in JSON
- **Location:** `<slug>.plan.json` (key `inherited`; M12 `inclusion_rule`: "reused from the published topic table"); `extra.json` and `<slug>.json` `verification_status.m02_state_of_the_art` ("Open: ... no value from them is used here").
- **Evidence:** "inherited" and "reused" are on the banned list, and the brief covers plan.json keys. The `verification_status` entry is a note on the writer's process. The `fig4_bar_order` entry is a fact about the paper and can stay. (The bars are 0.83/0.82/0.88/0.80; mean(0.82, 0.88, 0.80) = 0.833 matches the 83% "average"<!--calc-->, so the order is resolvable.)
- **Fix:** Rename the key and phrase (e.g. `unchanged`, "topic table carried over"), and delete the "Open:" entry or restate it as a fact.

## 17. Low: "intelligibility untested" in `short` overstates
- **Location:** `verdict.json` `short`; row `expert_take_short`; `en.summary`.
- **Evidence:** §IV-A measures intelligibility with STOI and ASR CCR. What is missing is a listener intelligibility test with a natural-speech ceiling.
- **Fix:** "...; no listener intelligibility test."

## 18. Low: `extra.json` disagrees with the review
- **Location:** `extra.json` `topics`.
- **Evidence:** The M06 usual design reads "STRAIGHT, WORLD or MLPG" (MLPG is a parameter-generation algorithm; the review says MLSA). The M12 `state_of_the_art` is 43.75% intracortical (pmc-12369848), while the review's M12 state of the art is 18.5% from Wu 2022. The M12 `read_fulltext` lists four pids, while the Appendix says "Read in full for this review: [2], [3]".
- **Fix:** Align the three entries with the review.

## 19. Low: the 30.1% vs 18.5% juxtaposition in the M06 state of the art invites a comparison that is not like-for-like
- **Location:** M06 State of the art ("the BLSTM-WORLD lineage scored 30.1% there [2]").
- **Evidence:** Taguchi predicts F0 from EMA and tests on a 65-sentence mngu0 subset. Wu 2022 feeds F0 extracted from the recorded speech plus palate-distance features and tests on 60 utterances. Part of the 11.6-point gap comes from the added inputs.
- **Fix:** Append "with predicted F0" after 30.1%, or say the two differ in F0 source.

## 20. Low: same-group concurrent work is not named
- **Location:** M02 body or Appendix.
- **Evidence:** The rules ask for the authors' own earlier papers. Target reference [38] (Chen, Hung, Chuang, Sherman, Lu, Tsao, arXiv 2011.01691, Nov 2020, [concurrent]) adds EMA to speech enhancement, and [35] (electropalatography plus audio enhancement) is from the same group. Neither is in the setting (they take acoustic input), but neither is named or excluded explicitly.
- **Fix:** Name [38] as [concurrent] same-group work, excluded because it takes acoustic input.

---

## Items checked and found correct
- M06 deciding prior: Angrick et al. bioRxiv 478644 was "posted November 27, 2018" and decodes 40-bin logMel from ECoG during overt word reading, voiced by "a Wavenet vocoder" that "uses a much larger training corpus" (JNE version §2). Its design matches EMA2S's (spectral prediction plus a neural vocoder pretrained on a larger corpus), and it precedes the target by more than 6 months. The `standard` verdict holds.
- M02 precedents: Lip2AudSpec (arXiv 2017-10, bottleneck target, pretrained decoder), Akbari 2019 (bioRxiv 2018-06; see finding 4) and Uttam 2019 (2019-09, audio autoencoder decoder) are all earlier than 2020-08, and the quotes are verified. EMA2S's 44 references cite none of them. Its deep feature loss source is Germain et al. 2019 (speech denoising), as stated.
- Deep feature loss numbers: S I 8.264 → S III 8.445 dB MCD; S III beats S I on PESQ, STOI and CCR (1.303/0.697/0.831 vs 1.259/0.679/0.796). The conditions are as §IV-C.2 states: S III = S I + Espec + L(1)spec + L(2)df, with no mel loss.
- Wu 2022: 18.5% human WER (Table 3, HiFi-CAR), MNGU0 single speaker, CREPE F0 from the speech, 70 listeners with 120 transcriptions per model. Wu 2024 says it omitted EMA-to-speech "since existing models are already intelligible [3]". No later measured-EMA result with a lower listener WER was found. Systems that resynthesize from articulatory features inverted from audio (e.g. 2024 articulatory codecs) take estimated rather than measured EMA and are not comparable (unverified as a full search).
- Wu 2024: 18.091 vs 18.866 WER (Table 4) and 41.326 vs 39.005 (Table 3) are exact.
- No Japanese, no model names, and no "slot-filled", "pattern match", "keyword match", "ledger", "wiki" or "(inference)" before the Appendix in the review text.
