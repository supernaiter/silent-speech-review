Evaluator: a language model separate from the writer

Target: arXiv:2501.04038v1 (first public 2025-01-03), wiki `papers/arxiv-2501.04038/source/text.txt` (v1, three authors; the journal DOI adds Gao, as the reference says). Version check passed.

Checked and confirmed (no finding): Table 1 values (all five rows), Table 2 ablation (lip removed #5 = 1.19; WER loss removed #2 = 1.25), the 0.21-point lead over GER (1.31 vs 1.10), the 4.0% vs 28.1% WERR at -10 dB, the quotes "we combined the original training and test sets from LRS3", "the original 0.9h test set" and "is consistent with UADF", the page locations (p. 2 LipGER, p. 5 dataset, p. 6 noise, p. 7 "We guess", p. 8 limitations), Eq. 11 (Levenshtein, no gradient estimator given), Tables 1-4 hold no other-dataset result. **Table 1 copies UADF Table 6:** confirmed. The AV-HuBERT column (30.3/13.5/4.9/2.5/1.45) and the UADF WER/WERR columns (21.8/28.1, 10.7/20.7, 4.6/6.1, 2.6/-4.0, 1.36/6.2) equal UADF (arXiv:2402.05457) Table 6 cell for cell. The V-HuBERT 26.9% and the MSRL 1.33/4.5/2.3 are also right. Su 2026 0.75% at 433 h (AVUR-LLM, Table 1, N-best rescoring) and M2S-AVSR 0.65% (ms1,759 h, Table III of v2) are confirmed. DOIs and arXiv ids all match their titles, authors and years. The prior/concurrent labels for LipGER (2024-06-06), Whisper-Flamingo (2024-06-14), Su 2026 and M2S-AVSR are right.

## Findings

1. **Major: standing at publication is wrong. A better matched prior result exists in the source the review cites.**
   Text at fault: Verdict, "was level with the best earlier audio-visual result trained on the 433 labelled LRS3 hours, Whisper-Flamingo's 1.1%". Also verdict.json `at_publication: "level with the best"`, `prior_best: "1.1% at 433 hours"`, and the same claim in linkedin.txt.
   Evidence: Whisper-Flamingo v3 Table 3 (wiki arxiv-2406.10082, line 327) has "Whisper-Flamingo, Fine-tuned w/ noise, Beam 1 ... 433 / 1,759 ... 1.0 / 0.86". The 1.1% the review uses is the noise-free fine-tune. AVGER itself trains on a 1:1 noisy/clean mix (p. 6), so the noise-trained 1.0% is the closer match, and it beats 1.10%. The same table also lists Llama-AVSR (arXiv:2409.12319, first public 2024-09-18, so [concurrent]) at 0.95% / 0.77% AVSR at 433 / 1,756 h (Llama-AVSR text, "Llama-AVSR Whisper + AV-HuBERT V 57 433 0.95"). The review never mentions it.
   Fix: change standing to "behind". Suggested wording: "1.10% was behind Whisper-Flamingo's 1.0% at 433 h (noise-trained, beam 1) and its 0.76% at 1,759 h; [concurrent] Llama-AVSR reported 0.95% / 0.77%". Update verdict.json `at_publication`, `prior_best`, `basis` and `short`, the LinkedIn text and the Appendix "Standing" line. Add Llama-AVSR as a [concurrent] reference.

2. **Major: the M07 state-of-the-art line wrongly says LipGER has no LRS3 result.**
   Text at fault: "At publication no earlier LLM corrector reported an LRS3 audio-visual result".
   Evidence: LipGER (Interspeech 2024, prior) Table 1 reports LRS3 test-real with the Auto-AVSR audio recogniser. WER goes from 1.2% to 1.1% with LipGER (also 1.1% for LipGER-LR and LipGER-All), and on LRS3 test-simu from 16.9% to 12.2%. That is an LLM corrector conditioned on lip video with an LRS3 result before AVGER, at the same 1.1% clean WER. Its first pass and training data differ (audio-only Auto-AVSR; the LipHyp noise simulation).
   Fix: replace the sentence. Suggested wording: "The only earlier LLM corrector with an LRS3 result, LipGER, reached 1.1% on the original test set from a 1.2% audio-only first pass, with different first pass and noise [6]; on the same AV-HuBERT model the best earlier fusion was MSRL ...". The "first demonstration" reasoning should then rest only on feeding both streams.

3. **Minor: the 7.8% and 22.7% averages come from rounded means.**
   Text at fault: "over the four noisy levels the cut is 7.8% relative, against 22.7% for UADF<!--calc-->". The same figure appears in linkedin.txt.
   Evidence: 7.8% is 1 - 11.8/12.8, which uses rounded averages. 22.7% is UADF's own Avg row. From the unrounded Table 1 cells the cuts are 1 - 47.0/51.2 = 8.2% for AVGER and 1 - 39.7/51.2 = 22.5% for UADF.
   Fix: "about 8% relative (47.0 against 51.2 summed WER), against 22.5% for UADF<!--calc-->". Alternatively, say the figures are taken from the rounded mean WERs (11.8%, 12.8%, 9.9%).

4. **Minor: the today value at 1,759 h drops its condition in the body.**
   Text at fault: Verdict, "the best result is 0.65% at 1,759 hours [4]". The same figure appears in linkedin.txt.
   Evidence: M2S-AVSR Table III gives 0.65% only with synthesized multi-view training data (ms1,759 h). On real LRS3+VoxCeleb2 it gives 0.68%, tied with Su 2026's 0.68%. verdict.json states the condition; the body and LinkedIn do not.
   Fix: "0.65% at 1,759 hours with synthesized multi-view training data (0.68% on the real 1,759 h) [4]".

5. **Minor: the train/test merge is stated more strongly than the paper's own numbers allow.**
   Text at fault: Verdict, "As written, the training pool merges the LRS3 training and test sets (p. 5)". verdict.json `short`: "its training pool may include test clips".
   Evidence: the quote is exact. But the same paragraph gives pretrain 408 h, trainval 30 h and test 0.9 h. A 270 h + 1 h pool after dropping clips over 20 s can only come from pretrain plus trainval, and the 0.9 h test set is "maintained". So the likelier reading is a wording slip for "pretraining and training(-validation)", not test leakage. The review's claims bullet ("If 'test' means the pretraining split ...") points to this but does not cite the hours. The stronger point stays valid: the N-best lists for training clips come from an AV-HuBERT fine-tuned on those clips.
   Fix: in the Verdict and `short`, present it as an ambiguity and cite the hours. Suggested wording: "the data section says training and test sets were merged, although its 270 h + 1 h figures fit the pretraining and training sets". Lead with the N-best mismatch.

6. **Minor: LinkedIn overstates the copied columns.**
   Text at fault (linkedin.txt): "The comparator columns of the main table are identical to UADF's published table".
   Evidence: only the AV-HuBERT and UADF columns match UADF Table 6. The GER column (33.6/13.6/4.4/2.3/1.31) is not in UADF Table 6.
   Fix: "The AV-HuBERT and UADF columns of the main table are identical to UADF's published table".

7. **Minor: the review misses an internal inconsistency in the WERR definition.**
   Missing from "Where the claims outrun the evidence".
   Evidence: Metrics (p. 6) says "a higher WERR signifies a greater improvement relative to the GER approach". All Table 1/2/3 WERR values are relative to AV-HuBERT (e.g. 1.45 to 1.10 gives 24.1%). Against GER the clean gain is 16.0%<!--calc-->. The abstract's "24% ... compared to them" rests on this.
   Fix: add one bullet that names the baseline mismatch.

8. **Minor: format and consistency of the changed slots.**
   Text at fault: the JSON lists M03 and M06 as `changed`, but the body has a `###` section only for M07. The M12 table row also says the paper departs from the usual approach ("comparator columns from UADF Table 6" against "comparators rerun or matched") yet gives `standard`.
   Evidence: review-format.md requires one `###` per changed component, opening with Usual approach / State of the art. The M12 departure is itself raised as a claims-outrun item.
   Fix: either add two-line sections for M03 (WER + CMD losses) and M06 (segment-wise Q-Former), or move them to incidental and keep them table-only. Set M12 to "not reported" for rerun comparators, or justify `standard`.

Body length: 6,929 characters before the Appendix (within 2,500-7,000). No banned words before the Appendix. `short` has no slot codes. English only.

Count: 8 findings (2 major, 6 minor).
