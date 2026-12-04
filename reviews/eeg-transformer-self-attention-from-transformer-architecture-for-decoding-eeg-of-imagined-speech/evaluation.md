# Evaluator: a language model separate from the writer

Review: eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech.md (Lee and Lee, EEG-Transformer, arXiv 2112.09239, BCI Winter Conference 2022). Date: 2026-12-04.

Checked against: target source text (arxiv-2112.09239, all sections, Figs. 1-2, reference list), Voice of Your Brain (arxiv-2105.14787), the 2021 pseudo-online study (arxiv-2112.08569), ADNN (arxiv-2112.06922), Krishna et al. 2020 (arxiv-2001.00501-eegtransformer), Diff-E (arxiv-2307.14389), MultiDiffNet (arxiv-2511.18294), Cooney 2020, Deng 2010 and Yoshimura 2016 passages, the three topic audits with their appended entries, the published M05 and M12 topic tables, the published Diff-E review, and Crossref.

Gate rerun (read-only): check_review.py 0 FAIL, 1 WARN (22 papers read in full besides the target, from the reused append-only tables; acceptable), body 6,965 characters (35 of headroom: fixes must be length-neutral or trade text); verify_quotes.py 114 found, 0 missing, 16 unchecked.

Confirmed correct (no action): first public 2021-12-15 (arXiv v1); prior before 2021-06 and [concurrent] 2021-06 to 2022-06 are right, and every cited work carries the right label in the body ([2] 2021-05-31 prior; [7] 2021-12-13 and [11] 2021-12 concurrent; [4], [5], [10] later). The 33-decoder population is the published target-time list of the M12 chance-reference table (prior before 2021-04, 33 named studies), with 2021-04 to 2021-05 checked; the design flags reproduce 22 shallow, 10 CNN, 8 RNN, 13 CNN or RNN, 20 chance term, and none of the 33 or the sampled same-laboratory 2020 papers has an attention layer. The chance sentence (§II.C), 13 outputs (§II.A), the ten channels (§II.B), 35.07% and 49.5% (§III.A), the absence of any single-channel or connectivity result in §III, the Fig. 1 caption, and one 2-s epoch per trial with only the first trial of each block kept (25 per word, 300 per condition; §II.A-B) all match the source. ADNN 0.5106 vs 0.5648 (four words, Table II) and the 7.7% chance with 46.54 ± 9.37% in [11] match. Diff-E 60.63% vs EEGNet 32.78%, 22 participants, 64 channels, the same twelve words plus rest, 20% fixed-seed test (Secs. 3.4-3.5, Table 1) match. MultiDiffNet 10.62 vs 11.26 (seen), 15.55 and 11.62, and three seeds match. Deng (binomial, n = 300, p = 1/3), Yoshimura (33.3%) and Cooney (16.67% for six words; nested cross-validation) match. Arithmetic: 1/13 = 7.69%, 35.07/7.69 = 4.6, 35.07/11.11 = 3.2, 49.5 - 35.07 = 14.43 = 29% of 49.5. M06 "standard" follows the rule: no prior has the design, but with no attention-free baseline the effect is not shown, so "ahead" is unavailable. M12 "behind" meets the rule of three with the best work (Cooney) read, and agrees with the published Diff-E review, which uses EEG-Transformer's five folds as its best comparable work and the 7.7% chance from [11]. All nine DOIs resolve to the cited works with matching authors, venue, volume and pages (Crossref). No Japanese, Chinese or Korean text in any file that is published.

Counts: 7 major, 17 minor, 0 critical.

---

## 1. Major: the ten channels were not used as a subset decoder in [2]; M05 rests on a misread prior
- Location: Verdict sentence 3; M05 body ("The authors had used the same ten channels for nine-speaker identification in 2021-05 [2]"); slots.json M05 `note`; verdict.json `position` and `short`; row `expert_take_long` and `en.summary`; reference 2 note ("same framework, channels and chance sentence"); bib/refs note.
- Evidence: In [2] the multi-channel speaker identification uses all channels; the ten Broca/Wernicke channels are tested one at a time ("For the optimal single channel selection, we tested each channel located in the Broca's and Wernicke's area", Sec. 2.2.3; Table 1) and used for phase-locking connectivity (Sec. 2.2.4). No ten-channel classifier is reported. [2] is also a speaker-identification study that the Appendix places outside the population, so it cannot be the deciding prior for a slot judged on that population. The appended M05 audit entry describes it correctly ("single-channel results"); the body does not.
- Fix: rest M05 on the population count: "M05 is standard: 4 of 33 prior decoders used an a-priori anatomical subset (Appendix), and the paper has no full-montage comparison." In the M05 body: "The authors had tested the same ten channels one at a time for speaker identification in 2021-05 [2]." Update slots note, verdict.json, row and reference note to match.

## 2. Major: the chance sentence is not repeated "word for word"
- Location: Verdict sentence 4; verdict.json `position` ("copies"); reference 2 note; appended M12 audit `same_group.prior` ("identical chance sentence"); claims row 38 quote ("same chance sentence").
- Evidence: target §II.C: "The probability of chance level of this experiment was 11.11% because the number of samples of each subject were the same for each state condition." [2] Sec. 2.2.2: "The chance level of this experiment is 11.11% as the number of samples of each subject were the same for imagined speech, overt speech, speech perception, and resting state conditions." Same value and reasoning, different wording.
- Fix: "repeats, nearly verbatim, the chance sentence of the authors' nine-speaker paper [2]" (length-neutral variant: "repeats the reasoning of the authors' nine-speaker paper [2]"). Use "same reasoning" in the notes, audit and claims rows; claims row 38 must quote the source, not paraphrase it.

## 3. Major: Krishna et al. 2020 does not decode EEG of heard speech
- Location: M06 body ("EEG recorded during spoken and heard sentences [6]"); Appendix M06 ("spoken and heard speech EEG"); reference 6 note; notes s12 `text` and `condition`; M06 audit `counterexample_outside_population.what`; claims rows 8 and 33 quote ("EEG recorded…during speaking and listening").
- Evidence: The paper uses "data set A and data set B used by authors in [2]" and describes them as "simultaneous speech and EEG data" (Sec. 3). "Listening utterances" appears only in its description of another group's work (its ref. [5], Sec. 1). The claims-table quote does not occur in the source.
- Fix: "A transformer had already decoded EEG recorded during spoken sentences [6]" and "(spoken-speech EEG)" in the Appendix; correct s12, the audit field and the reference note; replace the claims quote with "simultaneous speech and EEG data".

## 4. Major: the EEGConformer vs EEGNet line is on another dataset and near chance, without its conditions
- Location: M06 State of the art, sentence 2; M12 State of the art; table row M12 State of the art.
- Evidence: MultiDiffNet's imagined-speech benchmark is the Zhao and Rudzicz 2015 set (its ref. [45]; KaraOne), 14 subjects, 11 classes (Table 1 rows "14 11"); chance is 9.09% (inference). 10.62 ± 0.82 vs 11.26 ± 2.01 is the seen-subject column; unseen is 9.21 ± 3.00 vs 10.61 ± 0.93. Both are within about two points of chance and the spreads overlap, so the line says nothing about attention on the target's 13-class set, and the reader is not told the dataset, the subject split or the chance level. The published Diff-E review states the same MultiDiffNet numbers with "chance 9.1% (inference)"; this review omits it, so the two published reviews disagree in form. The rules require each state-of-the-art line to state the conditions that decide the result.
- Fix (length-neutral): "On another 11-class set (14 subjects, chance 9.1%, inference), EEGConformer scores 10.62% against 11.26% for EEGNet over three seeds, both near chance (2025) [5]." In M12: "… 15.55% seen and 11.62% unseen on 11-class imagined speech, chance 9.1% (inference) [5]."

## 5. Major: appended M05 table entries contradict the review and mislabel timing
- Location: M05 topic audit, keys `tally_eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech` and `state_of_the_art_eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech`.
- Evidence: the appended `tally_…` gives the usual approach as 31 of 53 with `state_of_the_art.timing` "prior", which are the figures of the earlier 2024 target; the review and `at_target_time_…` give 16 of 33. Both appended state-of-the-art records label Shah et al. 2024 as "prior" for a 2021-12 target; the review body correctly says [later]. These entries will be published in the M05 table.
- Fix: in `tally_…` set the usual approach to n 16, population_unique 33, and the timing to "later"; set `timing` to "later" in `state_of_the_art_…`. Rerun audit_tally.py.

## 6. Major: same-group priors in the target's own reference list are never named
- Location: Appendix (population and M05/M12 entries); M05 and M12 bodies.
- Evidence: §II.A says "The experimental protocol followed the previous works [16], [20]", and §II.C cites [16], [19] for SVM robustness. [16] S.-H. Lee, M. Lee, S.-W. Lee, "Neural decoding of imagined speech and visual imagery as intuitive paradigms for BCI communication," IEEE TNSRE 2020; [20] "EEG representations of spatial and temporal features in imagined speech and overt speech," ACPR 2019; [38] "Towards an EEG-based intuitive BCI communication system using imagined speech and visual imagery," IEEE SMC 2019. These are the group's earlier imagined-speech decoders on the same protocol, absent from the 33 and from the ledger. The rules require the authors' earlier papers to be searched and the target's own references to be checked, with missing priors named through the target's citation. They decide whether the ten-channel subset and the chance statement were the group's earlier practice, the exact question M05 and M12 raise.
- Fix: add one Appendix sentence: "Same-group decoders cited by the target and absent from the ledger: [16], [20] and [38] of the target (2019-2020, same protocol), described through the target's citation." If the M05 verdict keeps a same-group basis, it must rest on these, not on [2].

## 7. Major: the Diff-E state-of-the-art line omits a condition the published Diff-E review established
- Location: M06 State of the art, sentence 1; table row M06; M06 audit `state_of_the_art.metric`.
- Evidence: the published Diff-E review finds that the released script keeps the best test-set epoch with no validation set, so 60.63% may be a test-selected maximum, and that Diff-E trains per subject on session 1. This review gives 60.63% vs 32.78% as the state of the art with only "one fixed-seed 80/20 split". The two published reviews of the same group's work on the same word set then present the same number differently.
- Fix (length-neutral): "(22 participants, per subject, one 80/20 split, test-selected epochs in the released script)". Mirror in the audit metric.

## 8. Minor: two quotations are altered and the abstract claim is cut short
- Location: "Where the claims outrun the evidence", bullets 1 and 2.
- Evidence: source: "we show that the proposed method improved the BCI performance" (§IV) and "Also, only single channel EEG or ear-EEG can be used to decode the imagined speech for practical BCIs." (Abstract). The review capitalises "The" and "Only" inside quotation marks and drops "for practical BCIs", which the rules ask to quote in full.
- Fix: quote "the proposed method improved the BCI performance" in lower case, and "only single channel EEG or ear-EEG can be used to decode the imagined speech for practical BCIs".

## 9. Minor: "fewer parameters" is the abstract's aim; "no … test" overlooks §II.D
- Location: M06 body ("claims improved performance (§IV) and fewer parameters (Abstract)"); bullet 1 ("has no baseline, parameter count or test (§III)").
- Evidence: the abstract states a purpose: "we applied the self-attention module to decoding EEG to improve the performance and lower the number of parameters." §II.D does report Kruskal-Wallis and permutation tests, for overt vs imagined speech, not for the attention module.
- Fix: "aims at fewer parameters (Abstract)"; "has no baseline, parameter count or test of the attention gain (§III)".

## 10. Minor: M06 design counts overlap and leave 5 of 33 in neither family, without saying so
- Location: M06 Usual approach ("22 of 33 … or a convolutional or recurrent network (13 of 33)"); Appendix M06 counts.
- Evidence: in the 33-study list, 7 studies carry both a shallow-classifier and a CNN or RNN flag (JAMT 2019, Singh and Gumaste 2019 and 2020, Cooney 2020, Anaraki 2020, Lee 2020 Siamese, Clayton 2020) and 5 carry neither (Suppes 1997, Jahangiri 2018, Kim 2020, Sharon 2020b, Lee 2020 drone). "Or" reads as a partition; the Appendix "0 unclassified" refers to population membership, not to the decoder family.
- Fix: Appendix: "shallow classifier 22, convolutional or recurrent network 13 (7 in both), neither family by the pattern 5".

## 11. Minor: the M12 usual-approach count is a design the target meets
- Location: M12 Usual approach; table row M12 "Chance level stated (pattern match 20)".
- Evidence: the target states a chance level, so on the counted design it matches 20 of 33; the behind call rests on a different condition, chance consistent with the class count (3 read priors) plus spread. Read on its own, the table row makes "behind" look inconsistent with the usual approach.
- Fix: table cell "Chance tied to class count (3 read; chance term 20)"; or add to the M12 body: "The paper meets the counted design but states the wrong value."

## 12. Minor: "read" labels disagree with the extra record
- Location: Appendix M12 ("[12], [13], [3] read") and M05 ("Read: [8] (Sec. 2), [9] (Methods), [10] (Table 2)"); extra.json `papers_read_in_full` and `passages_reused_from_published_tables`.
- Evidence: Deng [12], Yoshimura [13], Chengaiyan [9] and Shah [10] are listed in extra.json as passages reused from published tables, not as papers read in full; the Appendix calls all of them "read". The published Diff-E review uses "Read (passages with the cited values)" for the same situation.
- Fix: "[12], [13] (passages in the published table) and [3] read"; for M05 "Read: [8] (Sec. 2); passages: [9] (Methods), [10] (Table 2)".

## 13. Minor: M12 known-item recall 0.0 is reported without the item
- Location: Appendix M12, last sentence.
- Evidence: "Known-item recall of the published table 0.0 (0 of 1 seed in the ledger pattern population)" names neither the missed seed nor why it does not affect the 33-study list.
- Fix: name the seed and add "(the study is in the 33 through earlier published entries)" or the actual reason.

## 14. Minor: 7.69% assumes a balanced rest class that the review itself questions
- Location: M12 body ("Uniform chance for 13 balanced classes is 7.69%"); "Questions for the authors", bullet 2.
- Evidence: §II.A gives 25 trials per word and no rest-trial count; the review asks for it. If the rest class is larger, majority-class chance exceeds 7.69%.
- Fix: "Uniform chance for 13 classes of 25 trials each is 7.69% (inference)".

## 15. Minor: the fourfold trial difference is the authors' own stated choice; [11] is pseudo-online
- Location: M05 body, last sentence.
- Evidence: §II.A: "only the first trial of each block was used to match the number of trials with different experimental conditions"; blocks repeat each word four times, hence 25 of 100. [11] scores 1-s sliding windows in a pseudo-online test after an 80/20 split (Sec. II.B), another protocol.
- Fix: "… 100 trials per class, all four repetitions the target discards (§II.A), in a pseudo-online test, for 46.54 ± 9.37% [11]".

## 16. Minor: ADNN conditions missing
- Location: M06 body ("EEGNet 0.5106, with multi-head attention 0.5648, four words [7]").
- Evidence: the ADNN comparisons are titled "subject-independent task" (Table I), with ten subjects and four words (chance 25%).
- Fix: "… four words, ten subjects, subject-independent [7]".

## 17. Minor: "epoch" in two senses in consecutive questions
- Location: "Questions for the authors", bullets 2 and 3.
- Evidence: bullet 2 uses data epochs ("rest-class epochs"); bullet 3 ("Which epoch is reported") means training epochs (1000, §II.C, no validation data named).
- Fix: "Which of the 1000 training epochs is reported, …".

## 18. Minor: claims-table quotations are paraphrases
- Location: claims.md rows 8 and 33 (see finding 3), row 20 ("tested each channel…for optimal single channel selection", reordered), row 38 ("same chance sentence").
- Evidence: none of these strings occurs in the sources; source order in row 20 is "For the optimal single channel selection, we tested each channel".
- Fix: replace with exact source strings, then regenerate the claim table.

## 19. Minor: banned process word in the published M12 table (fix at source)
- Location: published M12 table imagined-speech-eeg-chance-reference, key `usual_approach_inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features`, field `note`. The work copy of the M12 audit carries the same text.
- Evidence: the note reads "found by a full-text pattern over the whole wiki and t·r·i·a·g·e·d b·y h·a·n·d" (letters spaced here to keep this file free of the terms); it also contains "accepted 2017-07-26". The CSV export does not contain it.
- Fix: replace the clause with "found by a full-text pattern over the whole wiki and checked study by study"; republish the JSON.

## 20. Minor: other banned terms carried in the reused tables
- Location: published M05 table imagined-speech-eeg-a-priori-electrode-subset, key `usual_approach`, field `note` ("15 pattern hits classified b·y h·a·n·d"); published M12 table, `candidates[].reason` (199 entries containing the parenthesised banned word spelled i·n·d·e·x, e.g. "first public 2026 (…)"); M12 key `prior_tally_a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception`, field `basis` ("… i·n·d·e·x rows"). The work copies of both audits carry them.
- Fix: "15 pattern hits classified study by study"; reason "first public 2026 (ledger date)"; basis "ledger rows". Fix at source and refresh the work copies.

## 21. Minor: review-authored appended M05 entry uses process wording
- Location: M05 audit, key `at_target_time_eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech`, field `tier` ("subset decisions from the published hand classification").
- Fix: "subset decisions from the published study-by-study classification".

## 22. Minor: unattributed read_fulltext rows added to the M05 table
- Location: M05 audit `read_fulltext`: the new Pawar row at "Sec. 1" and the new doi-10.21203-rs.3.rs-2287259-v1 row (role sota, "'Thinking out loud' dataset open to public are employed."), both without `used_by`.
- Evidence: neither is used by this review; the second is unrelated to M05 and would be published as an unattributed state-of-the-art passage.
- Fix: remove both, or add `used_by` if a review uses them.

## 23. Minor: the stored M06 full-text pattern is narrower than the scan described; one non-decoder hit
- Location: M06 audit `fulltext_pattern` vs `at_target_time_…fulltext_scan.pattern`; Appendix M06 ("hits are the target and [concurrent] [7] only").
- Evidence: the stored regex matches only "self-attention", "multi-head attention" and "transformer encoder" after an imagined/covert/inner-speech term; the description lists attention module/mechanism/layer/block and transformer layer/block/model/architecture as well. osf-jfuws (2021, a theory paper on inner speech) is also a hit, listed under non-design mentions.
- Fix: store the regex actually run; Appendix: "decoder hits are the target and [concurrent] [7] only".

## 24. Minor: population size disagrees with the published Diff-E review (fix at source)
- Location: Appendix population (33 before 2021-06) vs the published Diff-E review, M12 split-repetition topic ("target-time population 32", prior before 2023-01).
- Evidence: both define the population as scalp-EEG closed-set imagined, covert or inner speech decoders; a later cut-off cannot hold fewer studies (the 33 here plus later decoders such as DAL 2021-07 and ADNN 2021-12).
- Fix: reconcile the Diff-E M12 population with the 33-study list plus 2021-04 to 2022-12 additions, or state its narrower boundary in that review's Appendix.
