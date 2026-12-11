Evaluator: a language model separate from the writer

# Evaluation: VisG AV-HuBERT (arxiv-2604-00982-visg)

Date: 2026-12-11. Inputs: visg-av-hubert-viseme-guided-av-hubert.md, verdict.json, slots.json, .json, extra.json, M02 audit, notes.json, plan.json, claims.md, linkedin.txt. Sources checked: target text (arXiv v1, sha256 6deca537..., the version the review cites), Shi et al. 2022 (arxiv-2201.01763), Kim et al. 2024 (arxiv-2407.03563), MoHAVE (arxiv-2502.10447), UniVPM (arxiv-2306.10563), Peymanfard 2023, LipGen, CAV2vec (arxiv-2504.18539); DOIs against Crossref.

Version check: the source text is the target itself (arXiv:2604.00982 v1, 1 April 2026, with supplement). Passed.

Gate re-run (read-only): check_review.py gives 0 FAIL, 1 WARN (9 papers read besides the target; budget 8); body 6,943 characters.

## Findings

### 1. (major) Noisy-LRS3 standing compares numbers from different test-noise mixings and a different babble basis as if like-for-like
Text at fault (Verdict, sentence 1, and verdict.json `standing`/`short`, linkedin.txt para 2): "averages 5.49% WER ... against 5.8% published for AV-HuBERT Large [2] and 4.2% for the best earlier system on an AV-HuBERT encoder [3]".
Evidence:
- The protocols are the same on paper: MUSAN babble, music and natural noise plus LRS3 speech noise, SNRs {-10,-5,0,5,10}, the four types weighted equally. The target's "Random Noise" is MUSAN noise (Sec. 4.1, following [26]=Shi 2022). Kim 2024 Table 1 gets 5.8 from (10.3 + 4.6 + 2 x 4.1)/4, where Music+Natural is averaged. That basis matches the target's four-type mean.
- The test-noise draw is not the same. The target's own re-run of AV-HuBERT Large on its mixing averages 6.00% over the 20 Table 3 cells <!--calc-->. Shi/Kim report 5.8% for that checkpoint and MoHAVE's re-run (Table 2) reports 5.7%. The -10 dB speech cell is 13.59% against 11.4% in both [2] and MoHAVE Table 5. The review states this mismatch itself ("the test-noise mixing differs from the published protocol", claims-outrun bullet 4). It still sets 5.49 beside 5.8/4.9/4.2 with no qualification.
- Like-for-like gains, each measured against the same paper's own AV-HuBERT Large baseline: VisG 6.00 to 5.49 (-8.5%, or -3.9% against the matched-recipe baseline); CMA [7] 5.8 to 4.9 (-16%); MoHAVE-Large 5.7 to 4.5 (-21%) <!--calc-->. "Below the best" survives, but the evidence for it is these relative gains, not the raw 5.49 vs 4.2.
- The 4.2% basis is uncertain. MoHAVE Table 3 lists "+ CMA (Kim et al., 2024) 8.1 2.9 3.7 4.6". That is CMA's LRS3-synthesised-babble value (Kim 2024 Table 1, green: babble 8.1, N-WER 4.6), not its MUSAN-babble 4.9, which the review uses as [7]. So the row "+ CMA + MoHAVE ... 4.2" sits in a table that mixes the two babble bases. The only MoHAVE value with a stated MUSAN basis and per-SNR detail is MoHAVE-LARGE 4.5% (Table 2/Table 5). 4.2 also combines CMA's cross-modal-attention fine-tuning with a 1.0B-total (553M active) MoE decoder, against VisG's 484M.
Fix:
- Rewrite Verdict sentence 1, `standing` and `short`. Give VisG's average next to its own re-evaluated AV-HuBERT Large (6.00% <!--calc-->) and state that the published 5.8% and MoHAVE's 5.7% come from different noise draws.
- Compare relative reductions over each paper's own baseline.
- Use MoHAVE-LARGE 4.5% (Table 2, MUSAN babble) as the cleanly matched best value. Cite 4.2% only with "CMA + MoHAVE, 1.0B-parameter MoE, babble basis not stated in MoHAVE Table 3", or drop it.
- Apply the same changes to linkedin.txt. "4.2% for MoHAVE" there is wrong: MoHAVE alone is 4.5%, and 4.2% is CMA + MoHAVE.

### 2. (major) The closest prior, UniVPM, is missing: viseme-structured fine-tuning of AV-HuBERT Large for noisy AVSR on the same benchmark, at 5.2%
Text at fault (M02 section): "Of the four exceptions ..."; "What is new is the placement ... which none of the 237 earlier and 40 [concurrent] AVSR decoders use (Appendix)"; Appendix: "Known-item recall over the AVSR decoders the target cites: 1.0 (9 of 9 ...)".
Evidence:
- Hu et al., "Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust AVSR", ACL 2023 (arxiv-2306.10563 / acl-2023-848-univpm, in the collection and in the topic table's candidates). It is cited by the target as [20] in Sec. 1 and Sec. 2.1: "the domain remains largely under-explored [7,20]".
- It fine-tunes AV-HuBERT Large with L = L_ASR + λ_GAN·L_GAN + λ_rec·L_rec + λ_var·L_var (Sec. 3.5, Eq. 12). Its viseme and phoneme banks come from online balanced clustering, and an adversarial mutual-information objective maps visemes to phonemes. These are training-time viseme-structured objectives on the AVSR model.
- On the same LRS3 noisy benchmark it reaches N-WER 5.2% (noisy pre-training), as cited in Kim 2024 Table 1 and MoHAVE Table 3. That is a prior result better than VisG's 5.49%.
- It is neither among the audit decisions (32 entries) nor among the 9 known-item seeds. "9 of 9 AVSR decoders the target cites" is therefore incomplete.
Fix:
- Classify UniVPM under the inclusion rule. Its targets are unsupervised clusters used during fine-tuning, which the stated boundary (cluster targets in pre-training only) does not exclude. Update 233/237 and the exception count if it qualifies, or state the boundary that excludes it.
- Name it in the M02 section as the nearest prior (viseme-informed AV-HuBERT fine-tuning for noise robustness, 5.2%).
- Add it to the standing as a better prior viseme-based result.
- Add it to the known-item seeds and recompute recall.

### 3. (major) Test-set selection of α and of the noise recipe is evident in the paper, but the review leaves it as a question
Text at fault (Questions): "Which data selected α, the noise recipe and the checkpoint?"
Evidence:
- Table 5's rows match the LRS3 test results. The Large baseline row (15.91, 6.965, 3.03, 2.07, 1.72, clean 1.4) matches the SNR-wise means of the Table 3 test cells at -10 and -5 dB (15.91, 6.96) and is close at 0 to 10 dB (3.30, 2.08, 1.75; 0 dB looks transposed) <!--calc-->. Its clean value equals the clean test WER in Table 2. The selected VisG Large row (α = 0.15) also equals the Table 3 test mean at -10 dB (13.96) and the clean test WER (1.38).
- The α grid (Table 5), the sub-network depth (Table 8) and the noise-recipe grid (Table 9, which repeats the same baseline row) were therefore scored on the LRS3 test set. Sec. 7 says α was chosen by "balanced improvements across both clean and noisy conditions". The released configuration selects checkpoints on valid (notes t58), so only the checkpoint is selected on held-out data.
- This is the M12 case the format allows: selection on test data undoes the paper's conclusion that viseme guidance improves noisy WER. The matched-recipe margin is only 5.72 to 5.49 <!--calc-->.
Fix: move this from Questions to "Where the claims outrun the evidence", stating that the baseline row of Tables 5 and 9 is the Table 3 test-set mean, so α, depth and noise recipe were tuned on the test set. Keep only the checkpoint part as a question.

### 4. (minor) Internal inconsistency in the target, not reported
Text at fault: none (omission in "Where the claims outrun the evidence").
Evidence: Table 5 (α = 0.15, Large) and Table 9 (p = 0.3, -2.5 dB, Large) give 7.89% at -5 dB, and Table 8 gives "17.89". The mean of VisG Large's Table 3 cells at -5 dB is 6.67%, and at 0 dB it is 3.06% against 3.31% in Tables 5 and 9 <!--calc-->. Both tables claim to report the selected model averaged over noise types. With 7.89, the selected configuration would be worse than the baseline (6.965) at -5 dB.
Fix: add one bullet noting that the selected model's -5 dB value disagrees between Table 3 and Tables 5, 8 and 9.

### 5. (minor) [7] is described as "training-only video targets", but it also adds inference-time modules
Text at fault (M02 State of the art; slots M02 sota; standing basis): "Training-only video targets on the same AV-HuBERT Large backbone reached 4.9%".
Evidence: Kim 2024 adds "Cross-modal attention modules ... to enrich video features with audio information" between the front ends and the encoder (Abstract, Sec. 3.1). These stay in the model at test time. Its fine-tuning also always adds noise at 0 dB (Sec. 4.1: "we sample 0 dB SNR noise and always add it"), not the 0.25 probability.
Fix: write "temporal-dynamics losses with added cross-modal attention modules, fine-tuned from the same noisy-pretrained AV-HuBERT Large checkpoint with noise always added at 0 dB". Mention the different noise recipe in the M03 section, since it bears on the claim that the recipe carries the gain.

### 6. (minor) M03 and M12 state-of-the-art cells are system-level, not component-level
Text at fault (table): M03 "[3] 4.2% average noisy WER on an AV-HuBERT encoder (2025)"; M12 "[3] 4.2% average noisy WER (2025)".
Evidence: MoHAVE's 4.2% is not a result of a noise-augmentation recipe (MoHAVE trains with SNR ~ N(0,5) at 25%, Sec. 5.1). M12 is evaluation design, not a WER. The rule allows a state-of-the-art cell only for the same task and condition.
Fix: set both cells to "–", or for M03 cite a matched recipe comparison. Keep the system-level value in `standing`.

### 7. (minor) Process note in JSON
Text at fault (extra.json verification_status.quotes): "released-code conditions not checked against text".
Evidence: process wording ("not checked") is banned in JSON values.
Fix: drop it or reword it as a plain fact about the source ("decoding settings from the released configuration").

## Checked and correct
- All target numbers in the body match the text: 13.59/6.60/51.4%; 6.29; 30.00 to 33.26; 58.0% CER; 27.1 to 24.13 (11% <!--calc-->) and 39.89 to 31.09 (22% <!--calc-->); p = 0.3 at -2.5 dB; 162M/484M.
- The averages are correct: VisG Large 5.49, matched baseline 5.72, 11 better / 9 worse; Base 10.27 vs 10.29 <!--calc-->.
- Quotes from Sec. 2.2 and Sec. 9.1 are exact.
- Prior numbers are correct: Peymanfard Table III 45.12 to 42.63 (beam WER, Persian Arman-AV); LipGen +0.4%; Sterpu "7% and 30%".
- All six DOIs resolve to the stated titles, venues, pages and years.
- arXiv ids match their titles.
- Prior/[concurrent] labels are right: the target is first public 2026-04, and [8] (2025-09) is prior.
- No banned wording before the Appendix. `short` has no slot codes.
- No stronger later result on the same protocol was found. CAV2vec (ICLR 2025) uses added visual corruption.

## linkedin.txt against the review
It matches the review except where findings 1 and 2 apply: the raw 5.49 vs 5.8/4.9/4.2 comparison without the protocol caveat, "4.2% for MoHAVE" (this is CMA + MoHAVE; MoHAVE alone is 4.5%), and no mention of UniVPM (5.2%, viseme-based, prior). Update it after the review is fixed.

Count: 7 findings (3 major, 4 minor).
