Evaluator: a language model separate from the writer

# Evaluation: Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish (doi-10.21437-odyssey.2026-19)

Sources checked: the target text (wiki `papers/doi-10.21437-odyssey.2026-19/source/odyssey2026_19_text.txt`, ISCA published version, pp. 129-135, which is the target article itself); IberSPEECH 2024 (blanco24_iberspeech.pdf, ISCA archive, Table 2, Sec. 2-3); the concurrent cross-modal masking paper (arXiv 2606.09667v1, Sec. IV-V, Table III); Lee et al. Interspeech 2026 (Table 1, Sec. 4-5); passages of Wand 2017, Felps 2010, Ren 2021, Chen 2025 and MEBM-Phoneme; the M03 audit (91 candidates, the decisions for the included ones); DOIs through doi.org/Crossref and arXiv ids through arXiv abstract pages.

## Confirmed (no change needed)

- Table 2 values in notes t6-t13 match the paper exactly.
- Pooled gains 2.7 (sEMG) and 3.6 / 2.3 / 1.7 (lip, scratch / frontend / entire) are correct. Twice the combined standard error, sqrt(SE1^2+SE2^2), is 3.68, 5.52, 5.37 and 3.82, so every gain is below it. The claim holds as computed (but see finding 3).
- 6 of 24 cells get worse: sEMG 004 and 006; lip scratch 006; lip frontend 003; lip entire 002 and 004. The count is correct (but see finding 1).
- Relative gains for lip: 3.6/60.8 = 5.9%, 2.3/58.1 = 4.0%, 1.7/28.8 = 5.9%. These are correct (see finding 4).
- 3.2 vs 3.6 discrepancy: Sec. 6 says 3.2. Table 2 Average gives 60.8 - 57.2 = 3.6. I also checked that neither the unweighted per-speaker mean (64.4 - 61.7 = 2.7) nor the mean without speaker 005 (57.9 - 56.1 = 1.8) gives 3.2, so the discrepancy is real.
- 2024 IberSPEECH: mono-speaker CER 0.372 / 0.395 / 0.409 (speakers 001, 002, 005), 10 test sentences per session, Conformer recognizer, "up to 150 epochs". These are correct.
- Concurrent labels: arXiv 2606.09667 v1 is 2026-06-08, MEBM-Phoneme arXiv is 2026-02-27, and Lee et al. is Interspeech 2026. All fall inside 2025-12 to 2026-12. CoM2S (arXiv 2025-06-13) is correctly prior.
- "No shared measure": no other CER on the ReSSInt 20-sentence silent test was found in the collection. The concurrent same-corpus paper reports WER only (54.5 lip-only without masking, 40.5 fused), and it trains multi-speaker. The standing label is defensible.
- M03 "ahead by design": after merging versions and protocol reports, the audit gives 14 prior unique studies (6 static, 6 difficulty-based, Felps 2010, CoM2S) and 8 concurrent. My own search for synonyms ("phoneme-weighted loss", "weighted by phone", "per-phone weight", "phoneme-level weight", "dynamically re-weight", "adaptively weighted loss/class", "class-wise difficulty", "difficulty-aware loss/weight") over all source texts turned up no prior speech synthesizer that weights its loss per phone or from the running per-class error. The design verdict stands, and the deciding priors were read (Felps, Ren, CoM2S, Gaddy and Klein).
- DOIs and arXiv ids match their titles. Pages: Odyssey 129-135, IberSPEECH 81-85, Interspeech 2026 5419-5423, Felps 1990-1993, Ren 13320-13328, Gaddy and Klein 175-181.
- Body is 6,908 characters (within 2,500-7,000). English only. No banned words before the Appendix. `short` is 185 characters and has no slot codes.

## Findings

1. **major**: wrong maximum degradation.
   - Text: "Per speaker, 6 of 24 cells get worse, up to 4.8 points for sEMG speaker 006, 83.7% to 88.5% (Table 2)".
   - Evidence: the largest degradation in Table 2 is lip reading from scratch, speaker 006: 62.1 ± 3.8 to 68.2 ± 4.7, which is 6.1 points. sEMG 006 (4.8) is second.
   - Fix: "6 of 24 cells get worse, by up to 6.1 points (lip video from scratch, speaker 006, 62.1% to 68.2%; sEMG speaker 006 worsens by 4.8)<!--calc-->."

2. **minor**: the standing leaves out which way the 2024 comparison points, and blames the gap on epochs without saying it is an inference.
   - Text: "where the group's earlier sEMG system reported 37.2 to 40.9% CER on three of these speakers with another recognizer and test set" and "a weaker baseline leaves more room for any added loss term<!--calc-->".
   - Evidence: on the same speakers, the target's best sEMG figures (adaptive) are 46.9 / 54.1 / 65.8. These are 9.7 to 24.9 points above the 2024 mono-speaker figures. The recognizer (Whisper Large-V3 vs Conformer) and the test sentences (20 vs 10 per session) both differ, so training length is only one candidate cause. The `<!--calc-->` marker sits on a sentence with no arithmetic.
   - Fix: add to the Verdict: "the new sEMG figures on those speakers are higher (46.9-65.8%), though recognizer and test sentences differ". In the claims bullet, write "the shorter training may leave a weaker baseline; the recognizer also differs", and drop the calc marker there.

3. **minor**: the "below twice the combined standard errors" test is unpaired, and the body does not say so.
   - Text: "each below twice the combined standard errors of Table 2" / short: "sit within error bars".
   - Evidence: both systems are scored on the same test utterances. A paired bootstrap (Bisani and Ney, which the paper cites as [39]) could find the differences significant even though the unpaired intervals overlap. The writer records this caveat only in verification_status. The body's question to the authors ("is the bootstrap paired") hints at it, but the Verdict reads as a firm non-significance claim.
   - Fix: "each below twice the combined standard errors of Table 2, an unpaired comparison; the paper gives no paired test".

4. **minor**: the relative-terms rebuttal rests on the review's own 3.6 rather than the authors' 3.2, and leaves out the 4.0% middle value.
   - Text: "the gain is 5.9% of the baseline both from scratch and with the encoder pretrained".
   - Evidence: with the authors' 3.2, the from-scratch relative gain is 5.3%, against 4.0% (frontend) and 5.9% (entire). The rebuttal still holds, because nothing shrinks from scratch to the fully pretrained encoder, but the Verdict hides the dependence on which figure is used.
   - Fix: "the relative gain is 5.9% (5.3% with the 3.2 points stated in Sec. 6) from scratch and 5.9% with the encoder pretrained<!--calc-->".

5. **minor**: the M03 population of 14 includes studies outside its own inclusion rule.
   - Text: "Of 14 earlier speech decoders that weight their loss by class or difficulty, 6 use fixed class weights".
   - Evidence: arXiv 2403.19002 ("Robust Active Speaker Detection in Noisy Environments") is not a speech decoder; the rule excludes non-speech tasks. Three included items decode listened speech (LibriBrain 2506.02098, 2510.21038 keyword spotting, 2501.04359 "EEG Speech Perception"). This is a production (silent articulation) target, and the population rules say to exclude perception studies for production unless the boundary is justified. The verdict is unaffected, since the design count is 0 either way, but the denominators (6/6/14) shift.
   - Fix: drop 2403.19002. Either drop the perception decoders and recount (static and difficulty-based counts, new N), or state in the Appendix that perception decoders are included on purpose.

6. **minor**: Appendix arithmetic on candidates.
   - Text: "keyword matches 22 unique studies in the structured records plus 66 records matched in the main text only ... every one of the 91 candidates".
   - Evidence: 22 + 66 = 88. The audit's 91 candidates include the two target records and items added from the reference list. Unique studies and records are also mixed in one sum.
   - Fix: "91 candidate records (22 unique studies in the structured records, 66 main-text records, 2 target records, 1 from the target's reference list)", using the actual breakdown.

7. **minor**: the "Usual approach" line describes the weighted-loss subgroup, not the task default.
   - Text: "**Usual approach:** Of 14 earlier speech decoders that weight their loss by class or difficulty, ...".
   - Evidence: in silent-speech synthesis the default is an unweighted frame-wise reconstruction loss, often with a fixed-weight auxiliary phone loss (Gaddy and Klein 2021; the 2024 IberSPEECH system, phone-loss weight 0.5). The 14 studies are the subset that weights at all, so the review compares the paper with a minority.
   - Fix: open with "Silent-speech synthesizers weight every frame equally, with a fixed-weight phone loss in the lineage of [[8]](#ref-8) and [[2]](#ref-2); among the 14 earlier decoders that do weight their loss, ...".

8. **minor**: the M03 state-of-the-art cell is the target itself.
   - Text: slots M03 `sota`: "27.1% CER, lip video, pretrained encoder [@delblanco2026phonewise] (2026)".
   - Evidence: format rule 4 allows a state-of-the-art cell only for a same-task, same-condition comparator, and the writer brief lists "target itself as SOTA" as a known defect. The prose already explains that no other CER exists on this test.
   - Fix: set the cell to "–", or to "No other CER on this test; [concurrent] same-corpus 40.5% WER fused [@delblanco2026xmask]".

9. **minor**: `<!--calc-->` markers on sentences with no arithmetic of the review's own.
   - Text: Verdict sentence 1 ("... is in word error rate [[3]](#ref-3)<!--calc-->"), the State of the art line ("a gap of corpus and language as much as method<!--calc-->"), and the 30-vs-150-epochs bullet.
   - Evidence: the marker is for the review's own arithmetic. These sentences state cited numbers or inferences.
   - Fix: remove the markers. Word the inferences as inferences, for example "the gap likely reflects corpus and language as much as method".

10. **minor**: the M03 table cell renders awkwardly.
    - Text: "Fixed class weights or focal loss in classifiers; of 14 prior (12)".
    - Fix: set `field` to "Fixed class weights or focal loss in classifiers (of 14 prior)" or similar, so the count reads "12 of 14".

11. **minor** (strengthens an existing point): the 3.2 vs 3.6 bullet and the pooling question.
    - Text: "The text gives a 3.2-point gain from scratch (Sec. 6); the pooled averages of Table 2 give 3.6".
    - Evidence: neither the per-speaker mean (2.7) nor the mean without speaker 005 (1.8) reproduces 3.2. The Average column (60.8 baseline) also differs from the per-speaker mean (64.4). This means the pooled figure is weighted toward speakers 001, 002 and 005, who have three sessions each, which the reader should know when judging "consistently improves".
    - Fix: add "neither the per-speaker mean (2.7) nor any subset we tried gives 3.2; the Average column weights the three-session speakers 001, 002 and 005 more heavily<!--calc-->".

Count: 11 findings (1 major, 10 minor).
