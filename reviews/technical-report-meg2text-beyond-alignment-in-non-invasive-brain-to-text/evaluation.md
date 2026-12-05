# Evaluator: a language model separate from the writer

Review evaluated: "Technical Report on RUNE: Beyond Alignment in MEG-to-Text Decoding" (arXiv:2611.34686), component review of M06 (standard) and M12 (behind). Date: 2026-12-05.

Severity counts: 2 major, 6 moderate, 9 minor (17 findings).

## Checks that pass

- Version and title. The source text read is v2 (stamp "arXiv:2611.34686v2 [cs.CL] 29 Nov 2026"), whose first page reads "Technical Report on RUNE: Beyond Alignment in MEG-to-Text Decoding". The review title, BibTeX, references JSON, row and notes all use this v2 title, and the v1 title appears only in the reference note. This is correct: the shown title should be the title of the version read.
- Dating. MEG-XL (arXiv:2602.02494, 2026-02) is prior. LibriBrain100 (arXiv:2608.25204 v1, 2026-08) and Removing Timing Shortcuts (arXiv:2609.40359 v1, 30 Sep 2026) fall inside 2026-05 to 2027-05 and are correctly labelled [concurrent]. Unlocking Non-Invasive Brain-to-Text (arXiv:2505.13446, 2025-05) is prior.
- Numbers checked against the paper: 60.21 to 63.98 (+3.77) on identical checkpoint-A features (Table 2). 16.92 = 7.17 + 3.91 + 5.84 (Sec. 5.1; Table 2: full system +3.91 over checkpoint-A similarity; Appendix B: 53.04 to 60.21). The T5 fusion adds +0.14 (Sec. 5.1; Table 8: 63.98 to 64.12). In-sample test offsets reach 64.31% (Table 4; Appendix C). +8.57 / −4.57 (Sec. 5.3). Top-1 16.32% (Table 3, cross-entropy readout row). 66.39 / 63.87 and 64.23 / 64.22 (Appendix A; Table 2). Selection "by test mean among 20 variants" and Subject 0 at "about 96% of training events" (Sec. 7; 95.87% in Sec. 4). The published MEG-XL values 49.2 / 43.1 / 50.1 / 46.4 (mean 47.20) and 58.5 for Sherlock-only training match LibriBrain100 Fig. 2. The 22.0% synthetic vs 22.3% real MEG and 5.8% without overlap match the timing-shortcut paper (Sec. 3).
- M06 population arithmetic: 15 + 13 + 9 + 2 = 39, and 13 + 9 = 22 closed-set designs. Unclassified 0.
- M12 three-paper rule for "behind". 7 of 39 earlier decoders in the stated population ran a no-brain, noise or shuffled-input control. That is at least 3. The closest one, Jayalath et al. 2025 on LibriBrain with mean- and SD-matched noise, was read and is named, and the yardstick is stated. The rule is met. Jo et al. (Sci. Rep. 2025, epub 2025-12-01, vol. 16, art. 350; arXiv:2405.06459) and NeuSpeech (arXiv:2403.01748) are both co-authored by both target authors.
- Published topic tables. All 693 candidate rows of both M06 and M12 are unchanged against origin/main. The earlier read_fulltext entries are kept as a prefix, used_by is appended, and the target's material sits in new keys suffixed with the slug. For one exception, see finding 12.
- No Japanese, Chinese or Korean text. No model names appear in the review, JSON fields or appended entries; the "GPT" hits are paper titles in candidate reasons. Every DOI and arXiv identifier checked resolves to the cited work.

## Findings

### 1. Major — the M06 state of the art leaves out higher concurrent Subject-0 results, and "the highest reported today" does not hold
- Location: M06 "State of the art" paragraph; 13-components table, M06 row; slots.json M06 sota; extra.json M06 state_of_the_art.
- Evidence:
  - LibriBrain100, Appendix E.1, Fig. 14, reports a balanced top-10 accuracy of 0.739 for the supervised d'Ascoli et al. decoder on Subject 0, against 0.585 for MEG-XL in the same panel. The 0.585 equals the Sherlock-only MEG-XL bar of Fig. 2, which suggests the Sherlock test set; the caption does not name the split.
  - The 2026 PNPL Competition paper (arXiv:2609.03231, v1 3 Sep 2026, [concurrent]) is in the ledger of this audit but was not used. Its Table 1, Deep track (Subject 0), gives the d'Ascoli reference model 73.23% BAcc@10 and 25.60% BAcc@1. That is on a 50-word competition vocabulary with chance 20%, on the competition test data, which is not the four-corpus official split.
  - RUNE reaches 70.78% on Sherlock and 64.12% as the four-corpus mean, with 16.32% Top-1 for the readout.
  - The paper compares only against published MEG-XL (Table 1).
- Fix:
  - Drop "the paper's 64.12% is the highest reported today", and drop "the best earlier value".
  - State the best concurrent Subject-0 value with its conditions: decoder, training data, vocabulary, split, metric and chance. Say that these conditions differ from the official four-corpus mean.
  - Note that the stronger concurrent decoder is the joint-window design whose timing shortcut the M12 section discusses, so the comparison bears on both slots.
  - Rewrite or remove the "Sherlock gap is 12.3 points, not 21.6" inference.

### 2. Major — "mostly class bias" and "a prior correction is the minimal explanation" go against the paper's own Table 4
- Location: M06 body ("The 'untapped' information is mostly class bias ..."); "Where the claims outrun the evidence", second bullet; "What the field needs next", M06 bullet.
- Evidence:
  - Table 4 shows a log-prior adjustment that uses the training prior. It scores 60.56%, with a 0.0% hit rate on the six zero-hit words, even with its setting chosen on test.
  - The cross-fitted temperature-and-bias correction scores 56.57%, and the cross-fitted metric-maximizing offsets score 56.43%. The fitted readout scores 63.98%.
  - Only offsets fitted and scored on the same test events reach 64.31%, and they still leave "the, of and i at zero hit rate" (Appendix C).
  - The +8.57 / −4.57 split compares checkpoint-B similarity with the checkpoint-A readout. The authors state that the six-class diagnostic uses "different checkpoints and do not isolate the readout's effect or establish the cause of the zero-hit pattern" (Sec. 7).
- Fix:
  - Remove "mostly class bias" and "minimal explanation".
  - Report that the class-prior and cross-fitted corrections the paper tested score below the readout, while only in-sample test offsets match its aggregate. Credit the Sec. 7 caveats on in-sample offsets and on the checkpoint mismatch.
  - In "needs next", note that a training-prior logit adjustment was run (Table 4, setting chosen on test). What is missing is a training-fitted per-class offset with selection on validation only.

### 3. Moderate — the same-group control count is inconsistent (two vs three)
- Location: Verdict ("two of them co-authored by both target authors"); M12 "Usual approach" ("among them two co-authored by both target authors"); Appendix M12 entry ("3 of them co-authored by both target authors"); extra.json note ("3 of them by the target authors group").
- Evidence: The audit tally lists three same-group priors with a control: Jo et al., NeuSpeech, and MAD (arXiv:2406.01512; Yang, Jo, Duan et al.).
- Fix: Use one value, three, everywhere. Either cite MAD or write "three, two of them cited".

### 4. Moderate — the M06 usual-approach population is too coarse for the "field's default" claim
- Location: Verdict ("returns the MEG-XL line to the field's default"); M06 "Usual approach"; Appendix M06.
- Evidence:
  - Most of the 13 "fitted closed-set classifier" priors are small-vocabulary word or category classifiers. Examples: "Brain wave recognition of words", "EEG decoding of spoken words in bilingual listeners", "Decoding the temporal dynamics of spoken word and nonword processing from EEG", a sleep semantic decoder, and an oscillation comparison of covert speech and perception.
  - Within the naturalistic-listening MEG word-retrieval line that the target belongs to (MEG-XL, Défossez et al., d'Ascoli et al., Jayalath et al. 2025), candidates are ranked by similarity to embeddings.
  - The 13-of-22 count therefore does not show that a fitted readout is usual for 50-candidate retrieval on aligned features.
- Fix: Report the sub-count within large-vocabulary word retrieval from listening MEG/EEG, or justify the broad boundary explicitly. Phrase the verdict as standard in the broad perception setting but a departure within its benchmark line, if the sub-count supports that.

### 5. Moderate — the Top-1 figure is given under the wrong condition, and the paired interval is left out
- Location: M06 body, sentence beginning "The identical-feature gain holds on every corpus ...".
- Evidence:
  - The Top-1 change of −0.21 [−2.17, +1.91] comes from the archived-score comparison against checkpoint-B similarity (Sec. 5.2; Table 3), not from the identical-feature comparison.
  - The same comparison gives a paired Top-10 difference of +4.00 [+1.02, +5.72] (Table 3). The review omits this while it quotes "no computed paired interval" for the 3.77-point gain.
- Fix: Attribute the Top-1 figure to the checkpoint-B comparison. Report the +4.00 interval together with the authors' own caveat that it uses different checkpoints (Sec. 7).

### 6. Moderate — the selection bullet presents a disclosed caveat as a new finding, and "best validation mean" cannot be checked
- Location: "Where the claims outrun the evidence", third bullet ("Selection: ...").
- Evidence:
  - The authors already state that "the full system was selected by test mean among 20 variants" (Sec. 7).
  - The paper gives validation means for only a few variants (Table 2; Appendix A), so "the best validation mean (66.39%)" cannot be confirmed across all 20.
  - 64.23% vs 64.22% differs by 0.01 points.
- Fix:
  - Open the bullet with the authors' Sec. 7 statement.
  - Write "a higher validation mean than the linear readout (66.39% vs 64.03%)" in place of "best".
  - Present the 0.01-point validation difference as a tie, not as a contrary choice.

### 7. Moderate — the M12 table row does not show the count that decides the verdict
- Location: 13-components table, M12 row; slots.json M12 (field, matched 22).
- Evidence: The Usual-approach cell shows closed-set accuracy or top-k (22 of 39), a design the target follows, next to a "behind" verdict. The deciding design is the no-brain control, 7 of 39 (Appendix).
- Fix: Show the control count in the cell, for example "Closed-set accuracy; no-brain control in 7 of 39", or put it in the slot note.

### 8. Minor — the M06 design counts do not sum to the denominator
- Location: M06 "Usual approach" first sentence.
- Evidence: 15 + 13 + 9 = 37 of 39. The 2 match/mismatch designs appear only in the Appendix.
- Fix: Add "and 2 decide match/mismatch".

### 9. Minor — the M12 control lacks its real-MEG isolated reference and its decoder
- Location: M12 "State of the art".
- Evidence: The 5.8% is the synthetic isolated condition. Real MEG decoded in isolation gives 9.5% (timing-shortcut paper, Sec. 3). The control was run on variants of the d'Ascoli et al. decoder, not on MEG-XL.
- Fix: Add the 9.5% isolated-MEG value and name the decoder. The "decoder and split differ" remark later in the section then has its basis.

### 10. Minor — the wording "best earlier value ... [concurrent]" contradicts itself
- Location: M06 "State of the art".
- Evidence: A [concurrent] work is not earlier work under the window rule.
- Fix: Write "the published concurrent MEG-XL value". This can be resolved together with finding 1.

### 11. Minor — process wording, close to the banned "screened by title"
- Location:
  - Appendix M06 ("every candidate folder re-screened on title and ledger text").
  - M06 "Usual approach" ("pattern match, screened, Appendix").
  - The design_counts tier fields in extra.json, the review JSON and the appended topic-table entries ("pattern match, screened on title and ledger text").
  - The appended screen note ("Every folder of the published population re-screened at the target date ...; 7 prior studies ... added to the 32 earlier ones").
- Evidence: These phrases narrate the procedure rather than state the result.
- Fix: Use the glossary tier only ("pattern match, unique studies") and the counts. Drop the screen narration from published fields.

### 12. Minor — an existing key in the published topic tables is overwritten, not appended
- Location: The M06 and M12 topic tables, key "tally".
- Evidence: Against origin/main, tally.read changes from 7 to 11 (M06) and from 7 to 12 (M12), and tally.read_prior gains entries. These values belong to the earlier review that uses the table. Everything else is append-only.
- Fix: Keep the origin/main tally values, and record this review's read lists under a key suffixed with the slug, unless the table convention explicitly treats tally.read as cumulative.

### 13. Minor — the row's descriptive fields are empty or wrong
- Location: Row JSON, en block.
- Evidence: speaker, session and mode read "Not stated", and task, vocabulary and key_result are empty. The paper states all of them: listening, a single evaluated subject (Subject 0) trained jointly with Subjects 1–32, a fixed 50-word set, offline, 64.12% Top-10 balanced accuracy.
- Fix: Fill these fields from the notes.

### 14. Minor — the authors' own caveats and recommendations are not credited where they are reused
- Location: Verdict and "What the field needs next".
- Evidence:
  - The paper itself cites the timing-shortcut work: "Overlapping windows expose timing cues [Jayalath and Parker Jones, 2026b]" (Sec. 7). The Verdict presents the overlap issue without saying so.
  - "Test on Subjects 1–32" follows the authors' "Generalization to unseen participants ... requires separate evaluation" (Sec. 7).
  - "Training-fitted logit adjustment" follows their own note that "the comparisons omit training-fitted offsets" (Sec. 7).
- Fix: Add "(the authors cite this, Sec. 7)" in the Verdict, and mark the two needs-next items as the authors' own.

### 15. Minor — a quote is given the wrong location
- Location: Verdict, "The T5 'language-model fusion' adds 0.14 points (Table 2)".
- Evidence: The phrase "language-model fusion" comes from the Abstract, while the number comes from Sec. 5.1 and Table 2 (and Table 8).
- Fix: Give both locations.

### 16. Moderate — the LinkedIn text is not promotional but has three accuracy problems
- Location: The LinkedIn post text (not published).
- Evidence:
  - The first sentence says the 16.92-point gain came "by replacing embedding-similarity scoring with a class-balanced word classifier". The next sentence correctly says the readout accounts for 3.91 points, so the lead misattributes the gain.
  - "13 of 22 earlier EEG/MEG perception decoders that score a closed word set": the 22 include category and sentence classes, not only word sets.
  - "the encoder still sees overlapping word windows, which a concurrent study showed can be decoded almost as well from a synthetic no-brain signal": that study measured Top-1 on the d'Ascoli decoder, not this encoder.
- Fix:
  - Rewrite the lead as "16.92 points above the published MEG-XL baseline, of which 3.91 come from replacing ...".
  - Say "closed class set".
  - Say "a concurrent study showed that this window design lets a related decoder score almost as well on a synthetic no-brain signal".

### 17. Minor — the first-public date of v1 is not shown in the source read
- Location: Reference 1 note; extra.json fixed_version ("first public as v1 2026-11-25").
- Evidence: The text read carries only the v2 stamp, 29 Nov 2026. The v1 date and title are not attested in the source text kept with the review. Both dates fall in 2026-11, so the window is unaffected.
- Fix: Record the source of the v1 date and title (the arXiv listing, with retrieval time) in the JSON metadata, or list it under verification_status open_items.
