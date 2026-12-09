# Evaluator: a language model separate from the writer

Date: 2026-12-09. Review evaluated: `eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer.md` with its slots, verdict, extra, refs, notes, claims and the three topic audits. Sources checked: the target (arXiv 2405.02165 v1, the only arXiv version), DeWave (arXiv 2309.14030, its own PDF), Jo et al. (PMC12770527), SemKey (arXiv 2603.03312), the Krishna et al. VAE paper (arXiv 2006.02902), the published Wang and Ji review, and `components/M12/brain-text-generation-test-controls.json` at silent-speech-review origin/main c7afa80.

Counts: 0 critical, 5 major, 5 medium, 7 minor (17 findings).

Body budget: the body is 6,987 of 7,000 characters. The Appendix and JSON are outside the body limit, so fixes there cost nothing. Each body fix below names the text it replaces. Where a fix adds text, it also names text to cut.

---

## 1. Major: DeWave, a prior work and the target's own baseline, already pre-trains its EEG encoder with a self-supervised objective (M03)

**Location:** Verdict, sentence 2 ("Neither design appears among the 32 prior brain-signal language decoders"). M03 "Usual approach" ("the encoder learns from the labelled task only, as in [6] and the paper's baseline [2]"). Appendix M03 entry.

**Evidence:** DeWave (first public 2023-09, a prior work, cited as [3] in the review and listed in Table 3 of the target) describes "Our self-supervised EEG wave encoder" trained by "Self-Reconstruction, where the encoder is trained to transform and subsequently reconstruct the original waveforms" (Sec. 3, Eq. 3). Its Table 3 ablation, "Ablation on self-supervised pre-trained codex weights", gives the effect of that pre-training:

- raw ZuCo waves: BLEU-1 20.51 with pre-training, 16.58 without (−3.93, −19.16%)
- word-level features: 41.35 with, 40.71 without

DeWave also compares the SSL encoders BENDR and SCL on ZuCo (Sec. 4, Table 1). It is therefore a language decoder on the same dataset that uses the M03 design, and it was public before the target.

The review counts DeWave as a missing prior for M12 (Appendix: "adding it gives 2 teacher-forced priors"). It ignores DeWave for M03. The Verdict's "Neither design" therefore reads as novelty for M03, although the target's own comparison system has the design. The target credits only BrainBERT, BENDR and MAEEG for pre-training (Sec. 5) and does not mention DeWave's. Sec. 3.1 presents self-supervised pre-training as room for improvement over the baselines.

**Fix:**
- Verdict: restrict the absence clause to M06, e.g. "Regional encoders appear in none of the 32 prior language decoders (Appendix), and DeWave already pre-trained its EEG encoder by self-reconstruction [3]; both are standard: …"
- M03 body: add one sentence: "DeWave, the paper's own baseline, already pre-trains its raw-EEG encoder by self-reconstruction on ZuCo (BLEU-1 20.51 against 16.58 without; DeWave Table 3) [3], which Sec. 5 does not credit." Cut "MEG-XL measures the benefit across labelled-data amounts, which this paper fixes." (about 85 characters). The "What the field needs next" M03 line already carries that point.
- Appendix M03: add "Target reference list: DeWave [3] (prior, outside the 32) has the design."
- Reader: add notes entries for DeWave Sec. 3, Table 3 and Sec. 4, with quotes. Keep M03 as standard. The rule still holds, because the difference from the closest prior is not shown with repetition.

## 2. Major: Table 3 compares the target's raw-EEG model with DeWave's eye-fixation row, not DeWave's raw-wave result (confound missing)

**Location:** "Where the claims outrun the evidence", first bullet. The Verdict's "3.9-point BLEU-1 gain over DeWave".

**Evidence:**
- EEG2TEXT takes sentence-level raw EEG (Sec. 3.2).
- The DeWave row in Table 3 (0.413) is DeWave's word-level, eye-fixation-assisted result: 41.35 in DeWave Tables 1 and 3, "Word-level features".
- DeWave's own raw-wave result under its teacher-forced setting is 20.51 BLEU-1, or 16.58 without pre-training (DeWave Table 3).
- The target's raw-EEG model without pre-training scores 0.400 (Tables 3-4). That is 2.4 times DeWave's 16.58 for the same input type and the same dataset. This points to different splits or protocols, not to a better encoder (inference).
- The target says it knows DeWave uses "both word-level EEG features and the raw EEG signals as input" (Sec. 4.1), but it compares against the word-level row.

**Fix:** Add a short bullet to "Where the claims outrun the evidence", e.g. "Table 3 sets the raw-EEG model against DeWave's eye-fixation row; DeWave's own raw-wave score is 20.51 BLEU-1 (16.58 without pre-training) against the paper's 0.400, so the protocols differ (inference) [3]." To pay for it, cut the Table 2 bullet's "with no validation set named", which the Questions section repeats, and shorten the Verdict as in finding 1. Add a question: "Which DeWave input and split does the Table 3 row reproduce?"

## 3. Major: The ZuCo-data and teacher-forcing statements about DeWave are wrong or cite a source that does not support them

**Location:** First bullet of "Where the claims outrun the evidence" ("one used ZuCo data the paper does not describe, and both are teacher-forced [4]"). M12 body ("its DeWave row (41.35) sits in the teacher-forced block of later comparisons [5]"). `verification_status.open_items`.

**Evidence:**
- DeWave Sec. 4: "DeWave utilize both ZuCo 1.0 and 2.0 for experiments". Both baselines therefore used ZuCo 2.0 data, not one.
- DeWave states its teacher forcing itself, in the Table 1 caption ("these results keep the same teacher-forcing evaluation setting as EEG-to-Text") and in its Limitations ("this paper uses a teacher-forcing setting in evaluation").
- Jo et al. [4] never test or mention DeWave, so [4] cannot support "both are teacher-forced".
- The target's Table 3 row reads 0.413. The figure 41.35 is DeWave's own report as reprinted by SemKey, so "its DeWave row (41.35)" misattributes the number.
- The open item "its scores and teacher-forcing status rest on the target's Table 3 and the later comparison table" can now be settled from DeWave's own text.

**Fix:**
- Bullet: "… both baselines used ZuCo 2.0 data the paper does not describe, and both were teacher-forced [3], [4]".
- M12 body: "its DeWave row (0.413) is DeWave's teacher-forced result (DeWave Sec. 5) [3]". This is about the same length.
- Remove the DeWave clause from `open_items`.

## 4. Major: The M06 state of the art is not a result on the M06 step

**Location:** M06 "State of the art". The 13-components M06 cell. M06 audit `state_of_the_art`.

**Evidence:** SemKey's 29.56% 10-way retrieval is a whole-system result. SemKey has no region-grouped or multi-view encoder: its text mentions EEG2Text only as a cited baseline. The rule requires state-of-the-art lines to cite a result on that slot's own step. The same SemKey figure is used in the published Wang and Ji review for a different M06 topic, a pretrained language model as the decoder, where it does fit better. Here it says nothing about regional encoding.

**Fix:** Take the best of the 15 all-years region-grouped matches (M06 audit `pattern_counts`) that sets region-grouped encoders against a single encoder. Check the entry against its source and state its conditions. If none isolates the step, set `sota` to "–" and write: "No later language decoder in the Appendix tests regional encoders against one encoder under free-running output." Either version is shorter than the current line.

## 5. Major: The version checked is arXiv v1, while the header and references present the BigData 2024 paper

**Location:** Bibliographic line. Reference [1]. `extra.json` `fixed_version` and `open_items` ("The published BigData version was not compared with arXiv v1").

**Evidence:** arXiv 2405.02165 has one version (v1, 2024-05-03). The IEEE version is retitled "EEG2Text: Open Vocabulary EEG-to-Text Translation with Multi-View Transformer" and spans 10 pages (1824-1833). All section and table locations in the review come from v1. The rules require the version to be checked first. One later source supports the numbers: SemKey cites the BigData version with 45.20/29.10/19.70/14.10 (SemKey Table 1). This matches v1 Table 3 (0.452/0.291/0.197/0.141) for the headline row.

**Fix:** Obtain the published version from a legal open source and confirm the Tables 3-8 values and section numbers. If it cannot be obtained, record in `verification_status` that the review's locations refer to arXiv v1 and that the BigData Table 3 headline row agrees per [5]. Reword the open item so it does not contain process phrasing.

## 6. Medium: The paper's own case study shows the teacher-forced token pattern (M12 evidence the review leaves out)

**Location:** M12 body and Verdict ("the paper does not say whether text was generated with teacher forcing"). Bullet 3 of "Where the claims outrun the evidence".

**Evidence:**
- Target Table 8, sentence 1: EEG2TEXT outputs "’s a a great romantic movie, but it is it the disaster movie one."
- The target's baseline row reads "was a a bad good story, but it is it bad bad. one."
- Jo et al. Table 3 gives the teacher-forced output for the same sentence as "’s a a bad good movie, but it is it bad bad. one.", for both EEG and random input.
- The EEG2TEXT output shares the per-position skeleton of teacher-forced output: the "a a" pair, "it is it", the final "one." and a length that follows the reference.
- This is internal evidence that Tables 3 and 8 are teacher-forced (inference).

The behind rule is now met on "states its generation mode", which comes close to not reported. This evidence makes the unmet condition concrete.

**Fix:** In the M12 body or bullet 3, add: "Table 8's outputs keep the teacher-forced token skeleton ('a a … but it is it … one.') seen in the rerun [4] (inference)." Replace "in the rerun, teacher-forced output for one sentence is identical for EEG and random input [4]" with this sentence, which is about the same length. Also state in the M12 verdict sentence which condition the target does not meet, e.g. "free-running output, stated and controlled".

## 7. Medium: The M12 Appendix gives another review's known-item recall

**Location:** Appendix M12 entry ("Known-item recall 0.89").

**Evidence:** In the M12 audit, the top-level `known_item_recall` (0.89, 8 of 9) belongs to the earlier Wang and Ji review. The figure for this review is `known_item_recall_eeg2text-…`: 0.70, 7 of 10, missing doi-10.1371-journal.pone.0233282, pmc-6197660-visualstim and pmc7252628_innerspeech. The rule says one quantity has one value and that all repetition figures must be reported.

**Fix:** Write "Known-item recall 0.70 (7 of 10)", or give both figures with their bases. Say whether the three missed items fall outside the population, since two look like inner-speech or visual-stimulus datasets.

## 8. Medium: The narrower novelty boundary is not justified, and one prior in the 32 is a boundary case (M03, M06)

**Location:** Verdict sentence 2. M03 and M06 "Usual approach". M06 body ("the Appendix agrees for language decoders"). The inclusion rules.

**Evidence:**
- Under the rules, published reviews count precedents from any signal when deciding novelty, unless a narrower boundary is justified explicitly.
- For M03, masked EEG reconstruction is already prior outside language decoders. The target itself says MAEEG (2022) "uses raw EEG signals as input … reconstruction goal is the raw EEG signals" (Sec. 5), and BENDR dates from 2021.
- The review mentions these only as inspiration. It never states that they place the M03 design itself before the target, so the change is applying it to text decoding.
- For M06, "the Appendix agrees" endorses the authors' "overlooked in previous work" (Sec. 3.4) beyond the population checked.
- Inside the 32, Krishna et al.'s constrained VAE (arXiv 2006.02902) trains an LSTM encoder with an MSE reconstruction loss jointly with an ASR loss and feeds its latent to the continuous-speech decoder (Secs. 2-3). The keyword pattern cannot detect this, and the inclusion rule does not classify it.

**Fix:**
- M03: replace "The authors credit BrainBERT, BENDR and MAEEG, which 'greatly inspired' the design (Sec. 5)" with "MAEEG already reconstructs raw EEG, as Sec. 5 says; the step here is its use in text decoding". This is about the same length.
- M06: change "the Appendix agrees for language decoders" to "true of the 32 language decoders only (Appendix)".
- Inclusion rule: state that joint reconstruction and task losses, as in Krishna 2020 VAE, are excluded, and give the reason.

## 9. Medium: The usual-design count for M03 and M06 is labelled as a keyword match, although it is a complement

**Location:** Appendix M03 and M06 ("usual design: … 32 of 32 (keyword match)"). M03 and M06 "Usual approach". Audit `usual_approach.tier` ("pattern match").

**Evidence:** No pattern detects "supervised only" or "one encoder". The 32 is the population minus the 0 studies the pattern matched. The M06 all-years tally even has a separate `single_encoder_all_channels` pattern with 13 hits. Labelling the complement as a match overstates how the count was obtained.

**Fix:** In the Appendix, write "usual design: … 32 of 32 (no keyword match for the design)". Do the same in the audit `usual_approach` note. The body can stay as it is.

## 10. Medium: The M06 frozen-encoder comparison and the gain without image EEG are not like-for-like

**Location:** M06 body.

**Evidence:**
- Table 7's "Only Global Transformer" (0.404) freezes pre-trained regional encoders and uses no image EEG (Sec. 4.2).
- The review compares it with the convolutional transformer trained from scratch (0.400, Table 3).
- The matching single-view model, pre-trained without image EEG, scores 0.431 (Table 6). Frozen multi-view is therefore 0.027 below it.
- The multi-view gain without image EEG is +0.011 (0.442 against 0.431, +2.6%). The review reports only the image-EEG gain (+0.007).

**Fix:** Replace "With regional encoders frozen it gives 0.404 (Table 7), level with the plain convolutional transformer (0.400; Table 3)" with "Frozen, the regional encoders give 0.404 (Table 7), below one pre-trained encoder (0.431; Table 6)", which is about the same length. Optionally add "+0.011 without image EEG". All differences are (inference).

## 11. Minor: The MEG-XL caveat is quoted without its qualifier

**Location:** M03 "State of the art" ("with abundant recordings, training from scratch eventually wins").

**Evidence:** Notes entry n13 reads: "In rare cases where recordings are abundant, learning from scratch eventually wins." Dropping "in rare cases" turns an edge case into a general statement.

**Fix:** Write "in rare cases with abundant recordings, training from scratch eventually wins", or drop the clause, which also saves characters.

## 12. Minor: "Reprinted, not rerun" is presented as stated in the paper

**Location:** Verdict ("two reprinted, teacher-forced baselines"). Bullet 1 ("the baselines are reprinted, not rerun (Sec. 4.1)").

**Evidence:** Sec. 4.1 describes the baselines but does not say whether they were rerun (notes n10). The equality of the values is the evidence: 0.401 against Wang and Ji's 40.1, and 0.413 against DeWave's 41.35.

**Fix:** Write "reprinted (values equal the original reports; inference)" in the bullet. Keep the Verdict wording, since it follows from the bullet.

## 13. Minor: Jo et al.'s 11.8 is a train-and-test-on-random condition

**Location:** Verdict ("11.8 on random input").

**Evidence:** In Jo et al. Table 2, 11.8 is "Random Random", that is, trained and tested on random input. EEG-trained, random-tested gives 11.3.

**Fix:** Write "11.8 when trained and tested on random input". That adds about 20 characters, so cut "(inference)" duplication elsewhere or apply finding 11's drop.

## 14. Minor: No search for the authors' earlier work is recorded

**Location:** Appendix. `extra.json`. Notes.

**Evidence:** The rules require a search for the authors' own earlier papers. No notes, plan or audit entry records one. The only collection entry naming the authors is a later citing work (arXiv 2506.13835, reference [9]). The result is probably 0 earlier works by the same group.

**Fix:** Add "Same-group priors: 0" to the Appendix window paragraph and to `component_review`.

## 15. Minor: Wording rules in audit text written for this review

**Location:** M12 audit, `screen_eeg2text-…population_note` ("… dated 2022-2023 without a month (88 folders) …").

**Evidence:** "folders" is on the list of wording not allowed. The review body correctly says "records".

**Fix:** Change it to "88 records".

## 16. Minor: Mixed score scales

**Location:** Verdict and M12 body.

**Evidence:** Target numbers appear as fractions (0.452, 0.445, 0.401) and in points (45.2, 40.1, 3.9-point), next to Jo's percentages (41.2, 11.6). In "Its Wang and Ji row (40.1 BLEU-1)", the target's row actually reads 0.401.

**Fix:** Use one scale: BLEU-1 in percent throughout the review, e.g. 45.2 against 44.5. Table cells can stay as printed if the scale is said once.

## 17. Minor: The verification_status entry still describes process

**Location:** `extra.json` `verification_status.reading` and `open_items`.

**Evidence:** "Priors, concurrent and later works read at the passages that decide the design" is acceptable. "DeWave's own text is not part of the collection" becomes outdated once finding 3 is applied, and it is process narration.

**Fix:** After applying findings 1-3, replace the DeWave clause with "DeWave read at Secs. 3-5 and Tables 1 and 3 (arXiv 2309.14030)". Then keep only the BigData version item from finding 5.

---

## Checks that passed

- **Chronology:**
  - The prior cut-off before 2023-11 is correct for first public 2024-05.
  - Jo et al. is correctly [concurrent]: arXiv 2405.06459 was first public 2024-05-10, within ±6 months of 2024-05-03. The Sci. Rep. 2026, 16, 350 citation is correct. Only the bib key "jo2025…" disagrees with the year.
  - SemKey (2026) and MEG-XL (2026) are correctly [later].
  - DeWave (2023-09), Wang and Ji (2021-12), Krishna 2019/2020 and Makin 2020 are correctly prior.
  - Wang and Ji's bug note is in arXiv v3, dated 2024-01-08, before the target. The target's authors could have known it.
- **DOIs and locators:** 10.1109/BigData62323.2024.10825980, 10.1609/aaai.v36i5.20472, 10.1038/s41593-020-0608-8 and 10.1038/s41598-025-29587-x match their works. DeWave, Krishna and the 2026 preprints have correct arXiv ids.
- **Target numbers:**
  - The Table 3-7 values quoted are correct, including 0.409/0.431/0.445/0.452, 0.404 and 0.400.
  - The Sec. 4.2 against Table 3 inconsistency holds: +1.8/+1.9/+1.8/+1.6 equals the 0.431 row minus DeWave. Table 3's +Pre-training row (0.445) is +3.2.
  - "Coherent, contextually relevant, and high-quality" is in Sec. 4.2.
  - The zero-shot image-to-text claim rests on two examples (Appendix B, Fig. A2). Both captions read "An image of car".
  - The grid is 3 batch sizes × 17 learning rates (Sec. 4.1).
  - The paper describes ZuCo 1.0 only (12 subjects, 1,107 sentences).
  - Wang and Ji's 40.1 is from SR v1.0 + NR v1.0 + NR v2.0.
  - Jo et al. report 41.2/11.6 (EEG-EEG) and 11.8 (random-random).
  - The "more than seven times" figure is correct: (41.2 − 11.6)/3.9 = 7.6, labelled (inference).
- **M12 behind rule:** 3 earlier autoregressive decoders were read (Makin, Krishna 2019, Krishna 2020), and the best one is named. 31 of 32 agrees with the published Wang and Ji review (23 of 23 before 2021-06).
- **Reused M12 table:** the local audit is append-only against origin/main. `read_fulltext` grows from 14 to 16 entries and `used_by` from 1 to 2, and new keys are added only under this review's slug. The top-level `tally`, `usual_approach`, `state_of_the_art` and `known_item_recall` are unchanged.
- **Language and labels:** no Japanese, model or tool names, or process notes in the body. "pattern match" appears only as tier labels, and "preprint" appears only in generated citations.
