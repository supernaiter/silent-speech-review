# Evaluator: a language model separate from the writer

Review: a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis (Gonzalez et al., Computer Speech & Language 39 (2016) 67-87, doi:10.1016/j.csl.2016.02.002). Date: 2026-12-03.
Checked against: the target accepted manuscript in the wiki (source text), Aryal and Gutierrez-Osuna 2016 (source text), TASLP 2017 (source text), Hofe 2011 (source text), Engwall 2005 (source text), the four topic audits, setting_pattern_counts.json, notes.json, refs.json, slots.json, verdict.json, extra.json, and Crossref for every DOI.
Gate re-run: check_review.py 0 FAIL, 1 WARN (read budget, reused tables), body 6,981 characters.

Severity counts: major 5, moderate 7, minor 5 (17 findings).

Verified without finding: target bibliographic line (7 authors, vol. 39, pp. 67-87); first public 2016-03 (Crossref created 2016-03-14, issued 2016-09; no earlier preprint found); BIOSIGNALS 2016 (Rome, February 2016) correctly [concurrent], not prior; TASLP 2017 [later] holds whether its month is 2017-09 (early access) or 2017-12 (Crossref issue; record created 2017-11-23); Aryal online 5 March 2015 and "a 9.8% reduction compared to the dGMM" (Sec. 5); TASLP Table II 67.07±5.25 / 68.96±5.06 / 67.69±5.10 / 74.81±4.54 and Table III 92.00±3.41 (speaker M4); Hofe 2011 Table 1 "Total F1 0.56 ... F2 0.71", 12 PMA channels; target §4.4.1 "optimum number of mixtures is 64" from Fig. 2 averaged over the 10 test rounds, "For a fairer comparison both approaches are evaluated using 64-mixture models"; CV set-up 128 mixtures / 240 ms chosen as "best results" in Fig. 8; 25 listeners; overall accuracy 68% (Table 2); "67.7% of them (10)" of 15 substitutions for [p] (10/15 = 66.7%); quotes "more or less the same results", "efficient approximation", "completely intelligible", "the conventional approach" exact; Bocquelet 2014 and Aryal 2015 are absent from the target's reference list and both are among the 11 priors; all 11 reference DOIs resolve.

---

## 1. Major: the context-window finding is attributed to Aryal backwards

- Location: M06 section, sentence "MMSE equalling MLE with 200-260 ms windows (§4.4.1) repeats the uncited DNN result that context replaces trajectory smoothing [[2]]".
- Evidence: Aryal and Gutierrez-Osuna (Sec. 5, Fig. 5b) report the opposite for mixture models: "whereas the DNN is able to take advantage of the added information in the tapped-delay line (up to 60 ms), the GMM accuracy decreases markedly for context window sizes larger than 20 ms", which they attribute to "near-singular covariance matrices in the GMM". The target uses 200-260 ms super-frames reduced by PLS (§4.2), and its GMM baseline on the same PLS features tracks the MFA over 20-260 ms (Fig. 5). So the target shows a mixture model benefiting from long context once the input is PLS-reduced, which contradicts the cited result rather than repeating it. Because GMM and MFA are equal in Fig. 5, the gain comes from PLS on the super-frames, not from the MFA (inference).
- Fix (about the same length): "Long windows help after PLS reduction (§4.2, §4.4.1) for GMM and MFA alike (Fig. 5), where [[2]] saw GMM accuracy fall beyond 20 ms of context; the gain is PLS's, not the MFA's (inference)."

## 2. Major: the whispered vs predicted-F0 gap is reported as a finding although it is not significant

- Location: Verdict ("the group later found it more intelligible than predicted F0 [[3]]"); M08 State of the art; table rows M08 and verdict.json `position`.
- Evidence: TASLP 2017 Sec. III: "The differences in results obtained are not statistically significant in our sample", and on the whispered result, "it is also apparent from the average results in Table II (although not statistically significant)". 74.81±4.54 vs 67.69±5.10 have overlapping 95% intervals. Only the conclusions call whispered output "far more intelligible". The review repeats the conclusion's wording without the authors' own qualification.
- Fix: Verdict: "and the group later found it more intelligible than predicted F0, though not significantly (Table II) [[3]]". M08 SOTA line: add "not significant (Table II)". Cost about 40 characters; recover by cutting item 15.

## 3. Major: a same-group PMA direct-synthesis prior is missing

- Location: Appendix ("Same-group prior designs: [[9]] in the setting ..."); M08 ("This is a scope step over that study"); M06 usual approach.
- Evidence: the target's §1 lists "shared Gaussian process dynamical models (Gonzalez et al., 2015)" among stereo-based mappings; its reference list gives Gonzalez, Green, Moore, Cheah, Gilbert 2015, "A non-parametric articulatory-to-acoustic conversion system for silent speech using shared Gaussian process dynamical models", Proc. UK Speech, p. 11. That is a same-group PMA-to-acoustic conversion from 2015 (the UK Speech meeting is held in June, before the 2015-09 cut-off). The rule requires the authors' earlier designs to be counted as same-group priors and the target's reference list to be checked for priors absent from the ledger. With it, [[9]] is not the only same-group prior in the setting, and "a scope step over that study" understates the lineage.
- Fix: Appendix: add "Gonzalez et al. 2015 (UK Speech), shared GPDM PMA-to-acoustic mapping, described through the target's citation (§1)" to the same-group priors. M08: replace "This is a scope step over that study (Appendix)." with "A 2015 same-group GPDM mapping (§1, Appendix) also preceded it." (similar length).

## 4. Major: the MFA mapping already existed in voice conversion; the review only reports absence among the 11

- Location: M06 ("None of the 11 priors uses an MFA (Appendix); only the group's [concurrent] conference paper does [[4]]"); "Where the claims outrun the evidence".
- Evidence: the target says the MFA approach "is proposed in this work" (§1) and cites only Ghahramani and Hinton (1996) for it (§3). Joint-density MFA conversion was published for voice conversion before the target: Uto, Nankaku, Toda, Lee, Tokuda, "Voice conversion based on mixtures of factor analyzers", Interspeech 2006, doi:10.21437/Interspeech.2006-585 (Toda co-author, the target's baseline author), and Wu, Kinnunen, Chng, Li, "Mixture of factor analyzers using priors from non-parallel speech for voice conversion", IEEE Signal Processing Letters 2012, doi:10.1109/LSP.2012.2225615. The target says its techniques transfer from voice conversion (§1). Read alone, the in-setting absence suggests the MFA was new; it was a transfer of a published VC model.
- Fix: M06, after the absence sentence: "The model itself is Uto et al.'s 2006 voice-conversion MFA, uncited (§1, §3)." Add both works to refs.json, labelled as voice-conversion precedents outside the articulography setting. Cost about 80 characters; recover with items 13 and 15.

## 5. Major: two of the four "next" experiments were already run by the group's 2017 paper, which the review cites

- Location: "What the field needs next", items 1 and 4.
- Evidence: item 1 asks for "MFA, GMM and a context DNN on the same PMA folds, with runtime". TASLP 2017 compares GMM, DNN and RNN mappings on the same PMA data with latency evaluation ("could enable a real-time speech synthesis with latencies of 25-50 ms", Sec. IV). Item 4 asks for "predicted voicing against whispered output, scored by transcription, not only by MOS". TASLP 2017 Table II does exactly this (RNN with predicted excitation vs RNN whispered, open transcription by 21 listeners). The review cites both results in its State of the art lines.
- Fix: replace item 1 with an experiment still open today, e.g. "M06: PLS window length against DNN context on the same PMA folds, with folds held out by session." Replace item 4 with "M08: predicted voicing scored by transcription in silently mouthed PMA input, where no voicing cue is available." Keep the same length.

## 6. Moderate: M06 state of the art departs from the topic table and does not take the best value

- Location: M06 "**State of the art:**"; slots.json M06 `sota`.
- Evidence: the M06 topic audit's `state_of_the_art` is arXiv 2209.06337 (2022), listener open-transcription WER 18.5% for EMA-to-speech (MNGU0, one speaker, HiFi-GAN-based vocoder), confirmed by `read_fulltext`. This is later work in the review's own setting (point-tracking articulography). The review instead restricts the line to "Same sensor, 2017" without saying why. Within TASLP Table II the best mapping under predicted excitation is DNN-MLEGV, 69.48±5.10, not DNN-MLE 68.96.
- Fix: state the 2022 EMA result with its conditions (single speaker, different metric: WER vs words correct, sentences) as today's state of the art and keep the PMA 2017 result as the same-sensor reference; in slots.json use "69.48% words correct, DNN-MLEGV" or the 2022 value. If the same-sensor restriction is kept, give the reason in one clause.

## 7. Moderate: the setting boundary is unjustified, and the GMM/NN "parity" misstates the field at the time

- Location: M06 "**Usual approach:**" ("GMM joint density appears in 3 of 11, neural networks in 3 of 11"); Appendix setting paragraph.
- Evidence: the rules ask for one setting, or an explicit reason for a narrower one. The M06/M08 setting keeps EMA and PMA only, without a stated reason, while the target's own §1 groups its peers across signals: GMMs (Toda et al. 2008, Nakamura et al. 2012), an HMM (Hueber et al. 2012, ultrasound and video), unit selection (Zahner et al. 2014, sEMG). The target's own baseline, Toda et al. 2008 (EMA, GMM), is not in the 11. Aryal calls GMM plus trajectory optimisation "the conventional approach". The target's reference list also contains Toutios, Ouni and Laprie 2011 (JASA, EMA to the control parameters of an articulatory model), which falls inside the setting and is not named in the Appendix. "3 of 11 vs 3 of 11" reads as parity, but GMM joint density was the dominant stereo method in 2015.
- Fix: Appendix: one clause justifying the point-tracking boundary (for example, input of the same kind as the target's), and add Toutios 2011 to the named reference-list priors. M06 usual approach: append "; the target's baseline, Toda 2008, adds a fourth GMM" or drop the NN count from this line.

## 8. Moderate: M08 counts can be tightened; "none predicts F0" needs its classified denominator

- Location: M08 "**Usual approach:**"; Appendix M08 entry; slots.json M08.
- Evidence: Engwall 2005 is listed as unclassified, but its Sec. 4 says "the input to the synthesis was the set of articulatory parameters and the pitch", with pitch extracted from the recording. So F0 was copied from the recording: 5 of 11, unclassified 3 of 11. "None predicts F0 from articulation" is stated over 11 while 4 (now 3) are unclassified.
- Fix: "5 copy F0 from the recording ..., 2 use constant pitch or rules, none of the 8 classified predicts F0, one outputs no waveform, 3 are unclassified (Appendix)." Update the audit tally, the Appendix and slots.json `matched` (5) to match.

## 9. Moderate: the target's own copied-F0 condition is omitted from M08

- Location: M08 ("The paper discards F0 and outputs whispered speech (§4.2)").
- Evidence: §4.4.2 also evaluates "DS-voicing: ... the voicing information (i.e. aperiodicity, F0 and voicing decision) is taken from the original files". It is the field's usual design (F0 copied, 4-5 of 11), and the authors report that with it naturalness "is significantly enhanced, outperforming even the whisper process" (Fig. 7). For a fair comparison with the usual approach, the reader needs to know that the paper tested that design as an oracle condition.
- Fix: replace "Listeners rated the output not significantly below whispered natural speech (§4.4.2)." with "Its oracle condition with copied F0, the field's usual design, raised MOS significantly (§4.4.2, Fig. 7)." (same length).

## 10. Moderate: the authors' own hedges and statements are presented as review findings

- Location: Verdict ("the advantages claimed over recognise-then-synthesise were never measured (§5)"); M06 ("Later, mapping family moved intelligibility by less than the interval (inference)"); "Where the claims outrun the evidence", real-time item.
- Evidence: §5 calls them "significant potential advantages", and §1 lists the advantages of recognise-then-synthesise itself. TASLP Sec. III states the authors' own result, "The differences in results obtained are not statistically significant in our sample", so the point is theirs, not an inference. §3.2.2 concedes MLE "is difficult to implement it in real time".
- Fix: Verdict: "the advantages the authors call potential over recognise-then-synthesise (§5) were not measured". M06: "the 2017 authors found the mapping families not significantly different [[3]]" (drop "(inference)"). Real-time item: add "(conceded for MLE, §3.2.2)".

## 11. Moderate: banned and process wording in published fields

- Location: References entry 1 in `<slug>.md`, `<slug>.json` and `<slug>.refs.json` (from refs.json `note`): "Target. Accepted version read; Crossref record created 14 March 2016." `extra.json`, `<slug>.json` and this review's `tally_at_target_time_*` blocks in all four audits: "re-cut at 2015-09" (and "re-checked"). Appendix M06: "(pattern match checked by snippet)".
- Evidence: "read" notes, "redrawn" and "checked" wording are on the banned list for every published field, JSON included. The M06 and M12-listener audits also carry "not in the wiki; cited by the target as [34]", and the M12-laryngectomy audit carries "outside the wiki; one patient ..." in blocks appended by earlier reviews. Those blocks are append-only and must not be edited here, but they need to be dropped or reworded when the topic tables are published.
- Fix: refs.json note: "Target. Crossref record created 14 March 2016." Tally `basis` strings: "dated at 2015-09 and classified by title and abstract". Appendix: "(pattern match, classified by snippet)", or the plain tier "pattern match". Rebuild the md, json and bib.

## 12. Moderate: the selection confound sentence mixes a verified fact with an unmarked inference and omits the authors' rationale

- Location: "Where the claims outrun the evidence", 4th bullet ("... and the GMM reuses the 64 mixtures tuned for MFA (§4.4.1), favouring MFA.").
- Evidence: Verified: 64 mixtures were chosen from Fig. 2 (MFA), averaged over the same 10 test rounds, and the GMM was run at 64 "For a fairer comparison" (§4.4.1). However, Fig. 5 compares GMM and MFA across every window from 20 to 260 ms, so the window was not tuned for the MFA in that comparison. "Favouring MFA" is a reviewer inference and is unmarked. Because the outcome is parity, the bias would only matter for the claim of equal accuracy.
- Fix: "... and the GMM reuses the 64 mixtures chosen for MFA, which the authors call 'a fairer comparison' (§4.4.1); that may favour MFA in the parity claim (inference)." Shorten elsewhere (item 15).

## 13. Minor: the M12 laryngectomy state-of-the-art line lacks its deciding conditions

- Location: M12 "**State of the art:**" ("a laryngectomy patient, sEMG, 2026: 20.2% listener WER, 14.9% for the reference speaker [[11]]").
- Evidence: the audit's conditions are five listeners, 19 held-out closed-domain date and time phrases, and one patient. The line is relevant because the topic is whether a laryngectomy user was tested. It is correctly called not like-for-like, but without the vocabulary and listener conditions the WER cannot be read.
- Fix: "one laryngectomy patient, sEMG, 2026: 20.2% WER from 5 listeners on 19 closed-domain phrases [[11]]" (drop the 14.9% reference value to stay length-neutral). The wider M12 setting (0 of 23, 1 unresolved) is justified in the Appendix and can stay.

## 14. Minor: "sessions not separated" is an inference

- Location: M12 ("folds split utterances within speaker, sessions not separated (§4.1, §4.3)").
- Evidence: §4.3 says "the data available for each speaker is randomly divided into ten sets with equal number of utterances", and §4.1 says the sessions "were carried out on different days". The paper never states how sessions were handled. Pooling across sessions follows from the random split but is not stated.
- Fix: "random utterance folds, sessions recorded on different days (§4.1, §4.3), so sessions are mixed (inference)". The matching question already asks this.

## 15. Minor: the [p] arithmetic bullet spends characters on a rounding slip

- Location: "Where the claims outrun the evidence", last bullet.
- Evidence: correct (paper: "among the 15 substitutions errors for [p], 67.7% of them (10)", and 10/15 = 66.7%), but it affects no conclusion. The body is at 6,981 of 7,000 characters, and items 2, 4 and 12 need room.
- Fix: delete the bullet (about 95 characters).

## 16. Minor: verdict.json `position` diverges from the published Verdict

- Location: verdict.json `position`.
- Evidence: it says "Whispered output is the honest choice", omits the authors' concession on laryngectomy (§4), and carries the unqualified "more intelligible than predicted F0". The Verdict text in the md differs.
- Fix: copy the final Verdict text into `position` after items 2 and 10, and regenerate `<slug>.verdict.json` and the row.

## 17. Minor: the Aryal comparison and the "chance" question lack conditions

- Location: Verdict ("an EMA DNN had already cut distortion by 9.8% against GMM trajectory optimisation [[2]]"); Questions ("What is chance for free transcription of the 48 syllables?").
- Evidence: Aryal's 9.8% is for one EMA speaker, a 60-ms context DNN, relative to the dGMM, with F0 and aperiodicity taken from the recordings (notes c3-c5). Listeners in the CV test were not told the vocabulary (§5: "This information, however, was not made available on purpose"), so free transcription has no meaningful chance level.
- Fix: Verdict: "(one EMA speaker, 60-ms context)". Replace the chance question with "What would accuracy be if listeners were given the 48-syllable list?"
