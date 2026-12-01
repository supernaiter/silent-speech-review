# Evaluator: a language model separate from the writer

Date: 2026-12-01. Target: Silva et al., Nat Biomed Eng 8:977-991 (2024), doi:10.1038/s41551-024-01207-5.
Checked against: target text (wiki `pmc-11554235-bilingual`), figure source data and Supplementary Information in `reader/supp/`, the comparator sources in the wiki (Moses 2021, Afouras 2020, Hong 2023, Zinonos 2023, Inoue 2025, Molinaro 2023), `curated.json`, both audits, the slots, extra and row JSON, and published reviews in `silent-speech-review` (same yardstick). DOIs were checked on Crossref.

Body length is 6,980 of 7,000 characters, so every fix below has to free the space it uses. Suggested cuts are in the last section.

## Findings

### 1. must-fix: P = 0.03 is attributed to the wrong model
- **Location:** "Where the claims outrun the evidence", bullet 2 ("the English-trained syllable model's cross-language drop gave P = 0.03").
- **Evidence:** Results, Fig. 3j: "P = 0.08 and P = 0.03, two-sided Mann–Whitney U-test, for train English (Spanish) and test Spanish (English), respectively". So P = 0.03 is the Spanish-trained model tested on English, and P = 0.08 is the English-trained model tested on Spanish. The source data agree when each test language is compared across training languages: a permutation Mann–Whitney test gives about 0.03 for test English (Spanish-trained vs English-trained) and about 0.10 for test Spanish. The drop goes the same way in both directions. Medians are 56.5 → 50.8 for the English-trained model and 53.8 → 48.1 for the Spanish-trained model (inference, from SD_FIG3_Panel_j.csv).
- **Fix:** "the Spanish-trained model tested on English gave P = 0.03 (P = 0.08 the other way; Fig. 3j)". The stronger point is that the cross-language drop is about 5–6 points in both directions (inference). Quote the authors' own wording, "compelling evidence that a shared syllable representation …" (Results), as the overreach.

### 2. must-fix: "The language model does most of the choosing" contradicts the review's own numbers
- **Location:** M07 section, first evidence sentence. The same idea appears in the Verdict ("chance-level choice …") and the row `limitations`.
- **Evidence:** Medians over 21 blocks recomputed from SD_FIG1_Panel_c.csv: chance 57.1, neural-only 75.0, full system 87.5. All three are confirmed. Neural evidence alone adds +17.9 points over chance, and the language model then adds +12.5. In error terms, the neural classifier removes 42% of chance-level language errors (42.9% → 25.0%), and the language model then removes half of what is left (→ 12.5%) (inference). The numbers do not support "most". The authors' own conclusion ("illustrating the importance of language modelling in choosing the correct language", Results, Fig. 1c) is not credited before it is reused.
- **Fix:** "Neural word probabilities alone already pick the language in a median 75% of phrases against 57.1% chance; the language model adds 12.5 points (inference, Fig. 1c source data), as the authors stress (Results)". Keep the masking point, but describe it correctly (finding 9).

### 3. must-fix: the Fig. 3g null is not low-power, and the trial count can be derived
- **Location:** Verdict ("rests on low-power null tests"), "Where the claims…" bullet 2 ("with the trial count not given … Low-power nulls do not show sharing"), Questions for the authors Q1, and the row `limitations`.
- **Evidence:** Every fold accuracy in SD_FIG3_Panel_g.csv is a multiple of 1/104 (e.g. 55.77 = 58/104, 47.12 = 49/104). That gives 104 test phrases per fold and about 1,040 trials over the 10 folds (inference). The reported 99% CI (49.0, 55.8%) is tight. The classifier rules out phrase-level language accuracy above about 56%, so a power argument does not apply. The authors' own wording is already hedged ("cannot strongly distinguish between languages", Results).
- **Fix:** Change the critique to what the data can carry. One whole-phrase classifier at chance does not support the Introduction's "no language-specific electrodes". The syllable test (finding 1) shows a consistent cross-language drop that the 0.01 cut-off hides. Drop Q1 or replace it, for example: "Were the 10 syllable-test folds independent sessions?" Change "low-power null tests" in the Verdict and row to "a single null classifier and a sub-threshold cross-language drop".

### 4. must-fix: the M03 state of the art "direction matches" rests on a pretraining-hours confound
- **Location:** M03 "State of the art" line, and "Direction matches video work; scale does not".
- **Evidence:** Zinonos 2023 Table 1: English-only pretraining used 1,333 h and Spanish monolingual pretraining 204 h ("Pre-Trained Data (Hours) 1 333 … 204"). The 35.9 vs 47.2 CER gap is therefore largely a 6.5-fold difference in data. At matched hours (§5.3, "Monolingual pre-training surpasses multilingual with same hours") same-language pretraining wins for Spanish (47.2 vs 49.6, Multilingual MH). The target pretrains both languages on equal data (4.33 h each) and finds no difference. The best Spanish value in that table is 32.8 (Multilingual RE), not 35.9.
- **Fix:** State the hours: "35.9% CER after 1,333 h of English pretraining against 47.2% after 204 h of Spanish (62 h fine-tuning)". Replace "Direction matches video work" with "at matched hours, video work favours same-language pretraining (Zinonos §5.3); the target's equal-data result does not", or with "not comparable". If the line is meant as the best Spanish value, cite 32.8 (Multilingual RE).

### 5. must-fix: Inoue 2025 is not "many-speaker" on the transfer side
- **Location:** M03 "State of the art" ("Both are many-speaker and offline, unlike the target").
- **Evidence:** Inoue 2025 §3.4, "Calibration on a single-subject EMG English dataset", uses Gaddy et al., "recordings from a single English speaker". The pretraining data are from many Japanese speakers. The reported metric is phoneme error rate, and the target's is word accuracy.
- **Fix:** "pretrained on many Japanese speakers, calibrated on one English EMG speaker, offline, phoneme error rate".

### 6. should-fix: M07 "standard" is consistent with the rules, but the reason is incomplete
- **Location:** Verdict sentences 2–3, M07 closing "Verdict: standard.", and the M07 slot note.
- **Evidence (yardstick):** Published reviews rate single-participant designs that are new to the ledger as `standard`. Examples: Metzger 2022 spelling, M04 "No prior code-word letter code; one participant"; Willett 2021 handwriting, M04 "New design, one participant"; the wireless synthesis BCI, M06 "Earliest in ledger; one participant". `ahead` has been given only with repetition across participants (Moses 2019 Q&A, M07: "gain in 3 of 3 participants") or across datasets. So `standard` is the right label here, and changing it to `ahead` would break the yardstick. The rules, however, require the review to say which repetition a single-participant study has and why it is not enough. The text instead lists weaknesses after a "but". The available repetition is 21 online blocks on the same 56 in-corpus phrases. The weakness that decides the case is that the language-model score selects the language and the test phrases are in that language model's corpus, so the selection mechanism itself is inflated.
- **Evidence (counterexamples to novelty, any-signal rule):** Acoustic language recognition has long chosen the language by competing language-specific language-model scores over parallel decoders (PPRLM). Examples in the wiki: Gauvain et al. 2004 (`isca-gauvain04_interspeech`), Toledano et al. 2007 (`isca-toledano07_interspeech`) and BenZeghiba et al. 2008 (`isca-benzeghiba08_interspeech`, excluded as a mention). The original is Zissman 1996, IEEE TSAP 4(1):31-44, doi:10.1109/tsa.1996.481450 (Crossref confirmed). The setting excludes acoustic-only input (40 studies), but neither the text nor the Appendix explains why the narrower boundary is used for a novelty count. No counterexample was found inside the setting: the only `lm_score_competition` pattern hits are the three target versions. Afouras 2020 classifies language directly from lips without a language model. Hong 2023 uses a language classifier that feeds the decoder. Luo 2020 uses an auxiliary language-identity task. The Kaggle Cantonese AVSR (code-switched commands) uses a joint model.
- **Fix:** Rewrite the Verdict clause along these lines: "Score competition is absent from the 24 prior decoders in this setting (Appendix) but is the PPRLM design of acoustic language recognition (Appendix); its only repetition is 21 blocks of one participant on phrases inside the scoring language model's corpus, so it is standard." Add the PPRLM sentence and the reason for the boundary to the Appendix, which does not count toward the 7,000 characters.

### 7. should-fix: the Moses 2021 comparison needs its conditions on both sides
- **Location:** Verdict sentence 4 ("178-word bilingual decoder at 25.0% … level with … 25.6% on 50 English words").
- **Evidence:** Moses 2021: median over 15 sentence blocks of 10 trials, 50-word classifier, Viterbi with a crowdsourced language model, 60.5% WER without the language model; only five false detections were excluded. Target: median over 21 blocks, a 104-class classifier (the 178 words include conjugations resolved by the language model), 70.6% WER without the language model, and 7 of 168 self-reported error trials excluded (Methods, System evaluation). The test phrase selection was "Similar to our previous work" (target Methods), so both values are on in-corpus phrases. "Level with" holds only after language modelling. Neural-only error is 10 points worse (inference), which supports the review's language-model-dependence theme.
- **Fix:** "… 25.0% median WER (104 classes, 178 words with conjugations; 7 of 168 trials excluded), level with the same participant's 25.6% on a 50-word set [2]; without the language model, 70.6% against 60.5%".

### 8. should-fix: the Afouras 2020 state of the art omits chance
- **Location:** M07 "State of the art".
- **Evidence:** Afouras 2020 Table 2 caption: LRS3-Lang+ average over 14 languages, "chance = 7%"; 84.0% is the 3×BLSTM-SAP result on 30 s, where the 30 s clips are merged from shorter clips. The target's chance is a median 57.1% (Fig. 1c source data). Afouras also reports a two-class test on bilingual speakers (Fig. 3, 5 s, chance 50%). That test is closer in class count, but its values are only in a figure.
- **Fix:** Add "(chance 7%)" and "(chance 57.1%)". The other conditions are stated correctly.

### 9. should-fix: masking is attributed to "that baseline"
- **Location:** M07 section: "that baseline was trained with off-language outputs masked out of the loss".
- **Evidence:** Methods, Classification: the masking applies to the single classifier used in every condition, online and neural-only. It is not a property of the baseline. Masking means the classifier was never trained to separate languages, which handicaps any neural-only language choice. That is the actual point.
- **Fix:** "the classifier was never trained to separate languages: off-language outputs were masked out of its loss (§ Methods, Classification)".

### 10. should-fix: the authors' Fig. 4f data already show what the "(inference)" asks for
- **Location:** "Where the claims…" bullet 4 ("without a non-speech pretraining control, participant-level features explain the gain as well … (inference)").
- **Evidence:** SD_FIG4_Panel_f.csv at 0.079 h: acoustically different pretraining 36.4%, semantically similar 41.3%, none 11.2%, acoustically similar 59.9%. Pretraining on acoustically unmatched words from the same participant already recovers most of the gain over no pretraining. Fig. 4b (English ≈ Spanish) points the same way.
- **Fix:** Cite these values. "Acoustically different pretraining already gives 36.4% against 11.2% without pretraining after 0.08 h (Fig. 4f source data)" carries the point with data rather than inference. The non-speech control can stay in "What the field needs next".

### 11. should-fix: credit the authors' own test on the Fig. 4e pairs
- **Location:** "Where the claims…" bullet 3.
- **Evidence:** Results: "the pairwise MCD between each word in the acoustically similar set and the corresponding word in the test set was significantly lower than that of the acoustically different set … (Fig. 4e; P = 0.004 …)". The review's estar–store 8.65 vs estar–go 7.78 is correct (SD_FIG4_Panel_e.csv), and so are tu–to at 0.0 and the not–no and you–yo pairs. The source data column is labelled `handpickedbest_set`, which supports "hand-picked".
- **Fix:** Before the counterexample pair, add "although the set differs on average (P = 0.004, Fig. 4e)". The critique stands because of the near-homophones and the 0-h evaluation.

### 12. should-fix: the production-only boundary needs one sentence of justification and its effect stated
- **Location:** Appendix setting paragraph (both slots).
- **Evidence:** The boundary is applied the same way in both audits: same inclusion rule, same 24 priors, and the same two listened-speech decoders excluded (`pmc-4319403-bilingual`, Correia 2015 EEG cross-language listened words; `pmc-11324895-coherent`). Under the any-signal rule, Correia 2015 (in the ledger) and Correia 2014 (target ref. 68) are earlier neural cross-language decoders, so the M03 "one neural prior" would become three. The M03 verdict does not change. Project scope (AGENTS.md, 2026-10-06) says listened-speech neural decoding is not to be excluded for that reason alone, so the narrower boundary has to be argued. The argument is available: the target's claim concerns articulatory representations in attempted speech.
- **Fix:** In the Appendix, add: "Listened-speech decoders are excluded because the target's claim concerns production; counted with them, the neural priors for M03 are three (Correia 2014, 2015), verdict unchanged." Also note that Molinaro 2023 and Afouras 2020 classify language rather than decode content, so the inclusion rule should name language-identity decoders explicitly.

### 13. minor: process notes in JSON fields
- **Location:** `<slug>.slots.json` M03/M07 `matched_tier`: "pattern match (not shown: curated counts in the Appendix)". `extra.json` / `<slug>.json` `usual_approach.note`: "… matched set to null in slots.json (curated counts)".
- **Evidence:** These are statements about our own pipeline in published JSON. The tier "pattern match" also mislabels the counts: 16/24 and 12/24 are content-screened design counts, as the text says ("curated").
- **Fix:** Set `matched_tier` to a plain tier label, or set `matched` to 16 and 12. The rules allow that, because these are design counts with a denominator at the target's time (24), and the table would then show them. Remove the "matched set to null" clauses.

### 14. minor: same-group priors are incomplete
- **Location:** Appendix, "Same group: 8 earlier decoders"; audit `same_group_priors`.
- **Evidence:** Anumanchipalli, Chartier & Chang 2019 (Nature, `doi-10.1038-s41586-019-1119-1`, same lab, English-only synthesis decoder) is in the wiki but not in the list. The conclusion does not change.
- **Fix:** Count 9 and add the pid.

### 15. minor: fairness wording on concessions the authors make themselves
- **Location:** Verdict ("with chance-level choice at the first word"), and "What the field needs next" M07 ("code-switched replies").
- **Evidence:** The authors report "chance classification at position 1" themselves (Results). They also propose code-switching language models and word-level language decoding (§ Discussion: "Future studies may explore a neural code-switching signal or utilize code-switching language models…").
- **Fix:** Add "(authors' own finding)" or "as the authors report", and add "as the authors propose (§ Discussion)" to the M07 next-step.

### 16. minor: in-corpus link to Moses 2021
- **Location:** "Where the claims…" bullet 1 ("as with the group's earlier crowdsourced model [2]").
- **Evidence:** The notes entry p2 shows only that the Moses language-model corpus was restricted to the 50 words. The support for "test phrases in corpus" in both studies is the target's own "Similar to our previous work 13, to form the bilingual test phrases…" (Methods, Phrase-decoding task).
- **Fix:** Cite that target passage instead of, or next to, [2].

### 17. minor: Molinaro title differs on Crossref
- **Location:** Reference 5.
- **Evidence:** Crossref now gives the title "Early language dissociation in bilingual minds: Non-invasive magnetoencephalography evidence through a machine learning approach". The cited title is that of v1 (2023-03-24), which the review read.
- **Fix:** Optional: add "(v1 title)".

### 18. minor (informational): a [concurrent] neural bilingual decoder outside the wiki
- "Cortical and Subcortical Articulatory Representations of Two Languages Revealed by Speech Decoding Based on sEEG", doi:10.1145/3691521.3691534, 2024-08, is [concurrent]. Only its Crossref record was checked; it was not read. It is not a missed citation and not a prior. It could be listed in the Appendix as [concurrent] if it enters the wiki.

## Checks that passed
- Population: 24 prior, 12 [concurrent], 830 excluded, 135 [later]. These recount exactly from `curated.json`. The M03 counts (12 pretrain-then-transfer, 11 joint, 3 per-language, 1 zero-shot) and the M07 counts (16 / 5 / 4 / 1 / 0) recount exactly. The only `lm_score_competition` pattern hits are the target's three versions.
- Same-group handling: Makin 2020 and Metzger 2023 crossed participants, not languages, and the authors' sentence is credited (§ Results, refs 57–58). Moses 2021 is the same participant.
- Source-data computations: neural-only median 75.0 and chance 57.1 (21 blocks each), first-word median 42.9, Fig. 4b values (45.6/44.5/7.2 at 0.197 h; 71.9/72.3/63.8 at 3.95 h), Fig. 4f 0-h values (53.4/1.2/11.2/10.5) and the Fig. 4e distances all match.
- Exact quotes: "Needing to build linguistic context to decode the intended language is one limitation of this study.", "may exist in higher-order cortical regions", "appeared at least 2 times in the generated corpus", and the Introduction claim.
- In-corpus critique: correct (t10, c1). Language-model corpora of 700 / 806 sentences (Supplementary Methods 2).
- DOIs 1–10 resolve on Crossref with matching titles, venues and pages (Molinaro: see finding 17). Hong 2023 (2023-10) is correctly prior, and Inoue 2025 is correctly [later].
- No model names or process disclaimers in the review body. The JSON process notes are covered in finding 13.

## Space plan (body 6,980 / 7,000)
Findings 1, 2, 4, 5, 6 and 7 add roughly 350–450 characters in total. Candidate cuts in the body:
- M03: replace the Fig. 4b restatement ("After pretraining on 4.33 h … 63.8% (Fig. 4b source data).", about 230 characters) with the gain at 0.2 h vs 3.95 h in one clause (+38 → +8 points, inference).
- M07: shorten the Molinaro sentence (about 330 characters) to about 150.
- "Where the claims…" bullet 2: dropping the power argument (finding 3) removes about 120 characters.
- Move the boundary justification (findings 6 and 12) to the Appendix, which is outside the count.

## Summary of required fixes, by impact
1. Attribute P = 0.03 to the Spanish-trained model (finding 1).
2. Withdraw "the language model does most of the choosing". The medians show the neural evidence contributes more than the language model (finding 2).
3. Withdraw "low-power" for Fig. 3g: about 1,040 trials with a tight CI. Drop or replace Q1 (finding 3).
4. Zinonos: state 1,333 h vs 204 h pretraining and the matched-hours result (finding 4). Inoue: one English EMG speaker (finding 5).
5. M07 stays `standard`. State the repetition (21 blocks, one participant, in-corpus phrases) and the PPRLM acoustic precedent, and justify the production/non-acoustic boundary in the Appendix (findings 6 and 12).
6. Add conditions to the Moses comparison (104 vs 50 classes, 7/168 excluded, neural-only 70.6 vs 60.5) and chance to the Afouras line (findings 7 and 8).
