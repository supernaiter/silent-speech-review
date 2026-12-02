# Evaluator: a language model separate from the writer

Review: audio-visual-efficient-conformer-for-robust-speech-recognition (Burchi & Timofte, WACV 2023, arXiv:2301.01456v1, 4 Jan 2023). Date: 2026-12-02.
I checked the target text (all pages), the named papers in the wiki, the released code (commit 1bf8ad0), the three audits, slots.json, notes.json, extra.json and Crossref for every DOI.

Checks that passed: the first-public date 2023-01 and the ±6-month window (prior before 2022-07). The chronology labels for AV-HuBERT (2022-01, prior), Serdyuk 2022 (2022-01, prior), Ma 2022 (arXiv 2022-02, prior), Pan 2022 (2022-03, prior), Auto-AVSR (2023-03, [concurrent]) and Whisper-Flamingo/USR 2.0 ([later]). All 8 DOIs and their page ranges match Crossref. The Table 6, 7, 9, 10 and 11 values are correct. Ma 2022's 34.7 best / 34.9 ± 0.2 mean over ten runs is correct (Ma 2022 Table 2 caption). AV-HuBERT's 1.4% clean and 5.8% babble 0 dB with LRS3-synthesised babble are correct (Shi 2022 Table 2, §3.2). Serdyuk 2022's 1.6% clean and 2.9% NoiseX babble 0 dB with 90k h are correct (Table 3, §3). Pan's 2.6% LRS2 with no LM is correct (§5). The 70 / 100 / 200 epochs (§3.2) and the 50 / 200-epoch ablations (§3.4) are correct, and 200/70 = 2.9. The quote "still lack behind Ma et al." is exact (§3.3). The code claim is literally correct: configs/LRS23/AV/EffConfInterCTC.py puts LRS2 `mode="pretrain+train+val"` in `training_dataset` and both test sets in `evaluation_dataset`, and main.py passes `dataset_eval` to `model.fit`. I searched the whole wiki for intermediate / Inter / self-conditioned CTC and found no VSR/AVSR counterexample before 2023-01. Every hit is [later] (2312.07254, 2401.03424, 2403.04245, 2405.12983, 2409.00481), a CTC-path mention (2108.13630, 2406.12233), a reference-list mention, or a 2026 brain-to-text paper (pmc-13483768). No Japanese anywhere.

Counts: High 4, Medium 7, Low 6 (17 findings).

---

## 1. High: M12 state-of-the-art value attributed to the wrong paper, year and citation
- Location: M12 "State of the art" line ("the [concurrent] LP Conformer (2023) reaches 1.9% with 100k hours, as tabulated by [8]"). The 13-components table, M12 row, gives "[8] (2024): 1.9% at NoiseX babble 0 dB". The same attribution appears in the audit `state_of_the_art_<slug>` (pid arxiv-2406.10082, year 2023).
- Evidence: in Whisper-Flamingo Table 3, the row "LP Conformer [28] NoiseX - 100k - - 0.9 1.9" cites [28] = Chang, Braga, Liao, Serdyuk, Siohan, "On robustness to missing video for audiovisual speech recognition," TMLR 2022. That paper is not the LP Conformer paper (arXiv 2302.10915). The LP Conformer text in the wiki reports 12.8% VSR and 0.9% clean AVSR, with no 0 dB babble result. The 1.9% is in the TMLR paper, which is in the wiki as arxiv-2312.10088 ("Published in Transactions on Machine Learning Research (08/2022)"), Appendix F: "Conformer CAT 0db 1.9 ± 0.36". It uses NoiseX babble on TED-LRS3. TMLR 08/2022 falls in the [concurrent] window. The table cell credits the value to Whisper-Flamingo (2024), which does not report it as its own result. extra.json `verification_status.open` already flags that the value was "not from its own paper".
- Fix: Replace with "under NoiseX babble at 0 dB on LRS3, the [concurrent] Chang et al. (TMLR 2022) Conformer reaches 1.9% ± 0.36 (YouTube training, Appendix F) [new ref arxiv-2312.10088]". Set the table cell to "[new] (2022): 1.9% NoiseX babble 0 dB". Correct the audit SOTA pid and year, and remove the open item. This costs about the same characters.

## 2. High: M02 "Usual approach" names a design most of the 137 priors do not use
- Location: M02 "Usual approach" ("a CTC or hybrid CTC/attention loss on the final encoder output only, in 137 of 137 prior ..."); table M02 "Final-layer CTC only, prior n=137".
- Evidence: the 137 count is the absence of intermediate-layer CTC (audit: `intermediate_ctc` 0 of 137 on reading). It does not count a final CTC loss. The prior population includes attention-only S2S (Zhang 2019, Xu 2020, Prajwal 2022 in target Table 5), LF-MMI (Yu 2020) and transducers (Makino 2019, Serdyuk 2021/2022), so "CTC or hybrid" in 137 of 137 is false.
- Fix: "a loss on the final output only (CTC, attention, hybrid or transducer) in 137 of 137 prior ..." Table: "Final-output loss only, prior n=137".

## 3. High: the M02 state-of-the-art line is not the best LRS3 VSR result, and the at-the-time gap is missing
- Location: M02 "State of the art" (USR 2.0, 17.6%); table M02 SOTA cell.
- Evidence: USR 2.0's own Table 7 lists lower LRS3 VSR WERs: LP Conf 12.8% (100k h; wiki arxiv-2302.10915, [concurrent], read in the M06 audit), SynthVSR 16.9%, and ViT3D-CM 17.0% (90k h). The 17.0% is Serdyuk 2022, a prior the writer read (abstract: "Our best video-only model obtains ... 17.0% on LRS3-TED"). USR 2.0 is best only among semi-supervised models using public data. The line also omits the gap at the target's date: the public-data leader was AV-HuBERT with 26.9% (433 h labelled + 1,759 h unlabelled, with self-training; wiki arxiv-2201.02184, ICLR 2022, line "lip-reading WER is further reduced to 26.9%"), against the target's 37.5% with LM. Target Table 5 omits it too.
- Fix: "[later] USR 2.0: 17.6% LRS3 VSR, best with public data and no LM (656 + 2,649 h) [5]; LP Conformer 12.8% on 100k non-public hours. At the time: AV-HuBERT 26.9% on public data [new], against 37.5%." To keep length, drop the LRS2 12.6% clause.

## 4. High: the like-for-like framing of the LRS3 state-of-the-art rebuttal is wrong for Serdyuk, and "only among supervised rows" contradicts it
- Location: Verdict ("fails like-for-like: ... AV-HuBERT ... 1.4% on public data and a Conformer model 1.6% on 90k hours"); "Where the claims outrun the evidence", bullet 1 ("holds on LRS3 only among supervised rows").
- Evidence: Serdyuk 2022 is supervised and trained on 90k non-public YouTube hours. Target Table 5 already separates public from non-public data and lists Serdyuk 2021 in the non-public block, so the 1.6% is not like-for-like with 818 public hours. Serdyuk's own Table 3 also shows its audio-only model at 1.6%. The like-for-like rebuttal rests on AV-HuBERT alone: public data, no external LM (the target's no-LM row is 1.9%), but 1,326 h of extra unlabelled VoxCeleb2. Bullet 1's "only among supervised rows" is false because Serdyuk is a supervised row below 1.8%.
- Fix: Verdict: "fails on public data: self-supervised AV-HuBERT had 1.4% without an LM [2] (target 1.9% without LM); with non-public data Serdyuk et al. reached 1.6% on 90k hours [3]." Bullet 1: "holds on LRS3 only among supervised public-data rows."

## 5. Medium: setting-wide precedent for M02 not named (Lee & Watanabe 2021; Nozaki & Komatsu 2021)
- Location: M02 section and Appendix M02.
- Evidence: the target's own §2.3 says it adopts intermediate CTC "Inspired by [27] and [33]" and uses "the same method proposed in [33] except that we do not share layer parameters". The audit notes them only under `outside_population`. The rules count precedents from any signal, or require an explicitly justified narrower boundary. The review does neither, and neither paper appears in References. As written, "holds for CTC" reads as design novelty, when the method is an audio ASR transfer.
- Fix: one clause in M02: "the loss and feedback path are Lee and Watanabe's and Nozaki and Komatsu's audio-ASR designs (target refs 27, 33; ICASSP 2021, arXiv 2104.02724); the novelty is the visual setting." Add both to refs.json, with Lee & Watanabe DOI 10.1109/ICASSP39728.2021.9414594. In the Appendix, state the narrower boundary (lip reading/AVSR) and why.

## 6. Medium: same-author Efficient Conformer prior and MViT pooling attention not cited
- Location: M06 "Usual approach" ("the design comes from the same group's audio-only Efficient Conformer (§1)"); Appendix ("counted as a prior through the paper's citation").
- Evidence: Burchi & Vielzeuf, ASRU 2021 (target ref [7]) is the first author's earlier design (co-author Vielzeuf, not Timofte), so "same group" is loose. It is described but has no reference entry, so the "counted as a prior" statement has no locator. §2.2 credits patch attention as "Similar to the pooling attention proposed by the Multiscale Vision Transformer (MViT) [13]". The review gives "0 of 137 prior" for patch attention without that author-stated precedent.
- Fix: "comes from the first author's audio-only Efficient Conformer [new: ASRU 2021, DOI 10.1109/ASRU51503.2021.9687874]; patch attention is MViT pooling attention (§2.2)." Add the reference.

## 7. Medium: M06 table usual-approach count is a mention count, not a design count
- Location: table M06 "Recurrent named, prior n=47 (pattern match 44)"; slots.json M06 `matched` 44.
- Evidence: per the audit, "recurrent_transformer_tcn: mention counts over 47, not classified on reading". Related-work mentions are included. The rendered cell drops the "mentions" label in `matched_tier`. Only the Conformer count was classified (4 used, 7 mentions, 0 unclassified). The writer brief requires design counts in the table, or `matched` = null. The prose also does not say that 44/36/23 are unread.
- Fix: set `matched` to null for M06 (cell "Recurrent or Transformer named, prior n=47"), or switch to the read design count ("Conformer encoder in 4 of 47, read"). In the Appendix, add "recurrent, Transformer and temporal convolution unclassified (mention counts)".

## 8. Medium: M06 state of the art is not the best matching candidate in the audit
- Location: M06 "State of the art" (Whisper-Flamingo 0.76%); table M06.
- Evidence: the M06/M12 audit `sota_candidates` include lower LRS3 clean AV WERs in the wiki. isca-yang25e_interspeech (Interspeech 2025) reports AVWhisper-LoRA Large V2 at 0.56% clean, 433 h labelled, Table 1. arxiv-2606.05763 (M2S-AVSR) reports 0.68% (1,759 h) and 0.65% (multi-view). Both are Whisper-based like Whisper-Flamingo, so the conditions are comparable. The line also gives "1,759 hours" without Whisper's 680k h of pretraining (Whisper-Flamingo §1: "680k hours").
- Fix: read the best one, or state why it is excluded, and cite "[later] AVWhisper-LoRA (2025): 0.56% LRS3 AV, Whisper (680k h) fine-tuned on 433 h". Otherwise keep Whisper-Flamingo but add "680k h Whisper pretraining" and drop the claim that it is the best.

## 9. Medium: misplaced quote location for the SOTA claim
- Location: "Where the claims outrun the evidence", bullet 1: "State-of-the-art performance of 2.3% and 1.8%" (Abstract).
- Evidence: the Abstract reads "achieves state-of-the-art performance, reaching WER of 2.3% and 1.8% on LRS2 and LRS3 test sets". The exact quoted string ("state-of-the-art performance of 2.3% and 1.8%") is from §4 Conclusion.
- Fix: change "(Abstract)" to "(§4)", or quote the Abstract wording exactly.

## 10. Medium: framing of the code finding implies test-set selection without evidence
- Location: "Questions for the authors", item 1; slots.json M03 note ("LRS2 validation split inside the released training set").
- Evidence: the configs include LRS2 val in training and pass the test sets to `fit` as evaluation data. Evaluation during training only becomes selection if checkpoints or hyperparameters are chosen on it. eval_models.sh evaluates fixed SWA ranges (AV `swa-equal-60-70`, VO 90-100, AO 200-210), which is consistent with the paper's "last 10 epoch checkpoints" (§3.2). So no checkpoint selection on test is visible. The real gap is the absence of any held-out validation split for LRS2 (val is trained on) and of any stated tuning split.
- Fix: "The released configs train on LRS2 pretrain+train+val, leaving no LRS2 validation split, and log both test sets during training (configs/LRS23/AV/EffConfInterCTC.py); checkpoints are fixed SWA ranges (eval_models.sh). Which split tuned the hyperparameters?" The added length is offset by finding 15.

## 11. Medium: four-times-fewer-steps attribution is an inference, and the LRS2 half is omitted
- Location: Verdict ("rests on 50- against 200-epoch ablations ..."); "Where the claims outrun the evidence", bullet 2.
- Evidence: the paper never says which runs support "4 times less training steps" (§1, §3.3). The 200/50 match is the reviewer's inference, so mark it "(inference)". On the same ablations the AV model without Inter CTC also trails audio-only on LRS2 (2.87 against 2.83, Table 7), not only on LRS3. With the final schedules (§3.2) the claim holds at 2.9 times (AV 1.9 against AO 2.1, Table 5, no LM).
- Fix: in the Verdict, "rests (inference) on ... trails audio-only on both test sets (2.87/2.54 against 2.83/2.13, Table 7)".

## 12. Low: Serdyuk 2022 called a "version" of Serdyuk 2021
- Location: "Where the claims outrun the evidence", bullet 1 ("its 1.6% Conformer version"); refs.json note for [3] ("the target cites the earlier ASRU 2021 version"); en.json limitations.
- Evidence: "Audio-visual speech recognition is worth 32x32x8 voxels" (ASRU 2021) and "Transformer-Based Video Front-Ends ... Single and Multi-Person Video" (Interspeech 2022) are distinct papers with different titles and venues. The rules merge only true versions.
- Fix: "the authors' 2022 follow-up" in all three places.

## 13. Low: relative change missing for the M02 gains
- Location: Verdict and M02 body ("3.57 and 4.33 points").
- Evidence: the rules require absolute and relative change with baselines. Relative changes are 9.5% (37.39 to 33.82) and 9.6% (44.96 to 40.63) for VO, and 10.1% / 21.7% for AV (inference).
- Fix: add "(9.5% and 9.6% relative, inference)" in the Verdict, and shorten the M02 body list to compensate.

## 14. Low: hours and LM conditions missing on side-by-side comparisons
- Location: M06 body (Auto-AVSR 0.9% "on 3,448 hours"); Verdict (Pan 2.6%).
- Evidence: Auto-AVSR decodes with a language model (USR 2.0 Table 7 "Lang. model ✓"). Pan uses wav2vec 2.0 pretrained on 60k h of Libri-Light plus ImageNet MoCo (Pan §5: "60K hours unlabelled data from LibriLight"). The target's 2.3% uses a neural LM, and its no-LM row (2.5%) still beats 2.6%.
- Fix: "holds against 2.6% without LM [4], also without LM (2.5%)"; "Auto-AVSR ... 0.9% with an LM on 3,448 hours".

## 15. Low: "Inherited" wording in slots.json notes
- Location: slots.json `note` for M01, M04, M05 and M08 ("Inherited.", "Inherited; audio feature normalisation off in the code.").
- Evidence: the brief bans "inherited" wording in all fields, JSON included.
- Fix: replace with "Taken from the LRS2/LRS3 lineage." (M05: "Audio feature normalisation off in the released code.").

## 16. Low: process wording in JSON verification_status
- Location: extra.json and <slug>.json `verification_status.quotes` ("all notes.json quotes found ... (verify_quotes.py)").
- Evidence: this names internal files and scripts in a published JSON field.
- Fix: "all quotes found in the source text or the released code".

## 17. Low: verdict.json position differs from the published Verdict
- Location: verdict.json `position` contains "while the one prior design with intermediate-layer losses reports ten-run means [@ma2022visual]" and "is worse than", which the md Verdict lacks. The md has "Today one semi-supervised model ...".
- Evidence: the two Verdict texts diverge.
- Fix: regenerate `position` from the final md Verdict after the fixes above.

---

Length note: the body is at 6,998 of 7,000 characters. Findings 1, 3, 4 and 5 add about 350 characters. To pay for them: drop the LRS2 numbers in the M02 SOTA line (12.6%), the M06 "Only 2 of 47 prior LRS2/LRS3 decoders name FLOPs" sentence (it is already in the M13 table note), the M12 sentence on AV-HuBERT's LRS3-synthesised babble (keep only "not NoiseX"), and the third "What the field needs next" bullet.
