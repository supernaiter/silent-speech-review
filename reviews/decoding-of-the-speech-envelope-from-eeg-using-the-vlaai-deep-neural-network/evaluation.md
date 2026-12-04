# Evaluator: a language model separate from the writer

Review: decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network (Accou, Vanthornhout, Van hamme, Francart, Scientific Reports 13:812, 2023; bioRxiv 10.1101/2022.09.28.509945, 2022-09-30).
Date: 2026-12-03. Sources checked: target text (wiki pmc-9842721-vlaai, text.txt; sha256 of paper.xml matches the manifest), ADT (doi-10.1177-23312165241282872 / pmc-11489951-adt), Bollens 2025 (scirep-13646-eegcontrast), Vanthornhout 2018 (pmc-5878153-entrainment), the three audits, screen_map.py, notes.json, slots.json, verdict.json, extra.json, Crossref for all eight DOIs and for dating.

Summary: 21 findings. Major 7, Medium 9, Minor 5.

Confirmed correct (no action): all eight DOIs and bibliographic data match Crossref (bioRxiv posted 2022-09-30; journal 2023-01-16; Research Square 2024-10-04). Body 6,572 characters; check_review.py reports 0 FAIL, 0 WARN. Receptive field formula (§VLAAI): RCB = (-(OC-1), (K-1)*M) = (-31, 35) per block, so 35 future samples (0.55 s at 64 Hz) per block without the output-context layer, and N = 4 gives (-124, 140) samples = (-1.94, 2.19) s. One to four blocks is "≈ a 10% increase in median reconstruction score compared to step 3" (§Ablation). Linear decoder: subject-independent, Pearson loss, 500 ms window (§Linear decoder); subject-specific ridge decoders 250 ms (same section). 52% (Abstract, Results, Conclusion). 0.18 vs 0.16 (Results, Fig. 7) and 0.19 vs 0.16 (Discussion). 61% (Results) vs 62% (Fig. 5 legend). p = 0.23 (§Generalization). "merely indicative" is an exact substring. ADT: average 0.167 on DTU, CNN 0.151, VLAAI 0.107, HappyQuokka 0.152 (ADT Results, Experiment 2). Bollens 2025: "the median correlation increases from 0.1992 to 0.2270"; "0.1992 for the seen subjects and a value of 0.1301 for the unseen subjects". Every notes.json quote and every audit read_fulltext quote is found in its source. No Japanese, no model names, and none of the banned words ("unscreened", "inherited", "redrawn", "triaged", "not read", "hits checked", "left unclassified", "without a folder", "reference-list residue", and so on) appear in the review, slots.json, verdict.json, extra.json, the row JSON, refs.json or the audits. "Inherited" occurs only as a key in the work file plan.json (finding 21).

---

## 1. Major. The 18-study prior population misses at least seven prior EEG envelope decoders in the wiki

- Location: Appendix M06/M03/M12; Verdict ("18 earlier EEG envelope decoders"); slots.json M03/M06/M12 (`n` 18, `matched` 15/14/15); audit `prior_time_tally`.
- Evidence: the population is the ledger pattern (EEG term AND an envelope/TRF/attention term in the ledger text) plus two title additions. Ledger rows that say only "linear_model ... decode" fall outside it, although their full texts describe backward envelope decoders from listening EEG, first public before 2022-03:
  - pmc-7200998-highgamma (2020): "A backward model (decoder) was employed to reconstruct the speech envelope".
  - pmc-6636082-thetadelta (2019, Etard and Reichenbach): "For the decoding approach (backward models) ... delta range".
  - pmc-6657402-selatt (2019/2020): spatio-temporal "decoder" with lags up to 510 ms for attention decoding in normal-hearing and CI listeners.
  - pmc-7083526-snhl (2020): a backward model "to reconstruct the speech envelope".
  - pmc-8032942-hanoisereduction (2021): "stimulus envelope reconstruction ... linear decoder".
  - pmc-5938416-bayesatt (2018, M/EEG real-time attention decoders).
  - Neural-network attention decoding from EEG and speech: pmc-8333999-cmaatt (2021, "a non-linear decoder for real-time AAD"), pmc-8365753-dualspk / doi-10.3389-fphys.2021.700655 (2021, CNN-LSTM, EEG with speaker spectrograms), pmc-8322190-aadrl (2021, RNN).
  
  None of these appear among the 216 candidates. Known-item recall of 1.0 (6 of 6) is computed on seeds that sit inside the pattern, so it does not measure this gap.
- Fix: widen the population (full-text pattern for "backward model|stimulus reconstruction|reconstruct* the (speech )?envelope|attention decod*" over scalp/ear-EEG folders up to 2023-03), screen the new folders, and recount the usual approach and denominators for M06, M03 and M12. Name the boundary for envelope-free AAD classifiers that take EEG and speech (count them with match/mismatch, or exclude them by rule). The verdicts may well stay standard, but 14/18, 15/18, 3/18 and 0/18 are not the field's counts as they stand.

## 2. Major. Dating 2023 journal items by journal year puts at least one prior decoder in [later]

- Location: screen_map.py and audit candidates (`first_public` "2023", reason "first public after 2023-03"); verification_status.open_items ("2023 journal items ... dated by journal year (after 2023-03)").
- Evidence: Ahmed et al., "The integration of continuous audio and visual speech in a cocktail-party environment depends on attention" (NeuroImage 2023, 10.1016/j.neuroimage.2023.120143; wiki pmc-12956257-av-cocktailparty, pmc-12956257-avcocktail, doi-10.1016-j.neuroimage.2023.120143). It was first public as bioRxiv 10.1101/2021.02.10.430634 on 2021-02-10 (Crossref). Its text trains "linear models (decoders) ... to reconstruct the audio speech envelope from multichannel EEG" with lags 0–500 ms. It is therefore a prior in the population, not [later]. Di Liberto et al. (Nat Commun 2023, 10.1038/s41467-023-43490-x) has preprint 10.1101/2022.10.11.511716, which falls in the [concurrent] window. That one probably drops out under the forward-model exclusion, but the reason must be the rule, not the date. Under the skill's own rule, a year with no month is "date unresolved", not "after 2023-03".
- Fix: date every 2023 item by its earliest public version (preprint relation in Crossref, or the month of publication). Mark items whose month cannot be found as date unresolved. Move Ahmed et al. to prior and include it (linear backward decoder), and recount.

## 3. Major. Same-group neural-network priors from the target's reference list are omitted from the review

- Location: Appendix M06 ("Same-group priors: [3], [6] and two further linear-decoder studies. Cited by the target and described through its citation: de Taillez et al. 2017 (prior), Thornton et al. 2022 ([concurrent])").
- Evidence: the audit's `target_reference_list_check` lists Accou et al. 2020 (EUSIPCO, dilated CNN match/mismatch, 10.23919/Eusipco47968.2020.9287417), Accou et al. 2021 (J. Neural Eng. 18:066008, 10.1088/1741-2552/ac33e9, nonlinear classification of intelligibility) and Monesi et al. 2020 (ICASSP, LSTM match/mismatch) as same-group priors. They are not in the wiki, and the review never names them. These are the group's own subject-independent deep models on the same corpus (target text: "A subset of this dataset was also used in Accou et al. 11, 12, Monesi et al. 9"). They bear directly on M06 (deep networks on this corpus already existed) and on M03 (pooled training was already the group's default).
- Fix: name all three in the Appendix as same-group priors cited by the target and described through its citation (prior). Add one clause to M06 and M03 stating that pooled deep models on this corpus predate the paper.

## 4. Major. The M03 "standard" verdict rests on a paper that was never opened, from a different task, with no stated boundary

- Location: M03 Usual approach ("Inter-subject fine-tuning of an EEG CNN for imagined speech was already reviewed in 2021 [7]"); M03 closing ("It stays standard: the step predates it in EEG decoding [7]"); Verdict ("a design absent from the 18 earlier decoders").
- Evidence: the only read source is the Panachakel and Ramakrishnan review (p7: "the two layers prior to the output layer are fine-tuned using the data from the target subject"). Cooney et al. itself was not read. It classifies imagined vowels and words, which is not continuous envelope regression from listening EEG. The body never states that M03 novelty is judged across tasks and signals, although plan.json does ("Novelty checks for M03 use a whole-wiki full-text scan across all signals"). Meanwhile the review says the design is absent from all 18 envelope decoders, and the target shows it over 26 held-out subjects, which counts as subject repetition. The rule requires the deciding prior to be read. As written, the Verdict calls M03 both standard and absent from the field.
- Fix: either (a) state the cross-task boundary in the M03 text and rest the verdict on a primary that has been read, for example the wiki's 2020 EEG transfer-learning review (pmc-7664219-tfeeg, Sensors 20:6321, which describes "fine-tuning the pre-trained network" with target-subject data) or Cooney et al. read in full; or (b) keep the envelope-decoder boundary and apply the ahead rule explicitly: N, the deciding priors read (including the same-group pooled models of finding 3), and repetition over 26 subjects on one corpus. Then remove the contradiction in the Verdict.

## 5. Major. M12: second-corpus testing is credited and then called standard without a reason, and "rests on one corpus" contradicts the DTU result

- Location: M12 closing paragraph ("Testing 26 held-out subjects and Danish DTU listeners without retraining exceeds the field's default ... Verdict: standard"); Where the claims outrun the evidence, bullet 1 ("'New state-of-the-art' (Conclusion) rests on one corpus").
- Evidence: the Appendix gives 0 of 18 priors testing a second corpus. The only reason offered for "standard" (p = 0.23 compares different people) concerns the unseen-subject test, not the DTU test. The paper evaluates all baselines on DTU: "The VLAAI network significantly outperforms all other models (p <0.01), with a relative performance increase of 61% over the linear decoder" (Results, Fig. 5). The Conclusion's subject-independent state-of-the-art claim therefore does not rest on one corpus.
- Fix: give the rule-based reason for M12 (for example, a single external corpus of 18 subjects without retraining, single-speaker trials only, and the authors' own call for further validation), or change the verdict. Rewrite bullet 1 to name what is actually missing: no spread across runs, one external corpus, and a [later] third-party retraining that ordered the models differently.

## 6. Major. "One run per model" is a run count the paper does not give

- Location: Where the claims outrun the evidence, bullet 1 ("one run per model with no seeds reported"); M03 ("shown on one corpus with no reported seeds").
- Evidence: notes t34 records only that the paper "does not report random seeds, repeated training runs, or variability". Code condition t43 shows the linked Thornton baseline code sets seeds to 0. The number of runs is unknown, not one.
- Fix: "no spread across training runs is reported (§Methods)". Drop "one run per model".

## 7. Major. The span confound is presented without the ablation step that partly controls it, and without the subject-specific linear comparison

- Location: Verdict ("The 52% gain ... is measured against a weak baseline ... no ablation step gives a linear model that span"); M06 paragraph 3.
- Evidence (§Ablation, Fig. 3D): the largest single step, linear to small CNN (+14% median), happens at a comparable span. The small CNN has M = 2 and kernel 20, about 38 samples or 0.59 s (inference), against the 500 ms linear window. The larger CNN at N = 1 spans 35 samples (0.55 s). So a nonlinear gain of the same size as the block gain appears without any span increase. The review mentions only the one-to-four-block step. The paper also compares against subject-specific ridge decoders, and the unfine-tuned VLAAI already beats them (0.18 vs 0.16, p < 0.01, Fig. 7). "Weak baseline" therefore holds only for the 52% figure. Also, "spans up to 2.19 s" gives only the future side; the maximal receptive field is (-1.94, 2.19) s.
- Fix: credit the linear-to-small-CNN step at about equal span as evidence that nonlinearity helps by itself. Keep the confound for the one-to-four-block step only. Say that the 52% is against the subject-independent 500 ms decoder, while the subject-specific comparison is smaller (0.18 vs 0.16). Give the receptive field as (-1.94, 2.19) s.

## 8. Medium. "Did not hold" overstates one third-party retraining; the ADT condition is incomplete

- Location: Verdict sentence 3; M06 State of the art; slots.json M06 sota "0.167 r DTU, 2024".
- Evidence: ADT is another group's retraining on SparrKULee and reports subject means ("average"). The retrained VLAAI reaches 0.107 on DTU against the target's own DTU median of 0.17, which points to a pipeline difference that ADT does not explain. ADT's own 0.167 is "slightly higher than 0.152 for Happyquokka and 0.151 for CNN, but not significantly different". The reversal does appear on both ADT datasets (SparrKULee VLAAI 0.130 vs CNN 0.147).
- Fix: "a [later] third-party retraining on SparrKULee ranked VLAAI below the CNN on both SparrKULee (0.130 vs 0.147) and DTU (0.107 vs 0.151, means) [2]". In the State of the art line, add that ADT's 0.167 is not significantly above the CNN's 0.151.

## 9. Medium. The M12 cross-study contrast compares different models, test sets and aggregations, against the work's own open item

- Location: M12 State of the art ("a 35% drop (inference), where this paper reports 0.19 to 0.18"); slots.json M12 sota "0.1301 r unseen, 2025".
- Evidence: Bollens 2025 scores the ICASSP 2023 challenge test sets (14 unseen subjects, its own windows). Its 0.1992 is called "mean correlation" in its Results and Conclusion ("we obtain a mean correlation of 0.1992 for the held-out stories test set") but "median correlation" in its Finetuning paragraph. The target's values are medians. extra.json verification_status says the gap is "used only for direction", but the text sets the two numbers side by side. The table cell shows a "state of the art" of 0.1301, below the target's own 0.18 on unseen subjects, so a reader will misread it.
- Fix: state only the direction, or drop the target's numbers from that sentence. Label Bollens' 0.1992 as reported (mean in Results, median in Finetuning). In the table, state the condition ("challenge test set 2, 14 unseen subjects") or use "–".

## 10. Medium. "No decline" is a shortened quotation

- Location: Verdict, last sentence ("The 'no decline' on unseen subjects ...").
- Evidence: the Discussion says "no significant decline in reconstruction scores was found for subjects unseen during training", and the Results report a "decrease from 0.19 to 0.18 median Pearson r, p = 0.23". Leaving out "significant" changes the claim.
- Fix: quote "no significant decline in reconstruction scores" (Discussion) in full.

## 11. Medium. The authors' own caveats are not credited before the review's criticism

- Location: M12 closing; What the field needs next (M03 bullet); Where the claims outrun the evidence.
- Evidence: notes t33, Discussion: validation across populations, measurement paradigms and more diverse stimuli "are still required to move towards a robust clinical application". Notes t32: the model "cannot be easily interpreted". Notes t45: the authors give three explanations for the CNN–FCNN disagreement with Thornton et al. The review reports none of these before its own critique of generalization. It also presents the linear-decoder sentence as a concession ("The authors concede ...") but quotes only part of it. The authors' stated reason, "to have a fair comparison with the other proposed subject-independent models", is left out, and the concession itself is "Contrary to most studies".
- Fix: credit t33 (Discussion) in M12 before the review's point. Quote the linear-decoder sentence including "Contrary to most studies" and the stated reason.

## 12. Medium. The linear comparator's band is an unmarked inference, and the 2018 band choice is misdescribed

- Location: Where the claims outrun the evidence, bullet 2 ("use 250 ms on broadband EEG (§Linear decoder), not the delta band the same group chose in 2018 [3]").
- Evidence: §Linear decoder gives ridge regression, Laplacian regularisation and 250 ms. It states no band. The only filter in §Preprocessing is the 0.5 Hz high-pass before downsampling to 64 Hz, so "broadband" is the reviewer's inference. Vanthornhout 2018 chose 0.5–4 Hz because it gave the best monotonicity of reconstruction with stimulus SNR ("We found best monotonicity using only the delta band"), not the highest r.
- Fix: write "with no band limit beyond the 0.5 Hz high-pass (inference from §Preprocessing)". Say that the 2018 band was chosen for monotonicity with SNR.

## 13. Medium. The fine-tuning scan for M03 is narrower than the wiki

- Location: Appendix M03 ("Whole-wiki full-text scan for fine-tuning to each, new or target subject up to 2022: 11 folders").
- Evidence: pmc-7664219-tfeeg (2020, EEG transfer-learning review in the wiki) describes "fine-tuning the pre-trained network" with target-subject data across EEG BCI paradigms. It is not among the hits listed. The phrase pattern is too specific.
- Fix: broaden the pattern (fine-tun*, transfer learning, pre-train*, subject adaptation), report the result as a mention count, and name the review if it carries the M03 verdict (see finding 4).

## 14. Medium. The 18 is cited as "18 earlier EEG envelope decoders" while the population boundary in the body is only partly stated

- Location: Verdict; M06 Usual approach ("Of 18 earlier envelope decoders from listening EEG").
- Evidence: the inclusion rule (Appendix) admits attention decoding only "when it works through envelope reconstruction", admits match/mismatch, and excludes MEG and intracranial recordings. The body never says that MEG decoders (for example pmc-4652844-robustmeg, 2015) and envelope-free AAD classifiers are outside. Readers will take 18 as the whole field.
- Fix: one clause in M06 Usual approach: "scalp or ear EEG; attention decoding only through envelope reconstruction; MEG and intracranial excluded (Appendix)".

## 15. Medium. The paper's internal inconsistencies are incomplete and partly misplaced

- Location: Where the claims outrun the evidence, bullet 3.
- Evidence: the Results paragraph and Fig. 7 legend contain both 0.18 ("median Pearson r of 0.18 vs 0.16") and 0.19 ("increase logarithmically from 0.19 ... to 0.25 Pearson r for 120 minutes"), so the split is not simply Results vs Discussion. The fine-tuned gain over subject-specific linear decoders is "55%" in the Finetuning results and "54%" in the Conclusion. The Abstract states 34% (0.18 to 0.25).
- Fix: "the unfine-tuned score is 0.18 in one Fig. 7 sentence and 0.19 in the next and in the Discussion; the fine-tuned gain is 55% (§Finetuning) and 54% (Conclusion)".

## 16. Medium. Wording about how the search was done appears in the published Appendix

- Location: Appendix M06 ("2 added from outside the pattern"); Appendix M03 ("(full-text pattern, snippets read)"); the same strings appear in the row JSON, extra.json and the M03/M12 audit `design_counts` tier ("snippets read").
- Evidence: these describe our own reading process rather than plain data. "Described through its citation" is required wording and stays.
- Fix: "2 included by title screen beyond the ledger pattern" → "pattern match plus title screen"; "(full-text pattern, snippets read)" → "(full-text pattern)".

## 17. Minor. "First" is attributed to the authors without support

- Location: M06 paragraph 3 ("the authors credit de Taillez et al. with first using previous predictions (Discussion)").
- Evidence: the Discussion says "De Taillez et al. 22 already showed the benefit of taking previous predictions into account". It does not say "first".
- Fix: "the authors credit de Taillez et al. with showing the benefit of previous predictions (Discussion)".

## 18. Minor. "Typically ... in the delta band" has no count

- Location: M06 Usual approach.
- Evidence: the delta band is backed by one same-group study [3]. The screen includes multi-band studies (Zuk et al. 2021; Etard and Reichenbach 2019 is missed, see finding 1).
- Fix: drop "typically" or give a count.

## 19. Minor. The look-ahead point needs the linear baseline's look-ahead as well

- Location: What the field needs next, last bullet.
- Evidence: backward decoders integrate post-stimulus EEG. The paper's linear decoder uses a 500 ms window, so linear decoding also needs future EEG.
- Fix: "2.19 s of future EEG against 0.5 s for the linear decoder (§VLAAI, §Linear decoder)".

## 20. Minor. Audit and notes metadata inconsistencies

- Location: notes.json `target.first_public` "2023-01" (the review, plan and extra.json use 2022-09); `state_of_the_art_selection_*` in the M03 and M12 audits repeats the M06 text ("subject-independent decoder on comparable data"), which does not describe the M03 fine-tuning or M12 unseen-subject choices; the audit candidates for pmc-13519811-aad_dualstream and pmc-13519811-aaddual (2026, [later]) carry a Chinese-language title, which would enter the published topic tables.
- Fix: set notes first_public to 2022-09; write slot-specific selection notes; give an English title or a transliteration for those candidates.

## 21. Minor. "Inherited" survives as a key in the work plan

- Location: decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network.plan.json (`"inherited": {...}`).
- Evidence: no published file (review .md, slots.json, verdict.json, row JSON, extra.json, refs, audits) contains the word. Only plan.json does.
- Fix: rename the key (for example `unchanged`) if plan.json is copied anywhere public. Otherwise no action.
