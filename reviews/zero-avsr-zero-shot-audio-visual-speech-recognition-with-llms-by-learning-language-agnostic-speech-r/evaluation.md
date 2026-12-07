# Evaluator: a language model separate from the writer

Review: Zero-AVSR (Yeo et al., ICCV 2025; arXiv 2503.06273). Date: 2026-12-07.
Checked against: ICCV text (cvf-yeo25-zeroavsr), arXiv v2 text (arxiv-2503.06273), Fast Conformer (arxiv-2405.12983), mWhisper-Flamingo (arxiv-2502.01547), VSP-LLM (arxiv-2402.15151), Kim 2024 and Yeo 2023/24 texts, the MMS Zero-shot arXiv abstract, the four topic audits, the published topic tables in silent-speech-review/components (M07, M12), and DOI metadata for all 18 references.

Findings: 21 (high 3, medium 10, low 8). The body is at 6,999 of 7,000 characters, so each fix says what to cut.

Confirmed correct (no action needed):
- Window: 2025-03 ± 6 months gives prior before 2024-09, [concurrent] 2024-09 to 2025-09 and [later] after 2025-09. MMS Zero-shot (2024-07), XLAVS-R (2024-03), Fast Conformer (2024-05), ViSpeR (2024-06) and Gimeno-Gómez CSL (2024-07) are prior. mWhisper-Flamingo (2025-02) and VALLR (2025-03) are [concurrent].
- All 18 DOIs resolve to the stated titles, venues and pages.
- Numbers checked:
  - Table 3 cascade mean 40.6 and unified mean 47.5 (unified worse in all 8 languages); v2 Table 7 Llama cascade mean 65.7; Table 5 seen-language mean 19.5.
  - Table 1 Arabic 13.1.
  - Table 2 Deu 27.8 and Eng 1.5; Zero-AVSR mean over 8 non-English languages 29.9.
  - Fast Conformer Table 4 multilingual AV + generated: es 8.2, fr 10.3, pt 9.9, it 10.4, de 23.6, all on the clean block; its Table 1 gives 3,910 of 4,957 h; its English model is 0.8 (Sec. 3.3). Fast Conformer beats Zero-AVSR on all 5 shared languages.
  - mWhisper-Flamingo Table I (clean): En 0.88, non-English average 20.4.
  - Table 6 French 55.8 to 61.0.
  - Quotes: "comparable performance under clean environment", "vast majority of errors stem from mis-romanization stage", "not directly comparable due to their different LLMs", "Language coverage depends on LLM support", "similar to [9, 23, 29]", and the MMS "only 2.5x higher compared to in-domain supervised baselines" (arXiv abstract).
- Banned wording: no Japanese, no tool model names and no process notes in the body or JSON values. The exception is "pattern" (finding L1). The audit `via` values "ledger" come from the script and are not flagged.

---

## H1 (high): the M06 "standard" verdict rests on a wrong premise ("shown once on MuAViC, with no spread")

- **Location:** Verdict, sentence 3 ("it is shown once on MuAViC, with no spread"); M06 section closing; slots.json M06 note "one benchmark, no spread"; verdict.json `short` ("shown once") and `position` ("it is shown once with no spread").
- **Evidence:** The held-out-language result is repeated, not shown once:
  - Sec. 5.2 trains "eight different models for each of Cascaded Zero-AVSR and Zero-AVSR", one per held-out language (notes t29, t30). That is 16 leave-one-language-out models.
  - Table 4 adds 12 held-out runs (Rus, Ita, Spa × 4 data settings; Sec. 5.3.1 "totaling 12 experiments").
  - v2 Sec. 5.5 tests a second dataset: CommonVoice Japanese, out of domain, audio-only, CER 60.9 and 64.9 (notes v5).

  The verdict rule asks for repetition across seeds, subjects *or datasets*. Languages and a second corpus are such repetition, so "shown once" is not a valid reason to deny "ahead". The comparison of the unified model with the GPT-4o-mini cascade compares two variants of the same component. It does not test the component against the field, and the authors themselves say the two are "not directly comparable due to their different LLMs" (Sec. 5.2). The review already holds the evidence that actually supports "standard":
  - The design is MMS Zero-shot's (read prior; credited in Sec. 2.2).
  - The only new element over MMS is the visual input, and it is shown only in figures, for two languages, with AV and audio-only "comparable ... under clean environment" (v2 Sec. 5.4, Fig. 4).
  - No seed spread is reported.
- **Fix:** Rewrite the reason in the Verdict as follows: "...yet M06 is standard: the recipe is MMS Zero-shot's [2], and the one change, lip video, is shown only in v2 figures for two languages, comparable to audio in clean speech (v2 Sec. 5.4)." Delete "shown once on MuAViC" and the cascade-versus-unified clause from that sentence; the clause is already in the M06 body. Do the same in slots M06 note ("recipe from [@zhao2025mmszeroshot]; video gain shown only in figures") and in verdict.json `short` and `position` (drop "shown once"). This is roughly net-zero in length.

## H2 (high): absence and novelty claims made without the required search-and-read step

- **Location:** Verdict, "No prior multilingual VSR or AVSR study recognizes a held-out language with an open vocabulary (0 of 22, Appendix)"; M02 "None uses Roman targets"; M07 "LLM at use time 0" (Appendix); "Where the claims outrun the evidence", bullet 1 ("'First zero-shot AVSR framework' (Sec. 1) holds (Appendix)").
- **Evidence:** All four audits have `"fulltext_pattern": null` and `"recall_sample": []`. The rules require a whole-collection term search with its recall sample read for any absence or novelty claim. The ledger-only search of the 95 unique studies cannot rule out studies whose ledger text lacks the lip-reading and multilingual terms. Finding H3 shows that such studies exist.
- **Fix:** Run the M06 topic with a `--fulltext-pattern` over the whole wiki, for example `unseen language|held-out language|zero-shot (language|ASR|speech recognition)|romani[sz]|uroman|pinyin|transliterat`, and read the recall sample. Report the hit count and the sample result in the Appendix M06 line, about 60 characters. To make room, cut "Every count is a design count over the 22 prior studies." (57 characters) from the Appendix setting line; it repeats "Of 22 prior" in each topic line. If any sampled study recognizes a held-out language, name it and revise "0 of 22" and the "First ... holds" bullet.

## H3 (high): incomplete population and one mis-binned study; the published M07 topic table was not reused

- **Location:** Appendix setting line (22 prior / 5 [concurrent] / 2 [later] / 65 excluded); all four audits; extra.json `published_table: false` for every topic; every "of 22" count in the body and in the 13-components table.
- **Evidence:**
  1. SyncVSR (isca-ahn24_interspeech; English and Mandarin VSR) was first public as arXiv:2406.12233 on 2024-06-18. It is prior, not [concurrent]; the audits give it 2024-09 from the Interspeech date.
  2. `silent-speech-review/components/M07/multilingual-output-language-selection.json` is a published table for an overlapping setting (lip-video decoders with two or more languages). It includes these lip-video priors, which are absent from all four audits' candidate lists:
     - arxiv-2402.13004 (continuous VSR in English LRS2/LRS3 and Spanish, 2024-02);
     - doi-10.3390-s23042071 (Tujia AV-ASR with transfer from Chinese, 2023);
     - doi-10.1109-access.2020.2982359 (lip password recognition, Arabic and Japanese, 2020);
     - arxiv-2207.02663 (Cantonese AVSR with code-switched commands, 2022);
     - isca-afouras20-vislang (visual language identification over 14 languages, 2020). Its output is a language label, not text, but it bears directly on M07 (see M4 and M5).

     The same table includes VSP-LLM, Whisper-Flamingo and AV2AV, which this review excludes. The rule is to reuse published topic tables and only append to them.
  3. The "2 studies of the published multilingual lip-reading table" covers only the M12 table, not the M07 table.

  The denominators 22/21/16/13 all change. The verdicts probably do not change, but every count in the body, the table, slots.json, extra.json and the row is affected.
- **Fix:**
  - Re-run the four topics with `--reuse` of the M07 published table.
  - Classify the missing priors and move SyncVSR to prior.
  - State in the Appendix setting line why VSP-LLM, Whisper-Flamingo, AV2AV and Afouras 2020 stay excluded (translation output, speech output, language label). This is about 70 characters; take it from the cut in M2 below.
  - Update every count consistently.

---

## M1 (medium): the M06 setting boundary is asserted, not justified, while its state of the art lies outside the setting; the target's own audio priors are not named

- **Location:** Appendix M06 line ("MMS Zero-shot, audio only, is outside the population."); M06 "State of the art".
- **Evidence:**
  - The rules say published reviews count precedents from any signal: follow that, or justify a narrower boundary. The review uses an audio-only system as M06's state of the art and design origin but gives no reason for excluding audio-only precedents.
  - The target's Sec. 2.2 cites the audio zero-shot-language line before MMS: ASR2K [43] ("requires only unlabeled text"), the allophone recognizer [44] (Allosaurus) and zero-shot G2P [45]. MMS's abstract says it cuts CER "by a relative 46% over 100 unseen languages compared to the best previous work", which is that line.
  - None of these are in the wiki, and the review names none of them.
- **Fix:** Replace the Appendix sentence with this: "Audio-only zero-shot-language ASR (ASR2K, an allophone recognizer, MMS Zero-shot [2]; target Sec. 2.2) is excluded because it has no visual input; MMS Zero-shot is the design origin." Name ASR2K and the allophone recognizer only through the target's citation, labelled; they need no reference entries. This adds about 90 characters, covered by M2.

## M2 (medium): the "mean ratio of 2.4" is mislabelled and is compared across protocols

- **Location:** M06 body: "averages 40.6% CER against 19.5% when the language is seen, a mean ratio of 2.4 (inference), near the audio-only figure on other data."
- **Evidence:**
  - The ratio of the two averages is 40.6/19.5 = 2.08. The figure 2.4 is the mean of the per-language ratios (Ara 1.25, Deu 2.71, Ell 2.01, Spa 2.35, Fra 3.14, Ita 2.30, Por 3.81, Rus 1.89; Table 3 diagonal against Table 5). Placed after the two averages, it reads as their ratio.
  - MMS's 2.5x compares zero-shot CER with separately trained in-domain supervised baselines over 100 languages, with lexicon decoding (MMS abstract; Fig. 1 caption, notes c9). Zero-AVSR's ratio compares one system with the language held out against the same system with the language seen, over 8 MuAViC languages. Calling the two "near" treats different protocols as like-for-like.
- **Fix:** Use "...40.6% CER against 19.5% when the language is seen (per-language ratio 1.3–3.8, inference)." and delete "near the audio-only figure on other data". This saves about 45 characters.

## M3 (medium): the M06 state-of-the-art line omits the conditions that decide the result

- **Location:** M06 "**State of the art:**".
- **Evidence:** The rules require metric, vocabulary and LM conditions. MMS's 2.5x is CER over 100 unseen languages, audio-only, decoded with a lexicon that maps words to romanized text (MMS Fig. 1 caption, c9), and "uses no labeled data for the evaluation languages" (abstract).
- **Fix:** "...error (CER, 100 unseen languages, lexicon decoding) 'only 2.5x higher ...'". This adds about 40 characters; cut "trained on 1,078 languages with romanized output," (≈50 characters), which the Verdict already implies.

## M4 (medium): the M02 and M07 state-of-the-art lines are not results on their own step; extra.json disagrees with the audit

- **Location:** M02 "State of the art" (3,910 of 4,957 h); M07 "State of the art" (23.6% German WER); table rows M02 and M07; extra.json `M02...state_of_the_art_this_review.value` = 4957 against audit `state_of_the_art.value` = 3910.
- **Evidence:**
  - An hours count is a data size, not a result. Fast Conformer's Table 4 does give the M02-step result: in the multilingual AV model, adding generated transcriptions moves German from 46.8 to 23.6 WER and the average from 18.1 to 12.5 (clean MuAViC).
  - For M07, a full-system German WER does not measure how the output language is chosen. Step results on this topic exist in the published M07 table: visual language identification over 14 languages, 84% average class accuracy, 30 s input, chance 7% (isca-afouras20-vislang); and the language-classification result of Hong et al. [9].
  - One quantity, one value: extra.json gives 4,957 where the audit gives 3,910.
- **Fix:**
  - M02 state of the art: "Fast Conformer [5] (2024): generated transcripts cut multilingual AV German WER from 46.8% to 23.6% (clean MuAViC, Table 4)." Add a notes entry for the 46.8 row.
  - M07: give a language-selection result; once the Fast Conformer German number moves to M02, the M07 line can be shorter.
  - Align extra.json with the audit.

## M5 (medium): M07 omits the closest same-group design, VSP-LLM, which names the output language in the LLM prompt

- **Location:** M07 section; Appendix M07 line "LLM at use time 0"; Appendix "Lineage: ... follows [18]"; the same-group prior count of 6.
- **Evidence:** VSP-LLM [18] (Yeo, Han, Kim, Ro; arXiv 2024-02, prior) decodes visual speech with an LLM at use time, controlled by instructions such as "Translate this English speech to {TGT LANG}" (VSP-LLM Fig. 2, Sec. 3.3). Zero-AVSR's prompt "back-transliterate them into the original script of {Language(Korean)}" (Fig. 2) has the same mechanism. VSP-LLM is the authors' own earlier design and should count as a same-group prior; it is not in the count of 6. The review cites it only for QLoRA.
- **Fix:** In M07 after "VALLR [10] [concurrent]", add: "The same group's VSP-LLM [18] already names the output language in an LLM instruction for translation (Sec. 3.3)." That is about 110 characters, covered by M2 + M3 and by trimming "LLM conversion of phonemes also appears in VALLR [10] [concurrent]" to "VALLR [10] [concurrent] also converts phonemes with an LLM" (≈−10). Count it among the same-group priors in the Appendix (7).

## M6 (medium): the M07 tally does not sum

- **Location:** M07 usual approach and Appendix M07 line: "per-language models 13; language given 2; language inferred 1; LLM at use time 0" out of 22.
- **Evidence:** 13 + 2 + 1 = 16; six priors are not accounted for. The audit note uses the same four classes.
- **Fix:** Name the sixth class with its count (for example "one-language output after cross-language transfer 6", if that is what the six are), or recount.

## M7 (medium): the Verdict and verdict.json overstate the cascade-versus-unified result and drop the authors' caveat

- **Location:** verdict.json `short`: "the LLM cascade beats the unified model"; Verdict sentence 3.
- **Evidence:**
  - The unified model loses only to the GPT-4o-mini cascade (Table 3). Against the cascade with the same Llama3.2-3B (v2 Table 7), it wins in all 8 held-out languages, and the authors say so (v2 Sec. 5.3.4, "improves performance over all 8 languages").
  - The authors also say the Table 3 comparison is "not directly comparable" (Sec. 5.2). The M06 body reports both points; the Verdict and the short summary do not.
- **Fix:**
  - verdict.json `short`: "...a GPT-4o-mini cascade beats the Llama-based unified model..."
  - Verdict: covered by the H1 rewrite, which removes the clause.

## M8 (medium): the German and mWhisper-Flamingo comparisons omit Zero-AVSR's unstated test condition and miss the stronger finding

- **Location:** Verdict, last sentence; M12 body; Where-claims bullet on English.
- **Evidence:**
  - Fast Conformer's 23.6 comes from the clean block of its Table 4, and mWhisper-Flamingo's 20.4 from Table I "(CLEAN)". Zero-AVSR's Table 2 test noise is not stated (notes u4, Question 3). The Verdict sentence gives no condition on either side.
  - The paper cites Fast Conformer ([29], Secs. 1–3) but leaves it out of the Table 2 comparison that supports its own "state-of-the-art" claim (Sec. 5.1). That omission is a finding about the paper.
  - The English 0.8 is Fast Conformer's English-only model, while 1.5 comes from a multilingual model.
- **Fix:**
  - Verdict: "...loses to the cited Fast Conformer [5], left out of Table 2, at 23.6% (clean; Zero-AVSR's test noise unstated)." This adds about 60 characters; cut "(Sec. 5.1)" and "The German" → "Its German".
  - M12: append "noise unstated" after 29.9%.

## M9 (medium): the Table 4 confound is overstated

- **Location:** Where-claims, bullet 4: "Table 4 changes language count and hours together (Russian 62.3% to 40.0% CER)."
- **Evidence:** The second row of Table 4 holds the language count at 8 and raises hours from 745 to 1,944. Russian moves only from 62.3 to 61.0 (notes t23), so hours are isolated at that step. Hours and languages change together only from 8 to 40 to 81 languages (1,944 → 2,418 → 2,793 h; 61.0 → 49.5 → 40.0). As written, the bullet hides the authors' controlled step.
- **Fix:** "Table 4 isolates hours only at 8 languages (Russian 62.3% to 61.0%); from 8 to 81 languages, hours rise with them (61.0% to 40.0%)." Roughly net +30; cut "(Sec. 5.4)" in bullet 5.

## M10 (medium): a read prior, Zhang et al. [15], is cited without saying what it shows

- **Location:** Appendix M06 "Read: ..., [15]"; nowhere in the body.
- **Evidence:** Zhang et al. (AAAI 2019) recognize Mandarin lip video as Pinyin, a romanization, and then convert Pinyin to characters (notes c20). It is the closest VSR precedent for a romanized intermediate converted to native script (M06/M07). The two-language rule excludes it from the 22 but does not make it irrelevant. Citing a read paper with no stated role leaves readers unable to tell why it was read.
- **Fix:** In the Appendix M06 line: "Single-language precedent: Pinyin then characters for Mandarin [15]." That is about 60 characters, taken from the H2 cut.

---

## L1 (low): banned word "pattern" in the published text and in audit values

- **Location:**
  - Body Appendix: "95 unique studies pattern match".
  - All four audits, `inclusion_rule`: "matching the multilingual lip-reading pattern". This is the review's own wording; the topic tables are published from these audits.
- **Evidence:** The word is on the caller's banned list. The `pattern_match_unique` keys and the `via` value "ledger" come from the schema and the script and are not flagged.
- **Fix:**
  - Body: "95 unique studies match the multilingual lip-reading search terms". This is about 10 characters longer; trim elsewhere.
  - Audits: "matching the multilingual lip-reading search terms".
  - If the glossary tier term "pattern match" must stay, raise it with the owner. Do not keep it silently.

## L2 (low): the M02 credit is misattributed, and the M02 verdict has no stated reason

- **Location:** M02 body: "The authors credit it, 'similar to [9, 23, 29]' (Sec. 3.1)." and "Verdict: standard."
- **Evidence:**
  - In the target's reference list, [9] is Auto-AVSR (Ma et al., ICASSP 2023), which uses English-only automatic labels. [23] is Yeo et al. and [29] is Burchi et al. The credit therefore covers 2 of the 3 multilingual priors; ViSpeR ([14] in the target) is not credited for this step.
  - Roman targets are 0 of 22, which departs from the usual approach, so "standard" needs the "not supported well enough" reason. The only evidence is a text-only round trip (Table 1); no recognition run compares Roman targets with uroman targets.
- **Fix:** "...credit two of them [4] [5] (Sec. 3.1). Roman targets are tested only as text round trips (Table 1): standard." This is roughly net-zero if the GPT-4o-mini Arabic sentence is merged into it.

## L3 (low): the authors' limitation is quoted without a location; their second limitation is not credited

- **Location:** M07: "The authors' limitation: 'Language coverage depends on LLM support.'"
- **Evidence:** The passage is in the arXiv v2 "Limitation" section; the ICCV text has no such section. Limitation 2 ("Prosodic information is lost through romanization ... discards tone, stress, and vowel-length distinctions", v2 Limitation; notes v7) bears on M06, and none of the 8 MuAViC held-out languages is tonal (inference).
- **Fix:** Add "(v2 Limitation)". Optionally add Limitation 2 to "What the field needs next" for M06 (tonal held-out languages), if length allows.

## L4 (low): the M03 table cell misnames the frozen encoder

- **Location:** 13-components table, M03: "Frozen AV-HuBERT encoder; QLoRA on the LLM".
- **Evidence:** The frozen encoder is the AV-Romanizer, trained with CTC on MARC (Sec. 3.4.1: "the pre-trained weights of the LLM including token embeddings and AV-Romanizer are kept frozen"). It uses the AV-HuBERT *architecture* (v2 Sec. 4.2: "we adopt the AV-HuBERT architecture").
- **Fix:** slots M03 choice: "Frozen CTC-trained AV-Romanizer (AV-HuBERT architecture); QLoRA on the LLM".

## L5 (low): the audio-only versus AV zero-shot test covers two languages, which the body does not say

- **Location:** M06 body ("The authors report that 'both models exhibit comparable performance under clean environment'...").
- **Evidence:** v2 Fig. 4 covers only Spanish and Russian held out (notes v4).
- **Fix:** "(v2 Sec. 5.4, Spanish and Russian, figures only)". This adds about 20 characters; it can replace "figures only" if H1 already says "two languages".

## L6 (low): the [later] count may double-count one experiment

- **Location:** Appendix setting line: "2 [later]".
- **Evidence:** arxiv-2512.14083 is a thesis whose multilingual AVSR experiment is MoHAVE, already counted as [concurrent] (arxiv-2502.10447). The rules say to dedupe multiple reports of the same experiment.
- **Fix:** Merge them ([later] 1), or state the new multilingual experiment the thesis adds.

## L7 (low): the Table 2 criticism omits the authors' own grouping rationale

- **Location:** Where-claims, bullet 2: "Table 2 lists the fully trained model as zero-shot".
- **Evidence:** Sec. 5.1 defines group (ii) as "methods that operate using Roman characters and cover a wider range of languages". The heading is a framework label, not a claim about the test condition.
- **Fix:** "Table 2 heads the fully trained models 'Zero-Shot' although Sec. 5.1 groups them only by Roman output; ...". The text can stay unchanged if no characters are available, but credit the rationale.

## L8 (low): the English comparison is not labelled as a different model type

- **Location:** Where-claims, bullet 3: "English 1.5% (Sec. 5.1) trails Fast Conformer's English model at 0.8% (Sec. 3.3)."
- **Evidence:** 0.8 comes from Fast Conformer's English-only model on LRS3 (its Sec. 3.3). Zero-AVSR's 1.5 comes from one multilingual model, and the authors make their claim against the multilingual Table 2 rows. The test set (LRS3, v2 Sec. 6) is the same.
- **Fix:** "...trails Fast Conformer's English-only model at 0.8% on the same LRS3 test (Sec. 3.3)". Add about 20 characters; drop "(Sec. 5.1)".

---

Length budget for the fixes above (approximate): H1 ±0, H2 +60/−57, M1 +90, M2 −45, M3 −10, M5 +100, M8 +40, M9 +30, M10 +60, L1 +10, L5 +20, L8 +10. That adds about +310 characters. Further cuts needed:
- Drop "Ma et al. [11] report ten runs (Sec. 1.1)" from the M12 usual approach (−45); it is already in the Appendix.
- Drop the "What the field needs next" M12 clause "cascade and unified model on one LLM" (−37), since v2 Table 7 already does this.
- Shorten the M07 usual-approach parenthetical locations "(Sec. 3.2) ... (Sec. 3.2)" (−20).
- Shorten Questions 1–2 (−60).
- Move "Kumar et al. ... (Sec. 5)" to the Appendix M06 line (−120 from the body).
