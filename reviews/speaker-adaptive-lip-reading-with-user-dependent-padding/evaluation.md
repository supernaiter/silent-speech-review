# Evaluator: a language model separate from the writer

Review: speaker-adaptive-lip-reading-with-user-dependent-padding (Kim, Kim, Ro, ECCV 2022, arXiv 2208.04498). Date: 2026-12-04.
Inputs checked: review .md, compact.md, claims.md, notes.json, slots.json, verdict.json, extra.json, refs.json, plan.json, both audits (appended keys compared against the published tables in components/), population/, rebuild.sh; target source text (ECCV version in the wiki) for every quoted passage and table value; source passages of Kandala 2019, Wand & Schmidhuber 2017, Liu et al. 2021 (CUHK) and Luo et al. 2023 (LSHUC); Crossref for every DOI.

Severity counts: High 4, Medium 5, Low 9, Info 1 (19 entries).

Body length: 6,999 characters by my count, against a limit of 7,000. Each fix below has to be offset by a cut. Candidates for cutting: the parenthesis "(the paper's baselines, CroMM-VSR, two GRID models named by citation)" in "Where the claims outrun the evidence", and the closing clause "Verdict ahead: 0 of 322 (Appendix), priors read, two corpora." in M03, which repeats the Verdict.

---

## 1. High: M03 "ahead as a design" overreaches on how new the idea is, and the full-text step that backs it is missing

- **Location:** Verdict sentence 2; M03 section; slots.json M03 (`verdict: ahead`, note "0 of 322 priors"); verdict.json `short`; M03 audit (`fulltext_pattern: null`, `recall_sample: []`).
- **Evidence:**
  - *Boundary.* The absence count covers one population of 322 prior lip-reading/VSR/AVSR decoders. The rules say published reviews count precedents from any signal when deciding novelty, or else justify a narrower boundary explicitly. The Appendix states the population but gives no reason for leaving out other signals and fields. The full-text step in its usual form (`--fulltext-pattern` over the whole wiki, plus the recall sample) was not run: the M03 audit has `fulltext_pattern: null` and an empty `recall_sample`.
  - *Whole-wiki check.* I grepped all wiki source texts for prompt tuning, visual prompts, model or adversarial reprogramming, learnable or trainable padding, learned prompts, prefix tuning and speaker codes. No paper first public before 2022-02 uses a learned input prompt or learned padding, in any signal. The only hits are speaker-code mentions in Chao et al. 2016 and Kandala et al. 2019, plus unrelated uses of "visual prompt" (stimulus cues) in neuroscience papers. So the absence probably holds across the whole wiki, but the review must document it in the standard form.
  - *Same mechanism outside the ledger.* Learning an input-space signal while the network stays frozen predates the target in vision, NLP and speech:
    - adversarial reprogramming (Elsayed, Goodfellow, Sohl-Dickstein, arXiv 1806.11146, 2018-06) learns a "program" in the border around an embedded image, which amounts to a learned input padding on a frozen ImageNet model;
    - prefix tuning (Li & Liang, arXiv 2101.00190, 2021-01) and prompt tuning (Lester et al., arXiv 2104.08691, 2021-04);
    - acoustic-model reprogramming (Voice2Series, Yang, Tsai, Chen, arXiv 2106.09296, 2021-06).
    
    Two [concurrent] works also exist: VPT (Jia et al., arXiv 2203.12119, 2022-03) and the visual prompts of Bahng et al. (arXiv 2203.17274, 2022-03), which include a learned *padding* prompt around the image. None of these is lip reading or speaker adaptation. Still, "ahead as a design", unscoped, reads as a claim that the mechanism itself is new, and it is not.
  - *Internal tension.* The same section says "The design transplants the ASR speaker-code and LHUC family". Abdel-Hamid & Jiang 2013 (target ref. 1) already learn a speaker-specific *input* per speaker while the trained network stays fixed, as the target's Sec. 2.2 and Sec. 4.2 describe.
  - *Comparison at equal conditions.* No comparison is made against the field's usual design (MLLR/MAP or normalisation; see finding 2). Against the closest design actually run (the authors' speaker code, Table 5), padding is slightly worse at GRID 1 min (6.80 vs 6.77% WER) and better in the other 5 cells. Fine-tuning beats it above 50% of the LRW-ID data (Sec. 4.3, the authors' own statement). Repetition holds: two corpora, 4 + 20 test speakers, 5 folds (Sec. 4.3).
- **Position:** Under the skill's mechanical rule (0 of N, deciding priors read, repetition), "ahead" is defensible only when scoped to the component in this task: speaker adaptation of a visual front end in lip reading. "Standard" would be over-correcting, because no lip-reading prior learns speaker-specific input inside the front end and the effect repeats. "Ahead as a design" without qualification is not defensible.
- **Fix:**
  1. Run `--fulltext-pattern` over the whole wiki with the learned-padding or prompt regex plus "reprogramm" and "learnable input", read the recall sample, and report the counts (hits, read, prior) in the Appendix.
  2. State the boundary explicitly in the Appendix ("lip-reading decoders; no prior in other signals in the wiki learns input padding or prompts, N hits, Appendix").
  3. Reword the Verdict to "M03 is ahead for lip reading: none of the 322 prior lip-reading decoders learns padding or input prompts (Appendix); the mechanism, a learned input on a frozen network, has prior forms in ASR speaker codes (the paper's ref. 1) and in input reprogramming, and the gain repeats on two corpora."
  4. Either name reprogramming (2018) and the [concurrent] padding prompts (2022-03) after reading them, or limit the claim to lip reading without implying the mechanism is new.
  5. Apply the same scoping to verdict.json `short` and the slots note.

## 2. High: the M03 "usual approach" leaves out the design class that the published table it appends to found most common

- **Location:** M03 "Usual approach" line ("adaptation is mostly MLLR or MAP of visual HMMs (22, pattern match)"); 13-components table M03 ("MLLR or MAP named, of 322 (pattern match 22)"); slots.json M03 `matched: 22`; Appendix M03 "Usual design"; appended audit key `dated_pattern_counts_<slug>.design_regex`.
- **Evidence:**
  - The published table components/M03/visual-speech-speaker-adaptation.json (dated block of the-challenge-of-multispeaker-lip-reading) classifies by a design list that includes `feature_normalisation`, and its usual approach is "feature or speaker mean normalisation named". This review's appended regex set drops that class.
  - I reran the published `feature_normalisation` regex over this review's own population (population/pop.json, prior, not excluded, reference lists removed by `slot_candidates.fulltext`): **49 of 322** prior decoders match. MLLR or MAP matches 22. Pattern match, upper bound.
  - Also, 282 of 322 priors name no speaker adaptation at all (40 name it). So at the target's time the field default is speaker-independent training with no adaptation, and among the adaptation designs, normalisation is named more often than MLLR/MAP.
  - "Adaptation is mostly MLLR or MAP" is therefore wrong on this population, and the table cell shows a minority design as "usual".
- **Fix:** Add `feature_normalisation` (the published regex) to the appended M03 counts, so one setting definition applies across reviews of this topic. Then rewrite the Usual approach line, for example: "Most of the 322 prior lip-reading decoders train speaker-independently with no adaptation (40 name speaker adaptation); named designs are feature or speaker normalisation (49), MLLR or MAP (22) ... (pattern match, Appendix)." Update slots.json M03 `field` and `matched` (49, or the no-adaptation count with its denominator), the Appendix "Usual design" line, and extra.json `usual_approach`.

## 3. High: the Verdict says [concurrent] prompt tuning wins "mostly through stronger unadapted models", which is false on GRID

- **Location:** Verdict sentence 3: "[concurrent] prompt tuning [4] and [later] LSHUC [5] beat it mostly through stronger unadapted models."
- **Evidence:**
  - LSHUC Table 6 (notes s5, quote "Prompt Tuning[25] 0 12.04 1 5.53 3 4.31 5 3.8"): prompt tuning starts *worse* than padding on GRID (12.04 vs 11.12% WER unadapted) and ends better (3.8 vs 5.67% at 5 min). That is a 68% relative WER reduction against 49% (inference).
  - On LRW-ID (LSHUC Table 4, notes s1/s2), prompt tuning's unadapted lead is 1.69 of a 2.08-point gap at 5 min, so the claim holds there.
  - For LSHUC on GRID, 1.53 of the 2.08-point gap predates adaptation (9.59 vs 11.12 unadapted; 3.59 vs 5.67 at 5 min).
- **Fix:** Restrict the claim to LRW-ID and add the GRID exception, for example: "... beat it on LRW-ID mostly through stronger unadapted models, while on GRID prompt tuning overtakes it from a weaker start (12.04% to 3.8% against 11.12% to 5.67% WER, LSHUC Table 6)."

## 4. High: banned wording ("by hand", hand-check variants) in the published body, JSON and appended table entries

- **Location and evidence:**
  - Review Appendix, M12 paragraph: "adaptation-set and clustering hits read by hand". Appendix population paragraph: "titles of prior and [concurrent] studies hand-checked". M03 paragraph: "Hand check of the 5 adaptor hits".
  - extra.json and speaker-adaptive-lip-reading-with-user-dependent-padding.json: `population` ("hand-checked"), M03 `usual_approach.note` ("Hand check" twice), M12 note ("0 after hand check").
  - plan.json M12 inclusion rule ("read by hand").
  - Appended audit keys that will be published to components/: M03 `usual_approach_speaker-adaptive-lip-reading-with-user-dependent-padding` ("Hand check" twice) and M12 `inclusion_rule_speaker-adaptive-lip-reading-with-user-dependent-padding` ("read by hand").
  - The same wording is carried into claims.md, compact.md and fill_claims.py.
  - None of the hits in the older published keys (e.g. "index titles", "not in the wiki", "not hand-checked") come from this review. They are left as they are under the append-only rule.
- **Fix:** Replace these with plain data wording, for example "the 5 adaptor hits, read: 1 visual-only lip reader ...", "clustering labels 2 hits, 0 on reading", "adaptation-set and clustering hits read in full", "prior and [concurrent] titles checked". Do this in the .md, extra.json, plan.json and both appended audit keys, then regenerate the derived files.

## 5. Medium: "The unsupervised state-of-the-art claim (Table 7) fails" goes beyond the evidence and does not credit the authors' disclosure

- **Location:** Verdict sentence 5; "Where the claims outrun the evidence", bullet 1.
- **Evidence:**
  - The authors define the setting openly. Sec. 3: "if the adaptation data Aj is not available, we try to adapt the pre-trained model directly on Tj in an unsupervised way". Sec. 3.1: "the user-dependent padding also can be trained directly on T". Sec. 4.1: "For the unsupervised adaptation setting, all data from the test speakers are utilized for the test" and "For the unsupervised adaptation, only the test set is used."
  - Transductive adaptation on unlabelled test data is a recognised protocol (Seko's closed condition, test-time adaptation). It is not a hidden leak.
  - The real weakness is comparability. Most Table 7 rows are unadapted or speaker-independent models, and the visual i-vector row starts from a different baseline (8.6%) and uses unseen-speaker data whose relation to the test set Kandala does not specify.
  - LSHUC [later] reports 6.99% WER on GRID "Using our method in the manner as [24]" (LSHUC Table 5), so under the target's own protocol the 7.2% has since been beaten.
- **Fix:** Change "fails" to "is not like-for-like". For example: "The unsupervised state-of-the-art claim (Table 7) compares transductive adaptation on the scored test videos, which the authors state (Sec. 4.1), with mostly unadapted rivals; ..." Optionally add the [later] 6.99% as the state of the art for this protocol after a notes entry.

## 6. Medium: the M11 concession is misattributed; the authors report a manual correction of the duplicates

- **Location:** Verdict last sentence ("though duplicate clusters are conceded (Sec. 3.2)"); M11 section ("The authors concede 'multiple clusters of the same speaker' after merging").
- **Evidence:** The full passage (Sec. 3.2, step 5): "Even if we merge the clusters through the previous step, we find that there still exist multiple clusters of the same speaker. ... To handle this, we extract the candidate clusters that exist in the boundary by using a lower threshold t4 than used before, and manually inspect whether the clusters are from the same person or not." This concedes duplicates after *automatic* merging (step 4), followed by a fix step. It does not concede duplicates in the final labels. The authors also state "having false positive samples are inevitable" (step 3), which they then split by face verification.
- **Fix:** For example: "The authors report duplicate clusters surviving automatic merging and correct boundary candidates manually (Sec. 3.2, step 5), but give no purity estimate for the final 17,580 labels." Mirror the change in the Verdict ("though the residual error after manual correction is not reported").

## 7. Medium: the M12 state of the art is inconsistent across the text, Appendix and JSON

- **Location:** The M12 "State of the art" line and the table cell name Wand & Schmidhuber 2017 [3]. Appendix M12 says "state of the art [5]". extra.json and the audit `state_of_the_art_<slug>` for M12 give bmvc23-separable-vsr, 90.45%.
- **Evidence:** One quantity should have one value. The audit SOTA for a protocol topic is a later accuracy figure, while the text uses a protocol property of a prior paper.
- **Fix:** Pick one. If Wand 2017 is the protocol yardstick, set the M12 audit `state_of_the_art_<slug>` and extra.json to arxiv-1708.01565 with metric "development and evaluation speakers separate; one-tailed paired t-tests" (notes p7, p9), and change the Appendix to "state of the art [3]". Keep LSHUC as the later work that reuses the division without spread.

## 8. Medium: priors from the target's own reference list that are missing from the ledger are not named in the review

- **Location:** M03 section and Appendix M03.
- **Evidence:** extra.json lists four priors that the target cites and that are absent from the population: speaker codes (Abdel-Hamid & Jiang 2013, ref. 1), LHUC (Swietojanski & Renals 2014, ref. 52), speaker-invariant adversarial ASR (Meng et al. 2018, ref. 40), and SAT with MLLT for lip reading (Almajai et al. 2016, ref. 6). The review names only "the paper's refs. 1 and 52". Almajai et al. 2016 is a lip-reading speaker-adaptation prior (described in the target's Sec. 2.2: "Combination of MLLT [19] and speaker adaptation [7] is applied to lip reading in [6]"), and it is the most directly relevant omission. The rules require naming such priors, described through the target's citation and labelled.
- **Fix:** Add one Appendix clause: "Priors named through the target's citations, absent from the population: Almajai et al. 2016 (SAT with MLLT for lip reading, ref. 6), Abdel-Hamid & Jiang 2013 (ref. 1), Swietojanski & Renals 2014 (ref. 52), Meng et al. 2018 (ref. 40)."

## 9. Medium: process notes in verification_status

- **Location:** extra.json `verification_status.quotes`: "verify_quotes: 114 found, 0 missing, 11 unchecked (unstated entries)". `target_read`: "per-speaker unsupervised results are in supplementary material outside the source".
- **Evidence:** These are script names and process narration in a published JSON field, which the brief forbids. "outside the source" is close to the banned "outside the wiki" phrasing.
- **Fix:** For example `quotes: "114 quotes match the source text"` and `target_read: "full text of the ECCV version, Tables 1-7; per-speaker unsupervised results are given only in the supplementary material"`.

## 10. Low: the prompt-tuning reference lacks its published DOI

- **Location:** References [4]; refs.json `kim2023prompt`.
- **Evidence:** Crossref: 10.1109/TPAMI.2024.3484658, "Prompt Tuning of Deep Neural Networks for Speaker-Adaptive Visual Speech Recognition", Kim, Kim, Ro, IEEE TPAMI (issue 2025-02). arXiv 2302.08102 was first public 2023-02. By the month rule that sits at the edge of the ±6-month window, so [concurrent] is correct.
- **Fix:** Add `"doi": "10.1109/TPAMI.2024.3484658"` and the journal container, keep `first_public: 2023-02`, and keep the [concurrent] label.

## 11. Low: a quote is altered

- **Location:** "Where the claims outrun the evidence", bullet 2: "Effective and practical even if enough adaptation data is available".
- **Evidence:** Sec. 4.3 reads "... the user-dependent padding is effective and practical even if enough adaptation data is available." The capital "E" changes the quote.
- **Fix:** Use a lowercase "effective", or quote "is effective and practical even if enough adaptation data is available".

## 12. Low: an authors' caveat is not credited (speaker code at LRW-ID 1 min)

- **Location:** M03, "on LRW-ID speaker code drops below the unadapted 85.85% at one minute (85.50%)".
- **Evidence:** The authors state it themselves (Sec. 4.3): "also shows improved performances when the adaptation is performed, except for the 1 minute adaptation on LRW-ID."
- **Fix:** Add "(as the authors note, Sec. 4.3)".

## 13. Low: the 0.15M figure is given for every configuration but holds for LRW-ID only

- **Location:** M03 "The paper tunes 0.15M padding values per speaker"; table M13 "0.15M parameters per speaker".
- **Evidence:** Sec. 4.3 gives "20×0.15M = 3M" for the LRW-ID ResNet-18 with 17 padded layers. No size is given for the GRID model (5 padded layers).
- **Fix:** "0.15M padding values per LRW-ID speaker".

## 14. Low: the authors' validation wording is not credited in M12

- **Location:** M12, "The paper has no development speakers".
- **Evidence:** Sec. 3.2: "We choose 20 speakers who contain more than 900 videos to construct the test and adaptation (or validation) sets." The paper calls the adaptation half "validation", so validation is within-speaker and there are no separate development speakers. The finding stands, but the authors' wording should be acknowledged. The learning rate for padding (0.01) and the layer count (17, chosen by the Table 3 ablation, which is scored on LRW-ID test results) are set without development speakers. That supports the review's point.
- **Fix (optional):** "The paper validates on the adaptation half of each test speaker (Sec. 3.2) and picks the padded-layer count from test results (Table 3); there are no development speakers."

## 15. Low: the claim that prompt tuning reuses the LRW-ID division has no notes entry

- **Location:** M11 "State of the art: [Concurrent] prompt tuning [4] and [later] LSHUC (2023) reuse the division".
- **Evidence:** notes.json has only c1 for arxiv-2302.08102, quoting the abstract about prompts. The reuse rests on a pattern hit ("LRW-ID") in the M12 audit. LSHUC's reuse is quoted (s4).
- **Fix:** Add a notes entry with the sentence from arxiv-2302.08102 that adopts LRW-ID, or drop [4] from this line.

## 16. Low: the search for the authors' own earlier designs is not reported

- **Location:** Appendix M03.
- **Evidence:** The rules require searching the authors' earlier papers and counting distinct earlier designs as same-group priors. The target's own same-group citations (refs. 23, 26–29: memory-augmented VSR, lip-to-speech) contain no speaker adaptation. The Appendix says nothing on this.
- **Fix:** Add "Same-group prior designs for speaker adaptation: 0 (Kim, Ro and co-authors' earlier lip-reading decoders in the population)", with the count of same-group prior folders searched.

## 17. Low: the facts given for refs [6] and [9] rest on reads from another review, with no local notes

- **Location:** References 6 and 9 notes ("separate adaptation and test sets"; "test speakers seen in training"); Appendix "Read priors".
- **Evidence:** In the M03 audit, the `read_fulltext` entries for isca-potamianos01-impaired and isca-lucey05_avsp carry `by: the-challenge-of-multispeaker-lip-reading`, and notes.json has no entries for them. The wiki folder isca-potamianos01-impaired has no source text; the text is under isca-potamianos01_avsp/source/sc_text.txt.
- **Fix:** Add notes entries quoting the passages behind the two reference notes, or cut the notes to what the audit quotes support.

## 18. Low: further per-speaker counterexamples to "robustly enhances" are not used

- **Location:** M12, after "S19 falls ...".
- **Evidence:** Table 4: S9 gains 0.00 at 1 min (88.46 to 88.46), and S18 falls 87.44 to 87.42 from 3 to 5 min. The authors' sentence is "robustly enhances the lip reading performances regardless of the adaptation video lengths" (Sec. 4.3).
- **Fix (optional, only if space allows):** "S9 is unchanged at 1 min (Table 4)".

## 19. Info: population/ scripts and rebuild.sh contain no full text, but must not be copied out

- **Location:** population/pop.json, population.py, counts.py, runcounts.sh, exclude.txt; rebuild.sh; fill_claims.py.
- **Evidence:**
  - pop.json holds only ids, titles, year/month, period and exclusion flags (1,348 rows). counts.py writes only counts and pid lists to the audits, and `slot_candidates.fulltext` reads wiki text without storing it. No wiki full text is stored in these files.
  - population.py contains absolute wiki and index paths, the word "index", and "hand-checked" in comments. fill_claims.py contains "hand check". None of these is in the step-10 publish list.
- **Fix:** None needed if only the step-10 files are published. Do not copy population/ or the helper scripts into silent-speech-review.

---

## Checks that passed (no finding)

- **Pooled mean:** weighting Table 4 by the Table 1 test-video counts gives 85.849 (baseline), 87.058 (1 min), 87.612 (3 min) and 87.912 (5 min), matching the reported 85.85/87.06/87.61/87.91. The unweighted 20-speaker means are 82.823 and 85.653 (reported 82.82 and 85.65).
- **Five-minute gains:** 0.28 (S4) to 8.32 (S11). S19 goes 90.17 to 89.74 from 3 to 5 min. S9 gains 0.00 at 1 min.
- **Fine-tuning "10%":** the adaptation sets run 468 (S19) to 7,239 (S7) videos, so 10% is 47 to 724 videos.
- **LSHUC:** 90.45 at 5 min from 87.91 unadapted; GRID 3.59 vs 5.67. The pre-adaptation gap is 2.06 of 2.54 points. Error reductions are 21.0% vs 14.6%. All match LSHUC Tables 4 and 6.
- **Table 7:** the text confirms adaptation on test videos (Sec. 3, Sec. 3.1, Sec. 4.1). The relative reductions (11.12 to 7.2 = 35%; 8.6 to 7.3 = 15%) are correct.
- **Kandala 2019:** speaker-specific visual i-vectors are given to the hidden layers "during train and test phases", with speaker-level normalisation, so training-speaker identities are needed (as the target's Sec. 2.2 also says). GRID speakers 1, 2, 20 and 22 are held out. The baseline is 8.6 and the i-vector result 7.3.
- **CUHK (Liu et al. 2021):** LHUC/HUB/PAct transforms are "applied to various parts of the DNN acoustic model", so the adaptation acts on acoustic input. This is correctly described.
- **Wand & Schmidhuber 2017:** "speakers 1-9 form the development speakers, used to determine optimal parameters"; "We use the one-tailed t-test with paired samples for evaluation"; "15 to 20 seconds of untranscribed target speech data". The untranscribed data come from the training part of the target speaker's data. Wand is not in the target's reference list, so the "not cited" point stands (prior, 2017).
- **M11 quotes:** "We choose 20 speakers who contain more than 900 videos" and "17,580" are exact.
- **M12 counts:** 139/103/106/7/3/2 of 322 match the audit and extra.json. M03 counts 40/22/9/5/2/0/0 match.
- **DOIs (Crossref):** 10.1007/978-3-031-20059-5_33 (pp. 576–593), 10.21437/Interspeech.2019-3237 (pp. 2758–2762), 10.21437/Interspeech.2017-421 (pp. 3662–3666) and 10.1109/TASLP.2021.3091805 (vol. 29, pp. 2267–2281) are all correct, with author lists matching.
- **Version:** the wiki source is the ECCV proceedings text of the target. The arXiv text is the same paper.
- No Japanese, Chinese or Korean characters in any work-dir file. No model names in the published files.
