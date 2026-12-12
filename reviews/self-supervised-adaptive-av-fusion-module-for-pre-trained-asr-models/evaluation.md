Evaluator: a language model separate from the writer

# Evaluation: Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models (arxiv-2312.13873)

Checked against: the target's source text (arXiv:2312.13873v1, Table 1, Secs. 3.2, 4, 5), Shi et al. 2022 (arxiv-2201.01763, Table 5), AVGER (arxiv-2501.04038, Table 1 and Sec. 4), the same group's later paper (arxiv-2502.01709, Table I and Sec. V.A), MSRL (arxiv-2212.05301, Tables 2-3), UniVPM (arxiv-2306.10563, Table 1), V-CAFE (arxiv-2207.06020), Whisper-Flamingo (arxiv-2406.10082, Table 3), and the M03 audit. All nine DOIs resolve to the stated titles, venues, years and pages, and all arXiv ids match their titles and first-public dates. The body measures 6,897 characters. No banned or pipeline words appear before the Appendix. `short` has no slot codes.

Recomputation from Table 1, used for findings 9 and 10. Each row has 15 noisy cells. The means are: row 1 22.9, row 4 21.2, row 5 17.7, row 8 20.7. Pooled over both pairs (30 cells), the paper's systems average 21.0 and AV-HuBERT 20.3. Per-cell relative changes averaged by category give babble -8.9, music+natural 22.3 and sidespeaker 11.2, and (11.2+22.4-8.8)/3 = 8.3. The 39.5-point gap (100.9 vs 61.4) is also correct. Every `<!--calc-->` marker sits on a sentence that holds its own arithmetic.

## Findings

1. **Major. The "today" anchors in the standing omit the conditions that decide them.**
   - Text at fault (Verdict sentence 1, `standing.today`, M03/M06 "State of the art" lines, table cells, linkedin.txt): "today the best LRS3 result with MUSAN babble at 0 dB is 3.7% (AVGER [3], [later])".
   - Evidence: AVGER is generative error correction with a language model on top of an AV-HuBERT recogniser. It uses AV-HuBERT's SNR definition and LRS3 with 433 h of labels. It also uses its own LRS3 re-split: "we combined the original training and test sets from LRS3 ... re-divided the dataset into a new 270h training set, and a 1h validation set, and maintained the original 0.9h test set" (Sec. 4).
   - The 4.7% from [4] uses VoxCeleb2 pretraining and 430 h of LRS3 labels. The paper's own number uses 30 h, its own pause-excluded SNR, and no LM correction.
   - With 433 h, results below 16.3% already existed before the target: UniVPM [prior, 2023-06] reports 4.0% at MUSAN babble 0 dB (arxiv-2306.10563, Table 1), and AV-HuBERT Large reports 5.0% (arxiv-2201.01763, Table 5). Read as written, "16.3% then, 3.7% today" suggests field progress that is mostly a difference in labels, SNR definition and post-correction.
   - Fix: state the deciding conditions in the standing, the Verdict and both SotA lines. For example: "today, with 433 h of labels, AV-HuBERT's SNR definition and LLM error correction on its own LRS3 re-split, 3.7% (AVGER [3], [later])". Add "433 h labels" to the table cells, or use "–" if the table must stay at the 30 h condition. Mirror the change in linkedin.txt.

2. **Minor. "On the same mixtures" is stated as fact, but the review itself says it is unestablished.**
   - Text at fault (Verdict sentence 1, linkedin.txt): "behind AV-HuBERT Large with 30 h of labels on the same mixtures (12.8%, Table 1 ...)".
   - Evidence: the review's own "SNR definition" paragraph says "the paper does not say how these rows were produced", and the first question asks exactly this. The paper says only "For all variants, we select the same input data from the official testset of LRS3-Ted dataset" (Sec. 4).
   - Fix: write "behind the AV-HuBERT Large 30 h row of the paper's Table 1, reported on the same test inputs (12.8%)".

3. **Minor. A stronger 30 h prior exists under AV-HuBERT's SNR definition.**
   - Text at fault (Verdict, `standing.prior_best`): "7.3% under its own SNR definition [2]".
   - Evidence: MSRL (Chen et al., arXiv:2212.05301, Dec 2022, prior) reports 6.36% for its Large model with 30 h of labels at MUSAN babble 0 dB on LRS3 (Tables 2-3). It builds on AV-HuBERT and uses the same noise sources. 7.3% is the best AV-HuBERT figure, not the best prior.
   - The standing is otherwise matched on what Table 1 controls: test inputs, the paper's SNR definition, and 30 h of fine-tuning labels for AV-HuBERT. It is not matched on pretraining. The paper uses Whisper plus 400 h of LRS3 audio-video without labels and 30 h with Whisper targets.
   - Fix: name MSRL 6.4% as the best 30 h prior under AV-HuBERT's definition, or write "7.3% for AV-HuBERT itself". Keep the 12.8% Table 1 pair as the matched comparison.

4. **Minor. The authors' later comparison reverses the babble deficit, and the review leaves this out.**
   - Text at fault (Verdict, M03 SotA line): "the authors' own module retrained on 430 h reaches 4.7% [4]".
   - Evidence: in [4], Table I, the retrained module scores 4.7% against 5.8% for AV-HuBERT Large at babble 0 dB. The authors report "an average reduction in WER of 2.1%" across noise types (Sec. V.A). The AV-HuBERT values there are copied from the official paper on different splits, which the authors concede.
   - The paper's babble deficit at 30 h therefore did not persist when labels matched AV-HuBERT's 433 h. That bears on the M03/M06 positions.
   - Fix: add one clause, e.g. "where it is below AV-HuBERT Large's published 5.8% (values copied from [2], different splits)".

5. **Minor. The review credits [4] with something [4] does not say.**
   - Text at fault ("What the field needs next"): "under AV-HuBERT's SNR definition, as the authors' later retraining [4] adopted."
   - Evidence: [4] says only "Following the AV-HuBERT methodology, we generate babble noise by merging 30 speech samples" (Sec. III.C). It does not say how pauses are treated in the SNR.
   - Fix: write "under AV-HuBERT's noise and SNR recipe", and drop "as the authors' later retraining adopted".

6. **Minor. The M03 verdict does not say which rule blocks `ahead`.**
   - Text at fault (M03): "none keeps it frozen behind a module that rewrites its input (Appendix)" ... "The placement is new in AVSR reuse; the mechanism is not ... Verdict: standard."
   - Evidence: within the stated AVSR-reuse topic, 0 of 8 prior designs share the design, which on its face meets rule (a). `standard` is still right. Kim et al. 2023 [7] already trains a visual front-end that writes a frozen recogniser's mel input. Mimic loss [8] already trains a front-end before a fixed recogniser on its clean-speech outputs. The only new element is feeding noisy audio and video together to that front-end. There is also no matched result in its favour: it is behind AV-HuBERT at babble 0 dB, on one dataset, with no repeated runs. `ahead` by design with [6]/[7] as "partial priors" would overstate the novelty.
   - Fix: add "in AVSR" to the Usual-approach sentence ("none in AVSR keeps it frozen..."). End the section with the basis: "Standard: [7] already rewrites a frozen recogniser's input from video, so the only new element is the audio-plus-video input, and it is not shown to beat the usual design on a matched condition."

7. **Minor. The M06 section misses its closest prior.**
   - Text at fault (M06): "visually guided enhancement ahead of recognition dates back to AE-MSR [5]".
   - Evidence: V-CAFE (Hong, Kim, Yoo, Ro, Interspeech 2022, arXiv:2207.06020, prior) uses visual context through attention to build a noise-reduction mask that enhances noisy audio features before an AVSR encoder-decoder, evaluated on LRS3. That is closer to the paper's cross-attention enhancement than AE-MSR. It sits in the M03 population but was excluded as a keyword match only.
   - Fix: name V-CAFE as the closest prior. It enhances features with cross-modal attention but trains jointly with the recogniser, unlike the paper's frozen stage. The verdict stays standard.

8. **Minor. The M02 priors are correct but come only from lip reading and audio-only work.**
   - Text at fault (M03 section, M02 sentence): "Recogniser outputs in place of transcripts (M02) were shown for lip reading by Afouras et al. [9]".
   - Evidence: Afouras 2020 (KL/CTC distillation from an ASR teacher, no transcripts) and mimic loss (2018) are valid priors, and the dates are right. The target's own reference [22], Auto-AVSR (arXiv:2303.14307, Mar 2023, prior), trains AVSR on ASR-generated labels. That is the AVSR-internal precedent for replacing transcripts with recogniser outputs.
   - Fix: add Auto-AVSR (target ref. [22]) next to [9]. The paper's multi-level targets (mel, encoder, logits) from the same recogniser on clean audio are closest to mimic loss [8]. Say so once.

9. **Minor. The averaging method is stated as the authors' method, but the paper does not define it.**
   - Text at fault ("The 8.3% average"): "It is the mean of three category averages of per-cell relative changes".
   - Evidence: the paper does not say how the averages were formed (Secs. 4-5). The recomputation above reproduces the paper's category figures to within 0.1 point and 8.3 exactly, so the claim holds, but it is the reviewer's reconstruction.
   - Fix: write "It matches the mean of three category averages of per-cell relative changes ...<!--calc-->".

10. **Minor. `short` overgeneralises the mean-WER result.**
    - Text at fault (`short`): "mean error favours AV-HuBERT."
    - Evidence: this holds pooled (21.0 vs 20.3) and for the larger pair (20.7 vs 17.7). For the base pair the mean favours the paper (21.2 vs 22.9), as the review's own body says.
    - Fix: write "mean error over all noisy conditions favours AV-HuBERT, clearly so for the larger pair".

11. **Minor. "30 noisy cells" is ambiguous.**
    - Text at fault (Verdict, linkedin.txt): "over the same 30 noisy cells mean WER is 21.0% against 20.3%".
    - Evidence: Table 1 has 15 noisy cells per row, so 30 means pooling both model-size pairs. A reader may take it to mean 30 conditions.
    - Fix: write "pooled over both size pairs (15 noisy cells each)".

Points checked with no finding:
- linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/self-supervised-adaptive-av-fusion-module-for-pre-trained-asr-models and matches the review. It carries over findings 1, 2 and 11.
- Prior/concurrent/later labels are right: target first public 2023-12-21; AVFormer 2023-03 and Kim 2023-02 are prior; Whisper-Flamingo 2024-06-14 is concurrent; AVGER 2025-01 and [4] 2025-02 are later.
- The M03 count of 5 of 8 has its denominator in the Appendix.
- No M12 section is included, which is correct here.
- The table puts "–" in every slot without a same-condition SotA value.

Count: 11 findings (1 major, 10 minor).
