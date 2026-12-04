# Evaluator: a language model separate from the writer

Review: diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg.md (Kim et al., Diff-E, Interspeech 2023, arXiv 2307.14389). Date: 2026-12-04.

Checked against: target source text (arxiv-2307.14389, Secs. 1-7, Tables 1-2), DAL (arxiv-2107.07064), constrained VAE (arxiv-2006.02902-eegvae), EEG-Transformer (arxiv-2112.09239), the 2021 pseudo-online study (arxiv-2112.08569), the multi-kernel ensemble (arxiv-2411.09302), MultiDiffNet (arxiv-2511.18294), deep metric learning (doi-10.1109-tnsre.2021.3096874), the three local audits, the published topic tables under components/, the released code clone used by the gates (git history and main.py/utils.py), Crossref and the arXiv API.

Gate rerun (read-only): check_review.py 0 FAIL, 0 WARN, body 6,972 characters (28 characters of headroom: fixes below must be length-neutral or trade text); verify_quotes.py 78 found, 0 missing, 13 unchecked.

Confirmed correct (no action): dataset is the group's own 22-participant, 13-class (12 words or phrases plus rest), 64-channel set from Lee et al. 2020 TNSRE (Sec. 3.5.1; "non-public dataset", Sec. 4.3), not BCI Competition 2020 Track 3; the review never says otherwise. DOI 10.21437/Interspeech.2023-1381 resolves to this paper, pp. 1159-1163 (Crossref). arXiv v1 2023-07-26; prior/[concurrent] windows (before 2023-01 / 2023-01 to 2024-01) are right. Table 1 and Table 2 values, alpha = 0.1 (Sec. 3.3), seed 42 and 20% test (Sec. 3.4), the duplicated 46.27 ± 6.79 (Table 2 AUC equals Table 1 Lee et al. accuracy) are exact. The 7.7% chance and 46.54 ± 9.37% CSP-SVM figures [7], EEG-Transformer five-fold, nine subjects, 35.07% [6], ensemble 85.47% vs 68.12% on spoken-speech EEG of the same 22 participants [4], MultiDiffNet 19.22/13.76 vs 15.55/11.62 (Table 13/17) and three seeds (App. D.1) [2] all match their sources. Every quotation in the review body is exact. No Japanese, Chinese or Korean text, and none of the banned process phrases, in the .md, slots, verdict, row, extra.json, refs, plan.json or the three audits. No code files sit in the work directory; notes.json holds single-line code fragments with file:line references only.

Counts: 9 major, 12 minor, 0 critical.

---

## 1. Major: test-set maxima stated as fact about the paper's tables
- Location: "Where the claims outrun the evidence", bullet 2; also slots.json M12 `choice` ("best test epoch"), M06 `note` ("test-epoch maxima"), verdict.short / en.summary ("test-epoch maxima").
- Evidence: Bullet 2 reads "The headline 60.63% and 90.39% AUC (Table 1) are test-set maxima in the released code". The paper gives no selection rule (Sec. 3.4, notes t43), and the code keeps per-epoch best test accuracy and best test AUC (main.py:194-218) but never writes them to a file or table. The paper does not say Table 1 came from this script (verification_status says the same). Elsewhere the review correctly frames this as what "the released script" does (Verdict, M06 body).
- Fix: "The released script keeps the best test accuracy and, separately, the best test AUC over 500 epochs (main.py); the paper gives no selection rule (§3.4), so the 60.63% and 90.39% (Table 1) may be such maxima." In slots/verdict.short use "script keeps best test epoch" in place of a statement about the reported results.

## 2. Major: "The 14.04-point DDPM gain is an upper bound" does not follow
- Location: Verdict, last sentence.
- Evidence: If both Diff-E and the w/o-DDPM ablation were selected the same way (maximum over 500 test evaluations), the difference of two maxima is not bounded above by anything; it can overstate or understate the true gain. The M06 body's own reasoning ("favours the model whose test score fluctuates most") gives no direction without knowing which arm fluctuates more.
- Fix: "The 14.04-point DDPM gain (Table 2) is measured on test-selected epochs in the released script, so its size is not established (inference)."

## 3. Major: M06 "standard" is reasoned on later results and one split, not on the verdict rule
- Location: Verdict sentence 2; M06 section, last paragraph; slots M06 note.
- Evidence: The rule for "ahead" needs 0 prior (met: Appendix), deciding priors read (none exist; full-text scan done), and repetition across seeds, subjects or datasets. Diff-E averages over 21-22 subjects (Sec. 3.5.1; main.py:264 loops subjects 2-22), so subject repetition is plausibly present; the review must say why it does not count. Instead the Verdict rests the call on "a [later] multi-seed study found the DDPM lowered imagined-speech accuracy [2]". MultiDiffNet is a different architecture on a different dataset (14 subjects, 11 classes, Table 1) at accuracies near 9.1% chance for 11 classes (inference), and [later] results cannot decide a verdict judged at the target's time ("judge the protocol, not results").
- Fix: keep "standard" under the rule's second clause, stated as: "the paper does not identify its ± values as across subjects (Tables 1-2), gives no per-subject paired comparison, and the released script selects epochs on the test set, so the repetition the rule needs for ahead is not shown." Move MultiDiffNet to State of the art context with its conditions (own architecture, 11 classes, accuracies near chance (inference)).

## 4. Major: novelty wording overstates the authors' claim and ignores [concurrent] diffusion decoders
- Location: Verdict sentence 2 ("It is the earliest diffusion EEG decoder, as claimed (§1 ...)"); verdict.short ("earliest"); slots M06 note; Appendix setting line.
- Evidence: The authors claim only "the first attempt to utilize diffusion models to decode EEG signals associated with imagined speech" (§1), so "as claimed" misattributes a broader claim. The setting rule says published reviews count precedents from any signal; the wiki holds [concurrent] diffusion decoders on other signals (LipVoicer, arXiv 2306.03258, June 2023; DiffV2S, arXiv 2308.07787, Aug 2023), and EEG diffusion decoding was public before Diff-E's arXiv v1 (DreamDiffusion, arXiv 2306.16934, 29 Jun 2023, EEG-to-image; Tosato et al., arXiv 2303.06068, Mar 2023, EEG synthesis). None is prior (all within 2023-01 to 2024-01), so "0 prior" survives, but "earliest" does not. The Appendix justification ("because the component came from generative modelling outside speech") argues for a wider boundary, not for stopping at EEG.
- Fix: "No prior EEG decoder used a diffusion model (0 of 1,026 EEG studies up to 2023, full-text scan, Appendix), and the authors claim the first for imagined-speech EEG (§1); diffusion decoders of other signals are [concurrent]." Either widen the M06 boundary to any signal (0 prior still holds) or justify EEG-only explicitly. Drop "earliest" from verdict.short.

## 5. Major: M06 table count is not a target-time design count
- Location: slots.json M06 (`n` 13, `matched` 0, field "No diffusion in prior EEG decoders"); rendered table cell "(pattern match 0)"; Verdict "0 prior of 13".
- Evidence: 13 is the all-years pattern-match population (it includes [later] studies to 2026); the brief requires design counts with denominators at the target's time and forbids all-years counts. "No diffusion ... (pattern match 0)" reads as zero studies use the usual design. The target-time denominator is the full-text scan: 1,026 unique EEG studies (1,118 folders) up to 2023, with 0 prior generative diffusion hits (audit `at_target_time_...fulltext_scan`).
- Fix: state the usual design as "No diffusion model (0 of 1,026 EEG studies up to 2023 use one, full-text scan)"; set `matched`/`n` to that design count and denominator or set `matched` to null; replace "0 prior of 13" with "0 of 1,026" in the Verdict.

## 6. Major: M02 State of the art cites the wrong step
- Location: M02 "State of the art"; slots.json M02 `sota`.
- Evidence: The line reports MultiDiffNet with versus without its DDPM (19.22 vs 15.55 seen; 13.76 vs 11.62 unseen), which is an M06 comparison. The same table isolates the reconstruction decoder: with the DDPM off, decoder used vs not used gives 19.22 vs 19.22 (seen) and 13.76 vs 11.36 (unseen) (MultiDiffNet Table 13, rows "n dp-x-u deco" and "n dp-x-n deco"). The rule requires a result on the slot's own step.
- Fix: "[later] MultiDiffNet (2025): adding its reconstruction decoder leaves seen-subject accuracy at 19.22% and raises unseen-subject accuracy from 11.36% to 13.76% (11 classes, three seeds) [2]." Add a notes entry for the "n dp-x-n deco" row; update slots `sota`.

## 7. Major: M12 "behind" does not show how the three-paper rule is met, and one of the three read priors fails the condition
- Location: M12 section, last paragraph and Usual approach line; Verdict sentence 4; Appendix M12.
- Evidence: The rule needs at least 3 earlier comparable papers that meet the condition, best one read and named, and the rules ask to say explicitly how it is met. The 23 of 30 is a pattern-match upper bound (a cross-validation term anywhere, including related work). Of the read priors, DAL (five-fold repeated four times, Sec. 3) and EEG-Transformer (5-fold, Sec. II-C) meet it; [7] does not: it uses one random 80/20 trial split ("The epochs were divided randomly into two groups, 80 ...", Sec. II-C), the same design as Diff-E, and differs only by stating chance; [2] is [later]. The target's own reference [31] (Lee, Lee, Lee, TNSRE 2021, deep metric learning; wiki doi-10.1109-tnsre.2021.3096874) is a same-laboratory prior imagined-speech EEG decoder that states "We evaluated the performance on each subject using 5-fold cross-validation" and a chance level, but it is missing from the 30-study population (the ledger pattern missed it). "Against the typical prior design (23 of 30) and the best comparable work" mixes the two yardsticks the skill asks to keep apart.
- Fix: read [31] and add it (population 31); write "Behind: three read priors on imagined-speech EEG cross-validate (DAL [3], EEG-Transformer [6], deep metric learning [31]); the best comparable, EEG-Transformer on the same 13-class word set, used five folds [6]. Pattern match: 23 of 30 (upper bound)." Keep [7] only for the chance-level point. Name the yardstick once ("best comparable work").

## 8. Major: published M06 topic table overwritten, not appended
- Location: diff-e-...audit/M06-diffusion-model-eeg-decoding.audit.json, `ledger_tally`.
- Evidence: Compared with components/M06/diffusion-model-eeg-decoding.json, the local `ledger_tally.design_values` were replaced by a recomputed list and `ledger_tally.pattern_counts` (generated_sample_augmentation 6, conditional_autoencoder 3, supervised_contrastive 3) is now empty. The skill and brief require reuse append-only ("Never recompute or overwrite them"); publishing this file would erase the published counts that the published `usual_approach` note cites.
- Fix: restore `ledger_tally` from the published table; keep this review's values only under the slug-suffixed keys and the appended `read_fulltext` entries.

## 9. Major: dating of the code partly wrong
- Location: notes.json question "Was the code available before the paper ..." (answer: "main.py and utils.py were last changed on 2023-03-28"); extra.json verification_status `reading` ("files last changed 2023-03-28 (utils.py ...)").
- Evidence: The dates come from the git history of a clone of github.com/yorgoon/DiffE in the session scratchpad (code/DiffE; run_gates.sh points verify_quotes at it). In that history utils.py was last changed on 2023-03-16 (commit f37ae1f); main.py on 2023-03-28 (6ae3107); later commits (c747634, adf8782 on 2024-09-19) touch only README.md. extra.json `code_files_last_changed: 2023-03-28` is right only as the latest date across code files. The clone is outside the work directory, so no repository contents can be published from it, but run_gates.sh in the work directory hard-codes that scratchpad path.
- Fix: "Code files last changed 2023-03-16 (utils.py) and 2023-03-28 (main.py, evaluation.py), before arXiv v1; determined from the repository's commit history at adf8782." Correct the notes answer and verification_status.

## 10. Minor: DAL loss weight reported the wrong way round
- Location: M02 section, paragraph 3 ("cross-entropy plus MSE at weight 0.9").
- Evidence: DAL Eq. (3): "Ltotal = αLCE + (1−α)LMSE", "we set α to 0.9" (Sec. 2.4): cross-entropy carries 0.9, MSE 0.1. Diff-E puts α = 0.1 on the classification term (Sec. 3.3), the reverse weighting.
- Fix: "cross-entropy at 0.9 plus MSE reconstruction at 0.1".

## 11. Minor: the w/o-DDPM ablation does not test a joint reconstruction loss
- Location: Verdict sentence 3 ("reconstruction without the DDPM gains nothing here (46.59% against 47.01%, Table 2)"); M02 section.
- Evidence: Sec. 4.2: the ablation trains "the CAE's encoder and classifier separately"; "the CAE was trained only to reconstruct the original signals, and a linear classifier was used". So 46.59 vs 47.01 compares a separately trained autoencoder plus linear classifier against a CNN classifier, not a jointly trained auxiliary loss as in DAL.
- Fix: "a separately trained reconstruction autoencoder gains nothing here (46.59% against 47.01%, Table 2; §4.2)".

## 12. Minor: "class labels alone" overstates what the pattern measures
- Location: M02 Usual approach; M06 Usual approach; slots M02 `field`.
- Evidence: The 26 are studies with no autoencoder, VAE or reconstruction term in the full text (audit `usual_approach.design`); other training-only objectives (metric learning, transfer from overt speech) are not excluded.
- Fix: "26 of 30 have no autoencoder, VAE or reconstruction term (pattern match)".

## 13. Minor: Verdict count without tier
- Location: Verdict sentence 4 ("23 of 30 prior imagined-speech EEG decoders used cross-validation or repeated runs (Appendix)").
- Evidence: 23 is a pattern-match upper bound (Appendix M12: "full-text counts are upper bounds").
- Fix: "23 of 30 ... mention cross-validation or repeated runs (pattern match, upper bound, Appendix)".

## 14. Minor: M06 [later] evidence lacks the conditions that decide it
- Location: M06 State of the art and last paragraph ("the ensemble repeats the drop on spoken speech").
- Evidence: The ensemble [4] is the same group on spoken speech of the same 22 participants with "a consistent random seed" and a 20% test split (Sec. III), so it inherits Diff-E's single-split protocol and adds no independent repetition; it is also a different task (overt, not imagined). MultiDiffNet's figures are on another dataset (14 subjects, 11 classes) near chance (inference).
- Fix: add "same split protocol" for [4] and "11 classes, chance 9.1% (inference)" for [2].

## 15. Minor: "Read in full" conflicts with the recorded reading
- Location: Appendix M02 and M12 ("Read in full: [3], [5] ... [2]"; "Read in full: [6], [3], [7], [2]"); M06 ("Read in full: [4], [2]").
- Evidence: verification_status says comparators were read "in the passages holding the cited values", and the ensemble and MultiDiffNet values were taken "as recorded for" earlier published reviews.
- Fix: either read the cited sections now and keep "Read in full", or write "Read: [3] (Secs. 2.4, 3) ..." with the sections.

## 16. Minor: Appendix scan scope and process wording
- Location: Appendix M06 ("1,026 unique EEG studies (1,118 folders) first public up to 2023"); Appendix M12 ("Added by hand: [7]").
- Evidence: The audit scope is "first public up to 2023 or with year unknown". "Added by hand" narrates our process.
- Fix: "... up to 2023 or of unknown year"; "Outside the ledger pattern: [7] (same group and word set)".

## 17. Minor: target reference list not fully checked against the wiki
- Location: Appendix M02 ("Named by citation: Lee et al. 2020 ...").
- Evidence: Besides Lee et al. 2020 (not in the wiki), the target cites [31] deep metric learning (TNSRE 2021, in the wiki, prior, missing from the population; see 7) and [11] "Towards voice reconstruction from EEG during imagined speech" (arXiv 2301.07173, same group, [concurrent], trains an EEG-to-voice generator with reconstruction-type losses), both relevant to M02/M12.
- Fix: name [31] as a prior in the population and [11] as [concurrent] in the Appendix.

## 18. Minor: existing published chance-reference table not reused
- Location: M12 topic (new) and its "chance term 16" count.
- Evidence: components/M12/imagined-speech-eeg-chance-reference.json covers the same 167-study ledger population and the chance-reference design; this review recounts chance inside a new topic instead of appending slug-keyed target-time values there.
- Fix: append this review's at-target-time chance count to the published chance table (append-only) or justify the separate count.

## 19. Minor: "CAE alone" bullet names the wrong ablation row
- Location: "Where the claims outrun the evidence", bullet 4.
- Evidence: The CAE-alone result is the w/o-DDPM row (46.59%), not the CNN ablation (w/o DDPM & Dψ, which Sec. 4.2 calls "essentially a CNN-based classifier"); the claim sets 46.59% against the Lee et al. CSP-SVM row (46.27%).
- Fix: "sets the w/o-DDPM row (46.59%) against a CSP-SVM row (46.27%) of unstated protocol (Tables 1-2)".

## 20. Minor: EEG-Transformer omission framed as a fault without its condition
- Location: M12 section ("omits EEG-Transformer, which it cites").
- Evidence: EEG-Transformer used nine subjects, a few selected channels and 300 trials per condition (Sec. II), not the 22-participant, 64-channel data, so its 35.07% could not enter Table 1 like-for-like.
- Fix: "omits EEG-Transformer, which it cites and which used other recordings of the same word set", or drop the clause to save length.

## 21. Minor: stray reader file with a model name
- Location: notes.reader.json (written 09:17, after the final outputs at 09:13).
- Evidence: Contains `"reader_model": "openai/gpt-6-luna"` and a venue reading ("no conference venue stated on the first page") that conflicts with notes.json; it is not used by the review.
- Fix: delete the model field or keep the file out of anything published; note which notes file is authoritative.

---

Top findings: (1) test-set maxima stated as a fact about Table 1; (3) M06 standard reasoned on [later] results instead of the repetition clause; (4) "earliest ..., as claimed" overstates a claim the authors limit to imagined speech, with [concurrent] diffusion decoders present; (5)/(6) the M06 table count uses an all-years denominator, and the M02 state-of-the-art line cites a DDPM ablation, not the reconstruction step; (7) M12 behind rests on two qualifying read priors plus an upper-bound count, with the target's own same-laboratory 5-fold prior [31] missing from the population; (8) the published M06 ledger tally was overwritten.
